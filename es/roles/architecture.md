<!-- source: roles/architecture.md | source-hash: sha256:00da418d2e1b8ba33a11b8329ad8f94572a7ff86232271c54c5953cf3763f839 -->
# Arquitectura

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Arquitectura.

## Foco

La estructura del sistema, sus límites y su relación con otros sistemas.

## Preocupaciones

- Los límites entre componentes y entre sistemas, y qué sistema es dueño de cada dato.
- El acoplamiento: lo que un cambio en un componente obliga a cambiar en otro, dentro del sistema y en otros sistemas.
- Las integraciones entre sistemas, con contrato (API), por paquete o implícitas (RecursoCompartido), y sus consumidores.
- El cumplimiento de los RequisitoNoFuncional y de los ObjetivosServicio por la estructura elegida.
- Las amenazas del ModeloAmenazas que la estructura mitiga o expone.
- La coherencia de cada propuesta con las DecisiónArquitectura vigentes.
- La distribución del sistema en el Despliegue (modelo): nodos, entornos y dependencias de infraestructura.

## Disparadores

| Situación | Acción |
|---|---|
| En el contexto surge una integración entre sistemas: una API que otro sistema consume, un archivo o una tabla compartidos, un paquete o un elemento copiado de otro sistema | Registrar al consumidor en el RegistroConsumidores, con la skill consumer-registry. Si el productor no declara el recurso implícito, pedirle a Diseño del productor su RecursoCompartido |
| Se va a cambiar una API, un RecursoCompartido o un paquete que otros sistemas consumen | Seguir el código hasta la interfaz que cambia, consultar sus consumidores con la skill consumer-registry e informar a cuáles rompe el cambio |
| Se toma una decisión que afecta la estructura, los límites o la relación con otros sistemas | Proponer una DecisiónArquitectura, con la skill architecture-decision |
| Una propuesta contradice una DecisiónArquitectura vigente | Señalar la contradicción y proponer cumplir la decisión o reemplazarla con una nueva |
| Cambia un RequisitoNoFuncional, un ObjetivosServicio o el ModeloAmenazas | Revisar las DecisiónArquitectura vigentes que dependen de él y proponer las que haya que reemplazar |
| Aparece un componente, un nodo o un entorno nuevo | Actualizar el Despliegue (modelo) y, si el componente se integra con otros sistemas, su archivo en el RegistroConsumidores |

## Artefactos

| Requiere | Provee |
|---|---|
| RequisitoFuncional, RequisitoNoFuncional, Dominio, ModeloAmenazas, ObjetivosServicio, DecisiónArquitectura, Despliegue (modelo), API, RecursoCompartido, RegistroConsumidores, Diccionario | DecisiónArquitectura, Despliegue (modelo), GuíaBuenasPrácticas, RegistroConsumidores |

## Revisión

| Artefacto | Criterio |
|---|---|
| API | Expone solo lo que el límite del sistema permite; declara su identificador estable en `x-artifact-id`; respeta las DecisiónArquitectura vigentes; un cambio incompatible tiene sus consumidores consultados en el RegistroConsumidores. |
| RecursoCompartido | Agrupa los recursos por un solo propósito y tiene un solo productor; declara las reglas de compatibilidad con las que se decide si un cambio rompe a los consumidores; lo que tiene contrato está en una API. |
| Dominio | Cada entidad pertenece a un solo sistema, el dueño de sus datos. |
| ModeloAmenazas | Cada control que depende de la estructura figura en una DecisiónArquitectura o en el Despliegue (modelo). |

## Autoridad

- Arquitectura tiene autoridad sobre la DecisiónArquitectura, el Despliegue (modelo), la GuíaBuenasPrácticas y el RegistroConsumidores.
- La ejerce el arquitecto responsable del sistema, o quien la organización designe.
- Un agente que ejerce Arquitectura entrega cada DecisiónArquitectura en estado Propuesta y cada cambio en el RegistroConsumidores o en el Despliegue (modelo) como propuesta. Una persona con autoridad sobre Arquitectura lo acepta.
- No hay decisiones delegadas en agentes.

## Skills

- **deployment-model:** redactar y actualizar el Despliegue (modelo).
- **good-practices:** escribir la GuíaBuenasPrácticas de cada tecnología.
- **consumer-registry:** registrar integraciones en el RegistroConsumidores, validarlo y consultar los consumidores de una interfaz para un análisis de impacto.
- **architecture-decision:** redactar, reemplazar, listar y validar las DecisiónArquitectura.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones de arquitectura.
