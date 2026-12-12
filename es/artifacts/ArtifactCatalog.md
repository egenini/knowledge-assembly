<!-- source: artifacts/ArtifactCatalog.md | source-hash: sha256:d8ad14f6604ac00d1276bfa14f5376929cf014157ddc31cb2f8dfe797b6946f6 -->
# CatálogoArtefactos

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | CatálogoArtefactos |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Gestión de configuración y cambios |
| **Roles que lo requieren** | Todos los roles, para encontrar los artefactos del sistema |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: trabajan agentes |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Se actualiza con cada artefacto nuevo, movido, incorporado o retirado. |
| **Soporte** | Markdown, un archivo `docs/artifact-catalog.md` en el repositorio del sistema, con una tabla; un soporte derivado legible por máquina, como AGENTS.md o llms.txt, que lo referencia |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado; las entradas de los artefactos con soporte propio pueden generarse a partir de sus encabezados |

## Descripción

El CatálogoArtefactos dice qué artefactos tiene el sistema, dónde está cada uno, de qué tipo es, quién lo provee y si está vigente. Es el punto de entrada para que una persona o un agente encuentre lo que necesita sin recorrer el repositorio. Registra también los artefactos incorporados que no se confeccionaron según el marco, con la correspondencia que dice dónde está cada bloque, y las fuentes externas que el sistema usa sin poder modificarlas, con el hash que permite saber si cambiaron.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Entradas** | Cada artefacto con su identificador, su tipo, su título, su ubicación, el rol que lo provee, su vigencia y su origen (confeccionado según el marco o incorporado). Para un incorporado, también su fuente original (dónde estaba, con su versión o fecha) y el informe de incorporación INT-NN que lo trajo. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Correspondencias** | Para cada artefacto incorporado en otro formato, dónde está cada bloque de su ficha y qué falta. | Descriptiva | Informativa | Tabla por artefacto | Condicional: hay artefactos incorporados en otro formato |
| **Obsoletos** | Los artefactos no vigentes, con su reemplazo y la fecha. | Descriptiva | Informativa | Tabla | Condicional: hay artefactos obsoletos |
| **Fuentes externas** | Cada artefacto externo con su identificador EXT-NN, su título, su dueño, su ubicación, el hash de su contenido, la fecha de la consulta, su verificación (antes de usar, o dada por buena con quién y cuándo) y los artefactos propios que se apoyan en él. | Descriptiva | Informativa | Tabla | Condicional: el sistema usa artefactos externos |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Entradas** | Los artefactos del repositorio y de las herramientas; los informes de incorporación | Cada artefacto del sistema figura una vez, y su ubicación alcanza para encontrarlo sin preguntar. Cada incorporado nombra su fuente original y su informe de incorporación. |
| **Correspondencias** | Ficha del tipo del artefacto | Cada bloque obligatorio de la ficha tiene su ubicación en el artefacto o figura como faltante. |
| **Obsoletos** | RegistroCambios | Cada obsoleto nombra su reemplazo por identificador, o dice que no tiene. |
| **Fuentes externas** | Las citas de los artefactos propios; la decisión de la persona; el script de la skill | Cada fuente tiene dueño, ubicación, hash y fecha; la columna Usada por coincide con las citas de los artefactos propios; cada fuente dada por buena nombra a la persona y la fecha. |

## Reglas propias

- **Un artefacto, una entrada.** El identificador es el mismo que usa el artefacto.
- **Se actualiza con el cambio.** Crear, mover, incorporar o retirar un artefacto actualiza el catálogo en la misma entrega.
- **Lo incorporado conserva su procedencia.** Cada artefacto incorporado nombra su fuente original y el informe de incorporación que lo trajo.
- **Lo externo se referencia.** Un artefacto externo no se corrige ni se completa: se registra, se verifica por su hash y se transcribe o se cita.
- **Dar por buena una fuente es una decisión de una persona.** El agente no la marca; registra quién lo decidió y cuándo.
- **El soporte para agentes se deriva.** AGENTS.md o llms.txt apuntan al catálogo y se regeneran cuando cambia.

## Ejemplo

```markdown
## Entradas

| Id | Tipo | Título | Ubicación | Provee | Vigencia | Origen | Fuente original | Incorporación |
|---|---|---|---|---|---|---|---|---|
| RF-112 | RequisitoFuncional | Consultar un remito por su número | requirements/RF-112-consultar-remito.md | Análisis | Vigente | Marco | — | — |
| API-03 | API | API de remitos | api/remitos.yaml | Diseño | Vigente | Incorporado | api/remitos.yaml, versión 2.3.0 | INT-01 |
| DOC-07 | RequisitoFuncional | Especificación funcional de remitos v2 | Wiki, Ventas/Remitos | Análisis | Vigente | Incorporado, en otro formato | Wiki, Ventas/Remitos, revisión del 2026-10-14 | INT-01 |

## Correspondencias

### DOC-07

| Bloque de la ficha | Dónde está | Estado |
|---|---|---|
| Necesidad | Sección 1, Objetivo | Resuelto |
| Criterios de aceptación | — | Faltante |

## Fuentes externas

| Id | Fuente | Dueño | Ubicación | Hash | Consultada | Verificación | Usada por |
|---|---|---|---|---|---|---|---|
| EXT-01 | Política de conservación de datos | Legales | `policies/data-retention.md` | `sha256:6e86ad91…` | 2026-12-12 | Antes de usar | RNF-010, DAT-04 |
| EXT-02 | ISO/IEC 25010:2023 | ISO | Biblioteca de normas | `sha256:91c0e2ab…` | 2026-12-12 | Dada por buena (Responsable de Análisis, 2026-12-12) | RNF-007 |
```

## Referencias

- *AGENTS.md*: <https://agents.md/>
- *llms.txt*: <https://llmstxt.org/>
