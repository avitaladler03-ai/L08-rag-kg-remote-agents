# Nobel laureates per million inhabitants: graph-only answer

**Question:** Which 10 countries have the most Nobel laureates per million inhabitants?

**Result:** the graphs can't answer it on their own. **No country** has both a laureate count and a population in graph node labels, so a per-million figure **can't be computed for any of the 25 countries**.

Rules for this run: numbers come only from what `graphify query` / `graphify explain` print from each session's `graph.json`. Neither session opened `converted/*.md` or the xlsx to read numbers, and nothing was answered from memory. A value that isn't in a graph node label is reported as MISSING. (The earlier, non-graph-only answer is in `combined-answer.md`, which was left unchanged.)

## Queries run

**Agent B – coordinator (kg-b, Nobel graph, 57 nodes)**
1. `graphify query "Top 25 countries by number of Nobel laureates" --budget 1500`, as the mission specifies. It showed 36 of the 57 nodes, truncated by the budget.
2. The same query with `--budget 1958` to print all 57 nodes and 71 edges, so I could confirm no other country nodes exist.

Only 5 country nodes carry a count: `United States (426 laureates)`, `United Kingdom (143 laureates)`, `Germany (116 laureates)`, `France (78 laureates)`, `Japan (34 laureates)`. These all hang off `Sheet: ByCountry`. The graph also has a node `Taiwan Laureate Count Left Empty`.

**Agent A (kg-a, countries graph, 55 nodes)**, as reported by message, with kg-a's files not read by the coordinator:
1. `graphify query "population of United States United Kingdom … Belarus" --graph graphify-out/graph.json --budget 4000`. It returned 26 nodes, and the only country nodes were India and Russia.
2. `graphify explain "Population (with estimate date)" --all --graph graphify-out/graph.json`. Only India and Pitcairn Islands (not on the list) link to it.

Only India's population is in a node label: `India (most populous, 1,429,404,000)`. Russia's only node is `Russia (largest area, 17,098,246 km2)`, which gives area, not population.

## Country list used

The graph can't list 25 countries by itself, because only 5 have count nodes. As instructed, I used the strict top 25 from the first run, with ties at 25th place broken alphabetically:

United States, United Kingdom, Germany, France, Japan, Sweden, Canada, Russia, Switzerland, Austria, Netherlands, Italy, Poland, Hungary, Australia, Denmark, Israel, Norway, India, Belgium, South Africa, Ireland, Spain, Ukraine, Belarus.

## Table

| # | Country | Laureates | Which session gave it (graph node) | Population | Which session gave it (graph node) | Per million |
| ---: | --- | ---: | --- | ---: | --- | --- |
| 1 | United States | 426 | kg-b: `United States (426 laureates)` | MISSING | kg-a: no node | not computable |
| 2 | United Kingdom | 143 | kg-b: `United Kingdom (143 laureates)` | MISSING | kg-a: no node | not computable |
| 3 | Germany | 116 | kg-b: `Germany (116 laureates)` | MISSING | kg-a: no node | not computable |
| 4 | France | 78 | kg-b: `France (78 laureates)` | MISSING | kg-a: no node | not computable |
| 5 | Japan | 34 | kg-b: `Japan (34 laureates)` | MISSING | kg-a: no node | not computable |
| 6 | Sweden | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 7 | Canada | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 8 | Russia | MISSING | kg-b: no node | MISSING | kg-a: node gives area only (`Russia (largest area, 17,098,246 km2)`) | not computable |
| 9 | Switzerland | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 10 | Austria | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 11 | Netherlands | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 12 | Italy | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 13 | Poland | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 14 | Hungary | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 15 | Australia | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 16 | Denmark | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 17 | Israel | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 18 | Norway | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 19 | India | MISSING | kg-b: no node | 1,429,404,000 | kg-a: `India (most populous, 1,429,404,000)` | not computable |
| 20 | Belgium | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 21 | South Africa | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 22 | Ireland | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 23 | Spain | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 24 | Ukraine | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |
| 25 | Belarus | MISSING | kg-b: no node | MISSING | kg-a: no node | not computable |

## Missing values

| | Laureate count (kg-b) | Population (kg-a) |
| --- | --- | --- |
| Found in a graph node | 5 of 25: US, UK, Germany, France, Japan | 1 of 25: India |
| MISSING | 20 of 25: Sweden, Canada, Russia, Switzerland, Austria, Netherlands, Italy, Poland, Hungary, Australia, Denmark, Israel, Norway, India, Belgium, South Africa, Ireland, Spain, Ukraine, Belarus | 24 of 25: every country except India |
| Both present | **0 of 25** | |

## Why it fails, and what this shows

Both graphs store a whole sheet as a single "Sheet" node. Individual rows become their own nodes only when the extractor found them notable: the top 5 by count in kg-b, and record holders in kg-a such as "most populous" or "largest area". The two sets don't overlap: kg-b's top 5 has no population nodes, and India, kg-a's only population node, has no laureate node. A query that needs a value for every row of a table can't be answered from these graphs alone. The numbers are in the source documents the nodes point to (`source_location`), which the first run used to produce `combined-answer.md`.
