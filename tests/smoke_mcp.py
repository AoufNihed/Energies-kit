"""Smoke test: start the MCP server over stdio and call its tools on the sample draft.

Run from the repo root:  python -I tests/smoke_mcp.py
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVER = ROOT / "src" / "energies_kit_mcp" / "server.py"
SAMPLE = ROOT / "tests" / "fixtures" / "sample_draft.md"


def main() -> int:
    proc = subprocess.Popen([sys.executable, "-I", str(SERVER)], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True, encoding="utf-8")
    n = 0

    def rpc(method, params=None, notify=False):
        nonlocal n
        msg = {"jsonrpc": "2.0", "method": method, "params": params or {}}
        if not notify:
            n += 1
            msg["id"] = n
        proc.stdin.write(json.dumps(msg) + "\n")
        proc.stdin.flush()
        if notify:
            return None
        return json.loads(proc.stdout.readline())

    init = rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                              "clientInfo": {"name": "smoke", "version": "0"}})
    print("server:", init["result"]["serverInfo"])
    rpc("notifications/initialized", notify=True)
    tools = [t["name"] for t in rpc("tools/list")["result"]["tools"]]
    print("tools:", ", ".join(tools))
    res = rpc("tools/call", {"name": "check_all",
                             "arguments": {"path": str(SAMPLE), "article_type": "article"}})
    print(res["result"]["structuredContent"]["summary"])
    res = rpc("tools/call", {"name": "energies_checklist", "arguments": {"article_type": "review"}})
    print(f"checklist items (review): {res['result']['structuredContent']['items']}")
    proc.stdin.close()
    proc.wait(timeout=10)
    return 0


if __name__ == "__main__":
    sys.exit(main())
