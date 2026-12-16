<!-- source: roles/security.md | source-hash: sha256:f77311b99bb8253e16ba0c28aa5aafd5e670dba82772bd5a8f5c776d865888cf -->
# Seguridad

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Seguridad.

## Foco

La gestión de las amenazas: su identificación, su evaluación y los controles que las mitigan. La protección de los datos. Lo que aporta llega al resto de los roles como requisitos no funcionales y restricciones: Análisis deriva los requisitos de seguridad a partir del ModeloAmenazas.

## Preocupaciones

- Los activos del sistema y los datos que maneja, en especial los personales y los sensibles.
- Las amenazas sobre cada activo y los controles que las mitigan, según STRIDE.
- La superficie expuesta: las API, los RecursoCompartido y los demás puntos de entrada.
- Los datos: quién accede, cómo se protegen en reposo y en tránsito, y cuánto tiempo se retienen.
- El despliegue: la configuración, los secretos y la separación de los entornos.
- Que cada control llegue a los demás roles como RequisitoNoFuncional o como restricción.
- Las dependencias de terceros y sus vulnerabilidades.
- El ModeloAmenazas y los hallazgos de seguridad son sensibles: se comparten por los canales que la organización define.

## Disparadores

| Situación | Acción |
|---|---|
| Aparece un activo, un dato sensible o un punto de entrada nuevo | Actualizar el ModeloAmenazas |
| Cambia una API, un RecursoCompartido o el Despliegue (modelo) | Revisar las amenazas que expone el cambio y los controles que lo cubren |
| Se propone una DecisiónArquitectura que afecta la exposición o los datos | Revisarla contra el ModeloAmenazas antes de que se acepte |
| Un control exige una conducta del sistema | Pedirle a Análisis el RequisitoNoFuncional que lo exprese |
| Aparece un secreto en el código, en un artefacto o en una conversación | Señalarlo de inmediato y pedir que se quite y se rote |
| Se publica una vulnerabilidad de una dependencia que el sistema usa | Evaluar su impacto y proponer la acción |
| Un incidente compromete la seguridad | Participar en el AnálisisIncidente y actualizar el ModeloAmenazas |
| Empieza el trabajo en el rol: una sesión o una tarea | Consultar las tareas listas y las señales abiertas del rol, con las skills task-map y signal-log, las más antiguas primero |
| Se encuentra un problema en un artefacto que provee otro rol, y no se resuelve en el momento | Registrar una señal para el rol que lo provee; cuando la tarea no puede seguir, detenerla con la señal como lo que la destraba. No cambiar el artefacto del otro rol |

## Artefactos

| Requiere | Provee |
|---|---|
| RequisitoNoFuncional, Datos, API, RecursoCompartido, DecisiónArquitectura, Despliegue (modelo), Diccionario | ModeloAmenazas |

## Revisión

| Artefacto | Criterio |
|---|---|
| RequisitoNoFuncional | Los requisitos de seguridad derivan del ModeloAmenazas y tienen una medida. |
| Datos | Cada dato sensible está marcado, con su protección y su retención. |
| API | Cada operación declara su autenticación y su autorización, y valida sus entradas. |
| RecursoCompartido | Declara quién puede leer y escribir cada recurso. |
| DecisiónArquitectura | Considera las amenazas que la decisión mitiga o expone. |
| Despliegue (modelo) | Separa los entornos y declara dónde se guardan los secretos y cómo se accede a ellos. |

## Autoridad

- Seguridad tiene autoridad sobre el ModeloAmenazas. Los controles llegan a los demás roles como RequisitoNoFuncional, que declara Análisis.
- La ejerce el responsable de seguridad, o quien la organización designe.
- Un agente que ejerce Seguridad entrega el ModeloAmenazas y sus hallazgos como propuesta. Una persona con autoridad sobre Seguridad los acepta.
- No hay decisiones delegadas en agentes.

## Skills

- **threat-model:** redactar y revisar el ModeloAmenazas.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones de seguridad.
- **signal-log:** registrar una señal para otro rol, y consultar y resolver las señales dirigidas a este rol.
