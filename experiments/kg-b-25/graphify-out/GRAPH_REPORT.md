# Graph Report - kg-b-25  (2026-12-12)

## Corpus Check
- Corpus is ~962 words - fits in a single context window. You may not need a graph.

## Summary
- 53 nodes · 101 edges · 17 communities (3 shown, 14 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 95,054 input · 0 output

## Community Hubs (Navigation)
- nobel.xlsx Dataset Hub
- Wikipedia Source Hub
- ByCountry Sheet Hub
- Belgium Laureates
- Denmark Laureates
- Hungary Laureates
- India Laureates
- Ireland Laureates
- Israel Laureates
- Italy Laureates
- Netherlands Laureates
- Poland Laureates
- Russia Laureates
- South Africa Laureates
- Spain Laureates
- United Kingdom Laureates
- United States Laureates

## God Nodes (most connected - your core abstractions)
1. `nobel.xlsx (Nobel dataset, 2000 to today)` - 26 edges
2. `nobel.xlsx sheet ByCountry` - 26 edges
3. `Wikipedia: List of Nobel laureates by country` - 25 edges
4. `Australia has 15 Nobel laureates (2000 to today)` - 3 edges
5. `Austria has 25 Nobel laureates (2000 to today)` - 3 edges
6. `Belarus has 6 Nobel laureates (2000 to today)` - 3 edges
7. `Belgium has 12 Nobel laureates (2000 to today)` - 3 edges
8. `Canada has 30 Nobel laureates (2000 to today)` - 3 edges
9. `Denmark has 14 Nobel laureates (2000 to today)` - 3 edges
10. `France has 78 Nobel laureates (2000 to today)` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Belgium` --references--> `nobel.xlsx (Nobel dataset, 2000 to today)`  [EXTRACTED]
  Belgium.md → Australia.md
- `Canada` --references--> `nobel.xlsx (Nobel dataset, 2000 to today)`  [EXTRACTED]
  Canada.md → Australia.md
- `Denmark` --references--> `nobel.xlsx (Nobel dataset, 2000 to today)`  [EXTRACTED]
  Denmark.md → Australia.md
- `France` --references--> `nobel.xlsx (Nobel dataset, 2000 to today)`  [EXTRACTED]
  France.md → Australia.md
- `Germany` --references--> `nobel.xlsx (Nobel dataset, 2000 to today)`  [EXTRACTED]
  Germany.md → Australia.md

## Hyperedges (group relationships)
- **Nobel laureate count facts (ByCountry, 25 countries)** — australia_australia_nobel_laureates_15, austria_austria_nobel_laureates_25, belarus_belarus_nobel_laureates_6, belgium_belgium_nobel_laureates_12, canada_canada_nobel_laureates_30, denmark_denmark_nobel_laureates_14, france_france_nobel_laureates_78, germany_germany_nobel_laureates_116, hungary_hungary_nobel_laureates_16, india_india_nobel_laureates_13, ireland_ireland_nobel_laureates_11, israel_israel_nobel_laureates_14, italy_italy_nobel_laureates_21, japan_japan_nobel_laureates_34, netherlands_netherlands_nobel_laureates_22, norway_norway_nobel_laureates_14, poland_poland_nobel_laureates_19, russia_russia_nobel_laureates_30, south_africa_south_africa_nobel_laureates_12, spain_spain_nobel_laureates_8, sweden_sweden_nobel_laureates_34, switzerland_switzerland_nobel_laureates_27, ukraine_ukraine_nobel_laureates_7, united_kingdom_united_kingdom_nobel_laureates_143, united_states_united_states_nobel_laureates_426 [INFERRED 0.85]

## Communities (17 total, 14 thin omitted)

### Community 0 - "nobel.xlsx Dataset Hub"
Cohesion: 0.22
Nodes (9): Australia, nobel.xlsx (Nobel dataset, 2000 to today), Austria, Belarus, Belarus has 6 Nobel laureates (2000 to today), Japan, Japan has 34 Nobel laureates (2000 to today), Switzerland (+1 more)

### Community 1 - "Wikipedia Source Hub"
Cohesion: 0.25
Nodes (8): Australia has 15 Nobel laureates (2000 to today), Wikipedia: List of Nobel laureates by country, Germany, Germany has 116 Nobel laureates (2000 to today), Norway, Norway has 14 Nobel laureates (2000 to today), Sweden, Sweden has 34 Nobel laureates (2000 to today)

### Community 2 - "ByCountry Sheet Hub"
Cohesion: 0.25
Nodes (8): nobel.xlsx sheet ByCountry, Austria has 25 Nobel laureates (2000 to today), Canada, Canada has 30 Nobel laureates (2000 to today), France, France has 78 Nobel laureates (2000 to today), Ukraine, Ukraine has 7 Nobel laureates (2000 to today)

## Knowledge Gaps
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `nobel.xlsx (Nobel dataset, 2000 to today)` connect `nobel.xlsx Dataset Hub` to `Wikipedia Source Hub`, `ByCountry Sheet Hub`, `Belgium Laureates`, `Denmark Laureates`, `Hungary Laureates`, `India Laureates`, `Ireland Laureates`, `Israel Laureates`, `Italy Laureates`, `Netherlands Laureates`, `Poland Laureates`, `Russia Laureates`, `South Africa Laureates`, `Spain Laureates`, `United Kingdom Laureates`, `United States Laureates`?**
  _High betweenness centrality (0.462) - this node is a cross-community bridge._
- **Why does `nobel.xlsx sheet ByCountry` connect `ByCountry Sheet Hub` to `nobel.xlsx Dataset Hub`, `Wikipedia Source Hub`, `Belgium Laureates`, `Denmark Laureates`, `Hungary Laureates`, `India Laureates`, `Ireland Laureates`, `Israel Laureates`, `Italy Laureates`, `Netherlands Laureates`, `Poland Laureates`, `Russia Laureates`, `South Africa Laureates`, `Spain Laureates`, `United Kingdom Laureates`, `United States Laureates`?**
  _High betweenness centrality (0.349) - this node is a cross-community bridge._
- **Why does `Wikipedia: List of Nobel laureates by country` connect `Wikipedia Source Hub` to `nobel.xlsx Dataset Hub`, `ByCountry Sheet Hub`, `Belgium Laureates`, `Denmark Laureates`, `Hungary Laureates`, `India Laureates`, `Ireland Laureates`, `Israel Laureates`, `Italy Laureates`, `Netherlands Laureates`, `Poland Laureates`, `Russia Laureates`, `South Africa Laureates`, `Spain Laureates`, `United Kingdom Laureates`, `United States Laureates`?**
  _High betweenness centrality (0.226) - this node is a cross-community bridge._