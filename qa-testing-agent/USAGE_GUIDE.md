# USAGE_GUIDE.md - QA & Testing Agent

## 1. Objetivo

Automatizar preparacion y validacion de pruebas, cobertura, tickets de certificacion DQA Peru, artefactos Xray y evidencia de PR. Integra GitHub MCP y un MCP Jira/Xray homologado o local de laboratorio.

## 2. Modelo

Modelo recomendado: **Claude Sonnet 5**.

Es el equilibrio recomendado para generacion/revision de tests, artefactos Jira/Xray y tareas agenticas frecuentes. Para un RCA de pruebas especialmente complejo puede utilizarse Claude Opus 5 si la organizacion lo permite.

## 3. Skills obligatorias

- `unit-test`
- `qa-ticket-jira`
- `xray-generator`
- `coverage-review`
- `qa-pr-readiness`

## 4. Preparar PyCharm + Copilot

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

1. Abrir `qa-testing-agent` en PyCharm.
2. Seleccionar `.venv`.
3. Confirmar GitHub Copilot.
4. Abrir Agent Mode.
5. Seleccionar `.github/agents/qa-testing.agent.md`.
6. Confirmar Claude Sonnet 5.

## 5. MCP GitHub

Para remoto corporativo usar:

```text
mcp/remote/github-bbva.jetbrains.json
```

Para laboratorio local con Docker:

```text
mcp/local/github-docker.jetbrains.json
```

Mantener acceso read-only durante la demo inicial.

## 6. MCP Jira/Xray

Para laboratorio:

```text
mcp/local/qa-github-jira-local.jetbrains.json
```

Para Jira corporativo:

```text
mcp/remote/jira-bbva.template.jetbrains.json
```

Reemplazar el endpoint unicamente con el MCP homologado por BBVA. No escribir tickets automaticamente: preparar payload, mostrarlo y pedir confirmacion.

## 7. Ejecutar Skills

### unit-test

```bash
python .github/skills/unit-test/scripts/detect_and_run_tests.py --root . --dry-run
```

Quitar `--dry-run` solo despues de revisar el comando detectado.

### qa-ticket-jira

```bash
python .github/skills/qa-ticket-jira/scripts/validate_qa_ticket.py examples/qa_ticket.json
```

Debe identificar campos incompletos antes de intentar Jira.

### xray-generator

```bash
python .github/skills/xray-generator/scripts/generate_xray.py examples/qa_request.json
```

Genera Test + Test Execution + placeholders de evidencia.

### coverage-review

```bash
python .github/skills/coverage-review/scripts/review_coverage.py examples/jacoco.xml --threshold 80
```

### qa-pr-readiness

```bash
python .github/skills/qa-pr-readiness/scripts/validate_pr_evidence.py examples/pr_evidence.json
```

## 8. Flujo completo de certificacion

```bash
python .github/skills/qa-pr-readiness/scripts/run_qa_certification_pack.py --ticket examples/qa_ticket.json --xray-request examples/qa_request.json --coverage examples/jacoco.xml --pr-evidence examples/pr_evidence.json --threshold 80
```

Orden logico:

```text
qa-ticket-jira
   -> xray-generator
   -> coverage-review
   -> qa-pr-readiness
```

## 9. Prompt realista

```text
Usa el QA & Testing Agent. Revisa la evidencia del PR con GitHub MCP en modo lectura. Ejecuta coverage-review sobre examples/jacoco.xml con umbral 80. Valida examples/qa_ticket.json con qa-ticket-jira y genera los casos Xray desde examples/qa_request.json. No crees ni actualices Jira. Primero muestra el payload propuesto, faltantes DQA Peru y evidencias que deben adjuntarse. Separa bloqueantes de observaciones.
```

## 10. Criterios DQA de la demo

El baseline incluido contempla, entre otros, Jira Validator, trazabilidad HU/PR, Test y Test Execution en Xray, evidencias por fuente y ultima build valida. Ver `docs/BBVA_PERU_RULES.md` y verificar vigencia antes de uso productivo.
