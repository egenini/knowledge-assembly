<!-- source: artifacts/IncidentAnalysis.md | source-hash: sha256:5813c0907a034af9dabe16fa8f6b07a13450503397d5ef59f5432db477f51c2c -->
# AnálisisIncidente

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Explicación |
| **Composición** | Simple |
| **Necesidad** | Entender |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Operación |
| **Roles que lo requieren** | Análisis |
| **Configuración predominante** | Argumentativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: incidentes con impacto significativo |
| **Alcance** | Evento |
| **Ciclo de vida** | Por estados: en análisis, cerrado. Sus acciones vuelven a Análisis como requisitos. |
| **Soporte** | Markdown con encabezado YAML, un archivo por análisis en la carpeta `incidents/` del proyecto, con el nombre `AI-NNN-título.md`, junto al RegistroIncidentes que analiza |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

El AnálisisIncidente, conocido como *postmortem*, explica por qué ocurrió un incidente y qué se cambia para evitarlo, con el enfoque sin culpables de *Site Reliability Engineering*. Sus acciones vuelven a los roles que proveen los artefactos afectados: a Análisis como requisitos, a Operación como procedimientos y alertas, y a los demás roles como mejoras de sus artefactos.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Resumen** | Qué pasó, su impacto y su causa, en un párrafo. | Expositiva | Informativa | Texto | Obligatorio |
| **Línea de tiempo** | Los hechos del incidente, tomados del RegistroIncidentes. | Narrativa | Informativa | Línea de tiempo | Obligatorio |
| **Causas** | La cadena de causas que llevó al incidente y las condiciones que lo permitieron. | Argumentativa | Informativa | Texto; cinco porqués; diagrama de causas | Obligatorio |
| **Lo que funcionó y lo que no** | Lo que ayudó a detectar y resolver, y lo que lo dificultó. | Expositiva | Informativa | Lista | Obligatorio |
| **Acciones** | Cada acción con el artefacto o el sistema que cambia, el rol que la realiza y su estado. | Descriptiva | Apelativa | Tabla | Obligatorio |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Resumen** | RegistroIncidentes | Quien no estuvo en el incidente entiende qué pasó, su impacto y su causa. |
| **Línea de tiempo** | RegistroIncidentes | Coincide con el RegistroIncidentes. |
| **Causas** | RegistroIncidentes; Despliegue (modelo); GuíaOperación | Cada causa se apoya en un hecho de la línea de tiempo, y la cadena llega a condiciones que se pueden cambiar; ninguna causa es una persona. |
| **Lo que funcionó y lo que no** | Conversación con quienes participaron | Cada punto nombra un hecho concreto. |
| **Acciones** | Bloque Causas | Cada causa tiene al menos una acción, y cada acción nombra su artefacto o sistema, su rol y su estado. |

## Reglas propias

- **Sin culpables.** El análisis busca condiciones que cambiar, no personas que señalar.
- **Cada acción llega a su rol.** Las que cambian el comportamiento del sistema van a Análisis como requisitos; las de procedimientos y alertas, a Operación; las de otros artefactos, al rol que los provee.
- **Se cierra cuando sus acciones tienen dueño.** El análisis pasa a cerrado cuando cada acción tiene rol y estado.
- **El estado se escribe en inglés.** El campo `status` del encabezado toma `in-analysis` o `closed`, en cualquier idioma del proyecto, para que las herramientas lo lean igual.

## Ejemplo

```markdown
---
id: AI-012
title: Análisis de INC-031, errores en la consulta de remitos
incident: INC-031
status: closed
---

## Resumen

Durante 38 minutos la API de remitos respondió con errores porque el disco /data se llenó con logs sin rotar.

## Línea de tiempo

- 2026-11-03 09:12 Se dispara ALR-05: tasa de errores de API-03 mayor al 5 % (INC-031).
- 09:20 El disco /data está al 100 %; se aplica GO-07.
- 09:50 La tasa de errores vuelve al 0 %.
- 09:55 Se cierra ALR-05.

## Causas

1. El disco se llenó con logs (línea de tiempo, 09:20).
2. La rotación de logs no estaba configurada en el nodo app.
3. La GuíaEntornoEjecución no incluía la rotación.

## Lo que funcionó y lo que no

- Funcionó: ALR-05 detectó los errores 8 minutos después de que empezaron, antes de que algún cliente los reportara.
- Funcionó: GO-07 tenía los pasos para liberar espacio en /data, y aplicarlo llevó 30 minutos.
- No funcionó: ninguna alerta avisó que el disco se estaba llenando; el problema apareció recién cuando la API ya fallaba.
- No funcionó: la GuíaEntornoEjecución no mencionaba la rotación de logs, por eso el nodo app se instaló sin ella.

## Acciones

| Acción | Cambia | Rol | Estado |
|---|---|---|---|
| Configurar la rotación de logs | GuíaEntornoEjecución | Despliegue | Hecha |
| Alerta al 85 % del disco | CatálogoMonitoreo, ALR-12 | Operación | Hecha |
```

## Referencias

- Betsy Beyer et al. (eds.), *Site Reliability Engineering*, Google, 2016, cap. 15, *Postmortem Culture: Learning from Failure*.
