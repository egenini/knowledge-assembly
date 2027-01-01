<!-- source: artifacts/_template.md | source-hash: sha256:308121e9f2c67dba32b35affb00390840eb2f1f7f1ffa79776867f9a7bb19719 -->
# Plantilla de artefacto

Cada artefacto de [Artefactos del desarrollo de software](../domains/software-development.md) tiene un archivo con esta estructura, basada en [Knowledge Assembly](../knowledge-assembly.md). El archivo describe qué contiene el artefacto, cómo se clasifica cada uno de sus bloques, de dónde sale su contenido y cómo se comprueba que está bien. Es la especificación del artefacto: guía a quien lo redacta, sea una persona o un agente, y le dice a quien lo lee qué puede esperar de él. Las reglas comunes a todos los artefactos están en [Reglas de redacción](_writing-rules.md).

---

# NombreArtefacto

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Tutorial, GuíaPráctica, GuíaReferencia, Especificación, Explicación, CatálogoArtefactos, Diccionario, Ejemplo o Registro |
| **Composición** | Simple o compuesta |
| **Necesidad** | La necesidad del receptor que cubre (sección 2 del marco) |
| **Receptores** | Persona, agente o ambos |
| **Rol que lo provee** | El rol que lo provee según la tabla de artefactos por rol (sección 1 de la aplicación al desarrollo de software) |
| **Roles que lo requieren** | Los roles que lo requieren según la misma tabla; cada uno hace la prueba del receptor (sección 6 del marco) |
| **Configuración predominante** | La configuración textual que predomina entre sus bloques |
| **Función predominante** | La función textual que predomina entre sus bloques |
| **Obligatoriedad** | Por omisión, condicional (con su condición) u opcional (con dónde suele aparecer el problema que lo pide) |
| **Alcance** | Unidad de trabajo, sistema o evento |
| **Ciclo de vida** | Se integra, acumulativo o por estados (con sus estados) |
| **Soporte** | Soportes que privilegia |
| **Estructura** | Definida por la ficha, o definida por el formato del soporte |
| **Origen** | Redactado, o generado a partir de una fuente (con la fuente y la herramienta) |

## Descripción

Qué es el artefacto y para qué sirve, en uno o dos párrafos.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **NombreBloque** | Qué contiene el bloque | Configuración textual | Función textual | Técnica con la que se construye | Obligatorio, condicional (con su condición) u opcional |

Los bloques se listan en el orden en que aparecen en el artefacto.

## Correspondencia con formatos

Sección de los artefactos cuyo soporte tiene un formato con estructura propia: indica qué elemento de cada formato representa cada bloque.

| Bloque | Formato A | Formato B |
|---|---|---|
| **NombreBloque** | Elemento del formato A | Elemento del formato B |

## Fuentes y criterios de aceptación

Las fuentes de cada bloque se toman de la tabla de artefactos por rol de la aplicación al desarrollo de software:

- **Lo que requiere el rol que provee el artefacto.** Cada bloque toma de ahí los artefactos que necesita.
- **Los roles que requieren el artefacto.** Son la fuente de los bloques que describen efectos sobre otros roles, como las consecuencias.

Además, un bloque puede tomar contenido de otros bloques del mismo artefacto y de la conversación entre los roles. Cada artefacto que figura como fuente de un bloque figura también en la tabla, y esa correspondencia se verifica automáticamente.

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **NombreBloque** | Artefactos, roles o conversaciones de los que sale su contenido | Condición que cumple el bloque cuando está bien redactado |

Además del criterio de aceptación de cada bloque, el artefacto entero pasa la prueba del receptor del marco (sección 6) con los roles que lo requieren, cuando la aplicación al dominio lo dice para su tipo. La Correspondencia con formatos dice dónde la registra el artefacto.

## Reglas propias

Reglas de redacción del tipo de artefacto, que se suman a las reglas comunes.

## Ejemplo

Un artefacto de este tipo bien redactado, completo o abreviado.

## Artefactos que reúne

Sección exclusiva de los artefactos compuestos: lista los artefactos que reúne y la relación de cada uno con el conjunto.

## Referencias

Estándares y técnicas en los que se basa el artefacto.
