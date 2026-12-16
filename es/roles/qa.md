<!-- source: roles/qa.md | source-hash: sha256:5ceea2da8e09dd2681d45e40bd70fb893c5fcd678ee81205ac413b32d89d9548 -->
# QA

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

QA.

## Foco

El aseguramiento de la calidad: que el sistema cumpla lo especificado.

## Preocupaciones

- Cada RequisitoFuncional tiene casos que verifican sus criterios de aceptación, y cada RequisitoNoFuncional una forma de medirlo.
- La cobertura: qué requisitos, reglas de la LógicaDecisión y contratos tienen casos, y cuáles no, y si cada caso verifica de verdad lo que nombra.
- Los contratos (API, RecursoCompartido): se verifican, y un cambio se prueba contra lo que usan los consumidores del RegistroConsumidores.
- Los ObjetivosServicio, que se miden antes de comprometerse.
- Los controles del ModeloAmenazas, que se verifican.
- Que la GuíaDeUso coincida con el sistema.
- Cada tarea delegada en un agente tiene los criterios que permiten comprobar su resultado; cada tarea de construcción tiene casos de aceptación escritos antes del código, que son su criterio de terminada.

## Disparadores

| Situación | Acción |
|---|---|
| Se acepta un requisito nuevo o modificado | Redactar o actualizar sus casos en la GuíaEjecuciónCasos |
| Un requisito no tiene un criterio de aceptación verificable | Devolverlo a Análisis con el criterio que falta |
| Se va a entregar un cambio | Ejecutar los casos que lo cubren, informar el resultado con su evidencia y validar con Análisis que resuelve la necesidad |
| Cambia una API o un RecursoCompartido | Probar el cambio contra lo que usan sus consumidores, según el RegistroConsumidores |
| Cambia una LógicaDecisión | Cubrir cada combinación de condiciones que cambió |
| Se encuentra un defecto | Registrarlo con los pasos para reproducirlo y agregar el caso que lo detecta |
| Se van a comprometer unos ObjetivosServicio | Comprobar que exista una forma de medirlos |
| Se va a construir un componente | Escribir sus casos de aceptación antes del código; las tareas de construcción los nombran como su criterio de terminada ([Artefactos del desarrollo de software](../domains/software-development.md), sección 3, Cómo se construye un componente) |
| Se termina una tarea de construcción | Ejecutar los casos que nombra y registrar el resultado con su evidencia en el Registro de la tarea |
| Se delega en un agente una tarea de codificación | Acompañarla con los criterios que permiten comprobar su resultado |
| Empieza el trabajo en el rol: una sesión o una tarea | Consultar las tareas listas y las señales abiertas del rol, con las skills task-map y signal-log, las más antiguas primero |
| Se encuentra un problema en un artefacto que provee otro rol, y no se resuelve en el momento | Registrar una señal para el rol que lo provee; cuando la tarea no puede seguir, detenerla con la señal como lo que la destraba. No cambiar el artefacto del otro rol |

## Artefactos

| Requiere | Provee |
|---|---|
| RequisitoFuncional, RequisitoNoFuncional, LógicaDecisión, GuíaDeUso, API, RecursoCompartido, RegistroConsumidores, ObjetivosServicio, ModeloAmenazas, EspecificaciónImplementación, Diccionario | GuíaEjecuciónCasos |

## Revisión

| Artefacto | Criterio |
|---|---|
| RequisitoFuncional | Cada criterio de aceptación es verificable. |
| RequisitoNoFuncional | Cada requisito tiene una medida y un umbral. |
| LógicaDecisión | Cada combinación de condiciones tiene un resultado que se puede probar. |
| API | Cada operación define sus errores y sus casos límite. |
| ObjetivosServicio | Cada objetivo tiene una forma de medirlo. |
| ModeloAmenazas | Cada control tiene una forma de verificarlo. |
| EspecificaciónImplementación | Su verificación nombra los casos que la comprueban. |
| GuíaDeUso | Coincide con el comportamiento del sistema. |

## Autoridad

- QA tiene autoridad sobre la GuíaEjecuciónCasos y sobre el veredicto de verificación de cada entrega.
- La ejerce el responsable de QA, o quien la organización designe.
- Un agente que ejerce QA entrega los casos como propuesta y los resultados de la ejecución con su evidencia. Una persona con autoridad sobre QA da el veredicto sobre una entrega.
- No hay decisiones delegadas en agentes.

## Skills

- **test-cases:** redactar los casos, ejecutarlos e informar el resultado con su evidencia.
- **consumer-registry:** consultar qué usan los consumidores de una API o un RecursoCompartido que cambia.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **question-map:** abrir, retomar y decidir las cuestiones sobre la calidad.
- **signal-log:** registrar una señal para otro rol, y consultar y resolver las señales dirigidas a este rol.
