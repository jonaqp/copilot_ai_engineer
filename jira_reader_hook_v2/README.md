# Jira Ticket Reader + Hook Demo

Repositorio educativo minimo para GitHub Copilot.

Contiene deliberadamente solo:

1. Un custom agent: `Jira Ticket Reader`.
2. Un hook: `preToolUse` para mostrar como un hook puede permitir o bloquear herramientas antes de ejecutarlas.
3. Una configuracion MCP de ejemplo para conectar Jira desde JetBrains.
4. Una demo local pequena para verificar el formato de lectura sin Jira real.

No contiene Skills ni subagentes.

## Que demuestra el hook

El archivo `.github/hooks/jira-readonly-guard.json` ejecuta `scripts/jira_readonly_hook.py` antes de una tool call. El script recibe JSON por stdin y devuelve una decision JSON por stdout.

- Si la herramienta parece de lectura, devuelve `allow`.
- Si la herramienta parece de escritura, devuelve `deny`.

Esto sirve para mostrar la diferencia entre una instruccion del agente (probabilistica) y un hook (control determinista de ciclo de vida).

## Importante para JetBrains

El agente y MCP se pueden usar desde GitHub Copilot en JetBrains. Los hooks de `.github/hooks/*.json` estan soportados por Copilot CLI y Copilot cloud agent; JetBrains Copilot Chat no ejecuta actualmente esos hooks de repositorio. Por eso, en JetBrains el agente sigue imponiendo read-only por instrucciones, mientras que el hook se prueba con Copilot CLI/cloud agent.
