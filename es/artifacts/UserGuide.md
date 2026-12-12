<!-- source: artifacts/UserGuide.md | source-hash: sha256:b970280c14c64ddbdc715661db464ef772ee864c5f2d3a7eaa48918705500a2e -->
# GuíaDeUso

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaPráctica |
| **Composición** | Simple |
| **Necesidad** | Resolver una tarea |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Diseño |
| **Roles que lo requieren** | Análisis, QA |
| **Configuración predominante** | Instructivo |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Condicional: el sistema tiene usuarios finales |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | Markdown con imágenes, un archivo por tarea en la carpeta `docs/user-guide/` del proyecto, o el sistema de ayuda de la organización |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado a partir de los RequisitoFuncional y de la UI |

## Descripción

La GuíaDeUso le dice al usuario final cómo usar el sistema: una tarea por página, con sus pasos sobre la interfaz y su resultado. Se basa en los requisitos funcionales y en la interfaz de usuario.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Tarea** | La tarea que el usuario quiere hacer, como título. | Instructivo | Apelativa | Título en forma de acción | Obligatorio |
| **Antes de empezar** | Lo que el usuario necesita: permisos, datos o tareas previas. | Descriptiva | Informativa | Lista | Condicional: la tarea tiene condiciones previas |
| **Pasos** | Los pasos sobre la interfaz, con el resultado de cada uno. | Instructivo | Apelativa | Texto paso a paso con imágenes | Obligatorio |
| **Resultado** | Lo que el usuario obtiene y cómo lo reconoce. | Descriptiva | Informativa | Texto | Obligatorio |
| **Problemas frecuentes** | Los mensajes que el usuario puede ver y qué hacer en cada caso. | Descriptiva | Apelativa | Tabla de mensaje y acción | Opcional |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Tarea** | RequisitoFuncional | Nombra una tarea del usuario con sus palabras. |
| **Antes de empezar** | RequisitoFuncional; UI | El usuario cumple las condiciones antes del primer paso. |
| **Pasos** | UI; Actividades | Cada paso nombra el elemento de la interfaz tal como aparece y su resultado; el usuario completa la tarea sin ayuda. |
| **Resultado** | RequisitoFuncional | El usuario sabe que terminó. |
| **Problemas frecuentes** | UI (mensajes) | Cada mensaje figura con el texto que ve el usuario. |

## Reglas propias

- **Una tarea por página.** Cada página resuelve una tarea del usuario.
- **Las palabras de la interfaz, tal cual.** Los nombres de botones, campos y mensajes coinciden con la UI, en cada idioma.
- **Se actualiza con la interfaz.** Un cambio en la UI o en un requisito que la guía describe la actualiza en la misma entrega.

## Ejemplo

```markdown
# Consultar un remito

## Antes de empezar

- Tener el número del remito, con el formato R-NNNNNNNN.

## Pasos

1. En el portal de clientes, abrir **Remitos**.
2. Escribir el número en **Número de remito** y elegir **Buscar**.

## Resultado

Se muestra el remito con su fecha y su estado.

## Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| No existe un remito con ese número. | Revisar el número; si es correcto, consultar con el área comercial. |
```

## Referencias

- Daniele Procida, *Diátaxis*, guías prácticas: <https://diataxis.fr/how-to-guides/>
