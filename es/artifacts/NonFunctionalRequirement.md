<!-- source: artifacts/NonFunctionalRequirement.md | source-hash: sha256:783681d395f551101b4266f7db9daf8e3cbb04bcead5bb03070a9e59901144b0 -->
# RequisitoNoFuncional

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar; conocer los límites |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Análisis |
| **Roles que lo requieren** | Arquitectura, QA, Seguridad, Operación |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Declarativa |
| **Obligatoriedad** | Opcional: hay que cumplir y medir una condición de calidad |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Cada requisito pasa por los estados propuesto, aceptado, reemplazado y descartado. |
| **Soporte** | Markdown con encabezado YAML, un archivo por requisito en la carpeta `requirements/` del proyecto, con el nombre `RNF-NNN-título.md`. Cuando la organización usa una herramienta de requisitos o de modelado, el requisito vive en ella con el mismo identificador |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado; los requisitos de seguridad se derivan del ModeloAmenazas |

## Descripción

El RequisitoNoFuncional establece una condición de calidad que el sistema cumple: cuán rápido, cuán disponible, cuán seguro, cuán fácil de mantener. Se expresa como un escenario con una medida y un umbral, de modo que Arquitectura lo use para decidir la estructura, QA lo mida, Seguridad compruebe los controles y Operación lo observe en producción.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador RNF-NNN y título que nombra la condición. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Característica** | La característica de calidad a la que pertenece. | Descriptiva | Informativa | Clasificación de ISO/IEC 25010 | Obligatorio |
| **Escenario** | El estímulo, su fuente, el entorno, la parte del sistema afectada y la respuesta esperada. | Descriptiva | Declarativa | Escenario de atributo de calidad, en tabla | Obligatorio |
| **Medida** | Cómo se mide la respuesta, el umbral que se cumple y dónde se observa. | Descriptiva | Declarativa | Tabla | Obligatorio |
| **Origen** | De dónde surge: quien lo pidió, una norma, un acuerdo de servicio o una amenaza del ModeloAmenazas. | Descriptiva | Informativa | Texto con referencias por identificador | Obligatorio |
| **Relaciones** | Los requisitos funcionales, las DecisiónArquitectura y los ObjetivosServicio relacionados. | Descriptiva | Informativa | Lista de referencias por identificador | Opcional |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML |
|---|---|
| **Identificación** | Campos `id` y `title`; el identificador es también el comienzo del nombre del archivo |
| **Estado** | Campo `status`: `proposed`, `accepted`, `superseded`, `discarded`; `replaced-by` cuando está reemplazado |
| **Característica** | Campo `characteristic` |
| **Escenario** | Sección `## Escenario` |
| **Medida** | Sección `## Medida` |
| **Origen** | Campo `source` y sección `## Origen` |
| **Relaciones** | Campo `related` |
| **Prueba del receptor** | Campos `recipient-check`, con la fecha, y `recipient-roles`, con los roles que lo requieren y no encontraron faltas abiertas |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Escenario | El título nombra la condición y la parte del sistema, y se entiende solo. |
| **Característica** | ISO/IEC 25010 | Usa una característica de la norma. |
| **Escenario** | Conversación con quien tiene la necesidad; ModeloAmenazas; LógicaDecisión de fuentes externas | Nombra el estímulo, su fuente, el entorno, la parte afectada y la respuesta, sin decir cómo se logra. |
| **Medida** | Bloque Escenario; conversación con Operación | Tiene una medida, un umbral y un lugar donde observarla; QA puede comprobarla y Operación puede observarla. |
| **Origen** | Conversación; ModeloAmenazas; LógicaDecisión de fuentes externas | Cita quién lo pidió, la norma o la amenaza, por identificador cuando existe. |
| **Relaciones** | Requisitos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **Un requisito, una condición medible.** "Rápido" o "seguro" sin medida no es un requisito.
- **La condición, no la solución.** El requisito dice qué se cumple; cómo se logra es de Arquitectura y de Diseño.
- **Los requisitos de seguridad se derivan del ModeloAmenazas.** Cada uno cita la amenaza o el control del que surge.
- **Los cambios no reescriben un requisito aceptado.** Un cambio es un requisito nuevo que lo reemplaza; el reemplazado pasa a `superseded` con `replaced-by`.
- **Un agente entrega el requisito propuesto.** Solo una persona con autoridad sobre Análisis lo pasa a aceptado, reemplazado o descartado.
- **Prueba del receptor antes de aceptar.** Antes de pasar a `accepted`, un actor de cada rol que lo requiere, que no lo redactó, comprueba que puede actuar con él (Knowledge Assembly, sección 6). La skill recipient-check la ejecuta; el hook de autoridad avisa cuando un artefacto pasa a `accepted` sin `recipient-check`.

## Ejemplo

```markdown
---
id: RNF-007
title: Tiempo de respuesta de la consulta de remitos
status: proposed
characteristic: Eficiencia de desempeño
source: Acuerdo de servicio con logística de clientes
related: [RF-112, OS-03]
---

## Escenario

| Elemento | Valor |
|---|---|
| Fuente | Sistema de logística de un cliente |
| Estímulo | Consulta de un remito por su número |
| Entorno | Operación normal, hasta 50 consultas por segundo |
| Parte afectada | API de remitos (API-03) |
| Respuesta | El sistema devuelve el remito |

## Medida

| Medida | Umbral | Dónde se observa |
|---|---|---|
| Percentil 95 del tiempo de respuesta | Menor que 300 ms | Métrica de latencia de API-03 en el CatálogoMonitoreo |
```

## Referencias

- ISO/IEC 25010:2023, *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model*.
- Len Bass, Paul Clements y Rick Kazman, *Software Architecture in Practice*, 4.ª ed., Addison-Wesley, 2021: escenarios de atributos de calidad.
- ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*.
