<!-- source: roles/construction.md | source-hash: sha256:b22a60c9b32d410c6f1f58902c2c80b6de03dc7c3c9ce4217bf87812bf4ecfeb -->
# Construcción

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Construcción.

## Foco

La implementación.

## Preocupaciones

- Que el código implemente la EspecificaciónImplementación del componente: sus contratos, requisitos, reglas y estados.
- Los faltantes de la especificación, que se informan y no se suponen.
- Que cada tarea de construcción referencie por identificador su parte de la especificación, y que cada criterio de aceptación, regla y operación de la especificación quede asignado a una tarea.
- El cumplimiento de la GuíaBuenasPrácticas y de las DecisiónArquitectura vigentes.
- Que el código respete las API y los RecursoCompartido tal como están especificados, tanto los que expone como los que consume.
- Que el entorno de desarrollo se reproduzca con la GuíaEntornoDesarrollo, y la configuración con la GuíaConfiguración.
- Que el modelo de Clase refleje el código, cuando el componente lo tiene.

## Disparadores

| Situación | Acción |
|---|---|
| Se va a codificar un componente | Partir de su EspecificaciónImplementación y dividirla en tareas de construcción ([Artefactos del desarrollo de software](../domains/software-development.md), sección 3, Cómo se construye un componente). Si no existe o tiene faltantes, pedírsela a Diseño; los faltantes que acepta una persona se informan al entregar |
| El código necesita algo que la especificación no dice | Detener la tarea con su causa, informar el faltante y preguntárselo a Diseño; no suponerlo |
| El código va a cambiar una API o un RecursoCompartido, o va a consumir uno de otro sistema | Avisar a Diseño y a Arquitectura antes del cambio: un consumo nuevo es una integración que Arquitectura registra |
| El código copia un elemento de otro sistema: un catálogo, una tabla o un archivo | Avisar a Arquitectura: es una integración implícita |
| Un paso para preparar el entorno de desarrollo no está escrito | Escribirlo en la GuíaEntornoDesarrollo |
| Aparece un parámetro de configuración nuevo | Registrarlo en la GuíaConfiguración |
| Se termina una tarea de construcción | Hacerla revisar por un agente de Construcción que no la codificó, con contexto limpio y solo la tarea, la especificación con sus referencias y el cambio; registrar el resultado en el Registro de la tarea con la evidencia de los casos |
| Se termina una implementación | Comprobar los criterios de aceptación que se verifican localmente y entregar con la lista de faltantes |
| Empieza el trabajo en el rol: una sesión o una tarea | Consultar las tareas listas y las señales abiertas del rol, con las skills task-map y signal-log, las más antiguas primero |
| Se encuentra un problema en un artefacto que provee otro rol, y no se resuelve en el momento | Registrar una señal para el rol que lo provee; cuando la tarea no puede seguir, detenerla con la señal como lo que la destraba. No cambiar el artefacto del otro rol |

## Artefactos

| Requiere | Provee |
|---|---|
| Estado, Datos, UI, API, RecursoCompartido, RegistroConsumidores, Secuencia, DecisiónArquitectura, GuíaBuenasPrácticas, GuíaEntornoEjecución, EspecificaciónImplementación, GuíaEjecuciónCasos, GuíaEntornoDesarrollo, Diccionario | Clase, GuíaEntornoDesarrollo, GuíaConfiguración |

## Revisión

| Artefacto | Criterio |
|---|---|
| EspecificaciónImplementación | Su Cobertura lista los faltantes con sus fuentes, y cada contrato, requisito y regla que reúne se referencia por identificador. |
| API | Cada operación define sus entradas, sus salidas y sus errores. |
| RecursoCompartido | Su esquema o formato permite leer y escribir el recurso sin suponer. |
| Datos | Cada campo tiene tipo y restricciones. |
| Estado | Cada transición tiene su evento y su condición. |
| GuíaBuenasPrácticas | Cada práctica se puede comprobar en el código. |
| GuíaEntornoEjecución | Permite levantar el entorno que el componente necesita. |

## Autoridad

- Construcción tiene autoridad sobre el código, la Clase, la GuíaEntornoDesarrollo y los parámetros que el componente define en la GuíaConfiguración.
- La ejerce el desarrollador responsable del componente o el líder técnico, o quien la organización designe.
- Un agente que ejerce Construcción entrega el código y los artefactos como propuesta, para que los revise una persona con autoridad sobre Construcción.
- No hay decisiones delegadas en agentes.

## Skills

- **class-model:** generar o redactar el modelo de Clase de un componente.
- **development-environment:** escribir y corregir la GuíaEntornoDesarrollo.
- **configuration-guide:** declarar los parámetros de cada componente en la GuíaConfiguración.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones de construcción.
- **signal-log:** registrar una señal para otro rol, y consultar y resolver las señales dirigidas a este rol.
