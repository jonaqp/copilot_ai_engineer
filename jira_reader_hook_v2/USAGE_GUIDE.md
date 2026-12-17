# Guia de uso

## 1. Probar la demo sin Jira

```bash
python scripts/demo_reader.py
```

Resultado esperado:

```text
JIRA TICKET READER - LOCAL DEMO
Key: DEMO-1234
Summary: DataX - PFCO - Pase a produccion
Status: Ready to Deploy
Attachments: 1
Links: 1
Subtasks: 1
Reader Result: READ_OK
```

## 2. Configurar MCP en JetBrains

En Copilot Chat > Agent mode > Configure your MCP server > Add MCP Tools, copia el contenido de `config/jetbrains-mcp.json` y reemplaza usuario/token.

No subas el token al repositorio.

## 3. Probar el agente en JetBrains

Selecciona `Jira Ticket Reader` y usa:

```text
Lee el ticket DEDATIOCL1-21347 con mcp-atlassian. No modifiques Jira. Devuelve summary, status, description, attachments, issue links y subtasks. Marca como UNKNOWN cualquier evidencia que el MCP no exponga.

```

## 4. Entender el hook

El hook se ejecuta en `preToolUse`, es decir, justo antes de que Copilot invoque una herramienta.

Prueba manual del script:

Lectura permitida:

```bash
echo '{"toolName":"jira_get_issue","toolArgs":{"key":"DEMO-1234"}}' | python scripts/jira_readonly_hook.py
```

Escritura bloqueada:

```bash
echo '{"toolName":"jira_update_issue","toolArgs":{"key":"DEMO-1234"}}' | python scripts/jira_readonly_hook.py
```

La segunda prueba debe devolver `permissionDecision: deny`.

## 5. Para que sirve un hook

Un hook permite ejecutar una regla determinista en un evento del agente. En esta demo evita que una herramienta con apariencia de escritura se ejecute, aunque el modelo intentara usarla.

Este proyecto usa un unico tipo de hook para mantener el ejemplo didactico: `preToolUse`.
