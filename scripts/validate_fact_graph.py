"""Check numbers that graphify put into node labels against the original workbooks.

usage: python validate_fact_graph.py {countries|nobel} GRAPH_JSON
Reads graph.json read-only. For each of the 25 step-15 countries it looks for a
node label that starts with the country name and holds a number, then compares
that number with countries.xlsx (Population) or nobel.xlsx (ByCountry).
"""
import json
import re
import sys
from pathlib import Path
import openpyxl

TOP25 = ["United States", "United Kingdom", "Germany", "France", "Japan", "Sweden", "Canada", "Russia",
         "Switzerland", "Austria", "Netherlands", "Italy", "Poland", "Hungary", "Australia", "Denmark",
         "Israel", "Norway", "India", "Belgium", "South Africa", "Ireland", "Spain", "Ukraine", "Belarus"]
root = Path(__file__).resolve().parent.parent
kind, graph = sys.argv[1], Path(sys.argv[2])
labels = [n.get("label", "") for n in json.loads(graph.read_text(encoding="utf-8"))["nodes"]]
if kind == "countries":
    ws = openpyxl.load_workbook(root / "kg-a" / "countries.xlsx", read_only=True, data_only=True)["Population"]
else:
    ws = openpyxl.load_workbook(root / "kg-b" / "nobel.xlsx", read_only=True, data_only=True)["ByCountry"]
truth = {r[0]: r[1] for r in ws.iter_rows(min_row=2, values_only=True) if r and r[0]}
ok = 0
for c in TOP25:
    hits = [l for l in labels if l.startswith(c) and re.search(r"\d", l)]
    nums = [int(m.replace(",", "")) for l in hits for m in re.findall(r"\d[\d,]*\d|\d", l)
            if not re.fullmatch(r"20\d\d", m.replace(",", ""))]
    good = truth.get(c) in nums
    ok += good
    print(f"{c:15} excel={truth.get(c)!s:>14} graph={hits[0] if hits else 'NO NODE'}  {'OK' if good else 'MISMATCH'}")
print(f"{ok}/25 match")
