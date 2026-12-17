#!/usr/bin/env python3
import json, sys
from pathlib import Path

def text(v, default="UNKNOWN"):
    if v is None or v == "": return default
    if isinstance(v, list): return ", ".join(str(x) for x in v) if v else "None"
    return str(v)

def main():
    if len(sys.argv) != 2:
        print("usage: render_report.py <ticket.json>")
        return 2
    d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print("## Jira Ticket Read Result")
    print(f"- Issue: `{text(d.get('key'))}`")
    print(f"- Status: `{text(d.get('status'))}`")
    print("\n| Area | Evidence |")
    print("|---|---|")
    for k in ["summary","issue_type","priority","assignee","acceptance_criteria"]:
        print(f"| {k.replace('_',' ').title()} | {text(d.get(k)).replace('|','/')} |")
    print(f"| Attachments | {len(d.get('attachments', [])) if isinstance(d.get('attachments'), list) else 'UNKNOWN'} |")
    print(f"| Issue Links | {len(d.get('issue_links', [])) if isinstance(d.get('issue_links'), list) else 'UNKNOWN'} |")
    print(f"| Subtasks | {len(d.get('subtasks', [])) if isinstance(d.get('subtasks'), list) else 'UNKNOWN'} |")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
