<!-- source: docs/adopt.md | source-hash: sha256:d6e5ab22d05e59635d14b4717ca6dce2fe0fe4834dae84f6158fc70c2d5a4e67 -->
# Adoptar Knowledge Assembly en un proyecto

Al terminar, cualquier agente de IA que trabaje en tu proyecto va a encontrar qué se decidió y por qué, qué falta hacer y cómo se verifica cada cambio, y vas a haber hecho un primer cambio de esa manera. Esta guía es para quien empieza a usar el [marco](../knowledge-assembly.md) en un proyecto, nuevo o en marcha. No escribís los archivos: decís qué necesitás, respondés lo que el agente pregunta y aceptás o rechazás lo que propone. Un agente también puede seguir la guía para preparar el proyecto, y vos confirmás cada paso.

Instala solo el núcleo: cuestiones, tareas y casos ejecutables. El resto del marco [se suma cuando un problema real lo pide](add-parts.md).

## Antes de empezar

Necesitás:

- Python 3.8 o posterior y Git.
- Un agente de IA que trabaje sobre tu repositorio, lea `AGENTS.md` y pueda correr comandos.
- Un proyecto: uno nuevo, o uno que ya tiene código y documentación.

En esta guía, `<clon>` es la carpeta donde clonás el marco, y `<proyecto>` la raíz de tu proyecto. Corré los comandos desde `<proyecto>`.

## 1. Conseguir el marco

```
git clone https://github.com/egenini/knowledge-assembly <clon>
python <clon>/skills/question-map/scripts/question_map.py --lang es overview
```

El segundo comando responde que no hay cuestiones activas: funciona. El marco es una carpeta de archivos Markdown y scripts de Python que usan solo la biblioteca estándar, así que no hay nada más que instalar. Tu proyecto no lo copia; lo apunta.

## 2. Contarles a tus agentes

Agregá este bloque a `<proyecto>/AGENTS.md`, el archivo que los agentes leen al empezar (crealo si no existe), con la ruta de tu clon. El bloque queda en inglés, como el resto de las instrucciones para agentes. El paso 3 completa la línea que dice dónde guardar:

```markdown
## Knowledge Assembly

This project uses Knowledge Assembly, in <clone>. Its core is the questions, the tasks and the executable cases: read <clone>/skills/question-map/SKILL.md, <clone>/skills/task-map/SKILL.md and <clone>/skills/test-cases/SKILL.md before doing their work.

- To resume work, run `python <clone>/skills/question-map/scripts/question_map.py overview` and `python <clone>/skills/task-map/scripts/task_map.py ready`.
- Before changing something, run `python <clone>/skills/question-map/scripts/question_map.py find WORDS` with the topic, and `find --path FOLDER` with the folder of the change. When the change contradicts a decision, tell the person and propose a question that replaces it; do not overturn it in silence.
- A topic that needs a decision goes into a question, with the decision, its reason and who can change it. Work that outlasts the session goes into a task, which says where the change comes from. A change of behavior has at least one executable case, in the test tool of the project (the guide in text of test-cases is written only when someone asks for it); any other change, the check that was done, in the evidence of its task.
- When the change meets one of these conditions, read the SKILL.md of its skill, in <clone>/skills/: an entity whose state limits what can be done with it (state-model); a result that depends on a combination of conditions (decision-logic); an interface consumed by other systems or by another team (api-specification); a resource shared with other systems without a contract (shared-resource); personal or sensitive data exposed through a new entry point or to a new recipient, or a regulation that requires a risk analysis (threat-model: after the decisions it depends on and before the code).
- When the project has no question about which regulations the system has to consider, open it with the question-map skill and settle it with the person before the first change that depends on the answer: ask for facts of the system, search official sources and propose the list (<clone>/knowledge-assembly.md, section 6, Regulations of the system).
- When a change collects, stores, shows or sends personal or sensitive data, say so before doing it and propose how to treat them; when a regulation may apply, say it clearly and set apart from the rest, with its source and who has to confirm it, also while the facts that settle it are missing, saying what you assume (<clone>/knowledge-assembly.md, section 6, Personal or sensitive data).
- When someone could not act, or something failed, because a piece of knowledge was missing, look in <clone>/skill-catalog.md for the artifact that holds it and propose it to the person, with the problem it solves. If they accept, record the problem in the task. Do not add an artifact because it could be useful.
- At the end of each block of work, save `questions/` and `tasks/` in the place the person chose: <where and how>.
- Agents propose; only a person accepts a decision or moves an artifact to accepted. Whoever asks for the work has the authority of every role, unless the project declares its roles.
- When you need several things from the person, send one short message: first the decision that holds the rest, then the facts you need, and last the warnings.
```

Si tu agente carga skills, también podés enlazar o copiar las tres del núcleo, `question-map`, `task-map` y `test-cases`, en la carpeta donde las lee; para Claude Code hay un [comando](#integraciones). Si no las carga, alcanza con el bloque: dice qué archivo leer.

Empezá una sesión nueva y preguntá *"¿Dónde nos quedamos?"*. El agente corre los primeros comandos del bloque y responde que todavía no hay nada abierto.

## 3. Elegir dónde se guarda la memoria

El agente va a crear dos carpetas en tu proyecto: `questions/`, con cada tema y lo que se decidió, y `tasks/`, con el trabajo y su avance. Son la memoria del proyecto: quien siga el trabajo, otra persona u otro agente, necesita poder acceder a ellas, y perderlas es perder los motivos de las decisiones.

Elegí cómo guardar una copia, y escribilo en el bloque en lugar de `<where and how>`. Por ejemplo:

- en el repositorio Git del proyecto, junto al código;
- en un repositorio aparte, cuando el proyecto es público y sus decisiones no;
- en una carpeta compartida o sincronizada.

El bloque ya dice dónde guardarlas, y todos los agentes lo hacen igual.

Después creá `tasks/task-map.json`, para que se avise cuando se toma la decisión que una tarea espera:

```json
{"references": [{"prefix": "C", "root": "..", "paths": ["questions/C-*.md"], "field": "status", "closed": ["decided", "discarded"]}]}
```

`python <clon>/skills/task-map/scripts/task_map.py --lang es check` responde que hay 0 tareas, 0 errores y 0 avisos.

## 4. Averiguar qué regulaciones aplican

Preguntale al agente: *"¿Qué regulaciones tiene que considerar este sistema?"*

Te pide hechos del sistema, como los países donde se usa, su sector, los datos de personas que trata y si cobra; busca en fuentes oficiales y propone una lista con lo que exige cada norma. Vos decidís cuáles se consideran, y queda como la primera cuestión del proyecto, `questions/C-001-…` ([regulaciones del sistema](../knowledge-assembly.md#obligatoriedad)).

Ayuda a no quebrantar una norma por desconocerla; no reemplaza el asesoramiento legal. Un proyecto personal o de prueba puede resolverla en una línea.

## 5. Hacer un primer cambio

Pedí algo chico que necesites, por ejemplo:

> Los clientes necesitan consultar un remito por su número.

El agente:

1. busca decisiones anteriores que afecten el cambio, y en un proyecto nuevo no encuentra ninguna;
2. abre una cuestión cuando hay algo que decidir, como qué mostrar si el número es de otro cliente, y propone una respuesta con su motivo. Vos la aceptás, la rechazás o la cambiás;
3. escribe una tarea con lo que hay que hacer y cómo saber que está hecho, que cita tu pedido y la decisión;
4. te avisa cuando el cambio trata datos personales o sensibles, y propone cómo tratarlos;
5. escribe los casos que verifican el comportamiento, hace el cambio, corre los casos y cierra la tarea con su resultado.

Al terminar, `tasks/` tiene la tarea, hecha y con su evidencia; `questions/`, la decisión; y las pruebas de tu proyecto, los casos nuevos.

## 6. Comprobarlo

```
python <clon>/skills/question-map/scripts/question_map.py check
python <clon>/skills/task-map/scripts/task_map.py check
```

Cada uno termina con una línea que cuenta los elementos, los errores y los avisos, y sale con 1 cuando encuentra un error, así que un hook o la integración continua pueden correrlos.

Para ver que la memoria funciona, cerrá la sesión, empezá una limpia y preguntá *"¿Dónde nos quedamos?"* y *"¿Por qué la búsqueda responde eso?"*. El agente contesta a partir de los archivos, sin la conversación anterior.

## Qué tiene ahora tu proyecto

| En el proyecto | Qué es |
|---|---|
| `AGENTS.md` | Lo primero que lee cualquier agente: el marco, qué correr, cuándo sumar algo y quién decide |
| `questions/` | La memoria de la conversación: cada tema con lo que se decidió, por qué, y dónde quedó |
| `tasks/` | La memoria del trabajo: cada tarea con su avance, lo que espera y su evidencia |
| Las pruebas del proyecto | Los casos que verifican cada cambio de comportamiento |

## Qué se probó

Los comandos de esta guía se corrieron como están escritos en un proyecto vacío. Las cuestiones y las tareas se usan para desarrollar el propio marco. A un agente con contexto limpio se le dio el bloque del paso 2 en un proyecto chico de prueba y se le pidió el cambio del paso 5: antes de escribir código abrió las cuestiones, propuso una decisión con su motivo, pidió los datos sobre regulaciones y avisó de los datos personales; después se corrigió el bloque con lo que le resultó poco claro. Seguir la guía completa en un proyecto real, hasta terminar un cambio, todavía no se probó.

## Siguiente

- Algo faltó y causó un problema: [sumar una parte del marco](add-parts.md).
- Cómo se conduce una conversación con cuestiones: [question-driven-conversations.md](../question-driven-conversations.md).
- Qué produce cada cambio, y el resto del marco: [knowledge-assembly.md](../knowledge-assembly.md#obligatoriedad).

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
