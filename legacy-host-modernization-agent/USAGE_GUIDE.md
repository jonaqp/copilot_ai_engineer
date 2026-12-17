# USAGE_GUIDE.md - Legacy / Host Modernization Agent

## 1. Objetivo

Analizar codigo COBOL/Host, descubrir dependencias, estimar modernizacion, evaluar conversion Online a Batch y validar evidencia basica de release. El agente no modifica sistemas Host ni CHANGEMAN automaticamente.

## 2. Modelo

Modelo recomendado: **Claude Opus 5**.

Usarlo para razonamiento multiarchivo, COBOL/CICS, dependencias y decisiones de modernizacion. Si no esta habilitado en el tenant de Copilot, solicitar su habilitacion o seleccionar otro modelo Anthropic permitido por la organizacion.

## 3. Skills

- `host-code-analysis`
- `cobol-modernization-assessment`
- `online-to-batch-conversion`
- `host-dependency-impact`
- `host-release-readiness`

Todas contienen scripts Python ejecutables.

## 4. Preparacion

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Abrir esta carpeta en PyCharm y seleccionar:

```text
.github/agents/legacy-host-modernization.agent.md
```

## 5. Demo local rapida

```bash
python scripts/run_demo_flow.py
python scripts/test_local_mcp.py
python -m pytest -q
```

## 6. Ejecutar Skills

### Inventario COBOL

```bash
python .github/skills/host-code-analysis/scripts/analyze_cobol.py examples/sample_online.cbl
```

Esperar un inventario de PROGRAM-ID, CALL, COPY, SQL, CICS y COMMAREA.

### Evaluacion de modernizacion

```bash
python .github/skills/cobol-modernization-assessment/scripts/assess_modernization.py --input examples/sample_online.cbl
```

### Online a Batch

```bash
python .github/skills/online-to-batch-conversion/scripts/assess_online_to_batch.py --source examples/sample_online.cbl
```

### Dependencias

```bash
python .github/skills/host-dependency-impact/scripts/build_dependency_graph.py --root examples
```

### Readiness Host

```bash
python .github/skills/host-release-readiness/scripts/validate_host_release.py examples/host_release.json
```

## 7. Flujo compuesto

```bash
python .github/skills/cobol-modernization-assessment/scripts/run_host_assessment.py --source examples/sample_online.cbl
```

Este flujo llama a varias Skills y consolida el assessment.

## 8. MCP

Por defecto usar:

- GitHub Enterprise BBVA MCP en lectura para repositorios, PRs y trazabilidad.
- `host-local` para laboratorio.
- Un MCP Host corporativo futuro solo si esta homologado.

Archivos:

```text
mcp/remote/
mcp/local/
mcp/internal-mcp-contract.example.json
```

## 9. Prompt recomendado en Copilot

```text
Actua como Legacy / Host Modernization Agent. Analiza el programa examples/sample_online.cbl. Ejecuta primero host-code-analysis, despues online-to-batch-conversion y finalmente cobol-modernization-assessment. No propongas una reescritura hasta identificar CICS, COMMAREA, SQL, CALL y COPY. Entrega evidencia, riesgo, estrategia recomendada y validaciones pendientes para BBVA Peru.
```

## 10. Caso BBVA Peru

Para readiness Host, contrastar paquetes a sincronizar, plan de retorno, trazabilidad Jira y evidencias disponibles. Tratar las reglas incluidas como baseline de taller y validar la normativa vigente antes del pase real.
