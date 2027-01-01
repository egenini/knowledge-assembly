<!-- source: artifacts/ThreatModel.md | source-hash: sha256:6e9565b0f4328b38e5422d3e6f5b321c0794c5bcf4821e64cbed0e8dcb8d283e -->
# ModeloAmenazas

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar; conocer los límites |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Seguridad |
| **Roles que lo requieren** | Análisis, Arquitectura, QA |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: el cambio expone datos personales o sensibles por una entrada nueva o a un destinatario nuevo, o una norma exige un análisis de riesgos |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Se revisa con cada cambio que modifica lo expuesto. |
| **Soporte** | Markdown con encabezado YAML, un archivo `threat-model.md` en la carpeta `security/` del proyecto, con el diagrama en Mermaid o en la herramienta de modelado de amenazas de la organización. Es sensible: se guarda donde la organización lo define |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

El ModeloAmenazas describe los activos del sistema, las amenazas que los afectan y los controles que los protegen. Parte de un diagrama de flujo de datos con sus límites de confianza y recorre cada elemento con STRIDE. Sus controles llegan a los demás roles como RequisitoNoFuncional, que deriva Análisis, y como restricciones para Arquitectura y Diseño.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Alcance** | La parte del sistema que el modelo cubre y la versión del sistema que describe. | Descriptiva | Informativa | Texto | Obligatorio |
| **Activos** | Los datos y las funciones que el sistema protege, con su sensibilidad. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Flujo de datos** | Los procesos, los almacenes, los actores externos, los flujos entre ellos y los límites de confianza. | Descriptiva | Informativa | Diagrama de flujo de datos | Obligatorio |
| **Amenazas** | Cada amenaza con el elemento que afecta, su categoría STRIDE, su probabilidad y su impacto. | Descriptiva | Informativa | Tabla de amenazas | Obligatorio |
| **Controles** | Cada control con las amenazas que mitiga, su estado (implementado, pendiente, aceptado como riesgo) y el requisito o la decisión que lo expresa. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Riesgos aceptados** | Las amenazas sin control, con quién aceptó el riesgo y hasta cuándo. | Descriptiva | Declarativa | Tabla | Condicional: hay riesgos aceptados |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Alcance** | Despliegue (modelo); DecisiónArquitectura | Quien lee sabe qué parte del sistema y qué versión cubre el modelo. |
| **Activos** | Datos; RequisitoNoFuncional | Cada dato sensible del modelo de Datos figura como activo, con su sensibilidad. |
| **Flujo de datos** | Despliegue (modelo); API; RecursoCompartido | Cada API, cada RecursoCompartido y cada actor externo figura en el diagrama, y cada flujo que cruza un límite de confianza está marcado. |
| **Amenazas** | Bloque Flujo de datos | Cada elemento del diagrama fue recorrido con las seis categorías de STRIDE, y cada amenaza tiene probabilidad e impacto. |
| **Controles** | DecisiónArquitectura; RequisitoNoFuncional | Cada amenaza tiene un control o figura como riesgo aceptado, y cada control con conducta del sistema tiene su RequisitoNoFuncional. |
| **Riesgos aceptados** | Conversación con quien tiene autoridad sobre el riesgo | Cada riesgo aceptado nombra a la persona que lo aceptó y su fecha de revisión. |

## Reglas propias

- **El modelo es sensible.** Se guarda y se comparte por los canales que la organización define; un agente no lo copia a servicios externos.
- **Se revisa con cada cambio de lo expuesto.** Una API, un RecursoCompartido, un actor externo o un cambio en el Despliegue (modelo) dispara su revisión.
- **Cada control llega a quien lo implementa.** Los controles con conducta del sistema pasan a Análisis como RequisitoNoFuncional; los estructurales, a Arquitectura como DecisiónArquitectura.
- **Aceptar un riesgo es una decisión de una persona.** Un agente propone; la aceptación de un riesgo la registra una persona con autoridad sobre Seguridad.

## Ejemplo

~~~markdown
---
id: MA-01
title: Modelo de amenazas de la consulta de remitos
system-version: 1.2
---

## Activos

| Activo | Sensibilidad |
|---|---|
| Remitos de cada cliente | Confidencial |

## Flujo de datos

```mermaid
flowchart LR
  C[Sistema del cliente] -- consulta --> A[API-03]
  A --> DB[(Base de remitos)]
  subgraph Límite de confianza
    A
    DB
  end
```

## Amenazas

| # | Elemento | STRIDE | Amenaza | Probabilidad | Impacto |
|---|---|---|---|---|---|
| T1 | API-03 | Divulgación de información | Un cliente consulta remitos de otro cliente | Media | Alto |

## Controles

| Control | Mitiga | Estado | Expresado en |
|---|---|---|---|
| Filtrar por el cliente del token | T1 | Implementado | RF-112, RNF-009 |
~~~

## Referencias

- Loren Kohnfelder y Praerit Garg, *The threats to our products*, Microsoft, 1999: STRIDE.
- Adam Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014.
- OWASP, *Threat Modeling Cheat Sheet*: <https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html>
