# GitHub Copilot - Jira Ticket Reader

Standalone read-only Jira agent built from scratch for GitHub Copilot.

## Components
- Custom agent: `.github/agents/jira-ticket-reader.agent.md`
- Agent skill: `.github/skills/jira-ticket-reader/`
- Copilot hooks: `.github/hooks/jira-reader.json`
- Local MCP configuration: `.mcp.json`
- JetBrains MCP example: `config/jetbrains-mcp.json`
- Demo ticket: `demo_jira_reader/DEDATIOCL1-21347.json`

The agent never needs Jira write capabilities. Its job is to read evidence, normalize it, validate structure, and report gaps.
