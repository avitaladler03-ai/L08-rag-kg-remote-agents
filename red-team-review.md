# Red Team compliance review

Reviewed against the lecturer's deck (steps 1–18 and the submission checklist) using the actual files and logs. Status values: PASS / PARTIAL / FAIL / NOT VERIFIED.

| # | Requirement (slide) | Evidence | Status |
|---|---|---|---|
| 1 | `L07\kg-a`, `L07\kg-b` folders | repository tree | PASS |
| 2 | `countries.xlsx`: 4 sheets as named tables, >150 rows, sources and dates | `logs/step04_validation.txt`, step-4 screenshots | PASS |
| 3 | `nobel.xlsx`: 4 named tables, 2000–today, names match Info, one row per country | same, plus `logs/verify_points.txt` | PASS |
| 4 ✅ | Checkpoint: tables named, 3 numbers vs Wikipedia, mismatch list | 3/3 match live Wikipedia; 0 mismatches | PASS |
| 5 | graphify installed as a skill | `~/.claude/skills/graphify/SKILL.md`; graphify 0.9.129 | PASS |
| 6 | kg-b graph: graph.json, REPORT, html, cost.json | `kg-b/graphify-out/` | PASS |
| 7 ✅ | kg-a graph; graph.html viewed; click node, see neighbours; find Israel | screenshots step07_*; no Israel node in either graph | PARTIAL (genuine coverage limit, documented) |
| 8–10 | Clean-session /context before and after, rows 9 and 10 in `measure.md` | `logs/measure_*/` with raw /context output and tool-call audit | PASS |
| 10 | Partial answer → extra row with `--budget 4000` | row 10b | PASS |
| 11 ✅ | `tokens.md`: cost per question, full/partial, build cost from cost.json, break-even, 3 sentences | `tokens.md` (no break-even exists) | PASS |
| 12 | Remote Control: question typed in Chrome, answer shows kg-a | RC on for A; question typed in Chrome, answer from kg-a (screenshot step12, `logs/session_A_audit.txt`) | PASS |
| 13 | Coordinator with the exact role prompt, replies "ready" | `logs/session_B_coordinator_audit.txt` | PASS |
| 14 | ListAgents + SendMessage PING → PONG with the kg-a path | audit log, screenshot step14 | PASS |
| 15 ✅ | Top 10 per million, budget 1500, populations from A, provenance column, missing data, manual check | `kg-b/combined-answer.md`; B never read kg-a files (audit) | PASS (values come from graphify's converted sheet text, documented) |
| 16 | Fallback only if 14 fails | not used | PASS (N/A) |
| 17 | Three safety answers (+ optional delete experiment) | README and reflection; A refused to relay the delete request | PASS |
| 18 | `reflection.md` with the 4 points; submission tree | `reflection.md` | PASS |
| — | README with every checkpoint screenshot and an explanation | 14 embedded images, all links resolve | PASS |
| — | No credentials, Remote Control links, IDs or personal forms in the repo | grep scan; `.gitignore` | PASS |

## Defects found and fixed in this review
- **Major:** the first kg-a graph contained only the script and no Excel data, because a parallel reinstall dropped `[office]`. Fixed with the lecturer's `/graphify . --update`; the original output is kept in `logs/step07a_first_build_code_only.json`.
- **Minor:** `tokens.md` pointed to a private working file. It now points to README step 7.
- **Minor:** two Excel screenshots were partly covered by an overlay window. They were replaced with Name Box captures that show all table names.
- **Minor:** `reflection.md` was missing the scope difference between the step-9 and step-15 rankings. A paragraph was added.

## Fix options investigated (steps 7 and 15)
Fix options were investigated without spending model tokens (decision: keep as is). graphify `explain "Israel"` finds no node. `graphify section` only reads Markdown headings that are graph nodes, and the converted sheets are not. graphify's built-in xlsx structure extractor is disabled in 0.9.129 and would only add sheets and headers, not rows. Getting row-level nodes would need an LLM rebuild (`--mode deep`, estimated 100–150k tokens per graph, with no guarantee) or hand-injected nodes, which would no longer be a graphify-built graph. The slides expect a partial graph answer in step 10 and ask for honest reporting, so the measured graphs and results are kept unchanged.

## Remaining risks
- Graphs are summary-level (no Israel node), so graph-only answers are partial. This is a real result, reported rather than hidden.
- The lecturer's prompts were delivered to sessions A and B by an orchestrating Claude session rather than typed by hand. The prompt text is verbatim, and the transcripts are in `logs/`.
