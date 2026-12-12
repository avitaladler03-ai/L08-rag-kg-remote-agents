# Graph Report - poc-a  (2026-12-12)

## Corpus Check
- Corpus is ~237 words - fits in a single context window. You may not need a graph.

## Summary
- 17 nodes · 25 edges · 4 communities (3 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 55,984 input · 0 output

## Community Hubs (Navigation)
- Asia and Shared Sources
- Nordic Europe
- United States
- Switzerland

## God Nodes (most connected - your core abstractions)
1. `countries.xlsx dataset` - 7 edges
2. `Wikipedia: List of countries and dependencies by population` - 7 edges
3. `India` - 4 edges
4. `Israel` - 4 edges
5. `Norway` - 4 edges
6. `Sweden` - 4 edges
7. `Switzerland` - 4 edges
8. `United States` - 4 edges
9. `Europe` - 3 edges
10. `Asia` - 2 edges

## Surprising Connections (you probably didn't know these)
- `Norway` --cites--> `countries.xlsx dataset`  [EXTRACTED]
  Norway.md → India.md
- `Sweden` --cites--> `countries.xlsx dataset`  [EXTRACTED]
  Sweden.md → India.md
- `Switzerland` --cites--> `countries.xlsx dataset`  [EXTRACTED]
  Switzerland.md → India.md
- `United States` --cites--> `countries.xlsx dataset`  [EXTRACTED]
  United_States.md → India.md
- `Norway` --cites--> `Wikipedia: List of countries and dependencies by population`  [EXTRACTED]
  Norway.md → India.md

## Hyperedges (group relationships)
- **Asian countries in dataset** — india_india, israel_israel, india_asia [EXTRACTED 1.00]
- **European countries in dataset** — norway_norway, sweden_sweden, switzerland_switzerland, norway_europe [EXTRACTED 1.00]
- **Country pages generated from countries.xlsx** — india_india, israel_israel, norway_norway, sweden_sweden, switzerland_switzerland, united_states_united_states, india_countries_xlsx [EXTRACTED 1.00]

## Communities (4 total, 1 thin omitted)

### Community 0 - "Asia and Shared Sources"
Cohesion: 0.43
Nodes (7): Asia, countries.xlsx dataset, India, New Delhi, Wikipedia: List of countries and dependencies by population, Israel, Jerusalem

### Community 1 - "Nordic Europe"
Cohesion: 0.40
Nodes (5): Europe, Norway, Oslo, Stockholm, Sweden

### Community 2 - "United States"
Cohesion: 0.67
Nodes (3): North America, United States, Washington, D.C.

## Knowledge Gaps
- **7 isolated node(s):** `New Delhi`, `Jerusalem`, `Oslo`, `Stockholm`, `Bern (de facto capital)` (+2 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 7 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `countries.xlsx dataset` connect `Asia and Shared Sources` to `Nordic Europe`, `United States`, `Switzerland`?**
  _High betweenness centrality (0.340) - this node is a cross-community bridge._
- **What connects `New Delhi`, `Jerusalem`, `Oslo` to the rest of the system?**
  _7 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Wikipedia: List of countries and dependencies by population` connect `Asia and Shared Sources` to `Nordic Europe`, `United States`, `Switzerland`?**
  _High betweenness centrality (0.340) - this node is a cross-community bridge._
- **Why does `United States` connect `United States` to `Asia and Shared Sources`?**
  _High betweenness centrality (0.242) - this node is a cross-community bridge._