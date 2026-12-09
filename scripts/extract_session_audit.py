"""Extract an audit of a Claude Code session transcript: user prompts, tool calls (inputs), peer messages, final replies."""
import json, sys
src, out = sys.argv[1], sys.argv[2]
lines = []
for l in open(src, encoding="utf-8"):
    try: e = json.loads(l)
    except Exception: continue
    m = e.get("message") or {}
    c = m.get("content")
    if e.get("type") == "user" and isinstance(c, str):
        lines.append(f"\n[USER/INCOMING] {c.strip()[:1500]}")
    if e.get("type") == "user" and isinstance(c, list):
        for b in c:
            if b.get("type") == "text": lines.append(f"\n[USER/INCOMING] {b['text'].strip()[:1500]}")
    if e.get("type") == "assistant" and isinstance(c, list):
        for b in c:
            if b.get("type") == "tool_use":
                if b["name"].startswith("mcp__ccd_turn"): continue
                lines.append(f"[TOOL {b['name']}] {json.dumps(b['input'], ensure_ascii=False)[:1200]}")
            elif b.get("type") == "text" and b["text"].strip():
                lines.append(f"[ASSISTANT] {b['text'].strip()[:1500]}")
open(out, "w", encoding="utf-8").write("\n".join(lines))
print(out, len(lines))
