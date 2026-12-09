"""Targeted checks: Faroe Islands ranking, Russia/USSR, Taiwan, excluded entities, 2026 laureates vs live Wikipedia."""
import io, re, requests, openpyxl, pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "L07-course-exercise/1.0 (student project)"}
get = lambda t: requests.get(f"https://en.wikipedia.org/wiki/{t}", headers=UA, timeout=60).text
wb = openpyxl.load_workbook(ROOT / "kg-b/nobel.xlsx")
laur = [[c.value for c in r] for r in wb["Laureates"][wb["Laureates"].tables["tblLaureates"].ref]][1:]
html = get("List_of_Nobel_laureates_by_country")
summ = max((t for t in pd.read_html(io.StringIO(html)) if t.shape[0] > 50), key=len)
summ.columns = [" ".join(map(str, c)) if isinstance(c, tuple) else str(c) for c in summ.columns]
c0 = summ.iloc[:, 0].astype(str)
for k in ["Faroe", "Russia", "Soviet", "Taiwan", "China", "Tibet", "Yugoslav", "Germany", "Iceland", "Saint Lucia"]:
    rows = summ[c0.str.contains(k, case=False)]
    for _, r in rows.iterrows(): print("WIKI summary:", " | ".join(str(v) for v in r.values[:3]))
m = re.search(r"Faroe.{0,3000}", html, re.S)
print("Faroe section mentions Finsen:", bool(m and "Finsen" in m.group(0)))
# 2026 laureates
x26 = sorted((r[0], r[2]) for r in laur if r[1] == 2026)
print("xlsx 2026 rows:", len(x26), x26)
lh = get("List_of_Nobel_laureates")
i = lh.find(">2026<")
seg = re.sub(r"<[^>]+>", " ", lh[i:i+6000]); seg = re.sub(r"\s+", " ", seg)
print("WIKI 2026 row text:", seg[:900])
