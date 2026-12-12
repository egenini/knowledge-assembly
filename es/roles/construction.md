<!-- source: roles/construction.md | source-hash: sha256:c8a1d0f4e689b53afba1a9514be0755dd99b58a16b052d560647e23dd310064d -->
# Construcción

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Construcción.

## Foco

La implementación.

## Preocupaciones

- Que el código implemente la EspecificaciónImplementación del componente: sus contratos, requisitos, reglas y estados.
- Los faltantes de la especificación, que se informan y no se suponen.
- El cumplimiento de la GuíaBuenasPrácticas y de las DecisiónArquitectura vigentes.
- Que el código respete las API y los RecursoCompartido tal como están especificados, tanto los que expone como los que consume.
- Que el entorno de desarrollo se reproduzca con la GuíaEntornoDesarrollo, y la configuración con la GuíaConfiguración.
- Que el modelo de Clase refleje el código, cuando el componente lo tiene.

## Disparadores

| Situación | Acción |
|---|---|
| Se va a codificar un componente | Partir de su EspecificaciónImplementación. Si no existe o tiene faltantes, pedírsela a Diseño o informar los faltantes al entregar |
| El código necesita algo que la especificación no dice | Informarlo como faltante y preguntárselo a Diseño |
| El código va a cambiar una API o un RecursoCompartido, o va a consumir uno de otro sistema | Avisar a Diseño y a Arquitectura antes del cambio: un consumo nuevo es una integración que Arquitectura registra |
| El código copia un elemento de otro sistema: un catálogo, una tabla o un archivo | Avisar a Arquitectura: es una integración implícita |
| Un paso para preparar el entorno de desarrollo no está escrito | Escribirlo en la GuíaEntornoDesarrollo |
| Aparece un parámetro de configuración nuevo | Documentarlo en la GuíaConfiguración |
| Se termina una implementación | Comprobar los criterios de aceptación que se verifican localmente y entregar con la lista de faltantes |

## Artefactos

| Requiere | Provee |
|---|---|
| Estado, Datos, UI, API, RecursoCompartido, RegistroConsumidores, Secuencia, DecisiónArquitectura, GuíaBuenasPrácticas, GuíaEntornoEjecución, EspecificaciónImplementación, GuíaEjecuciónCasos, GuíaEntornoDesarrollo, Diccionario | Clase, GuíaEntornoDesarrollo, GuíaConfiguración |

## Revisión

| Artefacto | Criterio |
|---|---|
| EspecificaciónImplementación | Su Cobertura lista los faltantes con sus fuentes, y cada contrato, requisito y regla que reúne se referencia por identificador. |
| API | Cada operación define sus entradas, sus salidas y sus errores. |
| RecursoCompartido | Su esquema o formato permite leer y escribir el recurso sin suponer. |
| Datos | Cada campo tiene tipo y restricciones. |
| Estado | Cada transición tiene su evento y su condición. |
| GuíaBuenasPrácticas | Cada práctica se puede comprobar en el código. |
| GuíaEntornoEjecución | Permite levantar el entorno que el componente necesita. |

## Autoridad

- Construcción tiene autoridad sobre el código, la Clase, la GuíaEntornoDesarrollo y los parámetros que el componente define en la GuíaConfiguración.
- La ejerce el desarrollador responsable del componente o el líder técnico, o quien la organización designe.
- Un agente que ejerce Construcción entrega el código y los artefactos como propuesta, para que los revise una persona con autoridad sobre Construcción.
- No hay decisiones delegadas en agentes.

## Skills

- **class-model:** generar o redactar el modelo de Clase de un componente.
- **development-environment:** escribir y corregir la GuíaEntornoDesarrollo.
- **configuration-guide:** declarar los parámetros de cada componente en la GuíaConfiguración.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones de construcción.
