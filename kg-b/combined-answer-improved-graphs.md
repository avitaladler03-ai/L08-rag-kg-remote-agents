# Nobel laureates per million inhabitants: answer from the improved graphs

**Question:** Which 10 countries have the most Nobel laureates per million inhabitants?

**Result:** Sweden (3.20), Switzerland (2.94) and Austria (2.71) lead. With one fact node per country in each graph, all 25 countries have both numbers, and **no data is missing**.

This is an additional experiment. `combined-answer.md` and `combined-answer-graph-only.md` were left unchanged.

Rules: numbers come only from `graphify` output. No session read the `.md` files, the xlsx, or `graph.json` directly. The coordinator didn't read any kg-a files; kg-a's numbers arrived by message.

## Commands run

**Agent B – coordinator (Nobel graph `..\experiments\kg-b-25\graphify-out\graph.json`, 53 nodes)**

```
graphify query "Top 25 countries by number of Nobel laureates" --budget 1500 --graph ..\experiments\kg-b-25\graphify-out\graph.json
```

This printed 49 of 53 nodes, cut by the budget. All 25 fact nodes with a laureate count, of the form "`<Country>` has N Nobel laureates (2000 to today)", were among them. Only bare country-name nodes were cut. No `graphify explain` call was needed.

**Agent A (countries graph `..\experiments\kg-a-25\graphify-out\graph.json`, 52 nodes)**, as reported by message:

```
graphify query "population of United States United Kingdom Germany France Japan Sweden Canada Russia Switzerland Austria Netherlands Italy Poland Hungary Australia Denmark Israel Norway India Belgium South Africa Ireland Spain Ukraine Belarus" --graph ../experiments/kg-a-25/graphify-out/graph.json --budget 6000
```

This returned all 52 nodes. Each country has a node "`<Country>` population N (estimate YYYY-MM-DD)", which cites countries.xlsx (Population sheet) and Wikipedia, *List of countries and dependencies by population*.

## Country list

These are the 25 countries the kg-b-25 graph holds count nodes for: the strict top 25, with ties at 25th place broken alphabetically. That gives Belarus and leaves out Czech Republic and Egypt, which also have 6.

## Top 10

| Rank | Country | Laureates | Population | Per million |
| ---: | --- | ---: | ---: | ---: |
| 1 | Sweden | 34 | 10,623,148 | **3.20** |
| 2 | Switzerland | 27 | 9,175,991 | **2.94** |
| 3 | Austria | 25 | 9,228,795 | **2.71** |
| 4 | Norway | 14 | 5,646,598 | **2.48** |
| 5 | Denmark | 14 | 6,044,001 | **2.32** |
| 6 | United Kingdom | 143 | 69,487,000 | **2.06** |
| 7 | Ireland | 11 | 5,525,600 | **1.99** |
| 8 | Hungary | 16 | 9,488,428 | **1.69** |
| 9 | Germany | 116 | 83,298,787 | **1.39** |
| 10 | Israel | 14 | 10,310,300 | **1.36** |

## Full table (all 25, ranked by laureates per million)

Laureates are from **kg-b** (node "`<Country>` has N Nobel laureates (2000 to today)"). Population is from **kg-a** (node "`<Country>` population N (estimate …)").

| # | Country | Laureates | Laureates from | Population | Population from (estimate date) | Per million |
| ---: | --- | ---: | --- | ---: | --- | ---: |
| 1 | Sweden | 34 | kg-b | 10,623,148 | kg-a (2026-10-31) | 3.20 |
| 2 | Switzerland | 27 | kg-b | 9,175,991 | kg-a (2026-09-30) | 2.94 |
| 3 | Austria | 25 | kg-b | 9,228,795 | kg-a (2026-10-01) | 2.71 |
| 4 | Norway | 14 | kg-b | 5,646,598 | kg-a (2026-10-30) | 2.48 |
| 5 | Denmark | 14 | kg-b | 6,044,001 | kg-a (2026-10-01) | 2.32 |
| 6 | United Kingdom | 143 | kg-b | 69,487,000 | kg-a (2025-06-30) | 2.06 |
| 7 | Ireland | 11 | kg-b | 5,525,600 | kg-a (2026-04-01) | 1.99 |
| 8 | Hungary | 16 | kg-b | 9,488,428 | kg-a (2026-01-01) | 1.69 |
| 9 | Germany | 116 | kg-b | 83,298,787 | kg-a (2026-06-30) | 1.39 |
| 10 | Israel | 14 | kg-b | 10,310,300 | kg-a (2026-10-31) | 1.36 |
| 11 | United States | 426 | kg-b | 341,784,857 | kg-a (2025-07-01) | 1.25 |
| 12 | Netherlands | 22 | kg-b | 18,192,693 | kg-a (2026-09-30) | 1.21 |
| 13 | France | 78 | kg-b | 69,081,996 | kg-a (2026-01-01) | 1.13 |
| 14 | Belgium | 12 | kg-b | 11,956,868 | kg-a (2026-10-01) | 1.00 |
| 15 | Canada | 30 | kg-b | 41,798,407 | kg-a (2026-07-01) | 0.72 |
| 16 | Belarus | 6 | kg-b | 9,056,080 | kg-a (2026-01-01) | 0.66 |
| 17 | Australia | 15 | kg-b | 27,921,150 | kg-a (2026-03-31) | 0.54 |
| 18 | Poland | 19 | kg-b | 37,212,000 | kg-a (2026-09-30) | 0.51 |
| 19 | Italy | 21 | kg-b | 58,946,570 | kg-a (2026-08-31) | 0.36 |
| 20 | Japan | 34 | kg-b | 122,430,000 | kg-a (2026-11-01) | 0.28 |
| 21 | Ukraine | 7 | kg-b | 28,500,000 | kg-a (2026-07-01) | 0.25 |
| 22 | Russia | 30 | kg-b | 146,028,325 | kg-a (2025-01-01) | 0.21 |
| 23 | South Africa | 12 | kg-b | 63,522,380 | kg-a (2026-06-30) | 0.19 |
| 24 | Spain | 8 | kg-b | 49,935,642 | kg-a (2026-10-01) | 0.16 |
| 25 | India | 13 | kg-b | 1,429,404,000 | kg-a (2026-07-01) | 0.01 |

## Missing data

- **Laureate counts:** none missing. All 25 were printed by the one `graphify query`.
- **Populations:** none missing. kg-a reports all 25 found.
- **Not covered:** countries outside these 25 aren't in either improved graph. That includes Czech Republic and Egypt (tied at 25th place) and small countries such as Iceland, which could rank high per million.

## Notes

- **Label wording:** every kg-b count node says "(2000 to today)", but the numbers match the all-time totals in the original workbook (e.g. US 426). The label looks mislabeled; the numbers are used as printed.
- **Same answer as before:** every number matches the first run (`combined-answer.md`), which read the source sheets. When each country is its own fact node, the graph-only route gives the full answer. With the original graphs it gave none (`combined-answer-graph-only.md`).
- **Overlapping counts:** laureates credited to several countries count once for each of them, so country totals overlap.
- **Population dates differ:** the estimates range from 2025-01-01 to 2026-11-01.
