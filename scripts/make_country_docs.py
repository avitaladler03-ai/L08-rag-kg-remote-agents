"""Deterministic preprocessing for the country-docs experiment (not part of the original steps).

Reads an original workbook read-only and writes one Markdown document per
country, so graphify's normal extraction sees each country as its own section.
Values are copied verbatim from the workbook. No graph.json is touched.

usage: python make_country_docs.py {countries|nobel} OUT_DIR [Country ...]
       (no country names = every country in the workbook)
"""
import sys
from pathlib import Path
import openpyxl

root = Path(__file__).resolve().parent.parent
kind, out = sys.argv[1], Path(sys.argv[2])
only = set(sys.argv[3:])
out.mkdir(parents=True, exist_ok=True)


def rows(wb, sheet):
    it = wb[sheet].iter_rows(values_only=True)
    head = next(it)
    return [dict(zip(head, r)) for r in it if r and r[0] is not None]


def slug(name):
    return "".join(ch if ch.isalnum() else "_" for ch in name).strip("_")


if kind == "countries":
    wb = openpyxl.load_workbook(root / "kg-a" / "countries.xlsx", read_only=True, data_only=True)
    pop = {r["Country"]: r for r in rows(wb, "Population")}
    area = {r["Country"]: r["Area_km2"] for r in rows(wb, "Area")}
    info = {r["Country"]: r for r in rows(wb, "Info")}
    src = {r["Sheet"]: r["URL"] for r in rows(wb, "Sources")}
    for c, r in pop.items():
        if only and c not in only:
            continue
        d = r["Date"].date().isoformat() if hasattr(r["Date"], "date") else r["Date"]
        i = info.get(c, {})
        text = (f"# {c}\n\n{c} is a country in the countries dataset (countries.xlsx).\n\n"
                f"- Population of {c}: {r['Population']:,} (estimate date {d})\n"
                f"- Area of {c}: {area.get(c, 'not in dataset')} km2\n"
                f"- Continent: {i.get('Continent', 'not in dataset')}\n"
                f"- Capital: {i.get('Capital', 'not in dataset')}\n\n"
                f"Source: countries.xlsx, sheets Population/Area/Info; population from {src.get('Population')}\n")
        (out / f"{slug(c)}.md").write_text(text, encoding="utf-8")
elif kind == "nobel":
    wb = openpyxl.load_workbook(root / "kg-b" / "nobel.xlsx", read_only=True, data_only=True)
    count = {r["Country"]: r["Laureates"] for r in rows(wb, "ByCountry")}
    laur = rows(wb, "Laureates")
    src = {r["Sheet"]: r["URL"] for r in rows(wb, "Sources")}
    for c, n in count.items():
        if only and c not in only:
            continue
        people = [f"{r['Name']} ({r['Year']}, {r['Category']})" for r in laur if r["Country"] == c]
        text = (f"# {c}\n\n{c} is a country in the Nobel dataset (nobel.xlsx, 2000 to today).\n\n"
                f"- Nobel laureates credited to {c}: {n}\n\n"
                f"## Laureates of {c}\n\n" + "\n".join(f"- {p}" for p in people) + "\n\n"
                f"Source: nobel.xlsx, sheets ByCountry and Laureates; counts from {src.get('ByCountry')}\n")
        (out / f"{slug(c)}.md").write_text(text, encoding="utf-8")
elif kind == "countriesfact":
    wb = openpyxl.load_workbook(root / "kg-a" / "countries.xlsx", read_only=True, data_only=True)
    pop = {r["Country"]: r for r in rows(wb, "Population")}
    src = {r["Sheet"]: r["URL"] for r in rows(wb, "Sources")}
    for c, r in pop.items():
        if only and c not in only:
            continue
        d = r["Date"].date().isoformat() if hasattr(r["Date"], "date") else r["Date"]
        n = r["Population"]
        text = (f"# {c}\n\n{c} is a country in the countries dataset (countries.xlsx).\n\n"
                f"- Total population of {c}: {n:,}\n"
                f"- Fact: {c} has a population of {n:,} (estimate date {d}).\n\n"
                f"Source: countries.xlsx, sheet Population; from {src.get('Population')}\n")
        (out / f"{slug(c)}.md").write_text(text, encoding="utf-8")
elif kind == "nobelcount":
    wb = openpyxl.load_workbook(root / "kg-b" / "nobel.xlsx", read_only=True, data_only=True)
    count = {r["Country"]: r["Laureates"] for r in rows(wb, "ByCountry")}
    src = {r["Sheet"]: r["URL"] for r in rows(wb, "Sources")}
    for c, n in count.items():
        if only and c not in only:
            continue
        text = (f"# {c}\n\n{c} is a country in the Nobel dataset (nobel.xlsx, 2000 to today).\n\n"
                f"- Total Nobel laureates of {c}: {n}\n"
                f"- Fact: {c} has {n} Nobel laureates (2000 to today).\n\n"
                f"Source: nobel.xlsx, sheet ByCountry; counts from {src.get('ByCountry')}\n")
        (out / f"{slug(c)}.md").write_text(text, encoding="utf-8")
print(len(list(out.glob("*.md"))), "documents in", out)
