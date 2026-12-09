# Tokens: direct read vs. knowledge graph

## Cost per question (from measure.md, rows 9 and 10)

| method | cost per question | answer (full / partial) |
|---|---|---|
| 9 · direct read of both Excel files | 7,100 | full |
| 10 · via the graph | 14,300 | partial |
| 10b · via the graph (`--budget 4000`) | 14,100 | partial |

Cost per question = token count after the question minus the count before it, in a clean session.
Both graph answers are partial. The graph extraction was sampled: kg-b covers only the top-5 countries, and neither graph has an Israel node (see README.md, step 7). The direct read sees every row.

## Build cost (from cost.json)

| graph | input tokens | output tokens |
|---|---|---|
| kg-a (countries) | 69,931 | 0 |
| kg-b (nobel) | 69,400 | 0 |
| **total, both graphs** | **139,331** | 0 |

## Break-even

- Graph path after N questions: 139,331 + 14,300·N
- Direct path after N questions: 7,100·N

The graph path is cheaper only when 139,331 + 14,300·N < 7,100·N.
That gives 7,200·N < −139,331, which no N satisfies. With `--budget 4000` (14,100 per question) the result is the same.

**There is no break-even point.** In this setup, each graph question costs about 2× a direct read, so the gap grows with every question:

| questions | direct | graph (build + queries) | difference |
|---|---|---|---|
| 1 | 7,100 | 153,631 | 146,531 |
| 10 | 71,000 | 282,331 | 211,331 |
| 100 | 710,000 | 1,569,331 | 859,331 |

A break-even would only exist if a graph query cost less than 7,100 tokens. The formula would then be N = 139,331 / (7,100 − graph cost per question). For example, a 2,000-token graph query would break even after about 28 questions. The likely reason graph queries are expensive here is that the two Excel files are small: reading them directly is already cheap, so the graph's overhead (loading the report and traversing the graph) costs more than it saves.

## When would I build a graph?

I would build a graph when the corpus is too large to read directly in each question: many files, long documents, or mixed code and docs. In that case a direct read costs far more than a graph query, and the build cost is paid back over many questions. For two small, well-structured Excel tables like these, a direct read is cheaper and also gives complete answers, so a graph is not worth building unless the questions are about relationships across many sources that a direct read cannot easily connect.
