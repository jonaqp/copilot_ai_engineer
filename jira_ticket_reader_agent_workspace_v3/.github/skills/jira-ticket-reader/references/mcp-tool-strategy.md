# MCP Tool Strategy

1. Prefer a direct `get issue`/`read issue` capability when exposed by `mcp-atlassian`.
2. Use search/JQL only when the key is not known or direct read is unavailable.
3. Fetch comments, attachments, links, or subtasks only if the initial payload does not contain the required evidence.
4. Never call write-capable operations for a read request.
5. Tool names differ between MCP server versions. Select based on capability/description, not assumed exact names.
6. If no read-capable Jira tools are visible, return `MCP_NOT_AVAILABLE` rather than fabricating a response.
7. If an MCP tool fails due to permissions, distinguish `MCP_PERMISSION_DENIED` from `ISSUE_NOT_FOUND` when the error permits.
