# USAGE_GUIDE.md - APX Development Agent

## 1. Objetivo

Asistir al desarrollo APX en BBVA Peru: generar trabajo desde plantillas aprobadas, revisar codigo, validar buenas practicas, revisar cobertura y estimar impacto de cambios.

## 2. Modelo

Modelo recomendado: **Claude Sonnet 5**.

Adecuado para coding, code review, refactor controlado y analisis de repositorios APX. Para impactos especialmente amplios puede escalarse a Claude Opus 5 si esta permitido.

## 3. Skills

- `apx-code-generation`
- `apx-code-review`
- `apx-best-practices`
- `apx-testing`
- `apx-change-impact`

## 4. Preparacion

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Abrir el proyecto en PyCharm y seleccionar:

```text
.github/agents/apx-development.agent.md
```

## 5. Flujo recomendado con GitHub MCP

1. Leer repositorio APX existente.
2. Identificar tipo de recurso y patrones locales.
3. Buscar plantilla/componente aprobado parecido.
4. Ejecutar `apx-code-generation` con parametros.
5. Ejecutar `apx-code-review`.
6. Ejecutar `apx-best-practices`.
7. Ejecutar `apx-testing`.
8. Ejecutar `apx-change-impact` antes del PR si hay dependencias.
9. No hacer push/merge sin confirmacion.

## 6. Skills ejecutables

### Plan de generacion

```bash
python .github/skills/apx-code-generation/scripts/generate_apx_workplan.py examples/apx_manifest.json
```

### Render desde plantilla aprobada

```bash
python .github/skills/apx-code-generation/scripts/render_from_approved_template.py --template-dir examples/apx-template-approved --params examples/apx_template_params.json --output-dir output/apx-demo
```

La plantilla es deliberadamente parametrizada para no inventar APIs APX propietarias.

### Code review

```bash
python .github/skills/apx-code-review/scripts/review_apx_repo.py --root .
```

### Buenas practicas

```bash
python .github/skills/apx-best-practices/scripts/validate_apx_practices.py examples/apx_manifest.json
```

### Cobertura APX

```bash
python .github/skills/apx-testing/scripts/review_apx_coverage.py examples/jacoco.xml --threshold 80
```

### Impacto

```bash
python .github/skills/apx-change-impact/scripts/analyze_apx_dependencies.py --root .
```

## 7. Quality gate compuesto

```bash
python .github/skills/apx-best-practices/scripts/run_apx_quality_gate.py --manifest examples/apx_manifest.json --coverage examples/jacoco.xml --threshold 80
```

## 8. Normativa APX incluida

La referencia de demo contempla conceptos observados en documentacion APX corporativa: gobierno por fases, tipos de recursos, modelo de ramas, tests, Sonar/Chimera y cobertura de nuevo codigo. Ver:

```text
docs/BBVA_PERU_RULES.md
.github/skills/apx-best-practices/references/bbva_peru_rules.md
```

No tratar estas copias como fuente normativa viva. Consultar la documentacion corporativa vigente antes de un cambio productivo.

## 9. MCP

- GitHub Enterprise BBVA MCP: repositorios, PRs, issues, Actions y trazabilidad.
- APX local MCP: laboratorio.
- MCP APX/CI/Sonar/Chimera corporativo: solo si existe y esta homologado.

No agregar MCP no autorizado al entorno corporativo.

## 10. Prompt recomendado

```text
Actua como APX Development Agent para BBVA Peru. Usa GitHub MCP solo en lectura para inspeccionar el repositorio actual y detectar un patron APX equivalente. Ejecuta apx-best-practices y apx-testing antes de proponer cambios. Para generar codigo, utiliza exclusivamente una plantilla aprobada del repositorio con apx-code-generation; no inventes APIs APX. Despues ejecuta apx-code-review y apx-change-impact. Devuelve archivos afectados, riesgos, pruebas y validaciones pendientes antes del PR.
```
