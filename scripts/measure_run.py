"""Steps 8-10 measurement, automated but following the lecturer's method:
clean session -> /context (before) -> prompt -> /context (after) -> prompt 3 records the row.
Each claude call resumes the same session. Full stream (incl. tool calls) is logged for audit.
Usage: python scripts/measure_run.py <label> <prompt_file> "<row name>" """
import json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
label, pfile, rowname = sys.argv[1], sys.argv[2], sys.argv[3]
TOOLS = "Read,Glob,Grep,Bash,Write,Edit"
log = ROOT / "logs" / f"measure_{label}"
log.mkdir(parents=True, exist_ok=True)

def run(args, name):
    p = subprocess.run(["claude", "-p", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    (log / f"{name}.out").write_text(p.stdout, encoding="utf-8")
    (log / f"{name}.err").write_text(p.stderr, encoding="utf-8")
    return p.stdout

def context_tokens(text):
    m = re.search(r"\*\*Tokens:\*\*\s*([\d.,]+)(k?)\s*/", text)
    v = float(m.group(1).replace(",", ""))
    return int(round(v * 1000)) if m.group(2) else int(v), m.group(0)

# 1. clean session + /context (before)
j = json.loads(run(["/context", "--output-format", "json"], "1_context_before"))
sid = j["session_id"]; before, before_raw = context_tokens(j["result"])
# 2. the question (stream-json keeps every tool call for the audit)
q = Path(ROOT / pfile).read_text(encoding="utf-8")
out = run(["--resume", sid, q, "--allowedTools", TOOLS, "--output-format", "stream-json", "--verbose"], "2_question")
events = [json.loads(l) for l in out.splitlines() if l.strip().startswith("{")]
res = [e for e in events if e.get("type") == "result"][-1]
calls = []
for e in events:
    if e.get("type") == "assistant":
        for b in e["message"].get("content", []):
            if b.get("type") == "tool_use":
                calls.append({"tool": b["name"], "input": b["input"]})
# 3. /context (after)
j2 = json.loads(run(["--resume", sid, "/context", "--output-format", "json"], "3_context_after"))
after, after_raw = context_tokens(j2["result"])
# 4. prompt 3 records the row (after the 'after' reading, so it is not part of the measurement)
p3 = (ROOT / "prompts/prompt3_record.txt").read_text(encoding="utf-8").format(ROW=rowname, BEFORE=f"{before:,}", AFTER=f"{after:,}")
j3 = json.loads(run(["--resume", sid, p3, "--allowedTools", "Read,Write,Edit", "--output-format", "json"], "4_record"))
u = res["usage"]
summary = {"label": label, "session_id": sid, "before": before, "before_raw": before_raw, "after": after,
           "after_raw": after_raw, "difference": after - before, "num_turns": res.get("num_turns"),
           "billed_question": {"input": u["input_tokens"], "cache_creation": u["cache_creation_input_tokens"],
                               "cache_read": u["cache_read_input_tokens"], "output": u["output_tokens"],
                               "total": u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"] + u["output_tokens"]},
           "cost_usd": res.get("total_cost_usd"), "tool_calls": calls, "answer": res.get("result"),
           "measure_md_reply": j3.get("result")}
(log / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: summary[k] for k in ("before", "after", "difference", "num_turns", "billed_question", "cost_usd")}))
print("tools:", [c["tool"] + ":" + str(c["input"].get("command", c["input"].get("file_path", "")))[:150] for c in calls])
print("ANSWER:", summary["answer"][-1500:])
