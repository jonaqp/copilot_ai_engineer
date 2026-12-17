#!/usr/bin/env python3
import json, re, sys
from pathlib import Path

KEY_RE = re.compile(r"^[A-Z][A-Z0-9]+-\d+$")

def nonempty(v):
    return isinstance(v, str) and bool(v.strip())

def main():
    if len(sys.argv) != 2:
        print("usage: validate_snapshot.py <ticket.json>")
        return 2
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    checks = []
    key = data.get("key")
    checks.append(("key", "PASS" if isinstance(key, str) and KEY_RE.match(key) else "FAIL"))
    checks.append(("summary", "PASS" if nonempty(data.get("summary")) else "FAIL"))
    checks.append(("description", "PASS" if nonempty(data.get("description")) else "WARNING"))
    ac = data.get("acceptance_criteria")
    checks.append(("acceptance_criteria", "PASS" if nonempty(ac) else "WARNING"))
    atts = data.get("attachments")
    checks.append(("attachments", "PASS" if isinstance(atts, list) else "UNKNOWN"))
    links = data.get("issue_links")
    checks.append(("issue_links", "PASS" if isinstance(links, list) else "UNKNOWN"))
    subs = data.get("subtasks")
    checks.append(("subtasks", "PASS" if isinstance(subs, list) else "UNKNOWN"))
    for name, status in checks:
        print(f"{name:24} {status}")
    if any(s == "FAIL" for _, s in checks):
        print("OVERALL: INCOMPLETE / REQUIRES ATTENTION")
        return 1
    if any(s in {"WARNING", "UNKNOWN"} for _, s in checks):
        print("OVERALL: VALID WITH WARNINGS")
        return 0
    print("OVERALL: VALID FOR REVIEW")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
