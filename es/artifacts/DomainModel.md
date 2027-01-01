<!-- source: artifacts/DomainModel.md | source-hash: sha256:c41b132742aef6a3d550d50d69e54f1cc568ab90413e37c89f1e27fb9ace5bf3 -->
# Dominio

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Análisis, para el dominio de análisis; Diseño, para el dominio de diseño |
| **Roles que lo requieren** | Arquitectura, Diseño |
| **Configuración predominante** | Expositiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Opcional: los conceptos del negocio se confunden, o el código no muestra cómo se relacionan |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | La herramienta de modelado de la organización, con el identificador del modelo; sin ella, Markdown con encabezado YAML y diagrama Mermaid, un archivo por modelo en la carpeta `models/` del proyecto, con el nombre `DOM-NN-título.md` |
| **Estructura** | Definida por la ficha; en la herramienta, por su notación |
| **Origen** | Redactado |

## Descripción

El modelo de Dominio describe los conceptos del negocio que el sistema maneja, sus atributos y las relaciones entre ellos, como diagrama de clases. Participa en Análisis, que modela los conceptos tal como los usa el negocio, y en Diseño, que los refina para resolver el sistema. Usa los términos del Diccionario.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador DOM-NN, título y alcance del modelo. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Diagrama** | Las entidades, sus atributos principales y sus relaciones con su multiplicidad. | Expositiva | Informativa | Diagrama de clases | Obligatorio |
| **Entidades** | Cada entidad con su término del Diccionario, su definición breve y el sistema dueño de sus datos. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Invariantes** | Las reglas que el dominio cumple siempre, como unicidad o cardinalidad. | Descriptiva | Declarativa | Lista | Condicional: hay reglas que el diagrama no expresa |
| **Relaciones** | Los artefactos de los que sale el modelo y los que lo usan, por identificador. | Descriptiva | Informativa | Lista de referencias | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | Herramienta de modelado |
|---|---|---|
| **Identificación** | Campos `id`, `title` y `scope` | Nombre y identificador del diagrama o del paquete |
| **Diagrama** | Bloque `mermaid` con `classDiagram` | Diagrama de clases de UML |
| **Entidades** | Sección `## Entidades` | Notas o documentación de cada clase |
| **Invariantes** | Sección `## Invariantes` | Restricciones del modelo |
| **Relaciones** | Campo `related` | Relaciones de trazabilidad del modelo |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Diagrama | El título y el alcance dicen qué parte del sistema modela. |
| **Diagrama** | RequisitoFuncional; Diccionario | Cada relación tiene su multiplicidad, y el diagrama no muestra detalles de implementación en el dominio de análisis. |
| **Entidades** | Diccionario; DecisiónArquitectura | Cada entidad usa un término del Diccionario y pertenece a un solo sistema, el dueño de sus datos. |
| **Invariantes** | RequisitoFuncional; LógicaDecisión | Cada invariante se puede comprobar en los datos. |
| **Relaciones** | Artefactos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **El dominio de análisis no se implementa.** Muestra los conceptos del negocio, sin claves técnicas ni tipos de la tecnología.
- **Cada entidad tiene un dueño.** Los datos de cada entidad los mantiene un solo sistema; las demás lo consumen.
- **La herramienta manda cuando existe.** Cuando la organización modela en una herramienta, el modelo vive en ella y el texto sigue sus identificadores; sin herramienta, el diagrama va en Mermaid dentro del archivo.
- **Los términos son los del Diccionario.** Cada elemento que nombra un concepto del negocio usa su término.

## Ejemplo

~~~markdown
---
id: DOM-01
title: Dominio de entregas
scope: Remitos, entregas y clientes
related: [RF-112]
---

```mermaid
classDiagram
  Cliente "1" -- "*" Entrega
  Entrega "1" -- "1..*" Remito
  class Remito {
    numero
    fecha
    estado
  }
```

## Entidades

| Entidad | Definición | Dueño |
|---|---|---|
| Remito | Documento que acompaña una entrega | Ventas |
~~~

## Referencias

- Eric Evans, *Domain-Driven Design*, Addison-Wesley, 2003.
- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
