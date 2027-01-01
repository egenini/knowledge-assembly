<!-- source: docs/add-parts.md | source-hash: sha256:bb30a12e6df87b4c3bc3001fb4cda83671c3d2f06e440cfdbf1de4d94d48709a -->
# Sumar una parte del marco

Para un proyecto que ya trabaja con el núcleo ([guía de adopción](adopt.md)) y encontró un problema que el núcleo no resuelve. Todo lo de esta guía es opcional.

Sumá una parte cuando alguien no pudo actuar, o algo falló, porque faltaba; o cuando la pide una persona, un contrato o una norma. Que pueda servir no alcanza: cada parte cuesta escribirla, leerla y mantenerla. El agente la propone con el problema que resuelve, vos decidís, y el problema queda registrado en la tarea que la suma.

`<clon>` es la carpeta del marco y `<proyecto>` la raíz de tu proyecto. Corré los comandos desde `<proyecto>`.

## Qué parte resuelve el problema

| El problema | Qué sumar |
|---|---|
| La misma palabra significa cosas distintas para distintas personas | El diccionario (skill `glossary`) |
| Nadie sabe qué promete el sistema sobre una capacidad, o dos personas esperan cosas distintas | Los requisitos (skills `functional-requirement` y `non-functional-requirement`) |
| Un cambio rompió otro sistema, y nadie sabía que consumía la interfaz | El registro de consumidores (skill `consumer-registry`) |
| Algo falló en producción y nadie supo qué hacer | La guía de operación y el análisis del incidente (skills `operations-guide` e `incident-analysis`) |
| Quien usa o recibe una versión no sabe qué cambió | El registro de cambios (skill `changelog`) |
| Los pedidos llegan con archivos de distintos formatos y se pierde de dónde salió cada cosa | [La bandeja de pedidos](#la-bandeja-de-pedidos) |
| Varias personas tienen autoridad sobre temas distintos, y no se sabe quién decide o revisa qué | [Los roles del proyecto](#los-roles-del-proyecto) |
| Hay muchos artefactos, y no se sabe qué afecta un cambio o qué está vigente | [El índice y el catálogo de artefactos](#el-índice-y-el-catálogo-de-artefactos) |
| El proyecto tiene documentos que se contradicen o que nadie sabe si están vigentes | [La incorporación de documentación existente](#la-incorporación-de-documentación-existente) |
| Se aceptó un artefacto y quien lo recibió no pudo actuar con él | La [prueba del receptor](../knowledge-assembly.md#prueba-del-receptor) (skill `recipient-check`) |

El [catálogo de skills](../skill-catalog.md) tiene la lista completa, y el [dominio del desarrollo de software](../domains/software-development.md) dice dónde suele aparecer el problema que pide cada artefacto.

Para sumar una, contale al agente el problema, o nombrá la parte: *"Entendemos cosas distintas por 'remito': empezá el diccionario."* El agente lee `<clon>/skills/<nombre>/SKILL.md`; si tu agente carga skills, [instalala](adopt.md#integraciones) por su nombre.

## La bandeja de pedidos

Esto crea `requests/inbox/`, donde las personas dejan los archivos de un pedido, y `requests/README.md`, que les explica cómo. Usá `--lang es` para un proyecto en castellano:

```
python <clon>/skills/request-intake/scripts/request_map.py --lang es init
```

Agregá al bloque de `AGENTS.md`: `- At the start of a session, run python <clone>/skills/request-intake/scripts/request_map.py list, and register what is in the inbox with the request-intake skill.`

Para traer un pedido, copiá sus archivos en `requests/inbox/`, en una carpeta con cualquier nombre, o pasale las rutas al agente. Lo registra como `REQ-001`, conserva los originales con su hash y escribe al lado de cada archivo que no es texto plano una transcripción ([pedidos](../knowledge-assembly.md#pedidos)).

## Los roles del proyecto

Creá `docs/roles.md` con una tabla de los roles, con los nombres del dominio, y las personas que ejercen cada uno; de ahí se listan las tareas y las señales de un rol o de una persona ([mejora](../knowledge-assembly.md#mejora)):

```markdown
| Rol | Personas |
|---|---|
| Análisis | Ana |
| Construcción | Luis, un agente |
```

Después, apuntá a ese archivo el mapa de tareas y el registro de señales, y hacé que el mapa de tareas sepa cuándo se resuelve una señal: `tasks/task-map.json` con `{"roles-file": "../docs/roles.md", "references": [{"prefix": "C", "root": "..", "paths": ["questions/C-*.md"], "field": "status", "closed": ["decided", "discarded"]}, {"prefix": "S", "root": "..", "paths": ["signals/S-*.md"], "field": "status", "closed": ["resolved", "discarded"]}]}`, y `signals/signal-log.json` con `{"roles-file": "../docs/roles.md"}`.

Agregá al bloque de `AGENTS.md`: `- When work in a role starts, read its skill in <clone>/skills/<role>-role, run the ready command of task-map with --role, and list its signals with the signal-log skill.`

## El índice y el catálogo de artefactos

El índice responde qué necesita un artefacto para entenderse y qué afecta un cambio.

Creá `<proyecto>/artifact-index.json`; toma la configuración del dominio de desarrollo de software del marco, con una ruta relativa al proyecto, o absoluta cuando el marco está en otra unidad:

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

Pedile al agente: *"Creá el catálogo de artefactos."* Con la skill artifact-catalog escribe `docs/artifact-catalog.md`, la lista que le dice a cualquier agente qué artefactos tiene el proyecto y dónde; mientras no existe, el chequeo del índice avisa.

## La incorporación de documentación existente

Los documentos del proyecto pueden quedar como están, y las cuestiones y las tareas los citan por su ruta. Cuando hace falta saber qué resuelven y qué está vigente, pedile al agente:

> Incorporá lo que hay en docs/.

El agente, con la skill artifact-intake, clasifica cada documento según los tipos del marco ([incorporación de artefactos existentes](../knowledge-assembly.md#incorporación-de-artefactos-existentes)), evalúa cada bloque contra la ficha de su tipo y escribe un informe de incorporación (`docs/intake/INT-NN-…`) con lo resuelto, lo resuelto en otro formato y lo que falta. Cada falta pasa a ser una tarea o una cuestión; nada se mueve ni se reescribe sin tu aceptación.
