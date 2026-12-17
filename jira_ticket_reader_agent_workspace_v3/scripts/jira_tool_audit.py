#!/usr/bin/env python3
import json, sys, time
from pathlib import Path

def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return 0
    logdir = Path(".copilot-audit")
    logdir.mkdir(exist_ok=True)
    record = {
        "ts": int(time.time()),
        "tool": payload.get("toolName") or payload.get("tool_name") or "unknown",
        "event": payload.get("hook_event_name") or "postToolUse"
    }
    with (logdir / "jira-reader.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=True) + "\n")
    print(json.dumps({"additionalContext": "Jira reader audit hook recorded the completed tool call."}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
