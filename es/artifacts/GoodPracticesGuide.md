<!-- source: artifacts/GoodPracticesGuide.md | source-hash: sha256:710f1cb47f583230cec7e0b492a07edb7d303dff9a238902c87ec2564bf9e347 -->
# GuíaBuenasPrácticas

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaPráctica |
| **Composición** | Simple |
| **Necesidad** | Resolver una tarea; conocer los límites |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Arquitectura |
| **Roles que lo requieren** | Construcción |
| **Configuración predominante** | Instructivo |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Opcional: el mismo problema se repite en el código y ningún control automático lo encuentra |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | Markdown, un archivo por tecnología en la carpeta `docs/practices/` del proyecto o de la organización, con el nombre de la tecnología; las reglas que un linter verifica, en su configuración |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado; las reglas automáticas se toman de la configuración de los linters |

## Descripción

La GuíaBuenasPrácticas reúne, para cada tecnología, las buenas prácticas que el equipo adopta como solución propuesta: cómo se estructura el código, cómo se nombra, cómo se manejan los errores y qué se evita. Construcción la sigue al codificar y la revisa al revisar código.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Alcance** | La tecnología y la versión a las que se aplica. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Prácticas** | Cada práctica con su regla, su motivo y un ejemplo de código que la cumple. | Instructivo | Apelativa | Texto con ejemplos | Obligatorio |
| **Verificación automática** | Las prácticas que verifica un linter o un formateador, con su configuración. | Descriptiva | Informativa | Referencia a la configuración | Condicional: hay herramientas que verifican prácticas |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Alcance** | DecisiónArquitectura | Nombra la tecnología y su versión. |
| **Prácticas** | DecisiónArquitectura; RequisitoNoFuncional | Cada práctica se puede comprobar en el código, dice su motivo y tiene un ejemplo. |
| **Verificación automática** | Configuración de los linters | Cada práctica que un linter verifica remite a su regla en la configuración. |

## Reglas propias

- **Lo verificable se automatiza.** Una práctica que un linter puede verificar va en su configuración, y la guía la referencia.
- **Cada práctica con su motivo.** Una práctica sin motivo se discute antes de adoptarse.
- **Una tecnología, una guía.**

## Ejemplo

```markdown
# TypeScript

## Alcance

TypeScript 5, servicios de backend.

## Prácticas

### Errores tipados en el límite de la API

Cada operación traduce sus errores a los de su contrato (API-03); ningún error interno llega al consumidor. Motivo: el contrato declara los errores que el consumidor maneja.

## Verificación automática

`eslint.config.js`: reglas `@typescript-eslint/no-floating-promises` y `no-console`.
```

## Referencias

- Martin Fowler, *Refactoring*, 2.ª ed., Addison-Wesley, 2018.
