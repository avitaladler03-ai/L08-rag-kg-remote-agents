"""Genuine screenshots of graphify's graph.html, rendered by real (headless) Chrome via the DevTools protocol.
Shots: overview, a focused node with its neighbour panel, and a search for 'Israel'.
Usage: uv run --with websocket-client --with requests python scripts/capture_graph.py <kg-a|kg-b> "<node label substring>" """
import base64, json, os, subprocess, sys, tempfile, time, requests, websocket
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
kg, focus = sys.argv[1], sys.argv[2]
PORT = 9400 + (1 if kg == "kg-a" else 2)
CHROME = os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe")
html = (ROOT / kg / "graphify-out" / "graph.html").resolve().as_uri()
prof = tempfile.mkdtemp()
p = subprocess.Popen([CHROME, "--headless=new", f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}",
                      "--window-size=1600,1000", "--hide-scrollbars", html])
try:
    for _ in range(50):
        try:
            tabs = requests.get(f"http://127.0.0.1:{PORT}/json", timeout=1).json(); break
        except Exception: time.sleep(0.3)
    ws = websocket.create_connection([t for t in tabs if t["type"] == "page"][0]["webSocketDebuggerUrl"])
    n = [0]
    def cmd(method, **params):
        n[0] += 1; ws.send(json.dumps({"id": n[0], "method": method, "params": params}))
        while True:
            m = json.loads(ws.recv())
            if m.get("id") == n[0]: return m.get("result", {})
    def js(expr): return cmd("Runtime.evaluate", expression=expr, returnByValue=True).get("result", {}).get("value")
    def shot(name):
        data = cmd("Page.captureScreenshot", format="png")["data"]
        out = ROOT / "screenshots" / name; out.write_bytes(base64.b64decode(data)); print("saved", out.name)
    time.sleep(8)
    print("nodes/edges:", js("nodesDS.length + ' / ' + edgesDS.length"))
    shot(f"step07_{kg.replace('/', '_')}_graph_overview.png")
    nid = js(f"(nodesDS.get().find(n => (n.label||'').includes({json.dumps(focus)}))||{{}}).id")
    print("focus node:", nid)
    js(f"focusNode({json.dumps(nid)})"); time.sleep(3)
    print("neighbour panel:", (js("document.getElementById('info-content').innerText") or "")[:400].replace("\n", " | "))
    shot(f"step07_{kg.replace('/', '_')}_node_neighbours.png")
    js("network.unselectAll(); var s=document.getElementById('search'); s.value='Israel'; s.dispatchEvent(new Event('input'));"); time.sleep(1.5)
    print("search 'Israel':", (js("document.getElementById('search-results').innerText") or "(no results)")[:200])
    shot(f"step07_{kg.replace('/', '_')}_search_israel.png")
finally:
    p.terminate()
