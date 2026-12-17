# Output Format

Use this compact structure:

## Jira Ticket Read Result
- Issue: `KEY`
- Status: `STATUS`
- Read result: `SUCCESS | PARTIAL | FAILED`

| Area | Evidence | Result |
|---|---|---|
| Summary | exact/summarized Jira value | PASS/WARNING/FAIL/UNKNOWN |
| Description | evidence | ... |
| Acceptance Criteria | evidence | ... |
| DoR / DoD | evidence | ... |
| Attachments | count + metadata | ... |
| Issue Links | count + relations | ... |
| Subtasks | count + statuses | ... |

## Findings
State only evidence-backed findings.

## Overall
Use exactly one:
- `VALID FOR REVIEW`
- `VALID WITH WARNINGS`
- `INCOMPLETE / REQUIRES ATTENTION`
- `MCP_NOT_AVAILABLE`
