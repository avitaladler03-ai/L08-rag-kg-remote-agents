# Graph Report - kg-a-25  (2026-12-12)

## Corpus Check
- Corpus is ~862 words - fits in a single context window. You may not need a graph.

## Summary
- 52 nodes · 76 edges · 24 communities (1 shown, 23 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 48,722 input · 0 output

## Community Hubs (Navigation)
- Data Sources (Denmark, Germany)
- Australia Population
- Austria Population
- Belarus Population
- Belgium Population
- Canada Population
- France Population
- Hungary Population
- India Population
- Ireland Population
- Israel Population
- Italy Population
- Japan Population
- Netherlands Population
- Norway Population
- Poland Population
- Russia Population
- South Africa Population
- Spain Population
- Sweden Population
- Switzerland Population
- Ukraine Population
- United Kingdom Population
- United States Population

## God Nodes (most connected - your core abstractions)
1. `countries.xlsx (Population sheet)` - 51 edges
2. `Australia` - 2 edges
3. `Australia population 27,921,150 (estimate 2026-03-31)` - 2 edges
4. `Austria` - 2 edges
5. `Austria population 9,228,795 (estimate 2026-10-01)` - 2 edges
6. `Belarus` - 2 edges
7. `Belarus population 9,056,080 (estimate 2026-01-01)` - 2 edges
8. `Belgium` - 2 edges
9. `Belgium population 11,956,868 (estimate 2026-10-01)` - 2 edges
10. `Canada` - 2 edges

## Surprising Connections (you probably didn't know these)
- `Austria` --references--> `countries.xlsx (Population sheet)`  [EXTRACTED]
  Austria.md → Australia.md
- `Austria population 9,228,795 (estimate 2026-10-01)` --cites--> `countries.xlsx (Population sheet)`  [EXTRACTED]
  Austria.md → Australia.md
- `Belarus` --references--> `countries.xlsx (Population sheet)`  [EXTRACTED]
  Belarus.md → Australia.md
- `Belarus population 9,056,080 (estimate 2026-01-01)` --cites--> `countries.xlsx (Population sheet)`  [EXTRACTED]
  Belarus.md → Australia.md
- `Belgium` --references--> `countries.xlsx (Population sheet)`  [EXTRACTED]
  Belgium.md → Australia.md

## Hyperedges (group relationships)
- **Countries in the countries.xlsx population dataset** — australia_australia, austria_austria, belarus_belarus, belgium_belgium, canada_canada, denmark_denmark, france_france, germany_germany, hungary_hungary, india_india, ireland_ireland, israel_israel, italy_italy, japan_japan, netherlands_netherlands, norway_norway, poland_poland, russia_russia, south_africa_south_africa, spain_spain, sweden_sweden, switzerland_switzerland, ukraine_ukraine, united_kingdom_united_kingdom, united_states_united_states [EXTRACTED 1.00]

## Communities (24 total, 23 thin omitted)

### Community 0 - "Data Sources (Denmark, Germany)"
Cohesion: 0.47
Nodes (6): countries.xlsx (Population sheet), Denmark, Denmark population 6,044,001 (estimate 2026-10-01), Germany, Germany population 83,298,787 (estimate 2026-06-30), Wikipedia: List of countries and dependencies by population

## Knowledge Gaps
- **1 isolated node(s):** `Wikipedia: List of countries and dependencies by population`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `countries.xlsx (Population sheet)` connect `Data Sources (Denmark, Germany)` to `Australia Population`, `Austria Population`, `Belarus Population`, `Belgium Population`, `Canada Population`, `France Population`, `Hungary Population`, `India Population`, `Ireland Population`, `Israel Population`, `Italy Population`, `Japan Population`, `Netherlands Population`, `Norway Population`, `Poland Population`, `Russia Population`, `South Africa Population`, `Spain Population`, `Sweden Population`, `Switzerland Population`, `Ukraine Population`, `United Kingdom Population`, `United States Population`?**
  _High betweenness centrality (0.980) - this node is a cross-community bridge._
- **What connects `Wikipedia: List of countries and dependencies by population` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._