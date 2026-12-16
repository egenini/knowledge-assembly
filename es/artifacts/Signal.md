<!-- source: artifacts/Signal.md | source-hash: sha256:10e4e0f3e3308f1093cfea14230ccba56b40cbe254a2f541f04ad695f04c0312 -->
# Señal

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Registro |
| **Composición** | Simple |
| **Necesidad** | Conocer lo sucedido, para mejorar los artefactos y el marco |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Cualquier rol que encuentra un problema en un artefacto que provee otro rol |
| **Roles que lo requieren** | El rol que provee el artefacto, que la resuelve; Gestión del marco, que cuenta las que se repiten |
| **Configuración predominante** | Narrativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: un rol encuentra un problema en un artefacto de otro rol y no lo resuelve en el momento |
| **Alcance** | Evento |
| **Ciclo de vida** | Por estados: abierta, resuelta, descartada. Se conserva después de resolverse o descartarse. |
| **Soporte** | Markdown con encabezado YAML, un archivo por señal en la carpeta `signals/` del proyecto, con nombre `S-NNN-titulo.md`; o un issue de la herramienta de la organización con etiquetas para su tipo, su artefacto y su rol |
| **Estructura** | Definida por la ficha |
| **Origen** | La escribe el rol que encuentra el problema; la resolución, el rol que la resuelve |

## Descripción

La Señal registra lo que un rol encuentra en un artefacto que provee otro rol: un faltante, una contradicción, un error, una parte que ya no describe el sistema (Knowledge Assembly, sección 5, Mejora). Se dirige al rol que provee el artefacto, que la resuelve; el rol que la encuentra no cambia el artefacto de otro rol. Mientras está abierta, la tarea que la necesita la espera.

Se conserva después de resolverse. Cada señal se resuelve por separado, y solo las señales conservadas muestran que el mismo tipo de problema se repite en los artefactos de un tipo, de un rol o de un proyecto: esa repetición es la señal para Gestión del marco de que el problema está en una ficha, un rol o una skill.

Cada rol consulta las señales dirigidas a él cuando empieza su trabajo; no se avisa a nadie. Los avisos (un chat, un correo, la herramienta de issues) pueden agregarse más adelante como un lector más de las mismas señales, sin cambiarlas.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador S-NNN, título, estado y fecha de creación. | Descriptiva | Informativa | Encabezado | Obligatorio |
| **Clasificación** | El tipo de señal, de la tabla de la sección 5; el artefacto y su bloque; el rol que la resuelve y, cuando la organización asigna a alguien, la persona; el rol que la encontró y la tarea en la que trabajaba. | Descriptiva | Informativa | Encabezado | Obligatorio |
| **Observado** | Lo que falta o está mal, y dónde se lo necesitó. | Narrativa | Informativa | Párrafo | Obligatorio |
| **Resolución** | Cómo se resolvió (un arreglo directo, una tarea, una cuestión) con el identificador, o por qué se descartó. | Narrativa | Informativa | Párrafo | Obligatorio cuando está resuelta o descartada |
| **Registro** | Entradas fechadas: creación, resolución o descarte. | Narrativa | Informativa | Entradas fechadas | Obligatorio |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | El script, al crearla | El identificador lo asignó el script, y el título dice lo que se encontró. |
| **Clasificación** | El artefacto y el trabajo donde apareció el problema | El tipo es uno de la tabla; el artefacto se nombra por su identificador o su ruta; el rol que la resuelve es el que provee el artefacto, nombrado como lo nombra el dominio. |
| **Observado** | El trabajo donde apareció el problema | El rol que la resuelve puede actuar sin preguntar: sabe qué falta o está mal y qué lo necesitó. |
| **Resolución** | El rol que la resuelve | Una señal resuelta nombra su arreglo, tarea o cuestión; una descartada dice por qué. |
| **Registro** | La creación y la resolución | Cada entrada tiene su fecha y un solo hecho. |

## Reglas propias

- **Un problema por señal.** Dos problemas en el mismo artefacto son dos señales, porque cada uno puede resolverse de otra forma.
- **La resuelve el rol que provee el artefacto.** Elige entre un arreglo directo, una tarea propia, una cuestión o un descarte, como dice la sección 5. Una persona con autoridad sobre el rol acepta el arreglo de un bloque declarativo y el descarte.
- **La tarea espera a la señal.** La tarea que no puede seguir sin ella se detiene con su causa y nombra la señal como lo que la destraba.
- **Las señales se conservan.** Una señal resuelta o descartada no se borra: el conteo de repeticiones las necesita.
- **Tipos y estados se escriben en inglés.** El campo `kind` toma correction, not-found, contradiction, validation, review, outdated, incident, repeated, missing-type, private-memory, external-change o periodic, y `status` toma open, resolved o discarded, en todos los idiomas del proyecto, para que las herramientas los lean igual.
- **Los roles son los del proyecto.** Los nombres de rol son los que les da el dominio, como el proyecto los declara con las personas que ejercen cada uno.

## Ejemplo

```markdown
---
id: S-004
title: El modelo de estados no tiene transición para un remito anulado
status: resolved
kind: not-found
artifact: EM-03
block: Transiciones
role: Diseño
found-by: Construcción
task: T-012
resolution: task T-015
created: 2026-12-16
---

# S-004 · El modelo de estados no tiene transición para un remito anulado

## Observado

T-012 codifica la regla 3 de LD-09 (un remito con reclamo se factura aparte). EM-03 no tiene transición desde Facturado cuando el remito se anula después de facturar, y RF-121 no dice qué pasa con la factura. El código lo necesita para decidir si se emite una nota de crédito.

## Resolución

Diseño agrega la transición Facturado → Anulado con la acción "emitir nota de crédito" en T-015.

## Registro

- 2026-12-16: La encuentra Construcción; dirigida a Diseño.
- 2026-12-16: Diseño: resuelta con T-015.
```

## Referencias

- ITIL 4, práctica *Continual improvement*: el registro de mejoras.
- ISO/IEC/IEEE 12207:2017, *Life cycle model management process*: la evaluación de los procesos a partir de lo que muestra su uso.
