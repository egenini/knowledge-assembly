<!-- source: artifacts/StateModel.md | source-hash: sha256:22cc23f95807495fec79934725add655224fa118325c4ef68a886eb5b94a4cbc -->
# Estado

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Diseño |
| **Roles que lo requieren** | Construcción |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: el cambio toca una entidad cuyo estado limita lo que se puede hacer con ella |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | La herramienta de modelado de la organización, con el identificador del modelo; sin ella, Markdown con encabezado YAML y diagrama Mermaid, un archivo por modelo en la carpeta `models/` del proyecto, con el nombre `EST-NN-título.md` |
| **Estructura** | Definida por la ficha; en la herramienta, por su notación |
| **Origen** | Redactado |

## Descripción

El modelo de Estado describe el ciclo de vida de una entidad: los estados por los que pasa, los eventos que la hacen cambiar, las condiciones de cada transición y las acciones que la acompañan, como diagrama de estados.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador EST-NN, título y alcance del modelo. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Diagrama** | Los estados, el inicial y los finales, y las transiciones con su evento. | Descriptiva | Informativa | Diagrama de estados | Obligatorio |
| **Transiciones** | Cada transición con su estado de origen, su evento, su condición, su acción y su estado de destino. | Descriptiva | Declarativa | Tabla | Obligatorio |
| **Relaciones** | Los artefactos de los que sale el modelo y los que lo usan, por identificador. | Descriptiva | Informativa | Lista de referencias | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | Herramienta de modelado |
|---|---|---|
| **Identificación** | Campos `id`, `title` y `scope` | Nombre y identificador del diagrama o del paquete |
| **Diagrama** | Bloque `mermaid` con `stateDiagram-v2` | Máquina de estados de UML |
| **Transiciones** | Sección `## Transiciones` | Propiedades de cada transición |
| **Relaciones** | Campo `related` | Relaciones de trazabilidad del modelo |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Diagrama | El título y el alcance dicen qué parte del sistema modela. |
| **Diagrama** | RequisitoFuncional; Dominio | Cada estado es alcanzable desde el inicial, y cada estado no final tiene una salida. |
| **Transiciones** | RequisitoFuncional; LógicaDecisión | Cada transición tiene evento y estado de destino, y las condiciones de las transiciones que salen de un estado con el mismo evento no se superponen. |
| **Relaciones** | Artefactos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **Una entidad, un modelo.** Cada entidad con estados relevantes tiene su propio modelo.
- **Los nombres de los estados son los del negocio.** Usan términos del Diccionario.
- **La herramienta manda cuando existe.** Cuando la organización modela en una herramienta, el modelo vive en ella y el texto sigue sus identificadores; sin herramienta, el diagrama va en Mermaid dentro del archivo.
- **Los términos son los del Diccionario.** Cada elemento que nombra un concepto del negocio usa su término.

## Ejemplo

~~~markdown
---
id: EST-03
title: Estados del remito
scope: Entidad Remito (DOM-01)
related: [RF-112, DOM-01]
---

```mermaid
stateDiagram-v2
  [*] --> emitido
  emitido --> entregado: confirmación de entrega
  emitido --> anulado: anulación
  entregado --> [*]
  anulado --> [*]
```

## Transiciones

| Origen | Evento | Condición | Acción | Destino |
|---|---|---|---|---|
| emitido | anulación | La entrega no salió del depósito | Libera el stock | anulado |
~~~

## Referencias

- OMG, *Unified Modeling Language (UML)*, máquinas de estados: <https://www.omg.org/spec/UML/>
