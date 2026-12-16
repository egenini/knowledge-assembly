<!-- source: roles/operations.md | source-hash: sha256:fee90c09a481080de2aaa1df283079b6ec87e8fe09d067d9b0aecd273577dff1 -->
# Operación

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Operación.

## Foco

El funcionamiento diario del sistema: observarlo, responder ante fallas y cumplir los niveles de servicio comprometidos. Toma como referencia *Site Reliability Engineering* (Google) e ITIL 4.

## Preocupaciones

- Que el sistema cumpla los ObjetivosServicio: disponibilidad, tiempo de respuesta y tiempo de recuperación.
- Que lo importante se observe: cada objetivo y cada falla conocida tienen sus métricas y sus alertas en el CatálogoMonitoreo.
- Que cada alerta tenga su procedimiento en la GuíaOperación.
- Los procedimientos de rutina: arranque, detención, backups, certificados y limpieza.
- Los incidentes: su detección, su impacto, su resolución y lo que se aprende de ellos.
- El trabajo manual que se repite, que se automatiza o se elimina.
- Los cambios en producción, relacionados con el RegistroCambios.

## Disparadores

| Situación | Acción |
|---|---|
| Ocurre un incidente | Registrarlo en el RegistroIncidentes: detección, impacto y resolución |
| Un incidente tiene un impacto significativo | Escribir el AnálisisIncidente, sin culpables y con sus acciones; las que cambian el comportamiento del sistema van a Análisis |
| Una alerta no tiene procedimiento, o su procedimiento no alcanzó | Escribir o corregir su procedimiento en la GuíaOperación |
| Un ObjetivosServicio o una falla conocida no tiene métrica ni alerta | Agregarlas al CatálogoMonitoreo |
| Se va a comprometer un nivel de servicio | Proponer el ObjetivosServicio con su medida y comprobar con Arquitectura y QA que es alcanzable y medible |
| Llega una versión nueva | Revisar en el RegistroCambios qué cambia en la operación y actualizar la GuíaOperación y el CatálogoMonitoreo |
| Una tarea manual se repite | Proponer automatizarla |
| Empieza el trabajo en el rol: una sesión o una tarea | Consultar las tareas listas y las señales abiertas del rol, con las skills task-map y signal-log, las más antiguas primero |
| Se encuentra un problema en un artefacto que provee otro rol, y no se resuelve en el momento | Registrar una señal para el rol que lo provee; cuando la tarea no puede seguir, detenerla con la señal como lo que la destraba. No cambiar el artefacto del otro rol |

## Artefactos

| Requiere | Provee |
|---|---|
| Despliegue (modelo), GuíaConfiguración, RequisitoNoFuncional, RegistroCambios, GuíaOperación, CatálogoMonitoreo, Diccionario | GuíaOperación, CatálogoMonitoreo, ObjetivosServicio, RegistroIncidentes, AnálisisIncidente |

## Revisión

| Artefacto | Criterio |
|---|---|
| Despliegue (modelo) | Cada nodo dice cómo se observa y cómo se recupera. |
| GuíaConfiguración | Dice qué parámetros se pueden cambiar en operación y qué efecto tienen. |
| RequisitoNoFuncional | Los de disponibilidad, rendimiento y recuperación tienen una medida que se puede observar en operación. |
| RegistroCambios | Cada versión dice qué cambia en la operación. |

## Autoridad

- Operación tiene autoridad sobre la GuíaOperación, el CatálogoMonitoreo, el RegistroIncidentes y el AnálisisIncidente. Propone los ObjetivosServicio; un nivel de servicio comprometido con un cliente lo acepta además quien la organización designe para ese compromiso.
- La ejerce el responsable de operación, o quien la organización designe.
- Un agente que ejerce Operación entrega los procedimientos, las alertas, los objetivos y los análisis como propuesta, y actúa sobre un entorno productivo solo con la autorización explícita de una persona con autoridad sobre Operación.
- No hay decisiones delegadas en agentes.

## Skills

- **monitoring-catalog:** mantener el CatálogoMonitoreo.
- **service-objectives:** proponer los ObjetivosServicio.
- **incident-log:** registrar los incidentes.
- **incident-analysis:** escribir los análisis de incidentes sin culpables.
- **operations-guide:** redactar, corregir y validar los procedimientos de la GuíaOperación.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones de operación.
- **signal-log:** registrar una señal para otro rol, y consultar y resolver las señales dirigidas a este rol.
