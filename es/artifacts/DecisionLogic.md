<!-- source: artifacts/DecisionLogic.md | source-hash: sha256:390d595ec41b213fe3ba14f5faa527220364eac608dfc0cd8b16d50fa9cdfb56 -->
# LógicaDecisión

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar; conocer los límites |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Análisis. La de una fuente externa la declara esa fuente; Análisis la transcribe |
| **Roles que lo requieren** | Análisis (la de fuentes externas), Diseño, QA |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Declarativa o apelativa |
| **Obligatoriedad** | Condicional: el cambio toca un resultado que depende de una combinación de condiciones |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Cada regla conserva su origen. Cada decisión pasa por los estados propuesta, aceptada, reemplazada y descartada. |
| **Soporte** | Markdown con encabezado YAML, un archivo por decisión en la carpeta `decision-logic/` del proyecto, con el nombre `LD-NN-título.md`. Cuando la organización usa una herramienta DMN, la decisión vive en un archivo `.dmn` con el mismo identificador |
| **Estructura** | Definida por la ficha; en DMN, definida por el formato |
| **Origen** | Redactado, o transcripto de una fuente externa |

## Descripción

La LógicaDecisión establece qué resultado corresponde a cada combinación de condiciones; toma el término *decision logic* de DMN (OMG). Cada archivo responde una pregunta de decisión, como qué tasa de impuesto corresponde a una venta o a quién se asigna un reclamo. Su origen puede ser el propio sistema o una fuente externa, como una regulación, un estándar o el acuerdo con un proveedor; la de una fuente externa se transcribe y cambia solo cuando cambia la fuente.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador LD-NN y la pregunta que la decisión responde. | Descriptiva | Informativa | Enunciado en forma de pregunta | Obligatorio |
| **Origen** | Propio del sistema o la fuente externa, con su versión o su fecha. | Descriptiva | Informativa | Texto con referencia | Obligatorio |
| **Entradas** | Cada dato que la decisión evalúa, con su tipo y sus valores posibles. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Reglas** | El resultado que corresponde a cada combinación de condiciones y la política de aciertos. | Descriptiva | Declarativa o apelativa | Tabla de decisión DMN; texto con pocas condiciones | Obligatorio |
| **Salidas** | Cada resultado posible, con su tipo y sus valores. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Ejemplos** | Combinaciones concretas de entradas con su resultado. | Descriptiva | Informativa | Tabla | Condicional: trabajan agentes |
| **Relaciones** | Los requisitos que la aplican y las decisiones de las que depende. | Descriptiva | Informativa | Lista de referencias por identificador | Opcional |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | DMN |
|---|---|---|
| **Identificación** | Campos `id` y `title` (la pregunta) | `decision` con su `id` y `name`; `question` |
| **Estado** | Campo `status`: `proposed`, `accepted`, `superseded`, `discarded` | Extensión con el estado |
| **Origen** | Campos `origin` (`system` o `external`) y `source` | `authorityRequirement` y `knowledgeSource` |
| **Entradas** | Sección `## Entradas` | `inputData` y columnas `input` de la tabla |
| **Reglas** | Sección `## Reglas`, con la política de aciertos | `decisionTable` con su `hitPolicy` y sus `rule` |
| **Salidas** | Sección `## Salidas` | Columnas `output` de la tabla |
| **Ejemplos** | Sección `## Ejemplos` | Casos de prueba de la herramienta |
| **Relaciones** | Campo `related` | `informationRequirement` |
| **Prueba del receptor** | Campos `recipient-check`, con la fecha, y `recipient-roles`, con los roles que lo requieren y no encontraron faltas abiertas | Extensión con los campos |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Conversación con quien tiene la necesidad; RequisitoFuncional | La pregunta se responde con un resultado de las Salidas. |
| **Origen** | LógicaDecisión de fuentes externas; conversación | Dice si es propia o externa; la externa cita la fuente con su versión o su fecha. |
| **Entradas** | Diccionario; Dominio | Cada entrada usa un término del Diccionario y declara sus valores posibles. |
| **Reglas** | LógicaDecisión de fuentes externas; conversación con quien tiene la necesidad | Cada combinación de valores de entrada tiene un resultado, y la política de aciertos resuelve las superposiciones. |
| **Salidas** | Bloque Reglas | Cada salida declara sus valores posibles, y cada regla produce uno de ellos. |
| **Ejemplos** | Bloque Reglas | Cada ejemplo da el resultado que dan las reglas, y los ejemplos cubren los bordes de cada condición. |
| **Relaciones** | Requisitos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **Una pregunta, una decisión.** Una decisión que necesita el resultado de otra la referencia en Relaciones.
- **Completa y sin ambigüedad.** Cada combinación de entradas tiene un resultado. Cuando dos reglas pueden aplicar a la vez, la política de aciertos de DMN (`U` única, `F` primera, `P` prioridad, `A` cualquiera, `C` colección) dice cuál vale.
- **La fuente externa manda.** La lógica de una fuente externa se transcribe sin cambios y cita la versión de la fuente; cambia cuando cambia la fuente.
- **Texto con pocas condiciones.** Con una o dos condiciones, alcanza una oración por regla.
- **Un agente entrega la decisión propuesta.** Solo una persona con autoridad sobre Análisis la pasa a aceptada, reemplazada o descartada.
- **Prueba del receptor antes de aceptar.** Antes de pasar a `accepted`, un actor de cada rol que lo requiere, que no lo redactó, comprueba que puede actuar con él (Knowledge Assembly, sección 6). La skill recipient-check la ejecuta; el hook de autoridad avisa cuando un artefacto pasa a `accepted` sin `recipient-check`.

## Ejemplo

```markdown
---
id: LD-04
title: ¿Qué cargo de envío corresponde a una entrega?
status: proposed
origin: system
source: Política comercial 2026, sección 3
related: [RF-112]
---

## Entradas

| Entrada | Tipo | Valores |
|---|---|---|
| Zona | Texto | CABA, GBA, Interior |
| Importe de la entrega | Decimal | Mayor que cero |

## Reglas

Política de aciertos: U (única).

| # | Zona | Importe de la entrega | Cargo de envío |
|---|---|---|---|
| 1 | CABA, GBA | < 50000 | 3500 |
| 2 | CABA, GBA | >= 50000 | 0 |
| 3 | Interior | < 80000 | 7000 |
| 4 | Interior | >= 80000 | 0 |

## Salidas

| Salida | Tipo | Valores |
|---|---|---|
| Cargo de envío | Decimal | 0, 3500, 7000 |

## Ejemplos

| Zona | Importe de la entrega | Cargo de envío |
|---|---|---|
| GBA | 49999.99 | 3500 |
| GBA | 50000 | 0 |
| Interior | 80000 | 0 |
```

## Referencias

- OMG, *Decision Model and Notation (DMN)*: <https://www.omg.org/spec/DMN/>
