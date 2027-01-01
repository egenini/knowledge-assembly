<!-- source: artifacts/Question.md | source-hash: sha256:da0c5105b1821053bce640328724171fde31f4d75be6161c01951fc24d0caf65 -->
# Cuestión

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Registro |
| **Composición** | Simple |
| **Necesidad** | Conocer lo sucedido, para retomar el trabajo desde donde se dejó |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Cualquier rol, sobre su propio tema |
| **Roles que lo requieren** | El rol que la retoma y los roles cuyas cuestiones dependen de su decisión |
| **Configuración predominante** | Narrativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: un tema queda abierto al terminar una sesión de trabajo, da lugar a otro o depende de otro |
| **Alcance** | Unidad de trabajo |
| **Ciclo de vida** | Por estados: abierta, en espera, propuesta, decidida, descartada. Al decidirse, su decisión se integra al artefacto que corresponda, como una DecisiónArquitectura o un requisito, y la cuestión conserva su registro |
| **Soporte** | Markdown con encabezado YAML, un archivo por cuestión en la carpeta `questions/` del proyecto. Los proyectos se anidan: cada uno tiene su carpeta `questions/` y su clave. El mapa de cuestiones es un soporte derivado, en Mermaid |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado. El mapa se genera a partir de las cuestiones |

## Descripción

La Cuestión registra un tema de trabajo como una pregunta abierta: por qué surgió, en qué estado quedó, qué posiciones se consideraron y, cuando se resuelve, qué se decidió. Las cuestiones forman un grafo: una cuestión surge de otra y depende de la decisión de otras. El grafo permite dejar un tema en espera sin cerrarlo, pasar a otro y retomarlo más tarde cargando solo su registro y las decisiones de las que depende, sin la conversación que las produjo.

Cómo se trabaja con cuestiones en una conversación (abrir, ramificar, retomar, decidir y distinguir los pendientes) se explica en [Conversaciones por cuestiones](../question-driven-conversations.md).

La Cuestión corresponde al *issue* de IBIS (*Issue-Based Information System*, Kunz y Rittel, 1970): sus posiciones y sus argumentos se registran en el bloque Posiciones, y la posición elegida en el bloque Decisión.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | El identificador estable (C-NNN) y la pregunta que plantea la cuestión. | Descriptiva | Informativa | Enunciado en forma de pregunta | Obligatorio |
| **Estado** | Abierta, en espera, propuesta, decidida o descartada. | Descriptiva | Declarativa | Valor de una lista cerrada | Obligatorio |
| **Rol** | El rol dueño del tema, cuya autoridad acepta la decisión. | Descriptiva | Declarativa | Enunciado | Condicional: un solo rol es dueño del tema |
| **Relaciones** | La cuestión de la que surge y las cuestiones de cuya decisión depende. | Descriptiva | Informativa | Lista de identificadores | Condicional: la cuestión surge de otra o depende de otras |
| **Contexto** | Por qué surgió la cuestión y qué la originó. | Argumentativa | Informativa | Contexto/Explicación | Obligatorio |
| **Estado actual** | Dónde quedó el trabajo, qué falta y qué espera de otras cuestiones o, por su id, de una tarea o un artefacto. Se reescribe en cada sesión y al terminar un bloque de trabajo. | Descriptiva | Informativa | Enunciado breve | Obligatorio mientras la cuestión está abierta o en espera |
| **Posiciones** | Las respuestas posibles, con sus argumentos a favor y en contra. | Descriptiva | Informativa | Tabla comparativa o lista de posiciones con sus argumentos | Condicional: hay más de una respuesta viable |
| **Decisión** | La respuesta elegida, su motivo, quién la puede cambiar y, cuando corresponde, las carpetas a las que se aplica, qué haría reconsiderarla y la referencia al artefacto en que se integra. | Descriptiva | Declarativa | Enunciado y líneas rotuladas: Motivo, La puede cambiar, Se aplica a, Se reconsidera si | Condicional: la cuestión está propuesta o decidida |
| **Reemplaza** | Las decisiones de otras cuestiones que esta reemplaza, enteras o en parte, o que puede reemplazar mientras no está decidida. | Descriptiva | Declarativa | Lista: el identificador de cada cuestión y qué se reemplaza de ella | Condicional: la respuesta cambia una decisión ya aceptada |
| **Registro** | Lo sucedido en la cuestión: aperturas, cuestiones que surgen, avances, propuestas y aceptaciones. | Narrativa | Informativa | Entradas cronológicas fechadas | Obligatorio |
| **Pendientes** | Las tareas que quedan por hacer dentro de la cuestión, incluso después de decidida, como integrar la decisión en otro artefacto. Cuando el proyecto lleva sus tareas en una herramienta de tareas, cada ítem es el id de su tarea, cuyo disparador es la cuestión. | Instructivo | Apelativa | Lista | Opcional |
| **Efecto esperado** | Lo que se espera que mejore con la decisión: la señal que la disparó con su punto de partida, el cambio, el resultado esperado como una condición observable, cuándo se revisa (una fecha o un hecho) y, una vez revisado, el resultado. | Descriptivo | Declarativa | Lista de líneas rotuladas: Señal, Cambio, Se espera, Se revisa, Resultado | Condicional: la decisión cambia algo cuyo efecto hay que comprobar, como una ficha, un rol o una skill del marco |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML (título de sección en inglés / castellano) |
|---|---|
| **Identificación** | Campos `id` y `question` del encabezado; título `# C-NNN · pregunta` |
| **Estado** | Campo `status`: `open`, `waiting`, `proposed`, `decided` o `discarded` |
| **Rol** | Campo `role` del encabezado, en texto libre |
| **Relaciones** | Campos `arises-from` y `depends-on`: `C-NNN` dentro del proyecto, `ruta/C-NNN` para una cuestión de otro proyecto (`product/C-003`) |
| **Contexto** | Sección `## Context` / `## Contexto` |
| **Estado actual** | Sección `## Current state` / `## Estado actual` |
| **Posiciones** | Sección `## Positions` / `## Posiciones` |
| **Decisión** | Sección `## Decision` / `## Decisión`, con las líneas `- Motivo:` y `- La puede cambiar:` y, opcionales, `- Se aplica a:` y `- Se reconsidera si:` (`Reason`, `Can be changed by`, `Applies to`, `Reconsider if`) |
| **Reemplaza** | Sección `## Replaces` / `## Reemplaza`, con una línea por cuestión: `- C-NNN · qué se reemplaza` |
| **Registro** | Sección `## Log` / `## Registro` |
| **Pendientes** | Sección `## Pending` / `## Pendientes` |
| **Efecto esperado** | Sección `## Expected effect` / `## Efecto esperado`, con las líneas `- Señal:`, `- Cambio:`, `- Se espera:`, `- Se revisa:` y `- Resultado:` (`Signal`, `Change`, `Expected`, `Review`, `Result`) |

Los nombres de los campos y de los estados están en inglés; los títulos de sección se escriben en inglés o en castellano, según el idioma del proyecto, y la herramienta lee ambos. El contenido de cada bloque se escribe en el idioma de quien trabaja.

El mapa de cuestiones (`questions/MAP.md`) se genera a partir de los encabezados: cada cuestión es un nodo, la relación "surge de" es una flecha continua y la dependencia es una flecha punteada.

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | La conversación entre los roles | La pregunta se entiende por sí sola y admite una decisión como respuesta. |
| **Estado** | La conversación; la aprobación de una persona con autoridad sobre el tema | Toma un valor de la lista. Solo una persona pasa la cuestión a decidida. |
| **Rol** | La tabla de roles del dominio; la conversación | Nombra un solo rol de la tabla de roles del dominio; queda vacío cuando el tema no tiene un rol dueño. |
| **Relaciones** | Las demás cuestiones del proyecto y de los proyectos que lo contienen o que contiene | Cada relación usa el identificador de una cuestión existente, las dependencias no forman ciclos y cada dependencia es del proyecto o de uno que lo contiene. |
| **Contexto** | La conversación; la cuestión de la que surge | Quien no participó de la conversación comprende por qué hubo que plantear la pregunta. |
| **Estado actual** | La conversación de la última sesión | Quien retoma sabe qué hacer a continuación sin leer la conversación anterior. |
| **Posiciones** | La conversación entre los roles | Cada posición es una respuesta viable y lleva sus argumentos. |
| **Decisión** | Bloque Posiciones; conversación entre los roles | Es una oración afirmativa que responde la pregunta. El motivo permite que quien no participó de la conversación explique la elección. Quien la puede cambiar es una persona o un rol; cuando no está escrito, es el rol dueño del tema. |
| **Reemplaza** | Las decisiones ya aceptadas; bloque Decisión | Cada línea nombra una cuestión existente del proyecto, de uno que lo contiene o de uno que contiene, y dice qué parte se reemplaza, o toda la decisión. |
| **Registro** | La conversación entre los roles | Cada entrada lleva su fecha y relata un hecho. |
| **Pendientes** | Bloque Estado actual; bloque Decisión | Cada pendiente es una acción comprobable que no necesita conversarse para resolverse. |
| **Efecto esperado** | La señal que disparó la cuestión; bloque Decisión; la observación después del cambio | El resultado esperado es una condición que alguien puede observar; Se revisa es una fecha AAAA-MM-DD o un hecho nombrable; Resultado queda vacío hasta la revisión y después dice si se cumplió, con la fecha y lo observado. |

## Reglas propias

- Una pregunta por cuestión. Un tema que plantea una pregunta nueva es una cuestión nueva, que surge de la que lo planteó.
- Abrir una cuestión que surge de otra no cierra la cuestión de origen. Si la cuestión de origen necesita la decisión de la nueva, pasa a en espera y la declara en `depends-on`.
- La decisión de una cuestión decidida se conserva. Un cambio de decisión es una cuestión nueva que nombra a la anterior en su bloque Reemplaza. La herramienta question-map muestra el aviso junto a la decisión anterior: en revisión, y todavía vigente, mientras la cuestión nueva no está decidida; reemplazada, con la decisión nueva, cuando lo está. La cuestión anterior no se modifica.
- Antes de cambiar algo, el agente busca las decisiones que lo afectan, por palabras o por carpeta (`find`). Cuando el cambio contradice una, se lo dice a la persona y propone una cuestión que la reemplace.
- Cuando pide la aceptación, el agente muestra la cuestión y su bloque Decisión completo, con el motivo, no solo la pregunta y su estado.
- Un agente deja la decisión en estado propuesta; pasa a decidida cuando la acepta una persona con autoridad sobre el tema (sección 5 del marco).
- El campo `role` nombra el rol dueño del tema, tomado de la tabla de roles del dominio. Quien retoma la cuestión toma el punto de vista de ese rol con su skill (`<rol>-role`) cuando existe, y el aporte de otro rol se rotula en el Registro con el nombre de ese rol. El campo queda vacío cuando el tema no tiene un rol dueño, como las cuestiones sobre el propio marco.
- La skill question-map funciona fuera del marco: el campo `role` es texto libre y el script no lo valida. Lo propio del marco (la tabla de roles y las skills de rol) está en esta ficha.
- Al retomar una cuestión se cargan su contenido, el camino hasta la raíz, las decisiones de las que depende y las decisiones de los proyectos que contienen al suyo, sin la conversación que las produjo.
- Los proyectos se anidan: un proyecto es una carpeta con `questions/`, su padre es el proyecto más cercano hacia arriba y su identidad es la ruta de claves desde el proyecto superior (`product/module-x`). Las decisiones de un proyecto rigen para los que contiene. Una cuestión depende solo de cuestiones de su proyecto o de los que lo contienen.
- Una cuestión que pasa a otro proyecto no se mueve: se abre una cuestión nueva en el destino, que surge de ella, y la original queda descartada con el destino en su Registro.
- Una decisión con Efecto esperado se comprueba en su revisión: el resumen de question-map lista las cuestiones decididas cuyo efecto no tiene resultado, y su chequeo avisa cuando la fecha de revisión pasó. Un efecto que no se cumplió es una señal nueva: surge una cuestión nueva de la decidida, que conserva su decisión.
- Un pendiente que necesita conversarse para resolverse es una cuestión: se abre como cuestión que surge de la que lo tenía y sale de sus Pendientes.
- Una idea que se evaluó y se rechazó, y que alguien podría volver a proponer, es una cuestión decidida: su decisión dice qué no se hace y por qué. Cuando la idea vuelve a aparecer, el agente avisa directamente que se rechazó, cuándo y por qué; la persona puede cambiar de parecer, y entonces una cuestión nueva la reemplaza.
- Todo lo que queda abierto tiene exactamente un lugar: una cuestión si necesita una decisión, un pendiente si es trabajo, o descartado con el motivo en el Registro. Un hallazgo o una observación no queda solo en Posiciones, en el Registro ni en la conversación.
- Los Pendientes de una cuestión son pendientes de conversación y duran entre sesiones; las tareas de una sesión o de un agente pertenecen a esa sesión. Al responder por lo pendiente, cada categoría se rotula por su origen, cada ítem dice si es una cuestión (con su estado) o un pendiente (con su cuestión), y se muestran los pendientes de las cuestiones activas y de las cerradas.

## Ejemplo

```markdown
---
id: C-012
question: ¿Cómo se versiona la API pública?
status: waiting
arises-from: C-007
depends-on: [C-015]
created: 2026-12-02
---

# C-012 · ¿Cómo se versiona la API pública?

## Contexto

Al definir los recursos de la API (C-007) apareció que dos clientes externos consumirán versiones distintas durante la migración.

## Estado actual

La versión irá en la ruta o en un encabezado. La elección espera C-015: si la autenticación usa un gateway, el gateway puede enrutar por encabezado.

## Posiciones

| Posición | A favor | En contra |
|---|---|---|
| Versión en la ruta (/v2/...) | Visible, fácil de probar | Duplica rutas |
| Versión en un encabezado | Rutas estables | Requiere enrutamiento por encabezado |

## Registro

- 2026-12-02: Se abre la cuestión a partir de C-007.
- 2026-12-03: Se descarta versionar por parámetro de consulta. Queda en espera de C-015.
```

## Referencias

- Werner Kunz y Horst W. J. Rittel, *Issues as Elements of Information Systems*, Universidad de California, Berkeley, 1970.
- Jeff Conklin, *Dialogue Mapping: Building Shared Understanding of Wicked Problems*, Wiley, 2006.
