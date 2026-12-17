# Usage Guide - Jira Ticket Reader

## 1. Configure credentials locally
Set environment variables outside the repository:

### macOS/Linux
```bash
export JIRA_USERNAME="your.username"
export JIRA_API_TOKEN="your_token"
```

### PowerShell
```powershell
$env:JIRA_USERNAME="your.username"
$env:JIRA_API_TOKEN="your_token"
```

Do not commit the token.

## 2. JetBrains MCP
In Copilot Chat -> Agent mode -> Configure your MCP server -> Add MCP Tools, copy the content of `config/jetbrains-mcp.json` into the IDE-managed `mcp.json` (adapt environment variable syntax if your plugin version requires it).

Confirm that `mcp-atlassian` appears and that Jira read tools are visible.

## 3. Select the agent
Choose `Jira Ticket Reader` from the GitHub Copilot agent dropdown.

## 4. First live prompt
```text
Lee el ticket DEDATIOCL1-21347 usando exclusivamente mcp-atlassian.
No modifiques Jira.
Devuelve summary, status, priority, description, acceptance criteria,
adjuntos, issue links y subtasks. Marca cualquier dato no disponible como UNKNOWN.
```

## 5. Validation prompt
```text
Usa Jira Ticket Reader para analizar DEDATIOCL1-21347.
Valida estructura, descripcion, acceptance criteria, DoR/DoD,
adjuntos, links y subtasks. No escribas ni transiciones el ticket.
Entrega PASS/WARNING/FAIL/UNKNOWN y una conclusion final.
```

## 6. Local demo without Jira
```bash
python .github/skills/jira-ticket-reader/scripts/validate_snapshot.py demo_jira_reader/DEDATIOCL1-21347.json
python .github/skills/jira-ticket-reader/scripts/render_report.py demo_jira_reader/DEDATIOCL1-21347.json
python scripts/test_hooks.py
```

## Hooks compatibility note
Repository hooks under `.github/hooks/*.json` are currently executed by GitHub Copilot CLI and Copilot cloud agent. JetBrains custom agents and MCP work in the IDE, but JetBrains does not currently execute these repository Copilot hooks directly. The agent therefore also enforces read-only behavior through its tool restrictions and prompt guardrails. Use the included hooks when the same repository is used with Copilot CLI/cloud agent.
