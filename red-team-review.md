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
| 14 | ListAgents + SendMessage PING → PONG with the kg-a path | audit log, screenshot step14; repeat 2026-12-12 seen in Chrome (`step14_repeat_chrome_ping_pong.png`) | PASS |
| 15 ✅ | Top 10 per million, budget 1500, populations from A, provenance column, missing data, manual check, A seen in Chrome | `combined-answer.md` (original, plus strict top-25 appendix and manual check); `combined-answer-graph-only.md` (graph-only repeat); Chrome screenshots of A receiving the list and replying | PARTIAL: Chrome, provenance, missing data and manual check are done. The complete ranking needs converted sheet text reached through graph pointers, because graph nodes alone give 0 of 25 computable countries. |
| 16 | Fallback only if 14 fails | not used | PASS (N/A) |
| 17 | Three safety answers (+ optional delete experiment) | README and reflection; A refused to relay the delete request | PASS |
| 18 | `reflection.md` with the 4 points; submission tree | `reflection.md` | PASS |
| — | README with every checkpoint screenshot and an explanation | 15 embedded images (16 files; the kg-b "Israel" search is linked in the text), all links resolve | PASS |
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

## Partner review (Noa)

*How this review was done:* the checks and edits were run with Claude Code on Avital's computer, in the same environment where the project was built, so the review is not fully independent of that tooling. Noa reviewed and approved the findings and changes, and committed and pushed them from her own GitHub account.

Second check of the repository against the lecturer's slides (steps 1–18 and the submission checklist). It used deterministic scripts and targeted reads only. No graphs were rebuilt, no experiments were rerun, and no data, measurements, screenshots or logs were changed.

**Verified (PASS)**
- `measure.md`: for all three rows, *after − before = difference* (7,100; 14,300; 14,100). The rows match the raw `/context` readings in `logs/measure_*/summary.json`.
- Build cost: `cost.json` gives kg-a 69,931 and kg-b 69,400, total 139,331. The same values appear in README, `tokens.md` and `reflection.md`.
- Break-even: a graph question (14,300) costs more than a direct read (7,100), so 139,331 + 14,300·N < 7,100·N has no positive N. The "no break-even" conclusion is correct.
- `combined-answer.md`: all 27 per-million values were recomputed from their laureate and population columns, with 0 mismatches. Spot values: Sweden 34 ÷ 10.623148 = 3.20, Israel 14 ÷ 10.3103 = 1.36, Faroe Islands (direct read) 1 ÷ 0.055616 = 17.98.
- Screenshots: all 15 embedded images exist and every link resolves. No Remote Control URL, ID number or personal form appears in the repository.

**Findings**
- *Minor (fixed):* this file said "14 embedded images". The README actually embeds 15.
- *Minor (documented, not fixable now):* the step-14 and step-15 self-checks ask to *see in Chrome* the PING and the 25-country request arriving at Agent A. Remote Control was on, but those two moments were not captured in Chrome. Their evidence is the sessions' own transcripts (`logs/session_A_audit.txt`, `logs/session_B_coordinator_audit.txt`) and the step-14 screenshot of the coordinator transcript. Step 12 does have a Chrome screenshot. Status: PARTIAL for the Chrome-view part only.
- *Confirmed limitation (steps 7 and 15):* neither graph has an Israel node, and the step-15 numbers come from graphify's converted sheet text, reached through the graph's source pointers. This is documented consistently in README, `reflection.md` and this review. Because step 10 itself anticipates partial graph answers, we agree with keeping the measured graphs unchanged.
- *Clarity note:* `tokens.md` labels the graph rows "partial", and README explains that the graph route produced no ranking at all. Both statements are consistent; README gives the more precise wording.

**Partner assessment:** the evidence supports a self-grade of about 90. The main deductions are the step-7 coverage limitation and the missing Chrome views for steps 14 and 15.

## Follow-up check (2026-12-12): step 15 country count
The partner review recomputed 27 per-million values, while step 15 asks for the top 25 countries by laureate count. A deterministic check of the ByCountry counts in the kg-b converted sheet resolves this. Ranks 1–24 run down to Ukraine (7 laureates). Belarus, Czech Republic and Egypt then tie at 6 laureates for 25th place, and the next country, Finland, has 5. Any strict top 25 would have to drop two of the three tied countries arbitrarily, so the mission kept all three (24 + 3 = 27). This is stated in `kg-b/combined-answer.md`. Their per-million values are 0.663, 0.550 and 0.055, far below 10th place (1.358), so the top 10 is the same under every tie-break. No correction to the ranking is needed.

## Follow-up (2026-12-12): Chrome evidence for step 14
This addresses the partner review's Chrome-view finding for step 14. Agent A was reopened with Remote Control on, and the coordinator repeated the step-14 PING with the lecturer's prompt. The Chrome view of Agent A shows the incoming message and the PONG with the kg-a folder (`screenshots/step14_repeat_chrome_ping_pong.png`, cropped to hide the session URL). The original 2026-12-09 evidence is kept. Step 15's Chrome view remains open: the mission was not rerun, because a graph-only rerun would cost about 30–50k tokens and would return missing populations for nearly every country.

**Chrome evidence for the improved-graph step 15:** not captured. After the run, the Chrome view of Agent A did not update. Even after a refresh it still showed the session as archived, with the earlier graph-only (MISSING) exchange as the last messages. The improved-graph exchange is evidenced by the sessions' transcripts, `kg-b/combined-answer-improved-graphs.md`, and the 25/25 validation against the xlsx. Chrome screenshots exist for step 12, step 14 (expanded PING/PONG) and the graph-only step-15 repeat.

## Compliance audit (2026-12-12): documented is not the same as done
| Gap | Status | What it would take to close |
| --- | --- | --- |
| Step 7: find the "Israel" node in graph.html | **Closed in the improved graphs (separate experiment); still open in the original build** | Improved graphs (`experiments/kg-a-25`, `kg-b-25`): Israel node found, screenshots step07_experiments_*. Original: | The graphs have no country-level nodes. kg-a has one population value as a node (India) and kg-b has five country counts. No graphify 0.9.129 option forces row-level nodes. `--mode deep` only adds inferred edges, and the xlsx structure extractor is disabled and would only add sheets and columns. The only route is an LLM rebuild with an uncertain result, which needs approval. |
| Step 15: numbers from graph nodes | **Closed in the improved graphs** (25/25 from graphify output, top 10 identical to the xlsx reference); original graphs: executed, result negative | The genuine graph-only rerun (`kg-b/combined-answer-graph-only.md`) found counts for 5 of 25 countries and a population for 1 of 25, with 0 overlap, so nothing is computable. The full ranking still relies on the graph's source pointers into converted text. |
| Step 15: Chrome view of A receiving the 25 countries | **Closed** | Graph-only repeat, 2026-12-12: `step15_repeat_chrome_A_receives_list.png`, `step15_repeat_chrome_A_replies_graph_only.png` |
| Step 15: exactly 25 countries | **Closed** | A deterministic alphabetical tie-break gives the same top 10 (`scripts/strict_top25.py`, `logs/step15_strict_top25.txt`). |
| Step 15: manual calculator check | **Closed** | Written in `combined-answer.md`. |
| Step 14: PING text visible in Chrome | **Closed** | `step14_repeat_chrome_ping_pong_expanded.png` shows the PING text and the PONG |

## Final self-assessment (2026-12-12): 92
Noa's earlier assessment of about 90 is kept above. It was written before the follow-up work.
- **Raised by:**
  - Chrome evidence now exists for steps 12, 14 (expanded PING/PONG) and the graph-only step 15.
  - A strict top 25 with a manual check.
  - The improved-graph experiment, which has an Israel node, 25/25 values validated against the xlsx, and a graph-only top 10 identical to the reference.
- **Held back by:**
  - The original graphs, which are the measured ones, still have no country nodes.
  - The fix relies on our own preprocessing rather than graphify reading the xlsx directly.
  - The improved-graph run was not seen in Chrome.
  - The lecturer's prompts were delivered by an orchestrating session.
