"""Build countries.xlsx from Wikipedia.

Run:  uv run --with pandas --with lxml --with openpyxl --with requests python build_countries.py
"""
import io
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

import pandas as pd
import requests
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

sys.stdout.reconfigure(encoding="utf-8")

UA = {"User-Agent": "CountriesXlsxBuilder/1.0 (educational script; python-requests)"}
WIKI = "https://en.wikipedia.org/wiki/"
API = "https://en.wikipedia.org/w/api.php"
OUT = Path(__file__).with_name("countries.xlsx")

PAGES = {
    "Population": "List_of_countries_and_dependencies_by_population",
    "Area": "List_of_countries_and_dependencies_by_area",
    "Continent": "List_of_sovereign_states_and_dependent_territories_by_continent",
    "Capital": "List_of_national_capitals",
}

# Display names in the population table that do not resolve to the same
# article title that the other pages link to.
ALIASES = {
    "Ireland": "Republic of Ireland",
    "Georgia": "Georgia (country)",
    "Micronesia": "Federated States of Micronesia",
    "Saint Martin": "Collectivity of Saint Martin",
}
# Extra article titles under which other pages list the same entity.
EXTRA_KEYS = {
    "Guernsey": ["Bailiwick of Guernsey"],
    "Saint Helena, Ascension and Tristan da Cunha": ["Saint Helena"],
}


def fetch(title):
    r = requests.get(WIKI + title, headers=UA, timeout=60)
    r.raise_for_status()
    return r.text


def tables(html_text):
    return pd.read_html(io.StringIO(html_text), attrs=None, match=".+",
                        flavor="lxml", extract_links="body")


def clean(s):
    if s is None or (isinstance(s, float) and pd.isna(s)):
        return ""
    s = re.sub(r"\[[^\]]*\]", "", str(s))          # footnote markers
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()


def cell(x):
    return x if isinstance(x, tuple) else (None, None)


def href_title(href):
    if not href or "/wiki/" not in href:
        return None
    t = unquote(href.split("/wiki/", 1)[1].split("#")[0])
    return t.replace("_", " ")


def resolve(titles):
    """Map titles -> canonical article titles (follows redirects)."""
    titles = sorted({t for t in titles if t and not re.search(r"[#<>\[\]|{}]", t)})
    out = {t: t for t in titles}
    for i in range(0, len(titles), 50):
        chunk = titles[i:i + 50]
        for attempt in range(6):
            resp = requests.post(API, headers=UA, timeout=60, data={
                "action": "query", "format": "json", "redirects": 1,
                "maxlag": 5, "titles": "|".join(chunk)})
            if resp.ok and resp.text.startswith("{") and "error" not in resp.json():
                break
            wait = resp.headers.get("Retry-After", "")
            time.sleep(int(wait) if wait.isdigit() else 15 * (attempt + 1))
        resp.raise_for_status()
        r = resp.json()["query"]
        time.sleep(1)
        step = {}
        for k in ("normalized", "redirects"):
            for m in r.get(k, []):
                step[m["from"]] = m["to"]
        for t in chunk:
            cur, seen = t, set()
            while cur in step and cur not in seen:
                seen.add(cur)
                cur = step[cur]
            out[t] = cur
    return out


def to_number(s):
    s = clean(s)
    m = re.match(r"^[\d,]+(\.\d+)?", s)
    if not m:
        return None
    v = float(m.group(0).replace(",", ""))
    return int(v) if v.is_integer() else v


def to_date(s):
    s = clean(s)
    for fmt in ("%d %b %Y", "%d %B %Y", "%b %Y", "%B %Y", "%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return s or None   # keep the source text if it is not a plain date


def main():
    retrieved = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    html = {k: fetch(v) for k, v in PAGES.items()}

    # ---------- Population (master list) ----------
    t = next(x for x in tables(html["Population"])
             if any("Location" in str(c) for c in x.columns))
    t.columns = [clean(c) for c in t.columns]
    pop = []
    for _, r in t.iterrows():
        name = clean(cell(r["Location"])[0])
        if not name or name == "World":
            continue
        # drop the sovereign/status suffix, e.g. "Guam (US)" -> "Guam"
        name = re.sub(r"\s*\([^()]*\)$", "", name)
        pop.append({"Country": name,
                    "Population": to_number(cell(r["Population"])[0]),
                    "Date": to_date(cell(r["Date"])[0])})

    # ---------- Area ----------
    t = next(x for x in tables(html["Area"])
             if any("Country / dependency" in str(c) for c in x.columns))
    ccol = next(c for c in t.columns if "Country / dependency" in str(c))
    acol = next(c for c in t.columns if str(c).startswith("Total"))
    area = []
    for _, r in t.iterrows():
        text, href = cell(r[ccol])
        area.append((clean(text), href_title(href), to_number(cell(r[acol])[0])))

    # ---------- Continent ----------
    from lxml import html as lh
    doc = lh.fromstring(html["Continent"])
    cont = []
    for tbl in doc.xpath('//table[contains(@class,"wikitable")]'):
        continent = clean(tbl.xpath("preceding::h2[1]")[0].text_content())
        for tr in tbl.xpath(".//tr"):
            cells = tr.xpath("./td|./th")
            if not cells:
                continue
            first = cells[0]
            txt = clean(first.text_content())
            if not txt or "↓" in txt or "↑" in txt or txt.startswith("Common and formal"):
                continue
            # "X → See X listing" rows are cross-listings of a country in a
            # second continent (transcontinental / disputed): keep them too.
            name = txt.split("→")[0].split(" – ")[0].strip()
            links = [a.get("href") for a in first.xpath(".//a[@href]")
                     if "/wiki/" in a.get("href") and "/wiki/File:" not in a.get("href")]
            if "→" in txt:
                links = []
            elif not links:
                continue
            cont.append((name, href_title(links[0]) if links else None, continent))

    # ---------- Capital ----------
    t = next(x for x in tables(html["Capital"])
             if any("City/Town" in str(c) for c in x.columns))
    caps = []
    for _, r in t.iterrows():
        city, chref = cell(r["City/Town"])
        ctext, href = cell(r["Country/Territory"])
        caps.append((clean(ctext), href_title(href), clean(city)))

    # ---------- match everything on canonical article title ----------
    strip = lambda s: re.sub(r"\s*\([^()]*\)$", "", s or "").strip()
    all_titles = ([ALIASES.get(p["Country"], p["Country"]) for p in pop]
                  + [x for v in EXTRA_KEYS.values() for x in v]
                  + [r[i] for rows in (area, cont, caps) for r in rows for i in (0, 1)]
                  + [strip(r[0]) for rows in (area, cont, caps) for r in rows])
    canon = resolve([t for t in all_titles if t and not t.startswith("File:")])
    key = lambda title: canon.get(title, title) if title else None

    master = {}                       # canonical title -> row index in pop
    for i, p in enumerate(pop):
        for k in [ALIASES.get(p["Country"], p["Country"])] + EXTRA_KEYS.get(p["Country"], []):
            master.setdefault(key(k), i)

    def match(text, title):
        """Row index for a (cell text, link title) pair: link first, then text."""
        for cand in (title, text, strip(text)):
            if cand and not cand.startswith("File:") and key(cand) in master:
                return master[key(cand)]
        return None

    area_by, cont_by, cap_by = {}, {}, {}
    # A row whose text is exactly the country name wins over a row that only
    # links to it (e.g. "Denmark" vs "Kingdom of Denmark" incl. Greenland).
    exact = {p["Country"]: i for i, p in enumerate(pop)}
    for text, title, val in area:
        if strip(text) in exact and exact[strip(text)] not in area_by:
            area_by[exact[strip(text)]] = val
    for text, title, val in area:
        i = match(text, title)
        if i is not None and i not in area_by:
            area_by[i] = val
    for text, title, c in cont:
        i = match(text, title)
        if i is not None and c not in cont_by.setdefault(i, []):
            cont_by[i].append(c)
    for text, title, city in caps:
        i = match(text, title)
        if i is not None and city and city not in cap_by.setdefault(i, []):
            cap_by[i].append(city)

    # The Antarctica section lists territorial claims; only use it when the
    # entity is not listed under any other continent.
    for i, v in cont_by.items():
        if len(v) > 1 and "Antarctica" in v:
            v.remove("Antarctica")

    # diagnostics
    def unmatched(rows):
        return sorted({r[0] for r in rows if match(r[0], r[1]) is None})
    print("Area rows not in population list:", unmatched(area))
    print("Continent rows not in population list:", unmatched(cont))
    print("Capital rows not in population list:", unmatched(caps))
    names = [p["Country"] for p in pop]
    print("Countries without area:", [n for i, n in enumerate(names) if area_by.get(i) is None])
    print("Countries without continent:", [n for i, n in enumerate(names) if not cont_by.get(i)])
    print("Countries without capital:", [n for i, n in enumerate(names) if not cap_by.get(i)])
    print("Multi-continent:", {names[i]: v for i, v in cont_by.items() if len(v) > 1})
    print("Multi-capital:", {names[i]: v for i, v in cap_by.items() if len(v) > 1})

    # ---------- write workbook ----------
    sheets = {
        "Population": (["Country", "Population", "Date"],
                       [[p["Country"], p["Population"], p["Date"]] for p in pop]),
        "Area": (["Country", "Area_km2"],
                 [[p["Country"], area_by.get(i)] for i, p in enumerate(pop)]),
        "Info": (["Country", "Continent", "Capital"],
                 [[p["Country"], "; ".join(cont_by.get(i, [])) or None,
                   "; ".join(cap_by.get(i, [])) or None] for i, p in enumerate(pop)]),
        "Sources": (["Sheet", "URL", "Retrieved"],
                    [["Population", WIKI + PAGES["Population"], retrieved],
                     ["Area", WIKI + PAGES["Area"], retrieved],
                     ["Info (Continent)", WIKI + PAGES["Continent"], retrieved],
                     ["Info (Capital)", WIKI + PAGES["Capital"], retrieved]]),
    }
    wb = Workbook()
    wb.remove(wb.active)
    for name, (header, rows) in sheets.items():
        ws = wb.create_sheet(name)
        ws.append(header)
        for row in rows:
            ws.append(row)
        ref = f"A1:{get_column_letter(len(header))}{len(rows) + 1}"
        tbl = Table(displayName="tbl" + name, ref=ref)
        tbl.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(tbl)
        for i, h in enumerate(header, 1):
            col = get_column_letter(i)
            width = max(len(str(h)), *(len(str(r[i - 1])) for r in rows if r[i - 1] is not None))
            ws.column_dimensions[col].width = min(width + 3, 70)
            for xc in ws[col][1:]:
                if h in ("Population", "Area_km2") and isinstance(xc.value, (int, float)):
                    xc.number_format = "#,##0.##" if isinstance(xc.value, float) else "#,##0"
                if h == "Date" and not isinstance(xc.value, str) and xc.value is not None:
                    xc.number_format = "yyyy-mm-dd"
        ws.freeze_panes = "A2"
    wb.save(OUT)

    print(f"\nSaved {OUT}")
    for name, (_, rows) in sheets.items():
        print(f"{name}: {len(rows)} rows")


if __name__ == "__main__":
    main()
