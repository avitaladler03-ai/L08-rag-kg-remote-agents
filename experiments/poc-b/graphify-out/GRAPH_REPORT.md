# Graph Report - poc-b  (2026-12-12)

## Corpus Check
- Corpus is ~1,425 words - fits in a single context window. You may not need a graph.

## Summary
- 206 nodes · 405 edges · 7 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 52,331 input · 0 output

## Community Hubs (Navigation)
- Economics Laureates
- Chemistry Laureates
- Medicine Laureates
- Physics Laureates
- Nordic Laureates & Sources
- Israel Laureates
- India & Peace Laureates

## God Nodes (most connected - your core abstractions)
1. `United States` - 175 edges
2. `Nobel Memorial Prize in Economic Sciences` - 51 edges
3. `Nobel Prize in Chemistry` - 49 edges
4. `Nobel Prize in Physiology or Medicine` - 43 edges
5. `Nobel Prize in Physics` - 39 edges
6. `Israel` - 12 edges
7. `nobel.xlsx Nobel Dataset (2000 to today)` - 7 edges
8. `Wikipedia: List of Nobel laureates by country` - 7 edges
9. `Sweden` - 7 edges
10. `India` - 6 edges

## Surprising Connections (you probably didn't know these)
- `Aaron Ciechanover` --conceptually_related_to--> `Nobel Prize in Chemistry`  [EXTRACTED]
  Israel.md → India.md
- `Ada Yonath` --conceptually_related_to--> `Nobel Prize in Chemistry`  [EXTRACTED]
  Israel.md → India.md
- `Avram Hershko` --conceptually_related_to--> `Nobel Prize in Chemistry`  [EXTRACTED]
  Israel.md → India.md
- `Dan Shechtman` --conceptually_related_to--> `Nobel Prize in Chemistry`  [EXTRACTED]
  Israel.md → India.md
- `Tomas Lindahl` --conceptually_related_to--> `Nobel Prize in Chemistry`  [EXTRACTED]
  Sweden.md → India.md

## Hyperedges (group relationships)
- **Laureates credited to both Israel and United States** — israel_daniel_kahneman, israel_robert_aumann, israel_arieh_warshel, israel_michael_levitt, israel_joshua_angrist, israel_joel_mokyr [EXTRACTED 1.00]
- **2013 Nobel Prize in Chemistry laureates** — israel_arieh_warshel, israel_michael_levitt, united_states_martin_karplus [EXTRACTED 1.00]
- **2014 Physiology or Medicine laureates (Mosers and O'Keefe)** — norway_edvard_moser, norway_may_britt_moser, united_states_john_o_keefe [INFERRED 0.85]

## Communities (7 total, 0 thin omitted)

### Community 0 - "Economics Laureates"
Cohesion: 0.08
Nodes (47): Nobel Memorial Prize in Economic Sciences, Alvin E. Roth, Angus Deaton, Ben Bernanke, Christopher A. Sims, Claudia Goldin, Dale T. Mortensen, Daniel McFadden (+39 more)

### Community 1 - "Chemistry Laureates"
Cohesion: 0.05
Nodes (40): Nobel Prize in Chemistry, Alan J. Heeger, Alan MacDiarmid, Alexey Ekimov, Aziz Sancar, Brian K. Kobilka, Carolyn Bertozzi, David Baker (+32 more)

### Community 2 - "Medicine Laureates"
Cohesion: 0.05
Nodes (40): Nobel Prize in Physiology or Medicine, Andrew Fire, Ardem Patapoutian, Bruce Beutler, Carol W. Greider, Charles M. Rice, Craig Mello, David Julius (+32 more)

### Community 3 - "Physics Laureates"
Cohesion: 0.05
Nodes (37): Nobel Prize in Physics, Adam Riess, Alexei Abrikosov, Andrea M. Ghez, Anthony James Leggett, Arthur Ashkin, Barry Barish, Brian Schmidt (+29 more)

### Community 4 - "Nordic Laureates & Sources"
Cohesion: 0.11
Nodes (21): nobel.xlsx Nobel Dataset (2000 to today), Wikipedia: List of Nobel laureates by country, Edvard Moser, Finn E. Kydland, Jon Fosse, Nobel Prize in Literature, May-Britt Moser, Norway (+13 more)

### Community 5 - "Israel Laureates"
Cohesion: 0.18
Nodes (11): Aaron Ciechanover, Ada Yonath, Arieh Warshel, Avram Hershko, Dan Shechtman, Daniel Kahneman, Israel, Joel Mokyr (+3 more)

### Community 6 - "India & Peace Laureates"
Cohesion: 0.22
Nodes (10): Abhijit Banerjee, India, Kailash Satyarthi, Navi Pillay, Nobel Prize in Peace, Venkatraman Ramakrishnan, Al Gore, Barack Obama (+2 more)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `United States` connect `Economics Laureates` to `Chemistry Laureates`, `Medicine Laureates`, `Physics Laureates`, `Nordic Laureates & Sources`, `Israel Laureates`, `India & Peace Laureates`?**
  _High betweenness centrality (0.844) - this node is a cross-community bridge._
- **Should `Economics Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.08325624421831637 - nodes in this community are weakly interconnected._
- **Why does `Nobel Prize in Chemistry` connect `Chemistry Laureates` to `Nordic Laureates & Sources`, `Israel Laureates`, `India & Peace Laureates`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Should `Chemistry Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.05 - nodes in this community are weakly interconnected._
- **Why does `Nobel Prize in Physiology or Medicine` connect `Medicine Laureates` to `Nordic Laureates & Sources`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `Medicine Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.05 - nodes in this community are weakly interconnected._
- **Should `Physics Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.05405405405405406 - nodes in this community are weakly interconnected._