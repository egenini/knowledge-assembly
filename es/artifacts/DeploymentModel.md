<!-- source: artifacts/DeploymentModel.md | source-hash: sha256:1312ef612ad40994c0b030b382055165d7a2b7c8df6202c70cb18cd17ded9cf3 -->
# Despliegue (modelo)

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Arquitectura |
| **Roles que lo requieren** | Arquitectura, Seguridad, Despliegue, Operación |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Opcional: el sistema corre en varios nodos o entornos |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | La herramienta de modelado de la organización, con el identificador del modelo; sin ella, Markdown con encabezado YAML y diagrama Mermaid, un archivo por modelo en la carpeta `models/` del proyecto, con el nombre `DM-NN-título.md` |
| **Estructura** | Definida por la ficha; en la herramienta, por su notación |
| **Origen** | Redactado, o generado a partir de la infraestructura como código |

## Descripción

El modelo de Despliegue describe la distribución física del sistema: los nodos, los entornos, los componentes que corre cada nodo, las conexiones entre ellos y las dependencias de infraestructura, como diagrama de despliegue.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador DM-NN, título y alcance del modelo. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Diagrama** | Los nodos, los componentes desplegados en cada uno y sus conexiones, por entorno. | Descriptiva | Informativa | Diagrama de despliegue | Obligatorio |
| **Nodos** | Cada nodo con su tipo, su capacidad, los componentes que corre y cómo se observa y se recupera. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Entornos** | Los entornos y lo que cambia entre ellos. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Relaciones** | Los artefactos de los que sale el modelo y los que lo usan, por identificador. | Descriptiva | Informativa | Lista de referencias | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | Herramienta de modelado |
|---|---|---|
| **Identificación** | Campos `id`, `title` y `scope` | Nombre y identificador del diagrama o del paquete |
| **Diagrama** | Bloque `mermaid` con `flowchart` y subgrafos por nodo | Diagrama de despliegue de UML |
| **Nodos** | Sección `## Nodos` | Propiedades de cada nodo |
| **Entornos** | Sección `## Entornos` | Paquetes o vistas por entorno |
| **Relaciones** | Campo `related` | Relaciones de trazabilidad del modelo |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Diagrama | El título y el alcance dicen qué parte del sistema modela. |
| **Diagrama** | DecisiónArquitectura; RequisitoNoFuncional | Cada componente del sistema figura en un nodo, y cada conexión entre nodos tiene su protocolo. |
| **Nodos** | RequisitoNoFuncional; ObjetivosServicio | Cada nodo dice qué corre, cómo se observa y cómo se recupera. |
| **Entornos** | DecisiónArquitectura | Quien despliega sabe qué cambia entre entornos sin leer la configuración. |
| **Relaciones** | Artefactos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **Coincide con lo desplegado.** Una diferencia entre el modelo y lo desplegado se corrige en uno de los dos.
- **Lo sensible del despliegue se marca.** Los límites de confianza y las conexiones expuestas se marcan para Seguridad.
- **La herramienta manda cuando existe.** Cuando la organización modela en una herramienta, el modelo vive en ella y el texto sigue sus identificadores; sin herramienta, el diagrama va en Mermaid dentro del archivo.
- **Los términos son los del Diccionario.** Cada elemento que nombra un concepto del negocio usa su término.

## Ejemplo

~~~markdown
---
id: DM-01
title: Despliegue de remitos
scope: Entornos de prueba y producción
related: [DA-12]
---

```mermaid
flowchart LR
  subgraph app[Nodo app]
    api[remitos-api]
  end
  subgraph db[Nodo db]
    pg[(PostgreSQL 16)]
  end
  api -- TCP 5432 --> pg
```

## Nodos

| Nodo | Tipo | Corre | Se observa | Se recupera |
|---|---|---|---|---|
| app | Contenedor | remitos-api | /health y métricas | GO-03 |
| db | Máquina virtual | PostgreSQL 16 | Métricas de la base | GO-04 |
~~~

## Referencias

- OMG, *Unified Modeling Language (UML)*, despliegue: <https://www.omg.org/spec/UML/>
- Simon Brown, *The C4 model*: <https://c4model.com/>
