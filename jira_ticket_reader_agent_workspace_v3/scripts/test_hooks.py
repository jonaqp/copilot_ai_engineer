#!/usr/bin/env python3
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
GUARD = ROOT / "scripts" / "jira_readonly_guard.py"

def run(payload):
    p = subprocess.run([sys.executable, str(GUARD)], input=json.dumps(payload), text=True, capture_output=True, check=True)
    return json.loads(p.stdout)

def main():
    read = run({"toolName":"mcp-atlassian/get_issue","toolArgs":{"key":"DEMO-1"}})
    write = run({"toolName":"mcp-atlassian/update_issue","toolArgs":{"key":"DEMO-1","summary":"x"}})
    assert read.get("permissionDecision") == "allow", read
    assert write.get("permissionDecision") == "deny", write
    print("PASS: read tool allowed")
    print("PASS: write tool denied")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
