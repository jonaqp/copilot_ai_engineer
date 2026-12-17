# Prompt Examples

## Minimal read
Lee `DEDATIOCL1-21347` con `mcp-atlassian`. No modifiques Jira. Devuelve key, summary, status, assignee y description.

## Full structural read
Analiza `DEDATIOCL1-21347` con Jira Ticket Reader. Lee summary, tipo, prioridad, descripcion, DoR, DoD, acceptance criteria, attachments, issue links y subtasks. Separa PASS/WARNING/FAIL/UNKNOWN.

## Evidence-only mode
Lee `DEDATIOCL1-21347` y responde solo con hechos obtenidos del MCP. Para cualquier dato no retornado por Jira escribe `UNKNOWN`. No completes informacion por inferencia.

## Attachment audit
Revisa los adjuntos de `DEDATIOCL1-21347`. Informa filename, MIME y size si Jira los expone. No declares que una imagen es correcta si no puedes leer su contenido.
