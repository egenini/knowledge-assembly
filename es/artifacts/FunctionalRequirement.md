<!-- source: artifacts/FunctionalRequirement.md | source-hash: sha256:c633de89a2d51a0695ad8d7b11952a3abb511f6d1fb7f09f98e624c82771cf90 -->
# RequisitoFuncional

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Análisis |
| **Roles que lo requieren** | Arquitectura, Diseño, QA |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Declarativa |
| **Obligatoriedad** | Condicional: el cambio agrega o modifica una capacidad. El arreglo de un comportamiento que un requisito aceptado ya pide cita ese requisito y agrega el caso de prueba que faltaba |
| **Alcance** | Unidad de trabajo |
| **Ciclo de vida** | Por estados: propuesto, aceptado, reemplazado, descartado. Se integra a la Especificación al entregarse. |
| **Soporte** | Markdown con encabezado YAML, un archivo por requisito en la carpeta `requirements/` del proyecto, con el nombre `RF-NNN-título.md`. Cuando la organización usa una herramienta de requisitos o de modelado, el requisito vive en ella con el mismo identificador |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

El RequisitoFuncional establece una capacidad que el sistema ofrece: qué hace, para quién y con qué resultado. Responde a una necesidad con origen conocido y se verifica con sus criterios de aceptación. Es la unidad con la que Análisis define el trabajo, y con la que Diseño, Construcción y QA trazan lo que hacen.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador RF-NNN y título que nombra la capacidad. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Necesidad** | Quién tiene la necesidad, qué capacidad pide y para qué. | Descriptiva | Informativa | Historia de usuario: "Como … quiero … para …" | Obligatorio |
| **Comportamiento** | Lo que el sistema hace: entradas, resultado y efectos. | Descriptiva | Declarativa | Texto; lista numerada cuando hay pasos | Obligatorio |
| **Reglas** | Las reglas que el comportamiento aplica, por referencia a la LógicaDecisión. | Descriptiva | Declarativa | Lista de referencias por identificador | Condicional: el comportamiento depende de condiciones |
| **Criterios de aceptación** | Las condiciones que el sistema cumple para dar el requisito por satisfecho. | Descriptiva | Declarativa | Escenarios "Dado … Cuando … Entonces …" (Gherkin) | Obligatorio |
| **Alcance** | Lo que queda fuera del requisito y los supuestos que lo condicionan. | Descriptiva | Informativa | Lista | Condicional: hay exclusiones o supuestos |
| **Relaciones** | Los requisitos, las Actividades, las entidades del Dominio y los RequisitoNoFuncional con los que se relaciona. | Descriptiva | Informativa | Lista de referencias por identificador | Opcional |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML |
|---|---|
| **Identificación** | Campos `id` y `title`; el identificador es también el comienzo del nombre del archivo |
| **Estado** | Campo `status`: `proposed`, `accepted`, `superseded`, `discarded`; `replaced-by` cuando está reemplazado |
| **Necesidad** | Sección `## Necesidad`; campo `source` con quién la planteó |
| **Comportamiento** | Sección `## Comportamiento` |
| **Reglas** | Sección `## Reglas` |
| **Criterios de aceptación** | Sección `## Criterios de aceptación`, un escenario por subsección o un bloque `gherkin` |
| **Alcance** | Sección `## Alcance` |
| **Relaciones** | Campo `related` |
| **Prueba del receptor** | Campos `recipient-check`, con la fecha, y `recipient-roles`, con los roles que lo requieren y no encontraron faltas abiertas |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Necesidad | El título nombra la capacidad con los términos del Diccionario y se entiende solo. |
| **Necesidad** | Pedido; conversación con quien tiene la necesidad; GuíaDeUso; AnálisisIncidente | Nombra un actor, una capacidad y un beneficio, y cita quién la planteó o el Pedido del que viene. |
| **Comportamiento** | Conversación con quien tiene la necesidad; LógicaDecisión de fuentes externas | Describe un solo comportamiento, sin decir cómo se implementa, con los términos del Diccionario. |
| **Reglas** | LógicaDecisión de fuentes externas; conversación | Cada regla con condiciones está en una LógicaDecisión, referenciada por identificador. |
| **Criterios de aceptación** | Bloque Comportamiento; bloque Reglas | Cada criterio es verificable por QA con un resultado observable, y juntos cubren el comportamiento y los casos de error. |
| **Alcance** | Conversación con quien tiene la necesidad | Quien lee sabe qué no pide el requisito, y cada supuesto está confirmado o marcado como no confirmado. |
| **Relaciones** | Requisitos existentes; ModeloAmenazas | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **Un requisito, una capacidad.** Dos capacidades son dos requisitos, relacionados entre sí.
- **El qué, no el cómo.** El requisito dice qué hace el sistema; cómo lo hace es de Diseño.
- **Verificable.** Un requisito sin un criterio de aceptación verificable vuelve a Análisis antes de diseñarse.
- **Los cambios no reescriben un requisito aceptado.** Un cambio en un requisito aceptado es un requisito nuevo que lo reemplaza; el reemplazado pasa a `superseded` con `replaced-by`.
- **Un agente entrega el requisito propuesto.** Solo una persona con autoridad sobre Análisis lo pasa a aceptado, reemplazado o descartado.
- **Prueba del receptor antes de aceptar.** Antes de pasar a `accepted`, un actor de cada rol que lo requiere, que no lo redactó, comprueba que puede actuar con él (Knowledge Assembly, sección 6). La skill recipient-check la ejecuta; el hook de autoridad avisa cuando un artefacto pasa a `accepted` sin `recipient-check`.

## Ejemplo

```markdown
---
id: RF-112
title: Consultar un remito por su número
status: proposed
source: Logística de clientes, reunión del 2026-11-20
related: [RF-110, LD-04, RNF-007]
---

## Necesidad

Como sistema de logística de un cliente, quiero consultar un remito por su número para conciliar las entregas recibidas.

## Comportamiento

El sistema devuelve el remito con su número, su fecha y su estado, solo si el remito pertenece al cliente que consulta.

## Criterios de aceptación

### Remito del cliente

Dado un remito R-00012345 emitido para el cliente C-01
Cuando C-01 consulta el remito R-00012345
Entonces recibe el número, la fecha y el estado del remito

### Remito de otro cliente

Dado un remito R-00012345 emitido para el cliente C-01
Cuando C-02 consulta el remito R-00012345
Entonces el sistema responde que el remito no existe

## Alcance

- Fuera de alcance: la consulta por rango de fechas (RF-110).
```

## Referencias

- ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*.
- Mike Cohn, *User Stories Applied*, Addison-Wesley, 2004.
- Cucumber, *Gherkin Reference*: <https://cucumber.io/docs/gherkin/reference/>
