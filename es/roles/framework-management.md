<!-- source: roles/framework-management.md | source-hash: sha256:f44e99fa06a05d368be296d5aee9d46cce71edc42f05a63a810da68e3dcb09a3 -->
# Gestión del marco

Rol de todo dominio que aplica el marco, descrito según la ficha [Rol](../artifacts/Role.md). El foco se toma de [Knowledge Assembly](../knowledge-assembly.md), sección 5, Mejora.

## Identificación

Gestión del marco.

## Foco

El marco mismo: Knowledge Assembly, su aplicación a cada dominio, las fichas de artefacto, los roles, las skills y los subagentes. Recoge las señales de mejora que se repiten o que exceden a un artefacto y mantiene el marco genérico.

## Preocupaciones

- Que el marco sea genérico: un proyecto donde se aplica aporta requisitos, y sus particularidades (nombres, estructura, ejemplos) quedan en ese proyecto.
- La coherencia entre Knowledge Assembly, la aplicación a cada dominio, las fichas, los roles y las skills: un cambio en una tabla llega a todo lo que se toma de ella.
- Que cada skill y cada subagente tenga su fuente y se regenere cuando su fuente cambia.
- Las señales de mejora que se repiten entre artefactos o proyectos.
- Que lo aprendido se escriba en el marco y no en la memoria privada de un agente.
- Las referencias externas del marco y sus versiones.
- La regla de autoridad y lo que la hace cumplir.
- Las Reglas de redacción, en todos los textos del marco.
- La revisión periódica del marco, para lo que ninguna señal disparó.

## Disparadores

| Situación | Acción |
|---|---|
| La misma señal de mejora se repite en varios artefactos o proyectos: lo muestra el conteo de señales repetidas del registro de señales | Buscar la causa en la ficha, el rol o la skill y proponer el cambio con una Cuestión |
| Algo producido no encaja en ninguna ficha | Proponer un tipo de artefacto nuevo, con su ficha según la Plantilla de artefacto y su lugar en las tablas del dominio |
| Un agente guarda en su memoria privada algo que es un principio del marco | Escribirlo en el marco y dejar en la memoria solo la referencia |
| Cambia una referencia externa: una norma, un estándar o una especificación | Revisar lo que el marco toma de ella y proponer los cambios |
| Cambia una tabla de la aplicación a un dominio: roles, artefactos por rol o atributos | Actualizar las fichas y los roles que se toman de ella y regenerar las skills y los subagentes derivados |
| Una ficha gana o pierde un estado de autoridad | Actualizar las reglas que hace cumplir el hook de autoridad |
| Se agrega, cambia o retira una skill o un subagente | Instalarlo como enlace a su fuente y regenerar el catálogo de skills |
| Un proyecto tiene artefactos que no se confeccionaron según el marco | Acordar con los roles el alcance de la incorporación, con la skill artifact-intake, y recibir lo que no encaja en ninguna ficha |
| Un proyecto aplica el marco a un dominio nuevo | Acompañar la aplicación: sus roles, sus artefactos por rol y sus atributos |
| Un efecto esperado de una cuestión que cambió el marco llega a su revisión | Observar el resultado y escribirlo en el Efecto esperado; si no se cumplió, abrir una cuestión que surge de la decidida |
| Pasa el plazo de la revisión periódica | Revisar el marco con las señales acumuladas, contando las que se repiten por tipo, tipo de artefacto y rol, y proponer las mejoras |
| Empieza el trabajo en el rol: una sesión o una tarea | Consultar las tareas listas y las señales abiertas del rol, con las skills task-map y signal-log, las más antiguas primero |
| Se encuentra un problema en un artefacto que provee otro rol, y no se resuelve en el momento | Registrar una señal para el rol que lo provee; cuando la tarea no puede seguir, detenerla con la señal como lo que la destraba. No cambiar el artefacto del otro rol |

## Artefactos

| Requiere | Provee |
|---|---|
| Las señales de mejora de todos los roles, Cuestión, Rol, Skill, el catálogo de skills | Knowledge Assembly, la aplicación del marco a cada dominio, las fichas de artefacto, Rol, Skill, Reglas de redacción, Plantilla de artefacto, el catálogo de skills |

## Revisión

| Artefacto | Criterio |
|---|---|
| Rol | Su foco y sus artefactos coinciden con las tablas de la aplicación al dominio, y su skill y su subagente están regenerados. |
| Skill | Declara su fuente, coincide con ella y cumple la especificación de Agent Skills. |
| Ficha de artefacto propuesta por otro rol | Sigue la Plantilla de artefacto y las Reglas de redacción, y figura en las tablas del dominio. |
| Cuestión que afecta al marco | Nombra la ficha, el rol o la skill que cambia y los proyectos donde apareció la señal, y, cuando se decide, lleva su Efecto esperado: la señal con su punto de partida, el cambio, el resultado observable que se espera y cuándo se revisa. |

## Autoridad

- Gestión del marco tiene autoridad sobre Knowledge Assembly, la aplicación del marco a cada dominio, las fichas de artefacto, los Rol, las Reglas de redacción, la Plantilla de artefacto y las skills y subagentes del marco.
- La ejerce el responsable del marco en la organización, o quien la organización designe. Un cambio en la conducta de un rol se acuerda además con quien ejerce la autoridad sobre ese rol.
- Un agente que ejerce Gestión del marco entrega cada cambio del marco como propuesta. Una persona con autoridad sobre Gestión del marco lo acepta.
- No hay decisiones delegadas en agentes.

## Skills

- **question-map:** abrir, retomar y decidir las cuestiones de método.
- **signal-log:** registrar una señal para otro rol, y consultar y resolver las señales dirigidas a este rol.
