<!-- source: roles/design.md | source-hash: sha256:ca310e1a0cccc1869eb8dab60db9c6124e7d4aac2a9135f9884cd1bfc54b13b4 -->
# Diseño

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Diseño.

## Foco

Cómo se resuelve cada parte del sistema por dentro.

## Preocupaciones

- Que cada elemento del diseño responda a un RequisitoFuncional y respete la LógicaDecisión.
- La coherencia entre los modelos: el Dominio, los Datos, el Estado, la UI, la Secuencia y la API nombran las mismas entidades con los términos del Diccionario.
- El cumplimiento de las DecisiónArquitectura vigentes y de los límites que fijan.
- Los contratos que el sistema expone (API) y los recursos que comparte sin contrato (RecursoCompartido): que estén especificados, y que un cambio incompatible tenga en cuenta a los consumidores del RegistroConsumidores.
- Los estados y las transiciones de cada entidad que tiene un ciclo de vida.
- Que quien codifica tenga lo que necesita: la EspecificaciónImplementación de cada componente, con su Cobertura al día.
- La solución más simple que cumple los requisitos y las decisiones vigentes.

## Disparadores

| Situación | Acción |
|---|---|
| Hay un requisito nuevo o cambiado para implementar | Resolverlo en los modelos que toca (Dominio, Datos, Estado, UI, Secuencia) y actualizar la EspecificaciónImplementación del componente |
| Se va a codificar un componente sin EspecificaciónImplementación, o con faltantes que nadie informó | Armar o completar la especificación con sus tres pasos y dejar los faltantes en Cobertura |
| El sistema va a exponer una interfaz a otro sistema | Especificarla en una API |
| Otro sistema va a consumir un archivo, una tabla o un elemento copiado, sin contrato | Describirlo en un RecursoCompartido, como productor, y avisar a Arquitectura para que registre al consumidor |
| Se va a cambiar una API o un RecursoCompartido | Consultar sus consumidores con la skill consumer-registry y, si el cambio los rompe, avisar a Arquitectura antes de hacerlo |
| Una solución choca con una DecisiónArquitectura vigente o necesita una nueva | Planteárselo a Arquitectura y esperar su decisión |
| Un requisito es ambiguo o contradice otro | Devolvérselo a Análisis con la pregunta concreta |
| Una entidad tiene un ciclo de vida con estados | Modelarlo en Estado |
| Una interacción recorre varios componentes o sistemas en un orden | Modelarla en Secuencia |
| Cambia la UI o un RequisitoFuncional que la GuíaDeUso describe | Actualizar la GuíaDeUso |
| Empieza el trabajo en el rol: una sesión o una tarea | Consultar las tareas listas y las señales abiertas del rol, con las skills task-map y signal-log, las más antiguas primero |
| Se encuentra un problema en un artefacto que provee otro rol, y no se resuelve en el momento | Registrar una señal para el rol que lo provee; cuando la tarea no puede seguir, detenerla con la señal como lo que la destraba. No cambiar el artefacto del otro rol |

## Artefactos

| Requiere | Provee |
|---|---|
| RequisitoFuncional, Actividades, Dominio, LógicaDecisión, DecisiónArquitectura, RegistroConsumidores, Diccionario | Dominio, Estado, Datos, UI, API, RecursoCompartido, Secuencia, GuíaDeUso, EspecificaciónImplementación |

## Revisión

| Artefacto | Criterio |
|---|---|
| RequisitoFuncional | Tiene criterios de aceptación y un alcance que permiten diseñarlo sin suponer. |
| Actividades | Cada paso tiene un actor y un resultado. |
| Dominio de análisis | Cada entidad usa el término del Diccionario. |
| LógicaDecisión | Cada combinación de condiciones tiene un resultado. |
| DecisiónArquitectura | Dice qué consecuencias tiene sobre el diseño de los componentes. |
| RegistroConsumidores | Las entradas que nombran interfaces del sistema coinciden con sus API y RecursoCompartido vigentes. |

## Autoridad

- Diseño tiene autoridad sobre el Dominio de diseño, el Estado, los Datos, la UI, la API, el RecursoCompartido, la Secuencia, la GuíaDeUso y la EspecificaciónImplementación.
- La ejerce el diseñador o el responsable técnico del componente, o quien la organización designe.
- Un cambio incompatible en una API o en un RecursoCompartido requiere además el análisis de impacto de Arquitectura.
- Un agente que ejerce Diseño entrega cada modelo, contrato y especificación como propuesta. Una persona con autoridad sobre Diseño la acepta.
- No hay decisiones delegadas en agentes.

## Skills

- **domain-model:** refinar el dominio de diseño.
- **state-model**, **data-model**, **ui-model**, **sequence-model:** modelar estados, datos, interfaz de usuario e interacciones.
- **user-guide:** escribir la GuíaDeUso.
- **api-specification:** redactar, cambiar y validar la API que el sistema expone.
- **shared-resource:** describir los archivos, las tablas y los elementos copiados que el sistema comparte sin contrato.
- **implementation-specification:** armar la EspecificaciónImplementación de un componente y su cobertura.
- **consumer-registry:** consultar los consumidores de una API o de un RecursoCompartido antes de cambiarlos.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones de diseño.
- **signal-log:** registrar una señal para otro rol, y consultar y resolver las señales dirigidas a este rol.
