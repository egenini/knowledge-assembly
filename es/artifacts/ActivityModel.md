<!-- source: artifacts/ActivityModel.md | source-hash: sha256:3c2857a838d843ad820bed967914f74a1aec6717f75cdb5a9a8a0f4338cb9b6c -->
# Actividades

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Análisis |
| **Roles que lo requieren** | Diseño |
| **Configuración predominante** | Narrativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: procesos con varios pasos o actores |
| **Alcance** | Unidad de trabajo |
| **Ciclo de vida** | Se integra a la GuíaReferencia al entregarse. |
| **Soporte** | La herramienta de modelado de la organización, con el identificador del modelo; sin ella, Markdown con encabezado YAML y diagrama Mermaid, un archivo por modelo en la carpeta `models/` del proyecto, con el nombre `ACT-NN-título.md` |
| **Estructura** | Definida por la ficha; en la herramienta, por su notación |
| **Origen** | Redactado |

## Descripción

El modelo de Actividades describe un proceso del negocio o un caso de uso: los pasos, quién los realiza, las decisiones que cambian el camino y lo que se produce. Se expresa como diagrama de actividades de UML o como proceso BPMN.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador ACT-NN, título y alcance del modelo. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Diagrama** | Los pasos, los carriles de cada actor, las decisiones, las bifurcaciones, los eventos de inicio, intermedios y de fin con sus plazos, los caminos de error y los mensajes que se intercambian con participantes externos. | Narrativa | Informativa | Diagrama de actividades o BPMN | Obligatorio |
| **Pasos** | Cada paso con su actor, su entrada, su resultado y el requisito que lo pide. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Decisiones** | Cada decisión del diagrama, con la LógicaDecisión que la resuelve. | Descriptiva | Informativa | Lista de referencias | Condicional: el proceso tiene decisiones |
| **Relaciones** | Los artefactos de los que sale el modelo y los que lo usan, por identificador. | Descriptiva | Informativa | Lista de referencias | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | Herramienta de modelado | Archivo BPMN |
|---|---|---|---|
| **Identificación** | Campos `id`, `title` y `scope` | Nombre y identificador del diagrama o del paquete | `id`, `name` y `documentation` del `process`; el identificador, en el CatálogoArtefactos |
| **Diagrama** | Bloque `mermaid` con `flowchart` | Diagrama de actividades de UML o proceso BPMN | `participant`, `lane`, tareas, compuertas, eventos (`timerEventDefinition`, `errorEventDefinition`), `sequenceFlow` y `messageFlow` |
| **Pasos** | Sección `## Pasos` | Propiedades de cada actividad o tarea | Cada tarea con su `lane`, su clase (la hace una persona, un servicio o una regla), sus asociaciones de datos y su `documentation` |
| **Decisiones** | Sección `## Decisiones` | Compuertas, con referencia a la decisión DMN | Compuertas exclusivas e inclusivas, y `businessRuleTask`, con la LógicaDecisión a la que remiten |
| **Relaciones** | Campo `related` | Relaciones de trazabilidad del modelo | `documentation` del `process` |

Una regla escrita dentro de un archivo BPMN (una `conditionExpression`, una `documentation` o una anotación) corresponde a una LógicaDecisión: se lleva ahí, y la compuerta remite a ella. El dibujo (`BPMNDiagram`) es propio del formato.

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Diagrama | El título y el alcance dicen qué parte del sistema modela. |
| **Diagrama** | RequisitoFuncional; conversación con quien tiene la necesidad | El proceso tiene un inicio y al menos un fin, cada camino llega a un fin, cada actor tiene su carril, y cada espera tiene su plazo o dice que no lo tiene. |
| **Pasos** | RequisitoFuncional | Cada paso tiene un actor y un resultado, y responde a un requisito. |
| **Decisiones** | LógicaDecisión | Cada decisión que depende de condiciones remite a una LógicaDecisión. |
| **Relaciones** | Artefactos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **Un proceso, un modelo.** Un subproceso que se repite en varios procesos es un modelo aparte, referenciado.
- **Lo que hace el negocio, no la pantalla.** Los pasos describen lo que se hace, no cómo se ve en la interfaz.
- **La herramienta manda cuando existe.** Cuando la organización modela en una herramienta, el modelo vive en ella y el texto sigue sus identificadores; sin herramienta, el diagrama va en Mermaid dentro del archivo.
- **Los términos son los del Diccionario.** Cada elemento que nombra un concepto del negocio usa su término.

## Ejemplo

~~~markdown
---
id: ACT-02
title: Conciliación de entregas del cliente
scope: Desde la recepción de la mercadería hasta el reclamo
related: [RF-112, LD-04]
---

```mermaid
flowchart TD
  A([Recibe mercadería]) --> B[Consulta el remito]
  B --> C{¿Coincide?}
  C -- Sí --> D([Conciliada])
  C -- No --> E[Registra reclamo] --> F([Reclamo abierto])
```

## Pasos

| Paso | Actor | Resultado | Requisito |
|---|---|---|---|
| Consulta el remito | Logística del cliente | Remito con su estado | RF-112 |
~~~

## Referencias

- OMG, *Business Process Model and Notation (BPMN) 2.0*: <https://www.omg.org/spec/BPMN/>
- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
