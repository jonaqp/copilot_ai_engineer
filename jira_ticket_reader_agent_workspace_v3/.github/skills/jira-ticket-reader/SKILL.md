---
name: jira-ticket-reader
description: Read and validate Jira issues through an Atlassian MCP server in a strict read-only workflow. Use when GitHub Copilot must inspect a Jira ticket, summarize its fields, validate summary/description/acceptance criteria/DoR/DoD metadata, review attachment metadata, issue links and subtasks, or produce an evidence-based Jira ticket report without modifying Jira.
---

# Jira Ticket Reader

Read Jira through the configured `mcp-atlassian` server and produce a normalized evidence report.

## Workflow
1. Extract the Jira issue key from the request.
2. Call the smallest available Jira read/search tool that returns the issue.
3. If the first result is incomplete, call additional read-only Jira tools for attachments, links, subtasks, or field metadata only when needed.
4. Normalize evidence using `references/jira-read-standard.md`.
5. Validate the normalized snapshot with `scripts/validate_snapshot.py` when a local JSON snapshot exists.
6. Report missing or inaccessible data as `UNKNOWN`; do not guess.
7. Return the structured output in `references/output-format.md`.

## Mandatory safety rules
- Do not call Jira create/update/delete/transition/comment/assign/upload tools.
- Do not print tokens, secrets, cookies, or authorization headers.
- Do not use filename alone to claim an image/attachment is correct.
- Do not silently substitute general knowledge for missing Jira data.
- Prefer progressive loading: request only the extra Jira data needed for the user's question.

## References
- Read `references/jira-read-standard.md` for the normalized field model and validation rules.
- Read `references/output-format.md` for response structure and statuses.
- Read `references/mcp-tool-strategy.md` when selecting MCP tools or handling missing capabilities.

## Deterministic scripts
- `scripts/validate_snapshot.py <ticket.json>` validates a local normalized/demo snapshot.
- `scripts/render_report.py <ticket.json>` generates a compact Markdown report from a local snapshot.

Use scripts for local fixtures and repeatable validation. For live Jira data, keep Jira access inside the MCP tool layer.
