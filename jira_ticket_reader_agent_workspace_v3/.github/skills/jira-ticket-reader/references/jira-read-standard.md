# Jira Read Standard

## Normalized snapshot
Capture these fields when Jira exposes them:

- `key`
- `summary`
- `issue_type`
- `status`
- `priority`
- `assignee`
- `reporter`
- `description`
- `labels[]`
- `components[]`
- `fix_versions[]`
- `sprint`
- `created`
- `updated`
- `due_date`
- `definition_of_ready`
- `definition_of_done`
- `acceptance_criteria`
- `attachments[]`
- `issue_links[]`
- `subtasks[]`

## Evidence statuses
- `PASS`: value is present and satisfies the applicable rule.
- `WARNING`: evidence exists but is incomplete, ambiguous, or unusual.
- `FAIL`: evidence exists and violates an explicit rule.
- `UNKNOWN`: Jira/MCP did not expose enough evidence.

## Core checks
1. Key must match a Jira-like key: uppercase project prefix, hyphen, numeric id.
2. Summary must be non-empty and descriptive.
3. Description should contain meaningful implementation/business context rather than placeholders only.
4. Acceptance criteria should be present when the ticket type/process expects them.
5. DoR/DoD must never be assumed complete from the ticket status alone.
6. Attachment metadata should include at least filename. If MIME/size are unavailable, mark those attributes `UNKNOWN`.
7. Attachment content quality is `UNKNOWN` unless actual content is available to the tool.
8. Issue links must preserve Jira's relation direction and linked key/status when available.
9. Subtasks must preserve key, summary, and status when available. Do not infer completion from parent status.
10. Custom fields should be reported by visible name when possible; retain field id when name resolution is unavailable.

## Read result
- `SUCCESS`: core issue loaded and requested evidence was available.
- `PARTIAL`: issue loaded but one or more requested evidence areas were unavailable.
- `FAILED`: issue could not be loaded.
