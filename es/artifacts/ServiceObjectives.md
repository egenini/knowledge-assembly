<!-- source: artifacts/ServiceObjectives.md | source-hash: sha256:6fc2a492050d5dc4b8433bc09e92608ad813421aff4ff5cf02814b4448b27d6a -->
# ObjetivosServicio

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar; conocer los límites |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Operación |
| **Roles que lo requieren** | Arquitectura, QA |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Obligativa |
| **Obligatoriedad** | Condicional: hay niveles de servicio comprometidos |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Cambia por un nuevo acuerdo. |
| **Soporte** | Markdown, un archivo `docs/service-objectives.md` en el repositorio del sistema, con una fila por objetivo; en formato OpenSLO cuando la herramienta de monitoreo lo admite |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

Los ObjetivosServicio establecen los niveles de servicio comprometidos: los indicadores (SLI), los objetivos internos (SLO) y los acuerdos con clientes (SLA), sobre disponibilidad, tiempo de respuesta y tiempo de recuperación. Arquitectura los usa para decidir la estructura, QA para medirlos y Operación para observarlos.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Objetivos** | Cada objetivo con su identificador OS-NN, su indicador, su meta, su ventana de medición y su presupuesto de error. | Descriptiva | Obligativa | Tabla | Obligatorio |
| **Acuerdos** | Los acuerdos con clientes que se apoyan en los objetivos, con su consecuencia si no se cumplen. | Descriptiva | Obligativa | Tabla | Condicional: hay acuerdos con clientes |
| **Política de presupuesto de error** | Lo que se hace cuando se agota el presupuesto de error. | Descriptiva | Apelativa | Lista | Opcional |

## Correspondencia con formatos

| Bloque | Markdown | OpenSLO |
|---|---|---|
| **Objetivos** | Sección `## Objetivos` | `SLO` con su `SLI`, `objectives` y `timeWindow` |
| **Acuerdos** | Sección `## Acuerdos` | Documentación asociada |
| **Política de presupuesto de error** | Sección `## Política de presupuesto de error` | `AlertPolicy` |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Objetivos** | RequisitoNoFuncional; CatálogoMonitoreo; conversación con Arquitectura y QA | Cada objetivo tiene un indicador que el CatálogoMonitoreo mide, una meta, una ventana y es alcanzable según Arquitectura. |
| **Acuerdos** | Conversación con quien la organización designa para el compromiso | Cada acuerdo nombra el objetivo en que se apoya y su consecuencia. |
| **Política de presupuesto de error** | Conversación con la organización | Dice qué se hace y quién decide cuando se agota el presupuesto. |

## Reglas propias

- **Un objetivo sin indicador medido no es un objetivo.** Cada objetivo tiene su métrica en el CatálogoMonitoreo.
- **El acuerdo es más laxo que el objetivo.** El SLA con el cliente deja margen sobre el SLO interno.
- **Comprometer un nivel de servicio es una decisión de una persona.** Operación propone; un acuerdo con un cliente lo acepta además quien la organización designe.

## Ejemplo

```markdown
## Objetivos

| Id | Indicador | Meta | Ventana | Presupuesto de error |
|---|---|---|---|---|
| OS-03 | Consultas de API-03 respondidas en menos de 300 ms | 99 % | 28 días | 1 % |
| OS-04 | Disponibilidad de API-03 | 99,9 % | 28 días | 40 min |

## Acuerdos

| Acuerdo | Se apoya en | Meta | Consecuencia |
|---|---|---|---|
| SLA logística de clientes | OS-04 | 99,5 % mensual | Bonificación del 5 % |
```

## Referencias

- Betsy Beyer et al. (eds.), *Site Reliability Engineering*, Google, 2016, cap. 4, *Service Level Objectives*.
- *OpenSLO*: <https://openslo.com/>
