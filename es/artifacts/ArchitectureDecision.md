<!-- source: artifacts/ArchitectureDecision.md | source-hash: sha256:2acb5cbd12d4b9c51cd8f3b098b0a2fc237313e2372d92d78554f87dbb80a142 -->
# DecisiónArquitectura

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Explicación |
| **Composición** | Simple |
| **Necesidad** | Entender |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Arquitectura |
| **Roles que lo requieren** | Arquitectura, Diseño, Construcción, Seguridad, Gestión de configuración y cambios |
| **Configuración predominante** | Argumentativa |
| **Función predominante** | Declarativa |
| **Obligatoriedad** | Opcional: una decisión de arquitectura se tiene que leer aparte de las cuestiones, por ejemplo por otros equipos |
| **Alcance** | Evento |
| **Ciclo de vida** | Por estados: propuesta, aceptada, obsoleta, reemplazada (en el archivo: `proposed`, `accepted`, `deprecated`, `superseded`) |
| **Soporte** | Markdown con encabezado YAML y estructura ADR, un archivo por decisión en la carpeta `architecture-decisions/` del proyecto, con el nombre `DA-NN-título.md` |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

La DecisiónArquitectura registra una decisión que afecta la estructura del sistema, sus límites o su relación con otros sistemas. Establece la decisión y la justifica. Su contenido se conserva: un cambio de decisión se registra en una DecisiónArquitectura nueva que reemplaza a la anterior.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Título** | Enunciado breve de la decisión. | Descriptiva | Declarativa | Enunciado | Obligatorio |
| **Estado** | Propuesta, aceptada, obsoleta o reemplazada, con la referencia a la decisión que la reemplaza. | Descriptiva | Declarativa | Valor de una lista cerrada | Obligatorio |
| **Contexto** | La situación y las fuerzas que llevan a decidir: necesidades, restricciones, requisitos no funcionales. | Argumentativa | Informativa | Contexto/Explicación | Obligatorio |
| **Opciones consideradas** | Las alternativas evaluadas, con sus ventajas y desventajas. | Descriptiva | Informativa | Tabla comparativa | Condicional: hay más de una opción viable |
| **Decisión** | La opción elegida, enunciada de forma directa. | Descriptiva | Declarativa | Enunciado | Obligatorio |
| **Justificación** | Por qué la opción elegida responde mejor al contexto. | Argumentativa | Informativa | Estructura ADR | Obligatorio |
| **Consecuencias** | Lo que la decisión habilita, lo que restringe y lo que exige a otros roles. | Expositiva | Informativa | Lista | Obligatorio |
| **Relaciones** | Decisiones a las que reemplaza, por las que es reemplazada o con las que se relaciona. | Descriptiva | Informativa | Lista de enlaces | Condicional: existen decisiones relacionadas |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML |
|---|---|
| **Título** | Campo `title` del encabezado y título `# DA-NN · título` |
| **Estado** | Campo `status`: `proposed`, `accepted`, `deprecated` o `superseded` |
| **Contexto** | Sección `## Contexto` |
| **Opciones consideradas** | Sección `## Opciones consideradas` |
| **Decisión** | Sección `## Decisión` |
| **Justificación** | Sección `## Justificación` |
| **Consecuencias** | Sección `## Consecuencias` |
| **Relaciones** | Campos `replaces`, `replaced-by` y `related` del encabezado |
| **Prueba del receptor** | Campos `recipient-check`, con la fecha, y `recipient-roles`, con los roles que lo requieren y no encontraron faltas abiertas |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Título** | La decisión | Enuncia la decisión tomada y se entiende por sí solo. |
| **Estado** | La aprobación de una persona con autoridad sobre Arquitectura | Toma un valor de la lista; si es "reemplazada", referencia por identificador a la decisión que la reemplaza. |
| **Contexto** | Lo que requiere Arquitectura: RequisitoFuncional, RequisitoNoFuncional, Dominio, ModeloAmenazas, ObjetivosServicio, DecisiónArquitectura vigentes. Conversación entre los roles. | Nombra cada fuerza que condiciona la decisión y cita el artefacto del que proviene; quien no participó de la conversación comprende por qué hubo que decidir. |
| **Opciones consideradas** | Conversación entre los roles | Cada opción es viable en el contexto y se evalúa con los mismos criterios. |
| **Decisión** | Bloque Opciones consideradas; conversación entre los roles | Es una sola oración afirmativa, verificable en el sistema. |
| **Justificación** | Bloques Contexto y Opciones consideradas | Relaciona la decisión con cada fuerza del contexto. |
| **Consecuencias** | Roles que requieren el artefacto: Arquitectura, Diseño, Construcción, Seguridad, Gestión de configuración y cambios | Cada consecuencia indica a qué rol afecta; incluye las que restringen, además de las que habilitan. |
| **Relaciones** | Lo que requiere Arquitectura: DecisiónArquitectura | Cada relación usa el identificador de la decisión relacionada. |

## Reglas propias

- Una decisión por artefacto. Dos decisiones que se toman juntas son dos artefactos relacionados.
- El contenido de una decisión aceptada se conserva. Un cambio se registra en una decisión nueva, que reemplaza a la anterior.
- La decisión la propone cualquier actor que ejerce el rol Arquitectura, y adquiere autoridad cuando la aprueba una persona con autoridad sobre ese rol. El hook de autoridad del marco (`hooks/authority-rules.json`) pide confirmación a la persona para pasarla a `accepted`, `deprecated` o `superseded`, y se lo niega a los subagentes.
- La skill architecture-decision crea, lista y valida las decisiones.
- Antes de pasar a `accepted`, un actor de cada rol que lo requiere, que no lo redactó, comprueba que puede actuar con él (Knowledge Assembly, sección 6). La skill recipient-check la ejecuta; el hook de autoridad avisa cuando un artefacto pasa a `accepted` sin `recipient-check`.

## Ejemplo

> **Título:** La integración entre Facturación y Cobranzas usa mensajería asincrónica.
>
> **Estado:** Aceptada.
>
> **Contexto:** Cobranzas necesita conocer cada factura emitida (RequisitoFuncional RF-112). Facturación emite picos de diez mil facturas por hora a fin de mes, y su tiempo de respuesta a los usuarios es de dos segundos como máximo (ObjetivosServicio OS-03). Cobranzas tiene ventanas de mantenimiento semanales.
>
> **Opciones consideradas:**
>
> | Opción | Desacople ante indisponibilidad | Impacto en el tiempo de respuesta de Facturación | Complejidad operativa |
> |---|---|---|---|
> | Llamada sincrónica a una API de Cobranzas | Bajo | Alto | Baja |
> | Mensajería asincrónica con un intermediario | Alto | Bajo | Media |
>
> **Decisión:** Facturación publica un evento por cada factura emitida, y Cobranzas lo consume desde una cola.
>
> **Justificación:** La mensajería asincrónica mantiene el tiempo de respuesta de Facturación durante los picos y absorbe las ventanas de mantenimiento de Cobranzas.
>
> **Consecuencias:** Diseño define el evento en AsyncAPI. Construcción incorpora el intermediario de mensajería. Operación monitorea la profundidad de la cola. Cobranzas trabaja con consistencia eventual: una factura puede aparecer con unos segundos de demora.
>
> **Relaciones:** Se relaciona con DA-07, que adopta el intermediario de mensajería de la organización.

## Referencias

- Michael Nygard, *Documenting Architecture Decisions*, 2011: <https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions>
- *MADR — Markdown Architectural Decision Records*, que agrega el bloque de opciones consideradas: <https://adr.github.io/madr/>
