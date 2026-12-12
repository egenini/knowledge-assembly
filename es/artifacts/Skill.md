<!-- source: artifacts/Skill.md | source-hash: sha256:f1e5c193017d1db85c01f196096c1d5e861ae757f6b0f1c72fd06b6008bc61d1 -->
# Skill

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaPráctica |
| **Composición** | Compuesta: reúne el archivo principal y los archivos de referencia, recursos y scripts |
| **Necesidad** | Resolver una tarea |
| **Receptores** | Agente |
| **Rol que lo provee** | El rol cuya tarea resuelve. Para una Skill que produce un artefacto, el rol que provee ese artefacto según la tabla de artefactos por rol. Las skills de rol las genera Gestión del método desde el Rol |
| **Roles que lo requieren** | Cualquier rol que un agente ejerce |
| **Configuración predominante** | Instructivo |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Condicional: un agente produce el artefacto o realiza la tarea |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo, con versiones |
| **Soporte** | Carpeta con el archivo `SKILL.md`, según la especificación Agent Skills |
| **Estructura** | Definida por el formato del soporte |
| **Origen** | Generado a partir de la ficha del tipo de artefacto que produce, o redactado para otras tareas |

## Descripción

Una Skill le indica a un agente cómo realizar una tarea: qué leer, qué pasos seguir, qué producir y cómo comprobar el resultado. Se carga de forma progresiva: el agente conoce siempre su nombre y su descripción, lee las instrucciones cuando la Skill aplica a la tarea y consulta los archivos de referencia solo cuando los necesita.

La Skill que produce un tipo de artefacto es un soporte derivado de la ficha de ese tipo: sus pasos, sus bloques, sus fuentes, sus criterios de aceptación y su ejemplo salen de la ficha y de la tabla de artefactos por rol.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Nombre de la Skill. | Descriptiva | Informativa | Enunciado con las restricciones del formato | Obligatorio |
| **Activación** | Qué hace la Skill y en qué tareas usarla. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Permisos** | Herramientas que la Skill puede usar sin pedir aprobación. | Descriptiva | Declarativa | Lista | Condicional: la tarea requiere herramientas preaprobadas |
| **Autoridad** | El rol que ejerce el agente y el estado en que entrega lo que declara. | Descriptiva | Declarativa | Enunciado | Condicional: la Skill produce bloques declarativos |
| **Pasos** | La secuencia para realizar la tarea: reunir las fuentes, producir, comprobar y entregar. | Instructivo | Apelativa | Texto paso a paso; diagrama de actividades con condiciones o ciclos | Obligatorio |
| **Estructura del resultado** | Los bloques que produce, con su contenido, sus fuentes y su criterio de aceptación. | Descriptiva | Apelativa | Tabla | Condicional: la Skill produce un artefacto |
| **Formato de salida** | El esqueleto del resultado en su soporte. | Descriptiva | Apelativa | Plantilla | Condicional: la Skill produce un artefacto |
| **Casos particulares** | Situaciones que requieren un tratamiento distinto y qué hacer en cada una, como una fuente faltante. | Descriptiva | Apelativa | Tabla o lista | Opcional |
| **Ejemplo** | Un resultado completo que cumple todos los criterios de aceptación. | La del resultado | Informativa | El soporte del resultado | Condicional: la Skill produce un artefacto |
| **Reglas de redacción** | Las reglas comunes y las propias del tipo de artefacto. | Descriptiva | Apelativa | Tabla | Condicional: la Skill produce un artefacto |
| **Scripts** | Código que el agente ejecuta como parte de la tarea. | Instructivo | Apelativa | Script ejecutable | Opcional |

## Correspondencia con formatos

| Bloque | Agent Skills |
|---|---|
| **Identificación** | Campo `name` del encabezado; coincide con el nombre de la carpeta |
| **Activación** | Campo `description` del encabezado |
| **Permisos** | Campo `allowed-tools` del encabezado |
| **Autoridad** | Sección del cuerpo de `SKILL.md` |
| **Pasos** | Sección del cuerpo de `SKILL.md` |
| **Estructura del resultado** | Sección del cuerpo de `SKILL.md` |
| **Formato de salida** | Sección del cuerpo de `SKILL.md`, o archivo en `assets/` |
| **Casos particulares** | Sección del cuerpo de `SKILL.md` |
| **Ejemplo** | Archivo en `references/` |
| **Reglas de redacción** | Archivo en `references/` |
| **Scripts** | Archivos en `scripts/` |

La versión de la Skill se registra en el campo `metadata` del encabezado.

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | El nombre del tipo de artefacto o de la tarea | Usa solo minúsculas, números y guiones, con hasta 64 caracteres, y coincide con el nombre de la carpeta. |
| **Activación** | La descripción de la ficha | Dice qué hace la Skill y cuándo usarla, con las palabras con que una tarea la nombraría, en hasta 1024 caracteres. |
| **Permisos** | Las herramientas que requieren los pasos | Incluye solo herramientas que los pasos usan. |
| **Autoridad** | Knowledge Assembly, sección 5; reglas propias de la ficha; el Rol que ejerce el agente | Nombra el rol que ejerce el agente e indica que lo declarativo se entrega como propuesta. Una Skill de artefacto remite a la skill de ese rol. |
| **Pasos** | Fuentes y reglas propias de la ficha | Cada paso es una acción comprobable; la secuencia empieza por reunir las fuentes y termina comprobando los criterios de aceptación. |
| **Estructura del resultado** | Bloques, fuentes y criterios de aceptación de la ficha | Coincide con la versión vigente de la ficha. |
| **Formato de salida** | Soporte de la ficha y su correspondencia con formatos | Produce el resultado en el soporte fuente del tipo de artefacto. |
| **Casos particulares** | Obligatoriedad de los bloques de la ficha; Recuperación y composición de artefactos, sección 7 | Cubre al menos el bloque obligatorio sin fuente disponible, que se informa como faltante. |
| **Ejemplo** | Ejemplo de la ficha | Cumple todos los criterios de aceptación de la ficha. |
| **Reglas de redacción** | Reglas de redacción comunes; reglas propias de la ficha | Coincide con las versiones vigentes de ambas. |
| **Scripts** | La tarea | Cada script es autocontenido, documenta sus dependencias e informa sus errores. |

## Reglas propias

- El archivo `SKILL.md` tiene menos de 500 líneas. El contenido extenso va en archivos de `references/`, que el agente lee cuando los necesita.
- Las referencias a otros archivos parten de `SKILL.md` y tienen un solo nivel.
- Una Skill derivada de una ficha se genera a partir de ella y se regenera cuando la ficha cambia. Lo que se agrega a mano va en archivos propios, separados de lo generado.
- Cada script separa las reglas (validaciones, consultas, generación de vistas) de la lectura y la escritura de los artefactos. Un adaptador por soporte (archivos, modelo publicado, grafo o base de recuperación) entrega a las reglas la misma estructura en memoria, de modo que un soporte nuevo agrega un adaptador sin cambiar las reglas.
- Las skills se organizan en dos capas. La skill de un rol se genera desde su artefacto [Rol](Role.md) y da el punto de vista: qué vigila el rol, cuándo interviene, qué revisa y con qué autoridad. La skill de un artefacto o de una tarea dice cómo realizarla. La conducta de un rol va en la skill del rol y no en la de un artefacto.
- La Skill se valida con la herramienta de referencia de la especificación antes de publicarse.
- La fuente de la Skill está en la carpeta `skills/` del marco, en una carpeta con su nombre. Se instala en `~/.claude/skills` como un enlace a la fuente, y figura en el [Catálogo de skills](../skill-catalog.md), que genera `skills/catalog.py`.

## Ejemplo

La Skill que produce una DecisiónArquitectura:

```
decision-arquitectura/
├── SKILL.md
└── references/
    ├── reglas-redaccion.md
    └── ejemplo.md
```

```markdown
---
name: decision-arquitectura
description: Redacta una DecisiónArquitectura (registro de decisión de arquitectura, ADR) a partir de los requisitos, el modelo de amenazas, los objetivos de servicio y las decisiones vigentes. Usar cuando hay que registrar, proponer o reemplazar una decisión que afecta la estructura del sistema, sus límites o su relación con otros sistemas.
metadata:
  version: "1.0"
---

# DecisiónArquitectura

## Autoridad
Quien redacta ejerce el rol Arquitectura. Un agente entrega la decisión en estado Propuesta.

## Pasos
1. Reunir las fuentes: lo que requiere Arquitectura y la conversación entre los roles.
2. Verificar que sea una sola decisión.
3. Redactar los bloques en orden, cumpliendo sus criterios de aceptación.
4. Aplicar las reglas de references/reglas-redaccion.md.
5. Comprobar los criterios de todos los bloques.
6. Entregar la decisión en estado Propuesta, con las fuentes usadas.

## Bloques
(tabla de bloques, fuentes y criterios de la ficha)

## Formato de salida
(esqueleto en Markdown)
```

## Referencias

- *Agent Skills Specification*: <https://agentskills.io/specification>
