# Nobel laureates per million inhabitants: combined answer

**Question:** Which 10 countries have the most Nobel laureates per million inhabitants?

**Method:** laureates ÷ (population ÷ 1,000,000)

| Source of each number | Session | Where it came from |
| --- | --- | --- |
| Laureate count | **Agent B – coordinator** (kg-b, Nobel graph) | `graphify query "Top 25 countries by number of Nobel laureates" --budget 1500` on `kg-b/graphify-out/graph.json`. It returned the 5 country nodes it had and pointed to "Sheet: ByCountry" (`graphify-out/converted/nobel_622da880.md` L3), so the remaining counts were read from that sheet (L6–L32). Original source: Wikipedia, *List of Nobel laureates by country*. |
| Population | **Agent A** (kg-a, countries graph), by SendMessage | Agent A's graph node "Population Sheet" (`graphify-out/converted/countries_22812207.md` L3). Original source: Wikipedia, *List of countries and dependencies by population*. India also has its own graph node. The kg-a files were not read by the coordinator. |

## Top 10

| Rank | Country | Laureates (kg-b) | Population (kg-a) | As of (kg-a) | Laureates per million |
| ---: | --- | ---: | ---: | --- | ---: |
| 1 | Sweden | 34 | 10,623,148 | 2026-10-31 | **3.20** |
| 2 | Switzerland | 27 | 9,175,991 | 2026-09-30 | **2.94** |
| 3 | Austria | 25 | 9,228,795 | 2026-10-01 | **2.71** |
| 4 | Norway | 14 | 5,646,598 | 2026-10-30 | **2.48** |
| 5 | Denmark | 14 | 6,044,001 | 2026-10-01 | **2.32** |
| 6 | United Kingdom | 143 | 69,487,000 | 2025-06-30 | **2.06** |
| 7 | Ireland | 11 | 5,525,600 | 2026-04-01 | **1.99** |
| 8 | Hungary | 16 | 9,488,428 | 2026-01-01 | **1.69** |
| 9 | Germany | 116 | 83,298,787 | 2026-06-30 | **1.39** |
| 10 | Israel | 14 | 10,310,300 | 2026-10-31 | **1.36** |

## All countries looked at (top 25 by count, plus 2 tied at 25th place)

*Note added 2026-12-12, after the partner review; the mission output below is unchanged:* Ranks 1–24 by count end with Ukraine (7). Belarus, Czech Republic and Egypt tie at 6 for 25th place, and the next country, Finland, has 5. All three tied countries are kept, which gives 27 rows. The top 10 is the same under any tie-break.

| Per-million rank | Country | Count rank | Laureates (kg-b) | Population (kg-a) | kg-a source line | Per million |
| ---: | --- | ---: | ---: | ---: | --- | ---: |
| 1 | Sweden | 5= | 34 | 10,623,148 | L95 | 3.201 |
| 2 | Switzerland | 9 | 27 | 9,175,991 | L105 | 2.942 |
| 3 | Austria | 10 | 25 | 9,228,795 | L104 | 2.709 |
| 4 | Norway | 16= | 14 | 5,646,598 | L124 | 2.479 |
| 5 | Denmark | 16= | 14 | 6,044,001 | L120 | 2.316 |
| 6 | United Kingdom | 2 | 143 | 69,487,000 | L27 | 2.058 |
| 7 | Ireland | 22 | 11 | 5,525,600 | L126 | 1.991 |
| 8 | Hungary | 14 | 16 | 9,488,428 | L101 | 1.686 |
| 9 | Germany | 3 | 116 | 83,298,787 | L24 | 1.393 |
| 10 | Israel | 16= | 14 | 10,310,300 | L97 | 1.358 |
| 11 | United States | 1 | 426 | 341,784,857 | L8 | 1.246 |
| 12 | Netherlands | 11 | 22 | 18,192,693 | L77 | 1.209 |
| 13 | France | 4 | 78 | 69,081,996 | L28 | 1.129 |
| 14 | Belgium | 20= | 12 | 11,956,868 | L87 | 1.004 |
| 15 | Canada | 7= | 30 | 41,798,407 | L42 | 0.718 |
| 16 | Belarus | 25= | 6 | 9,056,080 | L106 | 0.663 |
| 17 | Czech Republic | 25= | 6 | 10,903,655 | L92 | 0.550 |
| 18 | Australia | 15 | 15 | 27,921,150 | L59 | 0.537 |
| 19 | Poland | 13 | 19 | 37,212,000 | L46 | 0.511 |
| 20 | Italy | 12 | 21 | 58,946,570 | L30 | 0.356 |
| 21 | Japan | 5= | 34 | 122,430,000 | L16 | 0.278 |
| 22 | Ukraine | 24 | 7 | 28,500,000 | L58 | 0.246 |
| 23 | Russia | 7= | 30 | 146,028,325 | L14 | 0.205 |
| 24 | South Africa | 20= | 12 | 63,522,380 | L29 | 0.189 |
| 25 | Spain | 23 | 8 | 49,935,642 | L36 | 0.160 |
| 26 | Egypt | 25= | 6 | 108,613,296 | L20 | 0.055 |
| 27 | India | 19 | 13 | 1,429,404,000 | L6 | 0.009 |

## Missing data and caveats

- **Missing populations:** none. Agent A matched all 27 names exactly, with no aliases ("Russia" and "Czech Republic" are stored under those names).
- **Tie at 25th place:** Belarus, Czech Republic and Egypt each have 6 laureates. All three are included. None of them reaches the top 10, so the tie doesn't change the answer.
- **Taiwan:** its laureate count is empty in the Nobel graph (node "Taiwan Laureate Count Left Empty"). It isn't in the top 25 by count, but its per-million figure can't be computed.
- **Not in the top 25 by count:** small countries with a few laureates are outside the 25 we checked. For example, Iceland has 3 laureates (ByCountry sheet). With a small population it could score well per million, so the top 10 covers the 25 largest laureate counts only, not every country.
- **Organizations** (UN, EU, IPCC, …) have no country and are left out of the counts (node "Laureates Without Country (Organizations)").
- **Multi-country laureates** count once for each country they're credited to (e.g. Michael Levitt, 4 countries). Country totals therefore overlap and add up to more than the number of laureates.
- **Population dates differ** (2025-01-01 to 2026-11-01). Ukraine's figure (28.5 M, as of 2026-07-01) is the value in kg-a's source, which may count residents differently from older estimates. This doesn't change the top 10.

## Appendix (added 2026-12-12): exactly 25 countries

*This was added after the partner review. The mission output above is unchanged.* Step 15 asks for the top 25 countries. Three countries tie at 25th place with 6 laureates each. Rule: ties at the cut-off are broken alphabetically by English country name (A–Z), so Belarus is kept and Czech Republic and Egypt are dropped. The script `scripts/strict_top25.py` applies this rule to the same mission data (laureates from kg-b, populations reported by Agent A) and saves its output to `logs/step15_strict_top25.txt`. The top 10 is **identical** to the mission's top 10.

| Rank | Country | Laureates (kg-b) | Population (kg-a) | Per million |
| ---: | --- | ---: | ---: | ---: |
| 1 | Sweden | 34 | 10,623,148 | 3.201 |
| 2 | Switzerland | 27 | 9,175,991 | 2.942 |
| 3 | Austria | 25 | 9,228,795 | 2.709 |
| 4 | Norway | 14 | 5,646,598 | 2.479 |
| 5 | Denmark | 14 | 6,044,001 | 2.316 |
| 6 | United Kingdom | 143 | 69,487,000 | 2.058 |
| 7 | Ireland | 11 | 5,525,600 | 1.991 |
| 8 | Hungary | 16 | 9,488,428 | 1.686 |
| 9 | Germany | 116 | 83,298,787 | 1.393 |
| 10 | Israel | 14 | 10,310,300 | 1.358 |
| 11 | United States | 426 | 341,784,857 | 1.246 |
| 12 | Netherlands | 22 | 18,192,693 | 1.209 |
| 13 | France | 78 | 69,081,996 | 1.129 |
| 14 | Belgium | 12 | 11,956,868 | 1.004 |
| 15 | Canada | 30 | 41,798,407 | 0.718 |
| 16 | Belarus | 6 | 9,056,080 | 0.663 |
| 17 | Australia | 15 | 27,921,150 | 0.537 |
| 18 | Poland | 19 | 37,212,000 | 0.511 |
| 19 | Italy | 21 | 58,946,570 | 0.356 |
| 20 | Japan | 34 | 122,430,000 | 0.278 |
| 21 | Ukraine | 7 | 28,500,000 | 0.246 |
| 22 | Russia | 30 | 146,028,325 | 0.205 |
| 23 | South Africa | 12 | 63,522,380 | 0.189 |
| 24 | Spain | 8 | 49,935,642 | 0.160 |
| 25 | India | 13 | 1,429,404,000 | 0.009 |

**Manual check (calculator, step-15 checkpoint):** Sweden 34 ÷ (10,623,148 ÷ 1,000,000) = 34 ÷ 10.623148 = 3.2006, which matches 3.20 in the table.
