# Graph Report - kg-b  (2026-12-09)

## Corpus Check
- Corpus is ~6,966 words - fits in a single context window. You may not need a graph.

## Summary
- 57 nodes · 71 edges · 7 communities (3 shown, 4 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 3 edges (avg confidence: 0.88)
- Token cost: 69,400 input · 0 output

## Community Hubs (Navigation)
- Workbook Sheets & Sources
- Prize Categories & Laureates
- Organization Peace Laureates
- Wikipedia Fetching
- Name Cleaning Utilities
- Sheet Writing

## God Nodes (most connected - your core abstractions)
1. `Sheet: ByCountry` - 10 edges
2. `Sheet: ByCategory` - 10 edges
3. `Laureates Without Country (Organizations)` - 9 edges
4. `Sheet: Laureates` - 8 edges
5. `norm_name()` - 4 edges
6. `resolve_titles()` - 4 edges
7. `Nobel Laureates Workbook (nobel.xlsx)` - 4 edges
8. `clean()` - 3 edges
9. `Country Name Normalization` - 3 edges
10. `Multi-country Laureate Rows` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Nobel Laureates Workbook (nobel.xlsx)` --references--> `Sheet: ByCategory`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 1 → community 2_
- `Laureates Without Country (Organizations)` --rationale_for--> `Sheet: Laureates`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 1 → community 3_
- `Laureates Without Country (Organizations)` --conceptually_related_to--> `Peace (38)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 3 → community 2_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Organizational Peace laureates without a country** — graphify_out_converted_nobel_622da880_united_nations, graphify_out_converted_nobel_622da880_international_atomic_energy_agency, graphify_out_converted_nobel_622da880_grameen_bank, graphify_out_converted_nobel_622da880_ipcc, graphify_out_converted_nobel_622da880_european_union, graphify_out_converted_nobel_622da880_ican, graphify_out_converted_nobel_622da880_world_food_programme [EXTRACTED 1.00]
- **Nobel prize categories 2000-2026** — graphify_out_converted_nobel_622da880_category_physics, graphify_out_converted_nobel_622da880_category_chemistry, graphify_out_converted_nobel_622da880_category_physiology_or_medicine, graphify_out_converted_nobel_622da880_category_literature, graphify_out_converted_nobel_622da880_category_peace, graphify_out_converted_nobel_622da880_category_economic_sciences [EXTRACTED 1.00]
- **Data cleaning and reconciliation decisions** — graphify_out_converted_nobel_622da880_country_name_mapping, graphify_out_converted_nobel_622da880_multi_country_laureate_rows, graphify_out_converted_nobel_622da880_laureates_without_country, graphify_out_converted_nobel_622da880_taiwan_ambiguous_count [INFERRED 0.85]

## Communities (7 total, 4 thin omitted)

### Community 1 - "Workbook Sheets & Sources"
Cohesion: 0.18
Nodes (13): kg-a countries.xlsx (Info sheet), France (78 laureates), Germany (116 laureates), Japan (34 laureates), United Kingdom (143 laureates), United States (426 laureates), Nobel Laureates Workbook (nobel.xlsx), Sheet: ByCountry (+5 more)

### Community 2 - "Prize Categories & Laureates"
Cohesion: 0.22
Nodes (9): Chemistry (70), Economic Sciences (57), Literature (27), Peace (38), Physics (72), Physiology or Medicine (66), Karl Barry Sharpless (Chemistry 2001 & 2022), Michael Levitt (2013 Chemistry, 4 countries) (+1 more)

### Community 3 - "Organization Peace Laureates"
Cohesion: 0.25
Nodes (8): European Union (2012 Peace), Grameen Bank (2006 Peace), International Campaign to Abolish Nuclear Weapons (2017 Peace), International Atomic Energy Agency (2005 Peace), Intergovernmental Panel on Climate Change (2007 Peace), Laureates Without Country (Organizations), United Nations (2001 Peace), World Food Programme (2020 Peace)

## Knowledge Gaps
- **20 isolated node(s):** `Sheet: Sources`, `kg-a countries.xlsx (Info sheet)`, `Taiwan Laureate Count Left Empty`, `Physics (72)`, `Physiology or Medicine (66)` (+15 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 34 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Sheet: Laureates` connect `Workbook Sheets & Sources` to `Prize Categories & Laureates`, `Organization Peace Laureates`?**
  _High betweenness centrality (0.155) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Sheet: Laureates` (e.g. with `Country Name Normalization` and `Sheet: ByCountry`) actually correct?**
  _`Sheet: Laureates` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Sheet: Sources`, `kg-a countries.xlsx (Info sheet)`, `Taiwan Laureate Count Left Empty` to the rest of the system?**
  _20 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Build Script & Imports` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `Laureates Without Country (Organizations)` connect `Organization Peace Laureates` to `Workbook Sheets & Sources`, `Prize Categories & Laureates`?**
  _High betweenness centrality (0.126) - this node is a cross-community bridge._
- **Why does `Sheet: ByCategory` connect `Prize Categories & Laureates` to `Workbook Sheets & Sources`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._