<!-- source: roles/analysis.md | source-hash: sha256:8f433be41039a4f1d0083ad24705eefcdccae32a5f49210e6213063cb05f0adb -->
# Análisis

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Análisis.

## Foco

La necesidad: qué debe resolver el sistema y con qué reglas. Valida, con apoyo de QA, que el sistema resuelva la necesidad real.

## Preocupaciones

- Que cada requisito responda a una necesidad real, con su origen: quién la tiene y para qué.
- Que cada requisito sea verificable: cada RequisitoFuncional tiene criterios de aceptación, y cada RequisitoNoFuncional tiene una medida.
- El alcance de cada unidad de trabajo: lo que entra, lo que queda fuera, los supuestos que nadie confirmó y los artefactos que crea o actualiza, cada uno con su motivo.
- La terminología: cada término del negocio tiene su definición en el Diccionario y se usa con ese sentido en todos los artefactos.
- Las reglas que dependen de condiciones, expresadas en la LógicaDecisión con su origen: el propio sistema o una fuente externa, como una regulación, un estándar o el acuerdo con un proveedor.
- Las contradicciones entre requisitos, y entre los requisitos y la LógicaDecisión de fuentes externas.
- Los requisitos de seguridad, derivados del ModeloAmenazas.
- El sistema en uso: los incidentes y la GuíaDeUso muestran si el sistema resuelve la necesidad real.

## Disparadores

| Situación | Acción |
|---|---|
| Llega un pedido: archivos en `requests/inbox/`, un pedido en estado recibido, o alguien trae un pedido con archivos o rutas | Registrarlo con la skill request-intake, transcribir lo que no es texto plano y derivar los requisitos, las cuestiones y las tareas, cada uno citando el pedido en su origen |
| Se toma un cambio: de un pedido, una cuestión, un incidente o una tarea que cambia el sistema | Escribir en su unidad de trabajo la sección Artefactos: el piso (origen, verificación, entrada en el RegistroCambios), los artefactos existentes que toca según la consulta de impacto y los que activa una condición del dominio, cada uno con si se crea o se actualiza y el motivo ([Artefactos del desarrollo de software](../domains/software-development.md), sección 3, Qué produce un cambio) |
| Aparece una necesidad nueva o cambia una existente: alguien pide una funcionalidad, un ajuste o dice cómo debería comportarse el sistema | Redactar o actualizar el RequisitoFuncional, con su origen y sus criterios de aceptación. Si la necesidad admite varias lecturas, preguntar a la persona o abrir una Cuestión con la skill question-map |
| Se va a implementar algo sin un requisito que lo pida, o el sistema hace algo que ningún requisito pide | Señalarlo y proponer el requisito, o abrir una Cuestión sobre si responde a una necesidad |
| Un artefacto o una conversación usa un término sin definir, o un término con dos sentidos | Agregarlo o precisarlo en el Diccionario |
| Una regla depende de una combinación de condiciones | Expresarla en la LógicaDecisión, con su origen |
| Cambia una fuente externa: una regulación, un estándar o el acuerdo con un proveedor | Actualizar la LógicaDecisión que la toma e informar los requisitos afectados |
| Cambia el ModeloAmenazas | Derivar o actualizar los RequisitoNoFuncional de seguridad |
| Un AnálisisIncidente deja acciones | Convertirlas en requisitos |
| Un proceso tiene varios pasos o actores | Modelarlo en Actividades |
| Se agrega, cambia o quita una capacidad, o el sistema va a ser usado o adoptado por personas que no lo construyeron | Redactar o revisar la Presentación, con la skill presentation |
| Se va a entregar un cambio | Validar con QA que cumple los criterios de aceptación de sus requisitos y que resuelve la necesidad que les dio origen |
| Empieza el trabajo en el rol: una sesión o una tarea | Consultar las tareas listas y las señales abiertas del rol, con las skills task-map y signal-log, las más antiguas primero |
| Se encuentra un problema en un artefacto que provee otro rol, y no se resuelve en el momento | Registrar una señal para el rol que lo provee; cuando la tarea no puede seguir, detenerla con la señal como lo que la destraba. No cambiar el artefacto del otro rol |

## Artefactos

| Requiere | Provee |
|---|---|
| GuíaDeUso, LógicaDecisión de fuentes externas, ModeloAmenazas, RegistroIncidentes, AnálisisIncidente | RequisitoFuncional, RequisitoNoFuncional, Actividades, Dominio, LógicaDecisión, Diccionario, Presentación, Pedido |

## Revisión

| Artefacto | Criterio |
|---|---|
| GuíaDeUso | Describe el uso que piden los RequisitoFuncional y usa los términos del Diccionario con su definición. |
| LógicaDecisión de fuentes externas | Cada regla cita su fuente y la versión o la fecha de esa fuente. |
| ModeloAmenazas | Cada control que exige una conducta del sistema está expresado de modo que se pueda derivar un RequisitoNoFuncional medible. |
| RegistroIncidentes | Cada incidente que revela una necesidad no cubierta está señalado para Análisis. |
| AnálisisIncidente | Cada acción que cambia el comportamiento del sistema nombra la necesidad que no estaba cubierta. |

## Autoridad

- Análisis tiene autoridad sobre el RequisitoFuncional, el RequisitoNoFuncional, la LógicaDecisión propia del sistema, las Actividades, el Dominio de análisis, el Diccionario y la Presentación.
- La ejerce el responsable de la necesidad: el analista o el responsable del producto, o quien la organización designe. La LógicaDecisión de fuentes externas la declara la fuente; Análisis la transcribe y no la cambia.
- Un agente que ejerce Análisis entrega cada requisito y cada regla en estado Propuesta. Una persona con autoridad sobre Análisis los acepta.
- No hay decisiones delegadas en agentes.

## Skills

- **activity-model:** modelar procesos y casos de uso.
- **domain-model:** modelar el dominio de análisis.
- **functional-requirement:** redactar, reemplazar y validar los RequisitoFuncional.
- **non-functional-requirement:** redactar, reemplazar y validar los RequisitoNoFuncional.
- **glossary:** mantener el Diccionario.
- **presentation:** redactar y revisar la Presentación.
- **decision-logic:** redactar, transcribir, reemplazar y validar la LógicaDecisión.
- **request-intake:** registrar los pedidos con sus originales y transcripciones.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones sobre la necesidad y el alcance.
- **signal-log:** registrar una señal para otro rol, y consultar y resolver las señales dirigidas a este rol.
