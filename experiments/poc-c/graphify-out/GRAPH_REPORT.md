# Graph Report - poc-c  (2026-12-12)

## Corpus Check
- Corpus is ~76 words - fits in a single context window. You may not need a graph.

## Summary
- 8 nodes · 13 edges · 2 communities
- Extraction: 77% EXTRACTED · 23% INFERRED · 0% AMBIGUOUS · INFERRED: 3 edges (avg confidence: 0.92)
- Token cost: 48,209 input · 0 output

## Community Hubs (Navigation)
- Israel Nobel Record
- Sweden Nobel Record

## God Nodes (most connected - your core abstractions)
1. `nobel.xlsx (sheet ByCountry)` - 4 edges
2. `nobel.xlsx (sheet ByCountry)` - 4 edges
3. `Israel` - 3 edges
4. `Israel Nobel Laureates: 14 (2000 to today)` - 3 edges
5. `Wikipedia: List of Nobel laureates by country` - 3 edges
6. `Sweden` - 3 edges
7. `Sweden Nobel Laureates: 34 (2000 to today)` - 3 edges
8. `Wikipedia: List of Nobel laureates by country` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Israel` --conceptually_related_to--> `Sweden`  [INFERRED]
  Israel.md → Sweden.md
- `nobel.xlsx (sheet ByCountry)` --shares_data_with--> `nobel.xlsx (sheet ByCountry)`  [INFERRED]
  Israel.md → Sweden.md
- `Wikipedia: List of Nobel laureates by country` --shares_data_with--> `Wikipedia: List of Nobel laureates by country`  [INFERRED]
  Israel.md → Sweden.md

## Hyperedges (group relationships)
- **Countries documented from the nobel.xlsx ByCountry sheet** — israel_israel, sweden_sweden, israel_nobel_xlsx, sweden_nobel_xlsx [INFERRED 0.85]

## Communities (2 total, 0 thin omitted)

### Community 0 - "Israel Nobel Record"
Cohesion: 0.83
Nodes (4): Israel, Israel Nobel Laureates: 14 (2000 to today), nobel.xlsx (sheet ByCountry), Wikipedia: List of Nobel laureates by country

### Community 1 - "Sweden Nobel Record"
Cohesion: 0.83
Nodes (4): Sweden Nobel Laureates: 34 (2000 to today), nobel.xlsx (sheet ByCountry), Sweden, Wikipedia: List of Nobel laureates by country

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `nobel.xlsx (sheet ByCountry)` connect `Israel Nobel Record` to `Sweden Nobel Record`?**
  _High betweenness centrality (0.173) - this node is a cross-community bridge._
- **Why does `nobel.xlsx (sheet ByCountry)` connect `Sweden Nobel Record` to `Israel Nobel Record`?**
  _High betweenness centrality (0.173) - this node is a cross-community bridge._
- **Why does `Wikipedia: List of Nobel laureates by country` connect `Israel Nobel Record` to `Sweden Nobel Record`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._