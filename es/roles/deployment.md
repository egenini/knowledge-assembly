<!-- source: roles/deployment.md | source-hash: sha256:49a2110fb0fc6b4a8b47da2cd381766ef045be5cea91f9590514e66f082801b1 -->
# Despliegue

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Despliegue.

## Foco

La puesta en funcionamiento del sistema.

## Preocupaciones

- Que cada entorno se pueda crear y recrear a partir de la GuíaEntornoEjecución y la GuíaConfiguración.
- Que lo desplegado coincida con el Despliegue (modelo): nodos, entornos y dependencias.
- La configuración de cada entorno: qué cambia entre entornos y dónde vive cada valor. Los secretos viven fuera del código y de los artefactos.
- Que cada despliegue sepa qué versión instala y qué cambia, según el RegistroCambios.
- La vuelta atrás: cómo se revierte cada despliegue.
- Los pasos manuales, que están escritos o automatizados.

## Disparadores

| Situación | Acción |
|---|---|
| Se va a desplegar una versión | Revisar su entrada en el RegistroCambios, los cambios de configuración que trae y cómo se revierte |
| Un despliegue necesita un paso que no está escrito | Escribirlo en la GuíaEntornoEjecución o en la GuíaConfiguración |
| Aparece un parámetro de configuración o un entorno nuevo | Actualizar la GuíaConfiguración, con el valor en cada entorno o dónde se obtiene |
| Lo desplegado difiere del Despliegue (modelo) | Informarlo a Arquitectura para corregir el modelo o el despliegue |
| Un despliegue falla | Revertirlo según lo previsto e informar a Operación |
| Cambia el Despliegue (modelo) | Actualizar la GuíaEntornoEjecución y la GuíaConfiguración |
| Empieza el trabajo en el rol: una sesión o una tarea | Consultar las tareas listas y las señales abiertas del rol, con las skills task-map y signal-log, las más antiguas primero |
| Se encuentra un problema en un artefacto que provee otro rol, y no se resuelve en el momento | Registrar una señal para el rol que lo provee; cuando la tarea no puede seguir, detenerla con la señal como lo que la destraba. No cambiar el artefacto del otro rol |

## Artefactos

| Requiere | Provee |
|---|---|
| Despliegue (modelo), GuíaConfiguración, RegistroCambios, Diccionario | GuíaConfiguración, GuíaEntornoEjecución |

## Revisión

| Artefacto | Criterio |
|---|---|
| Despliegue (modelo) | Cada nodo y cada entorno tiene lo necesario para crearlo. |
| GuíaConfiguración | Cada parámetro dice su valor en cada entorno o dónde se obtiene, y ningún secreto figura en ella. |
| RegistroCambios | Cada versión dice qué cambios de configuración o de entorno trae. |

## Autoridad

- Despliegue tiene autoridad sobre la GuíaEntornoEjecución y sobre los valores de cada entorno en la GuíaConfiguración. Los parámetros que define cada componente son de Construcción.
- La ejerce el responsable de despliegue o de la plataforma, o quien la organización designe.
- Un agente que ejerce Despliegue entrega las guías como propuesta y despliega en un entorno productivo solo con la autorización explícita de una persona con autoridad sobre Despliegue.
- No hay decisiones delegadas en agentes.

## Skills

- **runtime-environment:** escribir y corregir la GuíaEntornoEjecución.
- **configuration-guide:** fijar los valores de cada entorno en la GuíaConfiguración.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones de despliegue.
- **signal-log:** registrar una señal para otro rol, y consultar y resolver las señales dirigidas a este rol.
