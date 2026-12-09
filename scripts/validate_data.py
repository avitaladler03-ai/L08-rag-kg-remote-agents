"""Step 4 validation: sheets, named tables, row counts, name consistency, spot checks vs live Wikipedia."""
import re, sys, requests, openpyxl
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "L07-course-exercise/1.0 (student project)"}

def tables(path):
    wb = openpyxl.load_workbook(path)
    out = {}
    for ws in wb.worksheets:
        out[ws.title] = {name: ref for name, ref in ws.tables.items()}
    return wb, out

def rows(ws, tname):
    ref = ws.tables[tname].ref
    data = [[c.value for c in r] for r in ws[ref]]
    return data[0], data[1:]

wa, ta = tables(ROOT / "kg-a/countries.xlsx")
wb, tb = tables(ROOT / "kg-b/nobel.xlsx")
print("== Sheets / tables / data rows ==")
for label, w, t in (("countries.xlsx", wa, ta), ("nobel.xlsx", wb, tb)):
    for sheet, tt in t.items():
        for name in tt:
            h, r = rows(w[sheet], name)
            print(f"{label:15} {sheet:11} {name:14} rows={len(r):4} cols={h}")

_, info = rows(wa["Info"], "tblInfo")
info_names = {r[0] for r in info}
_, pop = rows(wa["Population"], "tblPopulation")
popd = {r[0]: r[1] for r in pop}
_, byc = rows(wb["ByCountry"], "tblByCountry")
bycd = {r[0]: r[1] for r in byc}
_, laur = rows(wb["Laureates"], "tblLaureates")
miss = [c for c in bycd if c not in info_names]
print("\n== ByCountry names without exact match in Info:", len(miss), miss)
lmiss = sorted({r[3] for r in laur if r[3] and r[3] not in info_names})
print("== Laureates.Country values without match in Info:", lmiss)
print("== Laureates rows with empty Country:", sum(1 for r in laur if not r[3]))
print("== ByCountry empty Laureates:", [c for c, v in bycd.items() if v in (None, "")])
print("== Population empty:", sum(1 for v in popd.values() if v in (None, "")))
years = [r[1] for r in laur]
print("== Laureates year range:", min(years), max(years))
print("== Has Israel / United States in ByCountry:", "Israel" in bycd, "United States" in bycd)

print("\n== Spot checks vs live Wikipedia (pandas.read_html of the live page) ==")
import io, pandas as pd
def wiki_value(title, name, col_hint):
    html = requests.get(f"https://en.wikipedia.org/wiki/{title}", headers=UA, timeout=60).text
    for t in pd.read_html(io.StringIO(html)):
        t.columns = [" ".join(map(str, c)) if isinstance(c, tuple) else str(c) for c in t.columns]
        first = t.iloc[:, 0].astype(str).str.replace(r"\[.*?\]|\(.*?\)", "", regex=True).str.strip()
        hit = t[first == name]
        cols = [c for c in t.columns if col_hint.lower() in c.lower()]
        if len(hit) and cols:
            return f"{cols[0]} = {hit.iloc[0][cols[0]]}"
    return "not found"
checks = [("Population Israel", popd.get("Israel"), "List_of_countries_and_dependencies_by_population", "Israel", "Population"),
          ("Population Sweden", popd.get("Sweden"), "List_of_countries_and_dependencies_by_population", "Sweden", "Population"),
          ("Laureates United States", bycd.get("United States"), "List_of_Nobel_laureates_by_country", "United States", "Laureates")]
for label, val, title, name, hint in checks:
    print(f"{label}: xlsx={val} | wikipedia: {wiki_value(title, name, hint)}")
