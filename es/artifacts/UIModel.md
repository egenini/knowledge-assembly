<!-- source: artifacts/UIModel.md | source-hash: sha256:1c0d3721138ceede0d4953ab5ea46fc5c1e09a117113bbeaf0bd6529e8f4e0d3 -->
# UI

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
| **Obligatoriedad** | Condicional: el sistema tiene interfaz de usuario |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | La herramienta de modelado de la organización, con el identificador del modelo; sin ella, Markdown con encabezado YAML y diagrama Mermaid, un archivo por modelo en la carpeta `models/` del proyecto, con el nombre `UI-NN-título.md` |
| **Estructura** | Definida por la ficha; en la herramienta, por su notación |
| **Origen** | Redactado |

## Descripción

El modelo de UI describe la interfaz de usuario: las pantallas, lo que muestra y permite cada una, la navegación entre ellas y los mensajes al usuario. Se expresa como prototipo o maqueta, en la herramienta de diseño de la organización o en texto con la descripción de cada pantalla.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador UI-NN, título y alcance del modelo. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Navegación** | Las pantallas y cómo se pasa de una a otra. | Descriptiva | Informativa | Diagrama de navegación | Obligatorio |
| **Pantallas** | Cada pantalla con su propósito, sus datos, sus acciones, sus validaciones y el requisito que la pide; con su maqueta cuando existe. | Descriptiva | Informativa | Prototipo o maqueta; tabla por pantalla | Obligatorio |
| **Mensajes** | Los mensajes al usuario: confirmaciones, errores y ayudas, en cada idioma de la interfaz. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Relaciones** | Los artefactos de los que sale el modelo y los que lo usan, por identificador. | Descriptiva | Informativa | Lista de referencias | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | Herramienta de modelado |
|---|---|---|
| **Identificación** | Campos `id`, `title` y `scope` | Nombre y identificador del diagrama o del paquete |
| **Navegación** | Bloque `mermaid` con `flowchart` | Flujo o mapa de pantallas de la herramienta de diseño |
| **Pantallas** | Sección `## Pantallas`, una subsección por pantalla, con enlace a la maqueta | Marcos o pantallas del prototipo |
| **Mensajes** | Sección `## Mensajes` | Textos del prototipo |
| **Relaciones** | Campo `related` | Relaciones de trazabilidad del modelo |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Diagrama | El título y el alcance dicen qué parte del sistema modela. |
| **Navegación** | RequisitoFuncional; Actividades | Cada pantalla es alcanzable y cada camino del proceso tiene su recorrido. |
| **Pantallas** | RequisitoFuncional; Dominio; LógicaDecisión | Cada dato usa un término del Diccionario, cada acción responde a un requisito y cada validación remite a su regla. |
| **Mensajes** | RequisitoFuncional; LógicaDecisión | Cada error que el usuario puede provocar tiene su mensaje, que dice qué pasó y qué hacer, en cada idioma de la interfaz. |
| **Relaciones** | Artefactos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **Los textos de la interfaz se internacionalizan.** Cada mensaje figura en cada idioma de la interfaz.
- **La accesibilidad es parte del modelo.** Cada pantalla cumple el nivel de accesibilidad que fija un RequisitoNoFuncional, como WCAG 2.2 AA.
- **La herramienta manda cuando existe.** Cuando la organización modela en una herramienta, el modelo vive en ella y el texto sigue sus identificadores; sin herramienta, el diagrama va en Mermaid dentro del archivo.
- **Los términos son los del Diccionario.** Cada elemento que nombra un concepto del negocio usa su término.

## Ejemplo

~~~markdown
---
id: UI-02
title: Consulta de remitos
scope: Portal de clientes
related: [RF-112]
---

```mermaid
flowchart LR
  B[Búsqueda de remito] --> D[Detalle del remito]
```

## Pantallas

### Búsqueda de remito

| Elemento | Detalle |
|---|---|
| Propósito | Encontrar un remito por su número (RF-112) |
| Datos | Número de remito |
| Acciones | Buscar |
| Validaciones | Formato R-NNNNNNNN |

## Mensajes

| Clave | Español | English |
|---|---|---|
| remito.no-existe | No existe un remito con ese número. | No delivery note with that number exists. |
~~~

## Referencias

- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*: <https://www.w3.org/TR/WCAG22/>
