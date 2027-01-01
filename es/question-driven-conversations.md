<!-- source: question-driven-conversations.md | source-hash: sha256:3d27929122e023987cb5d15d9251fd3a0e8ecba153d842632b68121b2468fa67 -->
# Conversaciones por cuestiones

Este documento explica cómo se trabaja con cuestiones en las conversaciones entre personas y agentes: cómo se abre un tema, cómo se deja en espera para atender otro, cómo se retoma en otra sesión y cómo se distinguen los pendientes de una conversación de las tareas de una sesión. El artefacto que lo sostiene es la [Cuestión](artifacts/Question.md); la skill que lo aplica es question-map, cuya fuente está en [`skills/question-map/`](skills/question-map/SKILL.md).

---

## 1. Para qué sirve

Una conversación de trabajo cambia de tema: una pregunta lleva a otra, y la segunda a una tercera. Sin un registro, cada cambio de tema deja la pregunta anterior a medio resolver y llena la conversación de contexto que ya no sirve. Volver a un tema exige releer la conversación entera o recordar dónde quedó.

Las cuestiones resuelven las dos cosas. Cada tema queda registrado como una pregunta, con el punto exacto en que se dejó. La conversación puede pasar a otro tema sin perder lo decidido, y una sesión nueva retoma cualquier tema cargando solo su registro y las decisiones de las que depende, sin la conversación que las produjo.

## 2. La cuestión, unidad de trabajo

Una cuestión es un tema formulado como una pregunta que una decisión puede responder. Tiene un contexto (por qué surgió), un estado actual (dónde quedó y qué falta), las posiciones consideradas con sus argumentos, la decisión cuando la hay y un registro fechado de lo sucedido. Su estructura completa está en la ficha de la [Cuestión](artifacts/Question.md).

Las cuestiones forman un grafo con dos relaciones:

- **Surge de:** la cuestión nació mientras se trabajaba otra.
- **Depende de:** la cuestión necesita la decisión de otra para avanzar.

Cada cuestión pasa por estos estados:

| Estado | Significado |
|---|---|
| Abierta | Se está trabajando o se puede trabajar. |
| En espera | Necesita la decisión de otra cuestión, o algo externo, antes de avanzar. |
| Propuesta | Tiene una decisión redactada que espera la aceptación de una persona. |
| Decidida | Una persona aceptó la decisión. |
| Descartada | Se dejó de lado, con el motivo en el registro. |

El grafo se apoya en IBIS (*Issue-Based Information System*, Kunz y Rittel, 1970): la cuestión es el *issue*, las posiciones son las respuestas posibles y la decisión es la posición elegida.

## 3. Una conversación con cuestiones

### Abrir un tema

Un tema se registra como cuestión cuando va a ocupar más de un par de intercambios o cuando puede quedar abierto al terminar la sesión. Una aclaración breve que no plantea una pregunta nueva no se registra.

### Ramificar

Cuando la conversación pasa a una pregunta distinta de la actual, el agente lo señala en una línea ("Esto plantea otra pregunta: …? ¿La abro aparte?") y abre la cuestión nueva cuando la persona acepta. La persona también puede pedirlo directamente.

Ramificar no cierra la cuestión de origen. Antes de pasar al tema nuevo, el agente reescribe el estado actual de la cuestión de origen con el punto en que quedó y lo que le falta. Si la cuestión de origen necesita la decisión de la nueva, pasa a en espera y declara la dependencia; si no, sigue abierta.

### Retomar

Para retomar alcanza con decirlo con palabras propias: "¿dónde nos quedamos?", "¿seguimos?" o "volvamos a lo de…". Nadie tiene que recordar identificadores: el agente nombra cada cuestión por su pregunta.

- Ante una pregunta general, el agente propone la última cuestión trabajada. En el mismo mensaje menciona las cuestiones que quedaron listas para retomarse, porque se cerraron sus dependencias, y las decisiones que esperan aceptación.
- Ante un tema nombrado, el agente busca la cuestión activa que mejor coincide. Si dos coinciden, pregunta por sus textos.

Al retomar, el agente carga la cuestión, el camino hasta la cuestión raíz y las decisiones de las que depende, y resume en dos o tres líneas dónde quedó y qué sigue.

### Proponer y aceptar

Cuando el tema llega a una respuesta, el agente registra las posiciones consideradas, redacta la decisión en una oración afirmativa, con su motivo y quién la puede cambiar, y deja la cuestión en estado propuesta. La persona la acepta, la ajusta o la descarta. Al aceptarse, las cuestiones que esperaban esa decisión quedan listas para retomarse.

Cuando la decisión pertenece a otro artefacto, como un requisito, una DecisiónArquitectura o la ficha de un artefacto, se integra ahí y la cuestión la referencia. Una decisión aceptada se conserva: cambiarla es una cuestión nueva que nombra a la anterior entre las decisiones que reemplaza, y quien lee la decisión anterior recibe el aviso.

### Cerrar una sesión

Antes de terminar, el agente reescribe el estado actual de cada cuestión que se tocó, de modo que quien retome sepa qué hacer sin leer la conversación, y regenera el mapa.

### Empezar limpio

Una conversación larga acumula contexto que ya no hace falta. Cuando una cuestión queda bien registrada, conviene continuar en una sesión nueva: "¿dónde nos quedamos?" o nombrar el tema basta para retomarlo.

## 4. Quién decide

El agente ejerce el rol que corresponde al tema y deja cada decisión en estado propuesta. Solo una persona la pasa a decidida, aceptándola de forma explícita. Es la regla de autoridad del marco (sección 5 de [Knowledge Assembly](knowledge-assembly.md)): el agente propone y una persona decide.

Cuando un solo rol es dueño del tema, la cuestión lo registra en su campo `role`. Quien la retoma toma el punto de vista de ese rol, con la skill del rol si existe, y la decisión la acepta una persona con autoridad sobre ese rol. Con `overview --role` se ve lo pendiente de un rol.

La regla se hace cumplir con un hook de Claude Code (`hooks/authority_guard.py`). Cuando el agente de la sesión pasa una cuestión a decidida después de que la persona la aceptó, Claude Code le pide a la persona que confirme ese cambio. Si quien lo intenta es un subagente, el cambio se niega: el subagente devuelve su propuesta, y la persona la acepta en la conversación.

## 5. Pendientes de conversación y tareas de sesión

Lo pendiente tiene dos orígenes, y cada respuesta dice de cuál viene lo que lista:

| Categoría | Qué es | Dónde vive | Cuánto dura |
|---|---|---|---|
| Pendientes de conversación | Las cuestiones activas y las tareas que cada cuestión necesita para cerrarse | En las cuestiones | Entre sesiones |
| Tareas de sesión | El trabajo en curso de un agente o de una sesión: editar un archivo, ejecutar una prueba, desarrollar una funcionalidad | En la sesión | Lo que dura la sesión |

- Ante una pregunta general por lo pendiente ("¿qué falta?"), la respuesta tiene dos partes rotuladas: los pendientes de conversación y el resto del trabajo.
- Ante una pregunta por una categoría ("¿qué falta desarrollar?"), la respuesta va directo a esa categoría y además lista las cuestiones activas, señalando las que pueden afectar ese trabajo: un desarrollo puede depender de una decisión que una conversación todavía no tomó.
- Una cuestión decidida puede conservar tareas pendientes, como integrar su decisión en un artefacto. El resumen de "¿dónde nos quedamos?" muestra las tareas pendientes de todas las cuestiones, activas o cerradas, para que no queden ocultas.
- Cada ítem de la respuesta dice qué es: una cuestión con su estado, o una tarea pendiente con la cuestión a la que pertenece.
- Cuando el proyecto lleva sus tareas en una herramienta de tareas (como la skill task-map), cada pendiente de una cuestión es el id de su tarea, cuyo disparador es la cuestión; el estado de la tarea vive en la herramienta de tareas, que da también el resto del trabajo pendiente.
- Todo lo que queda abierto tiene exactamente un lugar: una cuestión, una tarea pendiente, o descartado con su motivo. Un hallazgo o una observación no queda solo en la discusión de una cuestión, en su registro ni en la conversación.
- Al terminar un bloque de trabajo, antes de un commit o del cierre de una sesión, el agente revisa lo pendiente, reescribe el estado actual de las cuestiones que tocó y verifica que todo lo abierto tenga su lugar; solo entonces dice que no queda nada.
- Un pendiente que necesita conversarse para resolverse es una cuestión, no una tarea: se abre como cuestión que surge de la que lo tenía, y sale de sus pendientes.

## 6. Varios proyectos

Cada proyecto tiene su propia carpeta `questions/`, y cada sesión se abre en el directorio del proyecto en que se trabaja. Las cuestiones de un proyecto no dependen de las de otro.

Las relaciones entre proyectos existen, pero son entre elementos concretos, no entre proyectos ni entre cuestiones, y cada una se registra en el proyecto donde está el elemento:

- Un elemento que un proyecto copia de otro, como un catálogo de errores, se declara como un [RecursoCompartido](artifacts/SharedResource.md) del productor, y Arquitectura registra al consumidor en el [RegistroConsumidores](artifacts/ConsumerRegistry.md). Cuando el original cambia, el análisis de impacto encuentra la copia.
- Una cuestión que toma como precedente una decisión de otro proyecto la cita en su contexto.

## 7. La herramienta

La skill question-map aplica este mecanismo. El agente la usa cuando la conversación cambia de tema, cuando la persona quiere retomar, cuando pregunta por lo pendiente y cuando se propone o se acepta una decisión. Sus operaciones son abrir, ramificar, retomar, responder por lo pendiente, proponer, aceptar o descartar, y mostrar el mapa.

La skill se apoya en un script, `question_map.py`, que el agente ejecuta desde la raíz del proyecto:

| Comando | Qué hace |
|---|---|
| `new` | Crea una cuestión, con su relación de origen y sus dependencias, y actualiza el mapa. |
| `overview` | Lista las cuestiones activas de la más reciente a la más antigua, las listas para retomar, las decisiones que esperan aceptación y los pendientes de las cuestiones cerradas. |
| `find` | Busca las decisiones, aceptadas o propuestas, que afectan un cambio, por palabras o por carpeta, antes de hacerlo. |
| `context` | Arma lo necesario para retomar una cuestión: la cuestión, el camino hasta la raíz y las decisiones de las que depende. |
| `map` | Regenera el mapa de cuestiones. |
| `check` | Valida el grafo: identificadores, relaciones, ciclos y bloques que cada estado exige. |

Cada cuestión es un archivo Markdown con encabezado YAML en `questions/`. El mapa, `questions/MAP.md`, es un soporte derivado: un diagrama Mermaid del grafo y una tabla con todas las cuestiones. El script separa sus reglas de la lectura de los archivos, de modo que las cuestiones pueden pasar a otro soporte (un modelo, una base de datos) agregando un adaptador.

## 8. Un recorrido de ejemplo

Una sesión de trabajo sobre el propio marco muestra el mecanismo completo:

1. **Retomar.** La persona pregunta "¿dónde nos quedamos?". El agente propone la última cuestión trabajada: cómo se relacionan cuestiones de proyectos distintos. La cuestión estaba abierta, a la espera de casos reales.
2. **Ramificar.** La persona plantea la trazabilidad entre sistemas. El agente abre una cuestión nueva sobre cómo se analiza el impacto entre proyectos, y la de los proyectos distintos pasa a en espera de esa decisión.
3. **Proponer y aceptar.** La conversación llega a una decisión sobre el análisis de impacto: recorrer el código hasta la interfaz y consultar un registro central de consumidores. La persona la acepta con un ajuste, y la cuestión de los proyectos distintos queda lista para retomarse.
4. **Convertir un pendiente en cuestión.** La decisión deja como pendiente definir cómo se declara una integración sin contrato. Como necesita conversarse, se abre como cuestión propia, que termina en el artefacto RecursoCompartido.
5. **Separar pendientes de tareas.** En medio del trabajo, la persona observa que los pendientes de una conversación y las tareas de una sesión se preguntan igual pero son distintos. Se abre una cuestión, se decide cómo responder por cada uno y la skill incorpora la regla.
6. **Seguir ramificando.** Del RecursoCompartido surge la cuestión del registro de consumidores, y de esta, la de independizar las skills del soporte de los artefactos. Cada una se decide, se integra en su artefacto o en la skill y queda registrada.

Al final de la sesión, cada cuestión dice dónde quedó, y las que siguen abiertas esperan la prueba del mecanismo en otros proyectos.

## Referencias

- Werner Kunz y Horst W. J. Rittel, *Issues as Elements of Information Systems*, Universidad de California, Berkeley, 1970.
- Jeff Conklin, *Dialogue Mapping: Building Shared Understanding of Wicked Problems*, Wiley, 2006.
