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

## Improved graphs for the 25 countries (2026-12-12)
Each country is stated as one fact per document. The same script was used with the `countriesfact` and `nobelcount` modes, and each graph was built with the normal `/graphify .`. graph.json was not edited by hand.

| Graph | Built from | Validation against xlsx (`scripts/validate_fact_graph.py`) | Build cost |
| --- | --- | --- | ---: |
| `kg-a-25/` | 25 population facts from countries.xlsx | **25/25 match** (`kg-a-25-validation.txt`) | $1.07 |
| `kg-b-25/` | 25 laureate-count facts from nobel.xlsx | **25/25 match** (`kg-b-25-validation.txt`) | $1.63 |

A population fact test on 2 countries (`poc-d/`, $1.00) ran first and confirmed that a stated population becomes its own node, for example "Israel population: 10,310,300".

- **Step 7 repeat:** `graphify explain "Israel"` finds the node in both improved graphs. In graph.html, searching "Israel" finds it (screenshots `step07_experiments_kg-a-25_*.png` and `step07_experiments_kg-b-25_*.png`).
- **Step 15 repeat:** the lecturer's mission was sent to coordinator B with the improved graphs. Both sessions used only `graphify query`. B sent the 25 names to Agent A by SendMessage, and A answered from `kg-a-25`. Result: `kg-b/combined-answer-improved-graphs.md`, with all 25 counts and 25 populations and nothing missing.
- **Verification:** the top 10 is identical, in the same order, to the reference computed directly from the two xlsx files (`reference_top10_from_xlsx.txt`): Sweden 3.20, Switzerland 2.94, Austria 2.71, Norway 2.48, Denmark 2.32, United Kingdom 2.06, Ireland 1.99, Hungary 1.69, Germany 1.39, Israel 1.36.
- **Measurements:** steps 8–11 (`measure.md`, `tokens.md`) measure the original graphs and stay valid for them. These improved graphs are a separate experiment, and their build cost ($2.70 for the two 25-country graphs, plus $5.74 of proofs of concept) is reported here, not in `tokens.md`. They hold only the 25 countries that step 15 needs, so a direct-versus-graph comparison on them would not measure the same corpus. For that reason the measurements were not repeated.
- **Chrome evidence for the improved-graph step 15:** not captured. After the run, the Chrome view of Agent A did not update. Even after a refresh it still showed the session as archived, with the earlier graph-only (MISSING) exchange as the last messages. The improved-graph exchange is evidenced by the sessions' transcripts, `kg-b/combined-answer-improved-graphs.md`, and the 25/25 validation against the xlsx. Chrome screenshots exist for step 12, step 14 (expanded PING/PONG) and the graph-only step-15 repeat.
- **Trade-off:** this works because we chose which facts to state. The graph answers the question we prepared it for, which is the limit of graph RAG that these experiments show.
