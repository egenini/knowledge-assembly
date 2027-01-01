<!-- source: artifacts/TestExecutionGuide.md | source-hash: sha256:7dbde9803882306fa816ba08df2117de54cfe01930d19a2c0d7158b919384b09 -->
# GuíaEjecuciónCasos

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaPráctica |
| **Composición** | Simple |
| **Necesidad** | Resolver una tarea; verificar el resultado |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | QA |
| **Roles que lo requieren** | Construcción |
| **Configuración predominante** | Instructivo |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Por omisión: todo cambio que modifica un comportamiento tiene al menos un caso ejecutable |
| **Alcance** | Unidad de trabajo |
| **Ciclo de vida** | Se integra a los casos de regresión del sistema al entregarse. |
| **Soporte** | Pruebas ejecutables en el repositorio del sistema; Markdown con encabezado YAML para las pruebas manuales, un archivo por conjunto de casos en la carpeta `test-cases/`, con el nombre `GEC-NN-título.md` |
| **Estructura** | Definida por la ficha; en las pruebas ejecutables, por el formato de la herramienta |
| **Origen** | Redactado; los casos ejecutables se generan o se escriben en la herramienta de pruebas del proyecto |

## Descripción

La GuíaEjecuciónCasos establece cómo se verifica el sistema: qué casos prueban cada requisito, cada regla y cada contrato, cómo se preparan y cómo se ejecutan. Para un agente, acompaña cada tarea con los criterios que permiten comprobar su resultado. Los casos automatizables son pruebas ejecutables; la guía en texto cubre las pruebas manuales y explica cómo correr las automáticas.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador GEC-NN y lo que verifica el conjunto de casos. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Cobertura** | Los requisitos, las reglas y los contratos que cubren los casos, por identificador. | Descriptiva | Informativa | Tabla de trazabilidad | Obligatorio |
| **Preparación** | El entorno, los datos de prueba y los accesos que necesita la ejecución. | Instructivo | Apelativa | Lista; script ejecutable | Obligatorio |
| **Casos** | Cada caso con su objetivo, sus pasos o su escenario y su resultado esperado. | Instructivo | Apelativa | Escenarios Gherkin; pruebas ejecutables; texto paso a paso para las manuales | Obligatorio |
| **Ejecución** | Cómo se corren los casos y dónde queda el resultado. | Instructivo | Apelativa | Comandos | Obligatorio |
| **Evidencia** | Qué se conserva de cada ejecución para demostrar el resultado. | Descriptiva | Apelativa | Lista | Condicional: la entrega requiere evidencia |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | EspecificaciónImplementación; RequisitoFuncional | Dice qué parte del sistema verifica. |
| **Cobertura** | RequisitoFuncional; RequisitoNoFuncional; LógicaDecisión; API; RecursoCompartido | Cada criterio de aceptación, cada combinación de condiciones de la LógicaDecisión y cada operación del contrato tiene al menos un caso, o figura como no cubierto. |
| **Preparación** | GuíaDeUso; EspecificaciónImplementación | Quien ejecuta prepara todo antes del primer caso sin preguntar, y los datos de prueba no son datos reales sensibles. |
| **Casos** | RequisitoFuncional; LógicaDecisión; API; ModeloAmenazas; ObjetivosServicio | Cada caso tiene un resultado esperado observable, y los casos cubren los errores y los bordes de cada condición. |
| **Ejecución** | EspecificaciónImplementación | Los comandos se copian y se ejecutan tal cual. |
| **Evidencia** | Conversación con quien acepta la entrega | La evidencia muestra qué casos pasaron y cuáles no, con la versión probada. |

## Reglas propias

- **Lo automatizable se automatiza.** Un caso que se puede ejecutar como prueba automática vive en la herramienta de pruebas del proyecto; la guía lo referencia.
- **Cada caso traza a lo que verifica.** Cada caso nombra el requisito, la regla o la operación que verifica, por identificador.
- **La cobertura nombra cada elemento.** Cada fila del bloque Cobertura nombra el identificador y el elemento que cubre: el título del criterio de aceptación, el número de la regla de la tabla de decisión ("regla 2") o la operación del contrato por su operationId. Así un script puede contar los elementos sin caso, como hace el comando check de artifact-index.
- **Un agente revisa lo que el conteo no ve.** Si cada caso verifica de verdad lo que nombra lo revisa un agente en el rol QA, que escribe el resultado como última línea del bloque Cobertura: `Revisión de la cobertura: AAAA-MM-DD, rol; faltas encontradas, o ninguna`.
- **Un defecto deja su caso.** Cada defecto encontrado agrega el caso que lo detecta.
- **El resultado lo informa la ejecución.** Un agente informa el resultado de los casos que ejecutó, con su evidencia, y dice cuáles no ejecutó.
- **El veredicto es de una persona.** El veredicto de una entrega lo da una persona con autoridad sobre QA.

## Ejemplo

```markdown
---
id: GEC-05
title: Consulta de remitos
covers: [RF-112, LD-04, API-03]
---

## Cobertura

| Verifica | Casos |
|---|---|
| RF-112, remito del cliente | C1 |
| RF-112, remito de otro cliente | C2 |
| LD-04, regla 1 | C1 |
| LD-04, regla 2 | C2 |
| API-03, getNote | C1, C2 |
| RNF-007 | C3 |

Revisión de la cobertura: 2026-12-14, QA; ninguna.

## Preparación

- Base de prueba cargada con `scripts/seed-remitos.sql` (clientes C-01 y C-02).
- Token de prueba del cliente C-01, de la bóveda del entorno de prueba.

## Casos

- C1 y C2: escenarios de RF-112, automatizados en `tests/remitos.feature`.
- C3: prueba de carga `tests/load/remitos.js`, 50 consultas por segundo durante 5 minutos; resultado esperado: percentil 95 menor que 300 ms.

## Ejecución

`npm test -- remitos` y `k6 run tests/load/remitos.js`.

## Evidencia

El informe de la ejecución, con la versión probada y el resultado de cada caso.
```

## Referencias

- ISO/IEC/IEEE 29119-3:2021, *Software and systems engineering — Software testing — Part 3: Test documentation*.
- Cucumber, *Gherkin Reference*: <https://cucumber.io/docs/gherkin/reference/>
