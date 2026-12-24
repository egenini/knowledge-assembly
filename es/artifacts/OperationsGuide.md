<!-- source: artifacts/OperationsGuide.md | source-hash: sha256:219fca5d199588d71e29638435c6bf9758a24e17530350123537d32870cba3e9 -->
# GuíaOperación

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaPráctica |
| **Composición** | Simple |
| **Necesidad** | Resolver una tarea |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Operación |
| **Roles que lo requieren** | Operación |
| **Configuración predominante** | Instructivo |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Condicional: el sistema está en producción |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo |
| **Soporte** | Markdown con encabezado YAML, un archivo por procedimiento en la carpeta `runbooks/` del proyecto, con el nombre `GO-NN-acción.md`; dentro, texto paso a paso, diagrama de actividades con condiciones o script ejecutable |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

La GuíaOperación, conocida como *runbook*, reúne los procedimientos para operar el sistema: arrancarlo y detenerlo, responder a cada alerta, recuperarlo de una falla y realizar las tareas periódicas, como limpiar logs y temporales, renovar certificados SSL y realizar backups. Cada procedimiento es una unidad que se usa por separado, y cada uno se compone de los bloques siguientes.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Título** | La acción que resuelve el procedimiento, expresada como pregunta o como descripción breve. | Instructivo | Apelativa | TítuloTexto | Obligatorio |
| **Disparador** | La situación que lleva a usar el procedimiento: la alerta del CatálogoMonitoreo, el síntoma o la tarea periódica. | Descriptiva | Informativa | Texto con referencia al CatálogoMonitoreo | Obligatorio |
| **Requisitos previos** | Accesos, permisos y herramientas necesarios, con su versión, y el estado en que debe estar el entorno, como el espacio libre. | Descriptiva | Informativa | Lista | Obligatorio |
| **Riesgo y autorización** | Qué interrumpe o pierde el procedimiento, cuánto tarda y quién lo autoriza. | Descriptiva | Informativa | Texto o tabla | Condicional: el procedimiento interrumpe el servicio, pierde datos o necesita autorización |
| **Procedimiento** | Los pasos para resolver la situación. | Instructivo | Apelativa | Texto paso a paso; diagrama de actividades o BPMN con condiciones, ciclos o varios actores | Obligatorio |
| **Decisión de escalamiento** | A quién se escala según las condiciones de la situación, y cómo ubicarlo. | Descriptiva | Declarativa | Tabla de decisión DMN; texto con pocas condiciones | Condicional: el escalamiento depende de condiciones |
| **Proceso de escalamiento** | Cómo circula la situación entre los actores que intervienen. | Narrativa | Informativa | BPMN | Condicional: intervienen varios actores |
| **Verificación** | Cómo comprobar que el procedimiento resolvió la situación. | Instructivo | Apelativa | Texto paso a paso; script ejecutable | Obligatorio |
| **Reversión** | Los pasos para deshacer el procedimiento. | Instructivo | Apelativa | Texto paso a paso; script ejecutable | Condicional: el procedimiento modifica el sistema |
| **Ejemplo** | Un caso real de aplicación del procedimiento, con sus valores concretos. | La del procedimiento | Informativa | Texto con los comandos y sus resultados | Condicional: trabajan agentes |
| **Artefactos relacionados** | Referencias a la GuíaConfiguración, el CatálogoMonitoreo, el RegistroIncidentes y los procedimientos que se usan en lugar de este o después. | Descriptiva | Informativa | Lista de enlaces | Opcional |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Título** | Bloque Disparador | Quien busca qué hacer ante una situación encuentra el procedimiento por su título. |
| **Disparador** | CatálogoMonitoreo | Nombra la alerta por su identificador en el CatálogoMonitoreo, el síntoma observable o la periodicidad de la tarea. |
| **Requisitos previos** | Despliegue (modelo); GuíaConfiguración | Quien ejecuta tiene todos los accesos, permisos y herramientas antes del primer paso. |
| **Riesgo y autorización** | ObjetivosServicio; ejecuciones reales del procedimiento; conversación con la organización | Quien autoriza sabe qué se pierde, qué se interrumpe y por cuánto tiempo, y quien ejecuta sabe a quién pedir la autorización y antes de qué paso. |
| **Procedimiento** | Despliegue (modelo); GuíaConfiguración; conversación con Construcción y Despliegue | Cada paso es una acción con su comando o su pantalla y su resultado esperado; quien no conoce el sistema lo ejecuta sin preguntar. |
| **Decisión de escalamiento** | RequisitoNoFuncional; conversación con la organización | Cada combinación de condiciones tiene a quién escalar, con su canal y su horario. |
| **Proceso de escalamiento** | Conversación con la organización | Cada actor sabe qué recibe, qué hace y a quién entrega. |
| **Verificación** | CatálogoMonitoreo; RequisitoNoFuncional | Dice qué observar y qué valor confirma que la situación se resolvió. |
| **Reversión** | Bloque Procedimiento | Devuelve el sistema al estado anterior al procedimiento. |
| **Ejemplo** | Ejecuciones reales del procedimiento | Muestra los comandos con sus valores y sus resultados, sin secretos. |
| **Artefactos relacionados** | GuíaConfiguración; CatálogoMonitoreo | Cada referencia usa el identificador del artefacto. |

## Reglas propias

- **Un procedimiento por situación.** Cada procedimiento vive en su propio archivo dentro de `runbooks/`, con el nombre `GO-NN-acción.md`. El identificador es único en el proyecto.
- **Cada alerta tiene su procedimiento.** Cada alerta del CatálogoMonitoreo nombra su procedimiento, y cada procedimiento que responde a una alerta nombra la alerta.
- **Los secretos quedan fuera.** Un paso que necesita una credencial dice dónde se obtiene.
- **Los comandos se copian y se ejecutan tal cual.** Los valores que cambian en cada ejecución se marcan como parámetros.
- **El procedimiento se corrige con cada uso que no alcanzó.** Cuando un incidente muestra que un procedimiento faltaba o no alcanzó, el AnálisisIncidente deja la acción de escribirlo o corregirlo.
- **Lo que se repite se automatiza.** Un procedimiento que se ejecuta con frecuencia pasa a un script, y la guía lo invoca.
- **Un agente ejecuta sobre producción solo con autorización.** Un agente que sigue un procedimiento sobre un entorno productivo lo hace con la autorización explícita de una persona con autoridad sobre Operación.

## Ejemplo

```markdown
---
id: GO-07
title: El disco de datos del servidor de aplicaciones supera el 85 %
trigger: ALR-12
---

## Disparador

Alerta ALR-12 del CatálogoMonitoreo: uso del disco /data por encima del 85 % durante 10 minutos.

## Requisitos previos

- Acceso SSH al servidor de aplicaciones con el usuario de operación.
- Permiso de escritura en /data/logs.

## Procedimiento

1. Ver el uso por carpeta: `du -sh /data/* | sort -h`. Resultado esperado: /data/logs es la carpeta más grande.
2. Comprimir los logs de más de 7 días: `find /data/logs -name '*.log' -mtime +7 -exec gzip {} \;`.
3. Borrar los logs comprimidos de más de 30 días: `find /data/logs -name '*.gz' -mtime +30 -delete`.

## Decisión de escalamiento

| Uso después del paso 3 | Escalar a |
|---|---|
| Menor que 85 % | Nadie |
| 85 % o más | Responsable de la plataforma |

## Verificación

`df -h /data` muestra un uso menor que 85 %, y la alerta ALR-12 se cierra sola en 10 minutos.

## Ejemplo

El 2026-11-03, `du` mostró /data/logs con 41 GB; después del paso 3, `df -h /data` mostró un uso del 62 %.

## Artefactos relacionados

- CatálogoMonitoreo: ALR-12.
- GuíaConfiguración: GC-02, retención de logs.
```

## Referencias

- Betsy Beyer, Chris Jones, Jennifer Petoff y Niall Richard Murphy (eds.), *Site Reliability Engineering*, Google, 2016: <https://sre.google/books/>
- Axelos, *ITIL 4*.
