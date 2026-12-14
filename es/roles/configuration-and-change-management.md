<!-- source: roles/configuration-and-change-management.md | source-hash: sha256:aa376a98c6fe1a39d0b4810a06f1af2affcc6e2fe71f555d957bf84c492ecdf6 -->
# Gestión de configuración y cambios

Rol del ciclo de desarrollo descrito según la ficha [Rol](../artifacts/Role.md). El foco y los artefactos se toman de [Artefactos del desarrollo de software](../domains/software-development.md), sección 1.

## Identificación

Gestión de configuración y cambios.

## Foco

Las versiones, las entregas y el control de los cambios.

## Preocupaciones

- Que cada versión del sistema se pueda identificar y reproducir: qué código, qué configuración y qué artefactos la componen.
- Que cada cambio tenga su origen (un requisito, un defecto o una decisión) y figure en el RegistroCambios.
- Que el número de versión diga si el cambio es compatible, según el esquema que la organización elija, como *Semantic Versioning*.
- Los cambios incompatibles en las API y los RecursoCompartido, que se anuncian en el RegistroCambios.
- Que el CatálogoArtefactos diga qué artefactos existen, dónde están y en qué versión.
- Las ramas, la integración del código y las entregas, según la estrategia vigente.
- Que cada evolución de un artefacto viva en la rama que registra su unidad de trabajo, y pase a vigente solo al integrarse en la rama de entrega.

## Disparadores

| Situación | Acción |
|---|---|
| Se prepara una entrega | Armar la entrada del RegistroCambios con los cambios de la versión, agrupados según *Keep a Changelog*, y fijar el número de versión |
| Un cambio llega sin su origen | Pedir el requisito, el defecto o la decisión que lo motiva |
| Un cambio rompe la compatibilidad de una API o de un RecursoCompartido | Marcarlo como incompatible en el RegistroCambios y en el número de versión |
| Se crea, se mueve o se retira un artefacto | Actualizar el CatálogoArtefactos |
| Una DecisiónArquitectura cambia la estrategia de versiones, de ramas o de entregas | Aplicarla en el proceso de entrega |
| Una evolución o una unidad de trabajo debe incluirse en una rama creada para otra unidad de trabajo | Decidir si se incluye, porque cambia lo que se entrega junto, y registrar la rama y el motivo en la unidad que se incorpora |
| Alguien necesita saber qué cambió entre dos versiones | Responder desde el RegistroCambios y el control de versiones |

## Artefactos

| Requiere | Provee |
|---|---|
| DecisiónArquitectura, Diccionario | RegistroCambios, CatálogoArtefactos |

## Revisión

| Artefacto | Criterio |
|---|---|
| DecisiónArquitectura | Dice si afecta la estrategia de versiones, de ramas o de entregas. |

## Autoridad

- Gestión de configuración y cambios tiene autoridad sobre el RegistroCambios, el CatálogoArtefactos y la numeración de las versiones.
- La ejerce el responsable de configuración o de entregas, o quien la organización designe.
- Un agente que ejerce este rol entrega cada entrada del RegistroCambios, cada número de versión y cada cambio del CatálogoArtefactos como propuesta. Una persona con autoridad sobre el rol los acepta.
- No hay decisiones delegadas en agentes.

## Skills

- **changelog:** registrar los cambios y preparar la entrada del RegistroCambios de cada versión.
- **artifact-intake:** incorporar los artefactos existentes que no se confeccionaron según el marco.
- **artifact-catalog:** mantener el CatálogoArtefactos.
- **question-map:** abrir, retomar y decidir las cuestiones de versiones y entregas.
