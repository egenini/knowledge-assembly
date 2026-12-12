<!-- source: artifacts/MonitoringCatalog.md | source-hash: sha256:464c37cf1436657255f0dc7638f000caed6ad018ab0ec002962efacdd67f1db8 -->
# CatálogoMonitoreo

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Operación |
| **Roles que lo requieren** | Operación |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: el sistema está en producción |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | Markdown, un archivo `docs/monitoring-catalog.md` en el repositorio del sistema, con una tabla de métricas, una de registros y una de alertas; las reglas de alerta como código cuando la herramienta de monitoreo lo admite |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado; las reglas de alerta pueden generarse desde la configuración de la herramienta de monitoreo |

## Descripción

El CatálogoMonitoreo describe qué se observa del sistema: las métricas, los registros y las alertas, con su significado y sus umbrales. Cada alerta remite al procedimiento de la GuíaOperación que la atiende, y cada ObjetivosServicio tiene las métricas que lo miden.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Métricas** | Cada métrica con su nombre, su significado, su unidad, su origen y el objetivo que mide. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Registros** | Los registros que emite el sistema, sus campos principales y dónde se consultan. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Alertas** | Cada alerta con su identificador ALR-NN, su condición, su umbral, su severidad, a quién avisa y su procedimiento en la GuíaOperación. | Descriptiva | Informativa | Tabla | Obligatorio |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Métricas** | RequisitoNoFuncional; Despliegue (modelo) | Cada ObjetivosServicio y cada RequisitoNoFuncional con medida observable tiene su métrica, con su unidad y su origen. |
| **Registros** | Despliegue (modelo); GuíaConfiguración | Quien investiga una falla sabe dónde buscar sin preguntar. |
| **Alertas** | RequisitoNoFuncional; GuíaOperación | Cada alerta tiene condición, umbral, severidad y procedimiento; ninguna alerta avisa por algo que no requiere acción. |

## Reglas propias

- **Cada alerta pide una acción.** Una alerta sin acción posible es ruido y se elimina o pasa a ser una métrica de consulta.
- **Cada alerta tiene su procedimiento.** Y cada procedimiento que responde a una alerta la nombra.
- **Lo que mide un objetivo de servicio se observa.** Cada ObjetivosServicio tiene sus métricas en el catálogo.

## Ejemplo

```markdown
## Métricas

| Métrica | Significado | Unidad | Origen | Mide |
|---|---|---|---|---|
| remitos_latency_p95 | Percentil 95 del tiempo de respuesta de API-03 | ms | remitos-api | RNF-007, OS-03 |

## Alertas

| Id | Condición | Umbral | Severidad | Avisa a | Procedimiento |
|---|---|---|---|---|---|
| ALR-12 | Uso del disco /data | > 85 % durante 10 min | Advertencia | Guardia de operación | GO-07 |
```

## Referencias

- Betsy Beyer et al. (eds.), *Site Reliability Engineering*, Google, 2016, cap. 6, *Monitoring Distributed Systems*: <https://sre.google/books/>
