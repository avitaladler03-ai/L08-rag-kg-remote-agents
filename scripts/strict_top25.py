"""Strict top-25 check for step 15 (deterministic, no LLM).

Reads the "All countries looked at" table that the step-15 mission wrote to
kg-b/combined-answer.md (laureates from kg-b, populations reported by Agent A),
keeps exactly 25 countries by laureate count, and breaks ties at the cut-off
alphabetically by English country name (A-Z). It then recomputes the
per-million ranking and compares its top 10 with the mission's top 10.
"""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
text = (root / "kg-b" / "combined-answer.md").read_text(encoding="utf-8")
rows = re.findall(
    r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|\s*[\d=]+\s*\|\s*(\d+)\s*\|\s*([\d,]+)\s*\|\s*L\d+\s*\|\s*[\d.]+\s*\|",
    text, re.M)
data = [(c, int(l), int(p.replace(",", ""))) for c, l, p in rows]
top10_mission = re.findall(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*\d+\s*\|\s*[\d,]+\s*\|\s*\d{4}-", text, re.M)
top10_mission = [c for _, c in top10_mission][:10]

by_count = sorted(data, key=lambda r: (-r[1], r[0]))
strict = by_count[:25]
cut = strict[-1][1]
tied = [c for c, l, _ in data if l == cut]
print(f"countries in mission table: {len(data)}")
print(f"cut-off count at rank 25: {cut}; tied at that count: {', '.join(sorted(tied))}")
print(f"tie-break rule: alphabetical (A-Z) -> kept: {', '.join(c for c, l, _ in strict if l == cut)}")
print(f"dropped: {', '.join(c for c, _, _ in by_count[25:])}")
print()
ranked = sorted(((l / (p / 1e6), c, l, p) for c, l, p in strict), reverse=True)
print("| Rank | Country | Laureates (kg-b) | Population (kg-a) | Per million |")
print("| ---: | --- | ---: | ---: | ---: |")
for i, (v, c, l, p) in enumerate(ranked, 1):
    print(f"| {i} | {c} | {l} | {p:,} | {v:.3f} |")
top10_strict = [c for _, c, _, _ in ranked[:10]]
print()
print("top 10 identical to mission top 10:", top10_strict == top10_mission)
sys.exit(0 if top10_strict == top10_mission else 1)
