<!-- source: artifacts/ClassModel.md | source-hash: sha256:e0df542ed45956b8604ff7737f1058f88f5d8bd876ad78d2a6d0c0f3571cb361 -->
# Clase

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Construcción |
| **Roles que lo requieren** | Construcción |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Opcional: la estructura de un componente es difícil de seguir en su código |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | La herramienta de modelado de la organización, con el identificador del modelo; sin ella, Markdown con encabezado YAML y diagrama Mermaid, un archivo por modelo en la carpeta `models/` del proyecto, con el nombre `CLA-NN-título.md` |
| **Estructura** | Definida por la ficha; en la herramienta, por su notación |
| **Origen** | Generado a partir del código, o redactado antes de codificar |

## Descripción

El modelo de Clase describe la estructura del código de un componente: las clases, sus responsabilidades y sus dependencias, como diagrama de clases de construcción. Cuando el código existe, se genera a partir de él.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador CLA-NN, título y alcance del modelo. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Diagrama** | Las clases o módulos, sus operaciones principales y sus dependencias. | Descriptiva | Informativa | Diagrama de clases | Obligatorio |
| **Responsabilidades** | La responsabilidad de cada clase o módulo. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Relaciones** | Los artefactos de los que sale el modelo y los que lo usan, por identificador. | Descriptiva | Informativa | Lista de referencias | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | Herramienta de modelado |
|---|---|---|
| **Identificación** | Campos `id`, `title` y `scope` | Nombre y identificador del diagrama o del paquete |
| **Diagrama** | Bloque `mermaid` con `classDiagram` | Diagrama de clases de UML, o el generado por la herramienta desde el código |
| **Responsabilidades** | Sección `## Responsabilidades` | Documentación de cada clase |
| **Relaciones** | Campo `related` | Relaciones de trazabilidad del modelo |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Diagrama | El título y el alcance dicen qué parte del sistema modela. |
| **Diagrama** | EspecificaciónImplementación; Dominio; GuíaBuenasPrácticas | Coincide con el código, y las dependencias respetan las capas que fijan las DecisiónArquitectura. |
| **Responsabilidades** | EspecificaciónImplementación | Cada clase tiene una sola responsabilidad, enunciada en una oración. |
| **Relaciones** | Artefactos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **El código es la fuente.** Cuando el código existe, el modelo se genera o se verifica contra él.
- **Solo lo que ayuda a entender.** El modelo muestra las clases que explican la estructura, no todas.
- **La herramienta manda cuando existe.** Cuando la organización modela en una herramienta, el modelo vive en ella y el texto sigue sus identificadores; sin herramienta, el diagrama va en Mermaid dentro del archivo.
- **Los términos son los del Diccionario.** Cada elemento que nombra un concepto del negocio usa su término.

## Ejemplo

~~~markdown
---
id: CLA-07
title: Servicio de remitos
scope: Componente remitos-api
related: [EST-03, SEC-05]
---

```mermaid
classDiagram
  RemitoController --> RemitoService
  RemitoService --> RemitoRepository
```

## Responsabilidades

| Clase | Responsabilidad |
|---|---|
| RemitoService | Aplica las reglas de consulta de remitos del cliente autenticado |
~~~

## Referencias

- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
