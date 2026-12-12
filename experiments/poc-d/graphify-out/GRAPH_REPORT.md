# Graph Report - poc-d  (2026-12-12)

## Corpus Check
- Corpus is ~68 words - fits in a single context window. You may not need a graph.

## Summary
- 6 nodes · 8 edges · 2 communities (1 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 46,150 input · 0 output

## Community Hubs (Navigation)
- Sweden and Shared Sources
- Israel Population

## God Nodes (most connected - your core abstractions)
1. `countries.xlsx (Population sheet)` - 5 edges
2. `Sweden population: 10,623,148 (estimate 2026-10-31)` - 3 edges
3. `Israel` - 2 edges
4. `Israel population: 10,310,300 (estimate 2026-10-31)` - 2 edges
5. `Wikipedia: List of countries and dependencies by population` - 2 edges
6. `Sweden` - 2 edges

## Surprising Connections (you probably didn't know these)
- `Sweden` --references--> `countries.xlsx (Population sheet)`  [EXTRACTED]
  Sweden.md → Israel.md
- `Sweden population: 10,623,148 (estimate 2026-10-31)` --cites--> `countries.xlsx (Population sheet)`  [EXTRACTED]
  Sweden.md → Israel.md
- `Sweden population: 10,623,148 (estimate 2026-10-31)` --cites--> `Wikipedia: List of countries and dependencies by population`  [EXTRACTED]
  Sweden.md → Israel.md

## Communities (2 total, 1 thin omitted)

### Community 0 - "Sweden and Shared Sources"
Cohesion: 0.83
Nodes (4): countries.xlsx (Population sheet), Sweden population: 10,623,148 (estimate 2026-10-31), Sweden, Wikipedia: List of countries and dependencies by population

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `countries.xlsx (Population sheet)` connect `Sweden and Shared Sources` to `Israel Population`?**
  _High betweenness centrality (0.650) - this node is a cross-community bridge._