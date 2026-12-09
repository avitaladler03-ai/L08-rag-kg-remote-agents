# Graph Report - kg-a  (2026-12-09)

## Corpus Check
- 1 files · ~6,711 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 55 nodes · 89 edges · 11 communities (7 shown, 4 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 9 edges (avg confidence: 0.85)
- Token cost: 69,931 input · 0 output

## Community Hubs (Navigation)
- Parsing & Cleaning Helpers
- Population & Info Sheets
- Wikipedia Title Resolution
- Continents (Americas, Africa, Oceania)
- Workbook Sheets & Sources
- Asia & Record Holders
- HTML Table Loading
- Area & Population Metrics
- Capitals
- Europe & Vatican City

## God Nodes (most connected - your core abstractions)
1. `main()` - 12 edges
2. `Continent` - 9 edges
3. `clean()` - 6 edges
4. `resolve()` - 6 edges
5. `Info Sheet (Continent, Capital)` - 5 edges
6. `Sources Sheet` - 5 edges
7. `to_number()` - 4 edges
8. `tables()` - 4 edges
9. `Countries Dataset (countries.xlsx)` - 4 edges
10. `Population Sheet` - 4 edges

## Surprising Connections (you probably didn't know these)
- `Transcontinental Countries (multi-continent entries)` --conceptually_related_to--> `Continent`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 4 → community 6_
- `Transcontinental Countries (multi-continent entries)` --conceptually_related_to--> `Europe`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 10 → community 6_
- `Pitcairn Islands (least populous, 35)` --conceptually_related_to--> `Dependent Territories and Disputed States`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 2 → community 8_
- `clean()` --calls--> `pandas`  [EXTRACTED]
  build_countries.py →   _Bridges community 1 → community 7_
- `main()` --calls--> `fetch()`  [EXTRACTED]
  build_countries.py → build_countries.py  _Bridges community 1 → community 3_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Population, Area and Info sheets joined on Country key** — graphify_out_converted_countries_22812207_population_sheet, graphify_out_converted_countries_22812207_area_sheet, graphify_out_converted_countries_22812207_info_sheet, graphify_out_converted_countries_22812207_country_key [INFERRED 0.95]
- **Wikipedia provenance of the dataset (retrieved 2026-12-09)** — graphify_out_converted_countries_22812207_wikipedia_population_list, graphify_out_converted_countries_22812207_wikipedia_area_list, graphify_out_converted_countries_22812207_wikipedia_continent_list, graphify_out_converted_countries_22812207_wikipedia_capitals_list, graphify_out_converted_countries_22812207_sources_sheet [EXTRACTED 1.00]
- **Data-quality edge cases (multi-continent, multi-capital, missing, dependencies)** — graphify_out_converted_countries_22812207_transcontinental_countries, graphify_out_converted_countries_22812207_multiple_capitals, graphify_out_converted_countries_22812207_missing_values, graphify_out_converted_countries_22812207_dependent_territories [INFERRED 0.75]

## Communities (11 total, 4 thin omitted)

### Community 1 - "Parsing & Cleaning Helpers"
Cohesion: 0.36
Nodes (8): cell(), clean(), href_title(), main(), match(), unmatched(), to_date(), to_number()

### Community 2 - "Population & Info Sheets"
Cohesion: 0.47
Nodes (6): Country (shared join key), Dependent Territories and Disputed States, Info Sheet (Continent, Capital), Missing / Null Values (Hong Kong, Macau capital; Western Sahara continent; Tokelau capital 'none'), Population Sheet, Wikipedia: List of countries and dependencies by population

### Community 4 - "Continents (Americas, Africa, Oceania)"
Cohesion: 0.40
Nodes (5): Africa, Continent, North America, Oceania, South America

### Community 5 - "Workbook Sheets & Sources"
Cohesion: 0.50
Nodes (5): Area Sheet, Countries Dataset (countries.xlsx), Sources Sheet, Wikipedia: List of countries and dependencies by area, Wikipedia: List of sovereign states and dependent territories by continent

### Community 6 - "Asia & Record Holders"
Cohesion: 0.50
Nodes (4): Asia, India (most populous, 1,429,404,000), Russia (largest area, 17,098,246 km2), Transcontinental Countries (multi-continent entries)

### Community 8 - "Area & Population Metrics"
Cohesion: 0.67
Nodes (3): Area_km2, Pitcairn Islands (least populous, 35), Population (with estimate date)

### Community 9 - "Capitals"
Cohesion: 0.67
Nodes (3): Capital, Multiple / De facto vs De jure Capitals, Wikipedia: List of national capitals

## Knowledge Gaps
- **5 isolated node(s):** `Africa`, `North America`, `South America`, `Oceania`, `Multiple / De facto vs De jure Capitals`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 15 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Continent` connect `Continents (Americas, Africa, Oceania)` to `Europe & Vatican City`, `Population & Info Sheets`, `Workbook Sheets & Sources`, `Asia & Record Holders`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._
- **What connects `Africa`, `North America`, `South America` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Info Sheet (Continent, Capital)` connect `Population & Info Sheets` to `Capitals`, `Continents (Americas, Africa, Oceania)`, `Workbook Sheets & Sources`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Why does `main()` connect `Parsing & Cleaning Helpers` to `Build Script Imports`, `Wikipedia Title Resolution`, `HTML Table Loading`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._