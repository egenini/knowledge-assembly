<!-- source: artifacts/IntakeReport.md | source-hash: sha256:7346da5ae02ad241c56e0bf21952feb7a157749d37cd58032833afbe55e98bf8 -->
# InformeIncorporación

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Registro |
| **Composición** | Simple |
| **Necesidad** | Conocer lo sucedido |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | El rol que provee los artefactos incorporados |
| **Roles que lo requieren** | Gestión de configuración y cambios, para el CatálogoArtefactos; Gestión del marco, para lo que no encaja en ninguna ficha |
| **Configuración predominante** | Narrativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: se incorporan artefactos que no se confeccionaron según el marco |
| **Alcance** | Evento |
| **Ciclo de vida** | Por estados: en curso, cerrado. No se reescribe: los cambios posteriores se agregan como entradas fechadas. |
| **Soporte** | Markdown con encabezado YAML, un archivo por incorporación en la carpeta `docs/intake/` del proyecto, con el nombre `INT-NN-scope.md` |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado durante la incorporación |

## Descripción

El InformeIncorporación registra una incorporación de artefactos existentes que no se confeccionaron según el marco (Knowledge Assembly, sección 5, Incorporación de artefactos existentes): qué se revisó, cómo se clasificó y evaluó cada artefacto contra la ficha de su tipo, qué se decidió con cada uno y por qué, y quién confirmó lo que ya estaba aprobado fuera del marco. Es la traza de la procedencia de lo incorporado: el CatálogoArtefactos remite a él desde cada artefacto que trajo.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador INT-NN, título, fecha, rol y estado. | Descriptiva | Informativa | Encabezado | Obligatorio |
| **Alcance** | Lo que se revisó (carpetas, espacios de una wiki, herramientas), lo que quedó afuera y por qué. | Descriptiva | Informativa | Lista | Obligatorio |
| **Artefactos** | Cada artefacto con su fuente original (ubicación y versión o fecha), su tipo o sus tipos por parte, el resumen de su evaluación, la decisión, su motivo y el identificador que recibe. Un artefacto que la persona decide tratar como externo lleva la decisión Fuente externa y su identificador EXT-NN. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Evaluación** | Para cada artefacto, el estado de cada bloque de su ficha (resuelto, resuelto en otro formato, faltante, no vigente) con su evidencia. | Descriptiva | Informativa | Tabla por artefacto | Obligatorio |
| **Confirmaciones** | El contenido declarativo aprobado fuera del marco: qué es, dónde y cuándo se había aprobado, quién lo confirmó y cuándo. | Descriptiva | Informativa | Tabla | Condicional: hay contenido declarativo aprobado fuera del marco |
| **Señales** | Lo que no encaja en ninguna ficha, y cada parte que alguien necesita para actuar y no entra en un bloque de ninguna ficha, informado a Gestión del marco. | Descriptiva | Informativa | Lista | Condicional: hay un artefacto sin ficha o una parte necesaria sin bloque |
| **Registro** | Entradas fechadas: inicio, decisiones, confirmaciones y cierre. | Narrativa | Informativa | Entradas fechadas | Obligatorio |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Conversación con la persona que pide la incorporación | El título nombra el alcance, y el rol es el que provee los artefactos incorporados. |
| **Alcance** | Conversación con la persona; inventario | Quien lo lee sabe qué se revisó y qué no sin preguntar. |
| **Artefactos** | Los artefactos existentes; la tabla del dominio y las fichas | Cada artefacto tiene su fuente original con versión o fecha, una decisión y un motivo, y la decisión es una de las del proceso o Fuente externa. |
| **Evaluación** | Ficha del tipo de cada artefacto; el sistema (código, configuración, despliegue) | Cada bloque obligatorio de la ficha tiene su estado y su evidencia, o figura como no verificado. |
| **Confirmaciones** | Conversación con la persona con autoridad sobre el rol | Cada confirmación nombra a la persona y su fecha; nada declarativo pasa a aceptado sin una. |
| **Señales** | Bloque Artefactos | Cada señal dice qué se encontró y por qué no encaja. |
| **Registro** | El trabajo de incorporación | Cada entrada tiene su fecha y un solo hecho. |

## Reglas propias

- **Es un registro.** No se reescribe; una corrección posterior se agrega como entrada fechada.
- **La confirmación es de una persona.** El agente lista lo que necesita confirmación; la persona confirma, y el informe registra quién y cuándo.
- **El catálogo remite al informe.** Cada artefacto incorporado figura en el CatálogoArtefactos con su fuente original y el identificador del informe.
- **Los datos sensibles quedan fuera.** Lo que expone secretos o identifica personas no se copia al informe.
- **El estado se escribe en inglés.** El campo `status` del encabezado toma `in-progress` o `closed`, en cualquier idioma del proyecto, para que las herramientas lo lean igual.

## Ejemplo

```markdown
---
id: INT-01
title: Artefactos existentes sobre remitos
date: 2026-12-12
role: Análisis
status: closed
---

## Alcance

Espacio de la wiki Ventas/Remitos y carpeta api/ del repositorio. Queda afuera el espacio Ventas/Histórico, que describe un sistema retirado.

## Artefactos

| Artefacto | Fuente original | Tipo | Evaluación | Decisión | Motivo | Id |
|---|---|---|---|---|---|---|
| Especificación funcional de remitos v2 | Wiki, Ventas/Remitos, revisión del 2026-10-14 | RequisitoFuncional | 3 resueltos en otro formato, 1 faltante | Mantener en su formato, con faltantes | Se mantiene en la wiki; faltan los criterios de aceptación | DOC-07 |
| api/remitos.yaml | Repositorio, versión 2.3.0 | API | Todos resueltos | Incorporar tal cual | Cumple la ficha | API-03 |

## Evaluación

### DOC-07

| Bloque | Estado | Evidencia |
|---|---|---|
| Necesidad | Resuelto en otro formato | Sección 1, Objetivo |
| Criterios de aceptación | Faltante | No hay criterios verificables |

## Confirmaciones

| Contenido | Aprobado | Confirmó | Fecha |
|---|---|---|---|
| Reglas de la sección 3 de DOC-07 | Comité de Ventas, 2026-10-14 | Responsable de Análisis | 2026-12-12 |

## Registro

- 2026-12-12: Se inicia la incorporación.
- 2026-12-12: Análisis confirma las reglas de DOC-07. Se cierra.
```

## Referencias

- ISO/IEC/IEEE 15289:2019, *Content of life-cycle information items (documentation)*.
