<!-- source: artifacts/DataModel.md | source-hash: sha256:af75af3390a0ebc817c9054a288443efbb6b74f0720da0aabe072d73356ec039 -->
# Datos

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Diseño |
| **Roles que lo requieren** | Construcción, Seguridad |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: el sistema persiste información |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | La herramienta de modelado de la organización, con el identificador del modelo; sin ella, Markdown con encabezado YAML y diagrama Mermaid, un archivo por modelo en la carpeta `models/` del proyecto, con el nombre `DAT-NN-título.md` |
| **Estructura** | Definida por la ficha; en la herramienta, por su notación |
| **Origen** | Redactado, o generado a partir del esquema de la base de datos o de las migraciones |

## Descripción

El modelo de Datos describe lo que el sistema persiste: las tablas o colecciones, sus campos con tipo y restricciones, las claves y las relaciones. Se expresa como diagrama entidad-relación o de clases, o como el esquema de la base de datos. Marca los datos sensibles para Seguridad.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador DAT-NN, título y alcance del modelo. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Diagrama** | Las tablas o colecciones, sus claves y sus relaciones. | Descriptiva | Informativa | Diagrama entidad-relación o de clases | Obligatorio |
| **Campos** | Cada campo con su tipo, sus restricciones, su significado y su sensibilidad. | Descriptiva | Informativa | Tabla por tabla o colección | Obligatorio |
| **Retención** | Cuánto se conserva cada dato y cómo se elimina. | Descriptiva | Declarativa | Tabla | Condicional: hay datos personales o con plazos de conservación |
| **Acceso** | Qué rol o componente lee y escribe cada tabla o campo. | Descriptiva | Apelativa | Tabla de roles por tabla | Condicional: el almacén separa el acceso por rol, o guarda datos sensibles |
| **Datos iniciales** | Los valores que el sistema necesita cargados para funcionar, como sus catálogos. | Descriptiva | Informativa | Tabla o script de carga | Condicional: el sistema parte de datos cargados |
| **Relaciones** | Los artefactos de los que sale el modelo y los que lo usan, por identificador. | Descriptiva | Informativa | Lista de referencias | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown con encabezado YAML | Herramienta de modelado | Esquema SQL |
|---|---|---|---|
| **Identificación** | Campos `id`, `title` y `scope` | Nombre y identificador del diagrama o del paquete | Comentario del encabezado; el identificador, en el CatálogoArtefactos |
| **Diagrama** | Bloque `mermaid` con `erDiagram` | Diagrama entidad-relación o de clases | `CREATE TABLE` con su `PRIMARY KEY` y sus `REFERENCES` |
| **Campos** | Sección `## Campos`, una subsección por tabla | Atributos de cada entidad | Columnas con su tipo, sus restricciones y sus comentarios (`COMMENT ON`, donde el motor lo tiene) |
| **Retención** | Sección `## Retención` | Propiedades o notas del modelo | Comentarios de las tablas |
| **Acceso** | Sección `## Acceso` | Propiedades o notas del modelo | `GRANT`, `REVOKE` y políticas de filas |
| **Datos iniciales** | Sección `## Datos iniciales` | Notas del modelo | `INSERT` de los valores del sistema |
| **Relaciones** | Campo `related` | Relaciones de trazabilidad del modelo | Comentario del encabezado |

Un esquema SQL suele traer partes de otros tipos: el motor, su versión y lo que debe existir antes de ejecutarlo corresponden a la GuíaEntornoEjecución; una regla de estados en un trigger, al Estado; los datos de ejemplo, a la GuíaEjecuciónCasos. Los índices y las funciones técnicas son del esquema y quedan en él.

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Bloque Diagrama | El título y el alcance dicen qué parte del sistema modela. |
| **Diagrama** | Dominio; DecisiónArquitectura | Cada tabla tiene su clave, y cada relación su cardinalidad. |
| **Campos** | Dominio; RequisitoNoFuncional | Cada campo tiene tipo y restricciones, y cada dato sensible está marcado. |
| **Retención** | RequisitoNoFuncional; LógicaDecisión de fuentes externas | Cada dato personal tiene su plazo y su forma de eliminación. |
| **Acceso** | RequisitoNoFuncional; conversación con Seguridad; esquema de la base | Cada rol tiene solo el acceso que necesita, y cada tabla con datos sensibles dice quién la lee. |
| **Datos iniciales** | LógicaDecisión; Diccionario; esquema de la base | Quien instala el sistema sabe qué datos cargar, aparte de los de ejemplo. |
| **Relaciones** | Artefactos existentes | Cada relación usa el identificador de un artefacto que existe. |

## Reglas propias

- **El esquema es la fuente cuando existe.** Cuando las migraciones o el esquema de la base definen la estructura, el modelo se genera o se verifica contra ellos.
- **Los datos sensibles se marcan.** Cada dato personal o sensible lleva su sensibilidad, para Seguridad.
- **La herramienta manda cuando existe.** Cuando la organización modela en una herramienta, el modelo vive en ella y el texto sigue sus identificadores; sin herramienta, el diagrama va en Mermaid dentro del archivo.
- **Los términos son los del Diccionario.** Cada elemento que nombra un concepto del negocio usa su término.

## Ejemplo

~~~markdown
---
id: DAT-04
title: Datos de facturación
scope: Base de facturación
related: [DOM-01]
---

```mermaid
erDiagram
  CLIENTE ||--o{ FACTURA : recibe
  FACTURA {
    string numero PK
    date fecha
    decimal importe
    string cliente_id FK
  }
```

## Campos

### FACTURA

| Campo | Tipo | Restricciones | Significado | Sensibilidad |
|---|---|---|---|---|
| numero | Texto | Único, formato F-NNNNNNNN | Identificador de factura | Pública |
| importe | Decimal | Mayor que cero | Total facturado | Confidencial |
~~~

## Referencias

- Peter Chen, "The Entity-Relationship Model", *ACM TODS*, 1976.
