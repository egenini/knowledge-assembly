<!-- source: artifacts/IncidentLog.md | source-hash: sha256:b3c620599b9afe5fba27e479f05ebdb1e1648ae587c7ab66eed85d5c439a56c9 -->
# RegistroIncidentes

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Registro |
| **Composición** | Simple |
| **Necesidad** | Conocer lo sucedido |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Operación |
| **Roles que lo requieren** | Análisis |
| **Configuración predominante** | Narrativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: el sistema está en producción |
| **Alcance** | Evento |
| **Ciclo de vida** | Por estados: abierto, resuelto, analizado. |
| **Soporte** | Markdown con encabezado YAML, un archivo por incidente en la carpeta `incidents/` del proyecto, con el nombre `INC-NNN-título.md`; o la herramienta de gestión de incidentes de la organización, con el mismo identificador |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado durante el incidente |

## Descripción

El RegistroIncidentes relata en orden cada incidente: cómo se detectó, su impacto, lo que se hizo y cómo se resolvió. Se escribe mientras el incidente ocurre y alimenta al AnálisisIncidente cuando el impacto es significativo.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador INC-NNN, título, severidad y estado. | Descriptiva | Informativa | Encabezado | Obligatorio |
| **Detección** | Cuándo y cómo se detectó: la alerta, el reclamo o la observación. | Narrativa | Informativa | Texto con referencia al CatálogoMonitoreo | Obligatorio |
| **Impacto** | A quién afectó, qué no pudieron hacer y durante cuánto tiempo. | Descriptiva | Informativa | Texto | Obligatorio |
| **Línea de tiempo** | Lo que se observó y se hizo, en orden, con su hora. | Narrativa | Informativa | Entradas fechadas | Obligatorio |
| **Resolución** | Qué resolvió el incidente y cuándo. | Narrativa | Informativa | Texto | Condicional: el incidente está resuelto |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | CatálogoMonitoreo | La severidad sigue la escala de la organización. |
| **Detección** | CatálogoMonitoreo | Nombra la alerta por su identificador, o quién reportó y cuándo. |
| **Impacto** | ObjetivosServicio | Dice a quién afectó, qué no pudo hacer y cuánto duró; indica si consumió presupuesto de error. |
| **Línea de tiempo** | Conversación durante el incidente; GuíaOperación | Cada entrada tiene su hora y un solo hecho, y nombra el procedimiento usado. |
| **Resolución** | Línea de tiempo | Dice qué acción resolvió el incidente y cómo se verificó. |

## Reglas propias

- **Se escribe mientras ocurre.** La línea de tiempo se llena durante el incidente, no de memoria.
- **Hechos, no culpas.** Cada entrada relata lo que pasó y lo que se hizo, sin juzgar a las personas.
- **Los datos sensibles quedan fuera.** Lo que identifica a clientes o expone secretos no se copia al registro.
- **El estado se escribe en inglés.** El campo `status` del encabezado toma `open`, `resolved` o `analyzed`, en cualquier idioma del proyecto, para que las herramientas lo lean igual.

## Ejemplo

```markdown
---
id: INC-031
title: La consulta de remitos responde con errores
severity: Alta
status: resolved
---

## Detección

2026-11-03 09:12, alerta ALR-05 (tasa de errores de API-03 mayor que 5 %).

## Impacto

Los sistemas de logística de los clientes no pudieron consultar remitos durante 38 minutos; consumió el 95 % del presupuesto de error de OS-04.

## Línea de tiempo

- 09:12 Se dispara ALR-05.
- 09:20 El disco /data está al 100 %; se aplica GO-07.
- 09:50 La tasa de errores vuelve a 0 %.

## Resolución

Liberar espacio en /data con GO-07; ALR-05 se cerró a las 09:55.
```

## Referencias

- Betsy Beyer et al. (eds.), *Site Reliability Engineering*, Google, 2016, cap. 14, *Managing Incidents*.
