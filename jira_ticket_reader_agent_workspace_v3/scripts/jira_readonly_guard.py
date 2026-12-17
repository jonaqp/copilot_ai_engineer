#!/usr/bin/env python3
import json, re, sys

DENY = re.compile(r"(create|update|edit|delete|transition|comment|assign|upload|attach|link_issue|unlink|move|write)", re.I)

def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"permissionDecision": "deny", "permissionDecisionReason": "Read-only Jira guard could not parse tool request."}))
        return 0
    name = str(payload.get("toolName") or payload.get("tool_name") or "")
    args = payload.get("toolArgs") or payload.get("tool_input") or {}
    blob = name + " " + json.dumps(args, ensure_ascii=True, default=str)
    if "jira" in blob.lower() or "atlassian" in blob.lower():
        if DENY.search(blob):
            print(json.dumps({"permissionDecision": "deny", "permissionDecisionReason": "This agent is Jira read-only. Jira write/mutation operations are blocked."}))
            return 0
    print(json.dumps({"permissionDecision": "allow"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
