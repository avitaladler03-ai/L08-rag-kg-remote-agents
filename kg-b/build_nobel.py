"""Build nobel.xlsx from Wikipedia.

Run:  uv run --with pandas --with lxml --with openpyxl --with requests python build_nobel.py
"""
import re
import sys
import time
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from io import StringIO
from pathlib import Path
from urllib.parse import unquote

import pandas as pd
import requests
from lxml import html
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
OUT = HERE / "nobel.xlsx"
COUNTRIES_XLSX = HERE.parent / "kg-a" / "countries.xlsx"
UA = {"User-Agent": "NobelTableBuilder/1.0 (educational course script; python-requests)"}
URL_BY_COUNTRY = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates_by_country"
URL_LAUREATES = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates"
FIRST_YEAR = 2000

# Wikipedia name -> name used in ..\kg-a\countries.xlsx (Info sheet)
COUNTRY_ALIASES = {
    "China, People's Republic of": "China",
    "China, Republic of": "Taiwan",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste",
    "Myanmar (Burma)": "Myanmar",
    "Russia and Soviet Union": "Russia",
    "Russia/ USSR": "Russia",
    "Russia/USSR": "Russia",
}
CATEGORY_ALIASES = {
    "Economics": "Economic Sciences",
    "Economic sciences": "Economic Sciences",
    "Medicine": "Physiology or Medicine",
    "Physiology and Medicine": "Physiology or Medicine",
}
CATEGORIES = ["Physics", "Chemistry", "Physiology or Medicine", "Literature",
              "Peace", "Economic Sciences"]


def fetch(url):
    r = requests.get(url, headers=UA, timeout=60)
    r.raise_for_status()
    return r.text, datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def clean(s):
    s = re.sub(r"\[[^\]]*\]", "", s or "")          # footnote markers
    return re.sub(r"\s+", " ", s).strip()


def norm_name(s):
    s = unicodedata.normalize("NFKD", clean(s)).encode("ascii", "ignore").decode()
    s = re.sub(r"^(Sir|Dame|Lord)\s+", "", s)
    return re.sub(r"[^a-z]", "", s.lower())


def href_key(a):
    h = a.get("href", "")
    return unquote(h.rsplit("/wiki/", 1)[-1]).replace("_", " ") if "/wiki/" in h else None


def resolve_titles(titles):
    """Map article titles to their canonical title (follows redirects) via the MediaWiki API."""
    out = {}
    titles = sorted(set(titles))
    for i in range(0, len(titles), 50):
        chunk = titles[i:i + 50]
        params = {"action": "query", "titles": "|".join(chunk), "redirects": 1,
                  "format": "json", "formatversion": 2, "maxlag": 5}
        for attempt in range(6):
            time.sleep(1)                       # be polite to the API
            r = requests.get("https://en.wikipedia.org/w/api.php", headers=UA,
                             timeout=60, params=params)
            if r.status_code != 429:
                break
            time.sleep(int(r.headers.get("Retry-After", 2 ** attempt * 5)))
        r.raise_for_status()
        q = r.json()["query"]
        step = {}
        for kind in ("normalized", "redirects"):
            for m in q.get(kind, []):
                step[m["from"]] = m["to"]
        for t in chunk:
            seen, cur = set(), t
            while cur in step and cur not in seen:
                seen.add(cur)
                cur = step[cur]
            out[t] = cur
    return out


def map_country(name, valid):
    name = COUNTRY_ALIASES.get(name, name)
    return name if name in valid else None


# ---------------------------------------------------------------- inputs
valid_countries = set(pd.read_excel(COUNTRIES_XLSX, sheet_name="Info")["Country"].dropna())

page_bc, ret_bc = fetch(URL_BY_COUNTRY)
page_l, ret_l = fetch(URL_LAUREATES)
doc_bc = html.fromstring(page_bc)
doc_l = html.fromstring(page_l)

# ---------------------------------------------------------------- 1. ByCountry
summary = None
for t in doc_bc.xpath('//table[contains(@class,"wikitable")]'):
    hdr = clean(" ".join(t.xpath(".//tr[1]//th//text()")))
    if hdr.startswith("Country") and "Number of Nobel laureates" in hdr:
        summary = t
        break
assert summary is not None, "summary table not found"

by_country, bc_dropped, bc_unparsed = [], [], []
for tr in summary.xpath(".//tr")[1:]:
    cells = tr.xpath("./td|./th")
    if len(cells) < 2:
        continue
    wname = clean(cells[0].text_content())
    raw = clean(cells[1].text_content())
    if not wname:
        continue
    m = re.fullmatch(r"(\d+)(?:\s*\(\d+\))?", raw)   # "426 (429)" -> 426 laureates
    country = map_country(wname, valid_countries)
    if country is None:
        bc_dropped.append(f"{wname} ({raw})")
        continue
    if not m:
        bc_unparsed.append(f"{country}: '{raw}'")
        by_country.append((country, None))
        continue
    by_country.append((country, int(m.group(1))))
df_bc = pd.DataFrame(by_country, columns=["Country", "Laureates"])
assert not df_bc["Country"].duplicated().any(), df_bc[df_bc["Country"].duplicated()]

# ---------------------------------------------------------------- country lists
# per country section: <ol><li><a>Name</a>[*], [born in ...,] Category, Year</li>
list_entries = []             # (article, name, year, category, country)
list_dropped = set()
for sec in doc_bc.xpath("//section[@data-mw-section-id]"):
    h = sec.xpath("./div/h2|./div/h3")
    if not h:
        continue
    lis = sec.xpath("./ol/li")
    if not lis:
        continue
    wname = clean(h[0].text_content())
    country = map_country(wname, valid_countries)
    for li in lis:
        text = clean(li.text_content())
        m = re.search(r",\s*([A-Za-z ]+?),\s*(\d{4})\s*$", text)
        if not m:
            continue
        year = int(m.group(2))
        cat = CATEGORY_ALIASES.get(m.group(1).strip(), m.group(1).strip())
        if year < FIRST_YEAR:
            continue
        if country is None:
            list_dropped.add(wname)
            continue
        a = li.xpath("./a[1]")
        name = clean(a[0].text_content()) if a else text.split(",")[0]
        list_entries.append((href_key(a[0]) if a else None, name, year, cat, country))

# ---------------------------------------------------------------- 2. Laureates
main = None
for t in doc_l.xpath('//table[contains(@class,"wikitable")]'):
    hdr = clean(" ".join(t.xpath(".//tr[1]//th//text()")))
    if hdr.startswith("Year") and "Physics" in hdr:
        main = t
        break
assert main is not None, "main laureates table not found"
headers = [clean(" ".join(th.itertext())) for th in main.xpath(".//tr[1]/th")]
headers = [CATEGORY_ALIASES.get(h, h) for h in headers]
assert headers[1:] == CATEGORIES, headers

main_entries = []             # (article, name, year, category)
for tr in main.xpath(".//tr")[1:]:
    cells = tr.xpath("./td|./th")
    if len(cells) != len(headers):
        continue
    ym = re.match(r"\d{4}", clean(cells[0].text_content()))
    if not ym or int(ym.group()) < FIRST_YEAR:
        continue
    year = int(ym.group())
    for cat, td in zip(CATEGORIES, cells[1:]):
        anchors = [a for a in td.xpath(".//a[@href]")
                   if not a.xpath("ancestor::sup") and "/wiki/" in a.get("href", "")]
        # sanity: one link per laureate (cells are "A; B; C")
        n_text = len([p for p in clean(td.text_content()).split(";") if p.strip()])
        assert len(anchors) == n_text, (year, cat, clean(td.text_content()))
        for a in anchors:
            main_entries.append((href_key(a), clean(a.text_content()), year, cat))

# join on the canonical Wikipedia article (redirects resolved), fallback on name
canon = resolve_titles([e[0] for e in list_entries + main_entries if e[0]])
by_href = defaultdict(set)     # (article, year, category) -> countries
by_name = defaultdict(set)     # (normalized name, year, category) -> countries
for art, name, year, cat, country in list_entries:
    if art:
        by_href[(canon.get(art, art), year, cat)].add(country)
    by_name[(norm_name(name), year, cat)].add(country)

rows, unmatched = [], []
for art, name, year, cat in main_entries:
    countries = (by_href.get((canon.get(art, art), year, cat)) if art else None) \
        or by_name.get((norm_name(name), year, cat))
    if not countries:
        unmatched.append(f"{name} ({year}, {cat})")
        rows.append((name, year, cat, None))
    else:
        for c in sorted(countries):
            rows.append((name, year, cat, c))

# list entries (2000+) that never joined to the main list -> report, never add silently
used = {(canon.get(a, a), y, c) for a, _, y, c in main_entries if a} | \
       {(norm_name(n), y, c) for _, n, y, c in main_entries}
orphans = sorted({f"{n} ({y}, {c}, {k})" for a, n, y, c, k in list_entries
                  if (canon.get(a, a), y, c) not in used and (norm_name(n), y, c) not in used})
df_l = pd.DataFrame(rows, columns=["Name", "Year", "Category", "Country"])
df_l = df_l.sort_values(["Year", "Category", "Name", "Country"], na_position="last",
                        key=lambda s: s.map(CATEGORIES.index) if s.name == "Category" else s)
multi = (df_l.dropna(subset=["Country"]).groupby(["Name", "Year", "Category"])
         .size().loc[lambda s: s > 1])

# ---------------------------------------------------------------- 3. ByCategory
uniq = df_l.drop_duplicates(["Name", "Year", "Category"])
df_cat = (uniq["Category"].value_counts().reindex(CATEGORIES, fill_value=0)
          .rename_axis("Category").reset_index(name="Count"))

# ---------------------------------------------------------------- 4. Sources
df_src = pd.DataFrame([
    ("ByCountry", URL_BY_COUNTRY, ret_bc),
    ("Laureates", URL_LAUREATES, ret_l),
    ("Laureates", URL_BY_COUNTRY, ret_bc),
    ("ByCategory", URL_LAUREATES, ret_l),
], columns=["Sheet", "URL", "Retrieved"])

notes = [
    f"Laureates: one row per (laureate, country). {len(multi)} laureate awards are linked to "
    f"two or more countries on Wikipedia's by-country page, so they appear once per country "
    f"({len(df_l)} rows for {len(uniq)} laureate awards).",
    "Laureates: Name/Year/Category from List_of_Nobel_laureates; Country from the "
    "per-country lists on List_of_Nobel_laureates_by_country (matched on the linked article).",
    f"Laureates: {len(unmatched)} laureates have no country on the by-country page, so their "
    f"Country cell is left empty: " + "; ".join(unmatched),
    "ByCountry: 'Laureates' is the number of laureates (first number) from the page's Summary "
    "table; the number of prizes in parentheses is not used.",
    "ByCategory: number of distinct laureate awards per category, years "
    f"{FIRST_YEAR}-today, counted from the Laureates sheet (not multiplied by countries).",
    "Country names were mapped to ..\\kg-a\\countries.xlsx (Info sheet): "
    + "; ".join(f"{k} -> {v}" for k, v in COUNTRY_ALIASES.items() if k != "Russia/USSR"),
]
if bc_dropped:
    notes.append("ByCountry: omitted (not a country in countries.xlsx): " + "; ".join(bc_dropped))
if bc_unparsed:
    notes.append("ByCountry: Laureates left empty because Wikipedia gives no single number: "
                 + "; ".join(bc_unparsed))
if list_dropped:
    notes.append("Laureates: country sections not in countries.xlsx, ignored: "
                 + "; ".join(sorted(list_dropped)))

# ---------------------------------------------------------------- write
wb = Workbook()
wb.remove(wb.active)


def add_sheet(name, df, table, widths=None):
    ws = wb.create_sheet(name)
    ws.append(list(df.columns))
    for rec in df.itertuples(index=False):
        ws.append([None if pd.isna(v) else v for v in rec])
    ref = f"A1:{get_column_letter(df.shape[1])}{len(df) + 1}"
    tab = Table(displayName=table, ref=ref)
    tab.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tab)
    ws.freeze_panes = "A2"
    for i, col in enumerate(df.columns, 1):
        w = max([len(str(col))] + [len(str(v)) for v in df[col].dropna()]) + 2
        ws.column_dimensions[get_column_letter(i)].width = min(w, 70)
    return ws


add_sheet("ByCountry", df_bc, "tblByCountry")
add_sheet("Laureates", df_l, "tblLaureates")
add_sheet("ByCategory", df_cat, "tblByCategory")
ws = add_sheet("Sources", df_src, "tblSources")
r = len(df_src) + 3
ws.cell(r, 1, "Notes")
for i, n in enumerate(notes, 1):
    ws.cell(r + i, 1, n)
wb.save(OUT)

# ---------------------------------------------------------------- report
print(f"Wrote {OUT}")
for name, df in [("ByCountry", df_bc), ("Laureates", df_l),
                 ("ByCategory", df_cat), ("Sources", df_src)]:
    print(f"  {name:<10} {len(df):>4} rows")
print(f"Multi-country laureates ({len(multi)}):")
for (n, y, c), k in multi.items():
    print(f"  {n} {y} {c}: " + ", ".join(df_l[(df_l.Name == n) & (df_l.Year == y)
                                               & (df_l.Category == c)].Country))
print(f"No country ({len(unmatched)}): " + "; ".join(unmatched))
print(f"By-country entries not matched to main list ({len(orphans)}): " + "; ".join(orphans))
print("ByCountry dropped:", bc_dropped, "| unparsed:", bc_unparsed,
      "| list sections dropped:", sorted(list_dropped))
