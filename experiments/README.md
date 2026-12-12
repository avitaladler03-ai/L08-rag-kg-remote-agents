# Additional experiment (2026-12-12): one document per country

**This is not part of the original steps 6–15.** The original graphs, measurements and results in `kg-a/`, `kg-b/`, `measure.md` and `tokens.md` are unchanged.

**Why:** the original graphs, built by `/graphify .` from the xlsx files as the slides require, store each sheet as one summary node. As a result they have no Israel node, and graph-only answers to step 15 are empty (see `kg-b/combined-answer-graph-only.md`).

**Method:**
- `scripts/make_country_docs.py` reads the original workbooks read-only and writes one Markdown file per country. Values are copied verbatim.
- Each folder was then built with graphify's normal pipeline (`/graphify .`, headless `claude -p`).
- No graph.json was edited by hand.

**Proof of concept:** 6 countries (Israel, Sweden, India, Switzerland, United States, Norway).

| Folder | Built from | Nodes | Build cost (headless run) |
| --- | --- | ---: | ---: |
| `poc-a/` | countries.xlsx → 6 country docs | 17 | $1.38, 204 s |
| `poc-b/` | nobel.xlsx → 6 country docs, with laureate lists | 206 | $1.35, 164 s |

**Findings (verified with `graphify explain` and graph.json):**
1. **Country nodes now exist.** `graphify explain "Israel"` finds the node in both graphs. In poc-a it links to Asia, Jerusalem and the source. In poc-b it links to 10 laureates and the source. This is what step 7 expected.
2. **Population is stored in the graph.** The extractor put `population: "10,310,300 (2026-10-31)"` and `area_km2: 21937` as attributes on poc-a's Israel node, and the same for the other countries. However, `graphify query` and `explain` print labels and edges only, not attributes, so the number can be read from graph.json but not from the query output.
3. **Laureate counts are not reliable.** poc-b's country nodes have no count attribute. Counting laureate edges gives 10 for Israel, while the workbook has 14, so 4 laureates were lost in extraction. The graph undercounts.

**Conclusion:** per-country documents fix node coverage (step 7) and make populations retrievable from the graph. Nobel counts taken from graph edges remain incomplete, so a graph-only step 15 would still be partly wrong for kg-b.

## Proof of concept C (2026-12-12): Nobel count as a stated fact
`poc-c/` holds Israel and Sweden only. Each document has no laureate list, just the count written as a fact: "Total Nobel laureates of Sweden: 34" and "Sweden has 34 Nobel laureates".

- Build: `/graphify .` headless, $1.18, 150 s. graph.json was not edited.
- **Result: success.** The extractor made the count its own node, linked from the country node: `Sweden --references--> "Sweden Nobel Laureates: 34 (2000 to today)"`, and the same for Israel with 14. `graphify explain "Sweden"` prints the node, so the number is retrievable through the supported query CLI, not only from graph.json.
- Checked against nobel.xlsx ByCountry: Israel 14, Sweden 34. Both match.
- Query options: `graphify query` and `explain` print labels and edges only. graphify's MCP `get_node` prints only a node's `attributes` field, not the top-level fields where poc-a stored population. Numbers are therefore reliably queryable only when the extractor makes them part of a node label, as it did here.
