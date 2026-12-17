# 📘 Guía de Uso: Agente Front-End (GitHub Copilot)

Esta guía explica cómo utilizar el Agente Front-End, el cual está configurado mediante instrucciones de repositorio (`.github/copilot-instructions.md`) y *skills* de Python para generar y validar interfaces consistentes con nuestros estándares locales.

## 📂 Estructura del Workspace

*   `.github/copilot-instructions.md`: Configura el comportamiento de GitHub Copilot Chat.
*   `reference-standards/`: Contiene los HTML y CSS base que el agente debe copiar y seguir (paneles, tablas).
*   `skills/`: Scripts (herramientas/skills) que el agente puede usar para automatizar tareas.

## 🚀 Paso 1: Configurar el entorno en tu IDE

1. Abre la carpeta descomprimida en **VSCode** o **PyCharm** con la extensión de GitHub Copilot instalada.
2. Copilot leerá automáticamente el archivo `.github/copilot-instructions.md` (Asegúrate de que esta característica esté habilitada en los ajustes de Copilot: `github.copilot.chat.codeGeneration.useInstructionFiles`).

## 🤖 Paso 2: Interactuar con el Agente en Copilot Chat

Abre el chat de Copilot y hazle peticiones utilizando tu contexto. Al estar configurado, Copilot buscará en la carpeta de referencias en lugar de inventar estilos.

**Ejemplo de Prompts que puedes usar:**
> *"Crea una vista HTML para listar los movimientos bancarios del mes. Utiliza la estructura de tabla que está en `reference-standards/table-standard.html` y asegúrate de aplicar las clases `ux-local-table`."*

> *"Genera un formulario de login dentro de un panel. Por favor, revisa `reference-standards/panel-standard.html` para entender cómo estructurar el header y el body del panel usando nuestros estándares locales."*

## 🛠️ Paso 3: Uso de Skills (Línea de Comandos o vía Agente)

Hemos incluido dos *skills* (scripts Python) que garantizan que el trabajo manual o generado por la IA cumple las normas. Si usas un Agente autónomo (como un servidor MCP o un CLI avanzado), el agente llamará estos scripts. Si usas Copilot Chat, puedes pedirle que te dé el comando para ejecutarlos.

**1. Skill: Generador de Componentes Base**
Genera un archivo HTML a partir del estándar para que empieces a trabajar rápido:
```bash
python skills/component_generator.py --type panel --output src/views/dashboard-panel.html
```

**2. Skill: Validador de Estilos**
Verifica si el código HTML generado (por ti o por la IA) incluye clases inventadas en lugar de las nuestras (`ux-local-*`):
```bash
python skills/style_validator.py --file src/views/dashboard-panel.html
```

## 🧠 ¿Por qué este enfoque es supereficiente?
En lugar de pegar 500 líneas de CSS en cada prompt, le decimos a Copilot **dónde** están las reglas (Carpeta `reference-standards/`). Así ahorras *tokens*, reduces alucinaciones y garantizas que el frontend siempre tenga el mismo "Look & Feel" de tu empresa.
