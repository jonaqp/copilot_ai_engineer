# USAGE_GUIDE.md - Security & Hardening Agent

## 1. Objetivo

Analizar reportes de hardening, validar controles de seguridad, revisar evidencia de pipeline y generar planes de remediacion revisables. No ejecuta cambios de infraestructura automaticamente.

## 2. Modelo

Modelo recomendado: **Claude Opus 5**.

Elegido para correlacion de findings, analisis de evidencia, controles cruzados y razonamiento de riesgo. Mantener aprobacion humana para cualquier remediacion.

## 3. Skills

- `hardening-report-analysis`
- `security-control-validator`
- `secure-pipeline-review`
- `security-remediation-plan`

## 4. Preparacion

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Seleccionar en PyCharm:

```text
.github/agents/security-hardening.agent.md
```

## 5. Ejecutar Skills

### Analizar hardening

```bash
python .github/skills/hardening-report-analysis/scripts/analyze_hardening.py examples/hardening_report.csv
```

### Validar controles

```bash
python .github/skills/security-control-validator/scripts/validate_security_controls.py examples/security_manifest.json
```

### Revisar pipeline

```bash
python .github/skills/secure-pipeline-review/scripts/review_pipeline.py examples/Jenkinsfile
```

### Construir plan de remediacion

```bash
python .github/skills/security-remediation-plan/scripts/build_remediation_plan.py examples/hardening_report.csv
```

## 6. Flujo compuesto

```bash
python .github/skills/security-remediation-plan/scripts/run_security_hardening_pack.py --report examples/hardening_report.csv --manifest examples/security_manifest.json --pipeline examples/Jenkinsfile
```

## 7. MCP

Usar GitHub Enterprise BBVA MCP con toolsets minimos relevantes, por ejemplo repositorios, PRs, Actions, code security, Dependabot y security advisories cuando esten autorizados.

Para laboratorio usar `security-local`.

No exponer herramientas de ejecucion remota de infraestructura desde este agente. Una herramienta corporativa futura de hardening debe pasar homologacion y requerir controles de autorizacion separados.

## 8. Prompt recomendado

```text
Actua como Security & Hardening Agent para BBVA Peru. Analiza examples/hardening_report.csv con hardening-report-analysis y contrasta examples/security_manifest.json mediante security-control-validator. Revisa examples/Jenkinsfile con secure-pipeline-review. Finalmente crea un plan con security-remediation-plan. No ejecutes comandos de remediacion ni cambies infraestructura. Para cada finding indica evidencia, control, severidad, accion propuesta, validacion, rollback y aprobacion requerida.
```

## 9. Baseline BBVA Peru

La demo incluye referencias de segregacion de entornos, proteccion de datos en transito, TLS, hardening, repositorio oficial, analisis de vulnerabilidades y calidad de pipeline. Validar vigencia y aplicabilidad con Arquitectura de Seguridad antes de una decision productiva.
