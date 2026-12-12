<!-- source: artifacts/SequenceModel.md | source-hash: sha256:2051defb8f383fe54ed83edbf2f8ff7fd77f5376f10acae0fa63f3dd80a371b3 -->
# Secuencia

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Diseño |
| **Roles que lo requieren** | Construcción |
| **Configuración predominante** | Narrativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: interacciones entre varios participantes |
| **Alcance** | Unidad de trabajo |
| **Ciclo de vida** | Se integra a la GuíaReferencia al entregarse. |
| **Soporte** | La herramienta de modelado de la organización, con el identificador del modelo; sin ella, Markdown con encabezado YAML y diagrama Mermaid, un archivo por modelo en la carpeta `models/` del proyecto, con el nombre `SEC-NN-título.md` |
| **Estructura** | Definida por la ficha; en la herramienta, por su notación |
| **Origen** | Redactado |

## Descripción

El modelo de Secuencia describe una interacción entre varios participantes, componentes o sistemas, en el orden en que ocurren los mensajes, con las alternativas y los errores, como diagrama de secuencia.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador SEC-NN, título y alcance del modelo. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Diagrama** | Los participantes, los mensajes en orden, las respuestas, las alternativas y los errores. | Narrativa | Informativa | Diagrama de secuencia | Obligatorio |
| **Mensajes** | Cada mensaje con la operación de la API o el recurso que usa. | Descriptiva | Informativa | Tabla | Condicional: los mensajes cruzan límites entre componentes o sistemas |
| **Relaciones** | Los artefactos de los que sale el modelo y los que lo usan, por identificador. | Descriptiva | Informativa | Lista de referencias | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | Herramienta de modelado |
|---|---|---|
| **Identificación** | Campos `id`, `title` y `scope` | Nombre y identificador del diagrama o del paquete |
| **Diagrama** | Bloque `mermaid` con `sequenceDiagram` | Diagrama de secuencia de UML |
| **Mensajes** | Sección `## Mensajes` | Propiedades de cada mensaje |
| **Relaciones** | Campo `related` | Relaciones de trazabilidad del modelo |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Diagrama | El título y el alcance dicen qué parte del sistema modela. |
| **Diagrama** | RequisitoFuncional; Actividades; API | Cada participante es un componente o sistema del modelo, cada mensaje tiene respuesta o es asincrónico de forma explícita, y los errores tienen su camino. |
| **Mensajes** | API; RecursoCompartido | Cada mensaje entre sistemas remite a su operación o a su recurso por identificador. |
| **Relaciones** | Artefactos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **Un caso de uso, una secuencia.** Las variantes menores van como alternativas dentro del mismo diagrama.
- **Los participantes son los de la arquitectura.** Se nombran como en el Despliegue (modelo) y en la EspecificaciónImplementación.
- **La herramienta manda cuando existe.** Cuando la organización modela en una herramienta, el modelo vive en ella y el texto sigue sus identificadores; sin herramienta, el diagrama va en Mermaid dentro del archivo.
- **Los términos son los del Diccionario.** Cada elemento que nombra un concepto del negocio usa su término.

## Ejemplo

~~~markdown
---
id: SEC-05
title: Consulta de un remito
scope: Sistema del cliente, API de remitos y base de remitos
related: [RF-112, API-03]
---

```mermaid
sequenceDiagram
  participant C as Sistema del cliente
  participant A as API de remitos
  participant B as Base de remitos
  C->>A: GET /remitos/{numero}
  A->>B: buscar remito del cliente
  alt existe
    B-->>A: remito
    A-->>C: 200 remito
  else no existe
    A-->>C: 404
  end
```
~~~

## Referencias

- OMG, *Unified Modeling Language (UML)*, interacciones: <https://www.omg.org/spec/UML/>
