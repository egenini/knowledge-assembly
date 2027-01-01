<!-- source: docs/adopt.md | source-hash: sha256:2f20e973dfa2ffb28706f4d3568dc0e3d5b5580282bedfb267684f58f8dc17c6 -->
# Adoptar Knowledge Assembly en un proyecto

No escribís los artefactos: decís qué necesitás, respondés lo que el agente pregunta y aceptás o rechazás lo que propone. Esta guía te lleva, paso a paso, de un proyecto que no usa el [marco](../knowledge-assembly.md) a uno donde cualquier agente de IA encuentra el conocimiento del sistema, recibe un pedido con sus archivos y hace un primer cambio chico con solo los artefactos que ese cambio necesita. Está escrita para una persona y para un agente: un agente puede seguirla para preparar el proyecto, y vos confirmás cada paso.

## Antes de empezar

Lleva una media hora. Necesitás:

- Python 3.8 o posterior y Git.
- Un agente de IA que trabaje sobre tu repositorio, lea `AGENTS.md` y pueda correr comandos.
- Un proyecto: uno nuevo, o uno que ya tiene documentación.

En esta guía, `<clon>` es la carpeta donde clonás el marco, y `<proyecto>` la raíz de tu proyecto. Corré los comandos desde `<proyecto>` salvo que el paso diga otra cosa.

## 1. Conseguir el marco

```
git clone https://github.com/egenini/knowledge-assembly <clon>
```

El marco es una carpeta de archivos Markdown y scripts de Python que usan solo la biblioteca estándar: no hay nada más que instalar. Tu proyecto no lo copia; lo apunta.

## 2. Conectar tu agente

El agente necesita saber que el marco existe, dónde están sus skills y qué correr al empezar una sesión. Eso va en `AGENTS.md` (paso 3), que los agentes leen al empezar. Cada skill es una carpeta con un `SKILL.md` que sigue la especificación Agent Skills: si tu agente carga skills, enlazá o copiá `<clon>/skills/<nombre>` en la carpeta donde las lee, según su documentación; si no, el bloque de `AGENTS.md` le indica leer el `SKILL.md` de cada tarea antes de hacerla.

Algunos agentes admiten más: subagentes por rol y un hook que le impide a un agente llevar un artefacto a un estado aceptado. El marco los incluye para los agentes con los que se probó; ver [Integraciones](#integraciones) al final.

## 3. Preparar el proyecto

**Contales a los agentes del marco.** Agregá este bloque a `<proyecto>/AGENTS.md` (creá el archivo si no existe), con la ruta de tu clon. El bloque queda en inglés, como el resto de las instrucciones para agentes:

```markdown
## Knowledge Assembly

This project uses Knowledge Assembly, in <clone>. Its skills are in <clone>/skills/: read the SKILL.md of a skill before doing its task, and act in the role that owns the task (<clone>/roles/).

- At the start of a session, run `python <clone>/skills/request-intake/scripts/request_map.py list`; what is in the inbox and every request in status received is taken by Analysis with the request-intake skill.
- To resume work, run `python <clone>/skills/question-map/scripts/question_map.py overview` and `python <clone>/skills/task-map/scripts/task_map.py ready`.
- Before changing something, run `python <clone>/skills/question-map/scripts/question_map.py find WORDS` with the topic, and `find --path FOLDER` with the folder of the change. When the change contradicts a decision, tell the person and propose a question that replaces it; do not overturn it in silence.
- When work in a role starts, run `python <clone>/skills/task-map/scripts/task_map.py ready --role <role>` and `python <clone>/skills/signal-log/scripts/signal_log.py list --role <role>`. A problem found in an artifact that another role provides is recorded as a signal for that role with the signal-log skill.
- Each change lists in its task, in a section Artifacts, the artifacts it creates or updates and the reason of each one (<clone>/domains/software-development.md, section 3, What a change produces).
- When the project has no question about which regulations the system has to consider, open it with the question-map skill and settle it with the person before the first change that depends on the answer: ask for facts of the system, search official sources and propose the list (<clone>/knowledge-assembly.md, section 6, Regulations of the system).
- When a change collects, stores, shows or sends personal or sensitive data, say so before doing it and propose how to treat them; when a regulation may apply, say it in a separate and clear message, with its source and who has to confirm it (<clone>/knowledge-assembly.md, section 6, Personal or sensitive data).
- Agents propose; only a person accepts a decision or moves an artifact to accepted.
```

**Preparar la bandeja de pedidos.** Esto crea `requests/inbox/`, donde las personas dejan los archivos de un pedido, y `requests/README.md`, que les explica cómo. Usá `--lang es` para un proyecto en castellano:

```
python <clon>/skills/request-intake/scripts/request_map.py --lang es init
```

**Declará los roles del proyecto.** Creá `docs/roles.md` con una tabla de los roles, con los nombres del dominio, y las personas que ejercen cada uno; de ahí se listan las tareas y las señales de un rol o de una persona ([mejora](../knowledge-assembly.md#mejora)):

```markdown
| Rol | Personas |
|---|---|
| Análisis | Ana |
| Construcción | Luis, un agente |
```

Después, apuntá a ese archivo el mapa de tareas y el registro de señales, y hacé que el mapa de tareas sepa cuándo se resuelve una señal: `tasks/task-map.json` con `{"roles-file": "../docs/roles.md", "references": [{"prefix": "S", "root": "..", "paths": ["signals/S-*.md"], "field": "status", "closed": ["resolved", "discarded"]}]}`, y `signals/signal-log.json` con `{"roles-file": "../docs/roles.md"}`.

**Configurar el índice de artefactos.** Creá `<proyecto>/artifact-index.json`; toma la configuración del dominio de desarrollo de software del marco, con una ruta relativa al proyecto, o absoluta cuando el marco está en otra unidad:

```json
{
  "format": "artifact-index/1",
  "extends": "<clon, relativo al proyecto>/domains/software-development.index.json"
}
```

Verificalo:

```
python <clon>/skills/artifact-index/scripts/artifact_index.py --lang es summary
```

Responde con los artefactos de cada tipo y sus relaciones: ninguno en un proyecto nuevo.

**Empezar el catálogo de artefactos.** Pedile al agente: *"Creá el catálogo de artefactos."* Con la skill artifact-catalog escribe `docs/artifact-catalog.md`, la lista que le dice a cualquier agente qué artefactos tiene el proyecto y dónde; mientras no existe, el chequeo del índice avisa.

Las demás carpetas aparecen cuando se escribe su primer artefacto: `requirements/`, `questions/`, `tasks/`, `signals/`, `test-cases/`, `architecture-decisions/`, `models/` y las demás que lista el dominio. No se crean de antemano.

**Averiguar qué regulaciones aplican.** Preguntale al agente: *"¿Qué regulaciones tiene que considerar este sistema?"* Te pide hechos del sistema, como los países donde se usa, su sector, los datos de personas que trata y si cobra, busca en fuentes oficiales y propone una lista con lo que exige cada norma. Vos decidís cuáles se consideran, y queda en `questions/` ([regulaciones del sistema](../knowledge-assembly.md#obligatoriedad)). Ayuda a no quebrantar una norma por desconocerla; no reemplaza el asesoramiento legal. Un proyecto personal o de prueba puede resolverla en una línea.

## 4. Si el proyecto ya tiene documentación

No la reescribas. Pedile al agente:

> Incorporá lo que hay en docs/.

El agente, con la skill artifact-intake, clasifica cada documento según los tipos del marco ([incorporación de artefactos existentes](../knowledge-assembly.md#incorporación-de-artefactos-existentes)), evalúa cada bloque contra la ficha de su tipo y escribe un informe de incorporación (`docs/intake/INT-NN-…`) con lo resuelto, lo resuelto en otro formato y lo que falta. Cada falta pasa a ser una tarea o una cuestión; nada se mueve ni se reescribe sin tu aceptación.

## 5. Traer un primer pedido

Copiá los archivos de un pedido en `requests/inbox/`, en una carpeta con cualquier nombre (un mail, un PDF, una planilla, una maqueta), o pasale las rutas al agente. Después empezá una sesión y decí:

> Llegó un pedido del equipo de ventas: los clientes necesitan consultar un remito por su número.

El agente lo registra como `REQ-001` con sus originales y su hash, escribe al lado de cada archivo que no es texto plano una transcripción que cualquier agente puede leer, y redacta el requisito `RF-001` en estado propuesto, citando `REQ-001` como origen ([pedidos](../knowledge-assembly.md#pedidos)). Te pide que lo aceptes. Cuando lo aceptás, el agente de QA escribe los casos de prueba que lo verifican.

## 6. Hacer un primer cambio chico

Pedí algo chico:

> El botón de búsqueda dice "Bsucar"; corregilo.

Lo que produce cada cambio lo fija el marco ([qué produce un cambio](../knowledge-assembly.md#obligatoriedad)). Un cambio chico no necesita un requisito nuevo: corrige un comportamiento que uno existente, RF-001, ya pide, y la tarea lo cita. El agente abre una tarea y lista lo que produce el cambio en su sección Artefactos, por ejemplo:

```markdown
## Artefactos

| Artefacto | Se crea o se actualiza | Motivo |
|---|---|---|
| GEC-001 | Se actualiza | Piso: un caso que verifica el texto |
| UI-001 | Se actualiza | Impacto: la pantalla muestra el texto |
| CHANGELOG.md | Se actualiza | Piso: entrada del cambio |
```

Un cambio más amplio, como exponer la búsqueda a otro sistema, lista más: la API, sus consumidores y la revisión del modelo de amenazas, cada uno porque lo pide una condición del dominio. Vos revisás la lista y objetás lo que sobra o lo que falta.

## 7. Verificar el proyecto

Antes de cerrar un bloque de trabajo, pedile al agente que verifique, o corré:

```
python <clon>/skills/artifact-index/scripts/artifact_index.py --lang es check
python <clon>/skills/request-intake/scripts/request_map.py check
python <clon>/skills/question-map/scripts/question_map.py check
python <clon>/skills/task-map/scripts/task_map.py check
```

Cada uno termina con 1 cuando encuentra un error, así que un hook o la integración continua pueden correrlos.

## Qué tiene ahora tu proyecto

| En el proyecto | Qué es |
|---|---|
| `AGENTS.md` | Lo primero que lee cualquier agente: el marco, qué correr al empezar, la regla de autoridad |
| `docs/artifact-catalog.md` | Qué artefactos tiene el proyecto, dónde está cada uno y si está vigente |
| `artifact-index.json` | Dónde están los artefactos y cómo se relacionan, extendiendo el dominio |
| `requests/` | La bandeja y una carpeta por pedido, con sus originales y transcripciones |
| `requirements/` | Los requisitos funcionales y no funcionales |
| `test-cases/` | Las guías de ejecución de casos |
| `questions/` | La memoria de la conversación: cada tema con lo que se decidió y dónde quedó, para que ninguna sesión dependa de un contexto largo |
| `tasks/` | La memoria del trabajo: cada tarea con su avance, lo que espera y su sección Artefactos |
| `docs/roles.md` | Los roles del proyecto y quién ejerce cada uno |
| `signals/` | Lo que un rol encontró en un artefacto de otro rol, con cómo se resolvió; se conserva para ver qué se repite |
| `docs/intake/` | Los informes de incorporación de lo que ya existía |

## Siguiente

- Los artefactos que necesita un sistema de software, y cuándo: [domains/software-development.md](../domains/software-development.md).
- Qué vigila cada rol y cuándo interviene: [roles/](../roles/).
- El marco en sí: [knowledge-assembly.md](../knowledge-assembly.md).

## Integraciones

Agregados opcionales para los agentes que los admiten. Los pasos anteriores funcionan sin ellos.

**Claude Code.** En el clon, `python skills/catalog.py --install` enlaza las skills del núcleo (cuestiones, tareas y casos) en `~/.claude/skills` (una unión de directorio en Windows, un enlace simbólico en los demás sistemas). `--install NOMBRE` suma cualquier otra skill, o un subagente de rol, que va a `~/.claude/agents` con las skills que carga; `--install all` enlaza todo. El [catálogo](../skill-catalog.md) las muestra en tres grupos. Instalá solo lo que el proyecto usa: el agente carga la descripción de cada skill instalada en todas las sesiones. `--uninstall NOMBRE` muestra qué enlace quitaría, y lo quita con `--yes`; la fuente queda. Claude Code lee `AGENTS.md` cuando `CLAUDE.md` lo importa con una línea `@AGENTS.md`. El hook de autoridad le impide a un agente llevar un artefacto a un estado aceptado, y avisa cuando uno se acepta sin su prueba del receptor; registralo en `~/.claude/settings.json`, con la ruta de tu clon:

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Edit|Write|NotebookEdit|Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "python \"<clon>/hooks/authority_guard.py\" --lang es", "timeout": 30 }] }
    ],
    "PostToolUse": [
      { "matcher": "Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "python \"<clon>/hooks/authority_guard.py\" --lang es", "timeout": 30 }] }
    ]
  }
}
```

**Otros agentes.** Todavía no probados. Si adoptás el marco con otro agente, contá qué funcionó y qué necesitó.
