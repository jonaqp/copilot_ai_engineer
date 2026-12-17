#!/usr/bin/env python3
"""Educational GitHub Copilot preToolUse hook.

The hook receives a tool invocation as JSON on stdin. It denies tool names that
look like write/mutation operations and allows the rest. This is intentionally
simple so users can see how a preToolUse hook can enforce a deterministic guard.
"""
import json
import re
import sys

BLOCK = re.compile(
    r"(create|update|edit|delete|remove|transition|comment|assign|attach|upload|link|move|set|write|mutate)",
    re.IGNORECASE,
)


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({
            "permissionDecision": "deny",
            "permissionDecisionReason": "Hook could not parse tool payload; fail closed for read-only Jira demo."
        }))
        return 0

    tool_name = str(payload.get("toolName") or payload.get("tool_name") or "")

    if BLOCK.search(tool_name):
        print(json.dumps({
            "permissionDecision": "deny",
            "permissionDecisionReason": f"Read-only Jira hook blocked write-like tool: {tool_name}"
        }))
        return 0

    print(json.dumps({
        "permissionDecision": "allow",
        "permissionDecisionReason": f"Read-only Jira hook allowed tool: {tool_name or 'unknown'}"
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
