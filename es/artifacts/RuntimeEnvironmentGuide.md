<!-- source: artifacts/RuntimeEnvironmentGuide.md | source-hash: sha256:996635756577dd6f713a017479201f9d3aa1b08e5c596c10bbf00a4ee3919f38 -->
# GuíaEntornoEjecución

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaPráctica |
| **Composición** | Simple |
| **Necesidad** | Resolver una tarea |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Despliegue |
| **Roles que lo requieren** | Construcción |
| **Configuración predominante** | Instructivo |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Opcional: crear el entorno de ejecución lleva pasos que ningún script ni archivo del repositorio ejecuta |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | Markdown, un archivo `docs/runtime-environment.md` en el repositorio del sistema; infraestructura como código (Docker Compose, Terraform, Helm u otra) cuando el procedimiento es automatizable |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

La GuíaEntornoEjecución establece cómo se crea un entorno donde el sistema se ejecuta, local o remoto: la infraestructura, el software de base, como la base de datos, y los servicios de los que depende. Si se usan servicios u otros recursos, se complementa con una GuíaConfiguración.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Entorno** | Qué entorno crea la guía y cómo se corresponde con el Despliegue (modelo). | Descriptiva | Informativa | Texto con referencia al modelo | Obligatorio |
| **Requisitos previos** | La infraestructura, los accesos y las herramientas necesarios. | Descriptiva | Informativa | Lista | Obligatorio |
| **Creación** | Los pasos para crear el entorno y su software de base. | Instructivo | Apelativa | Texto paso a paso; infraestructura como código | Obligatorio |
| **Verificación** | Cómo comprobar que el entorno quedó listo para recibir el sistema. | Instructivo | Apelativa | Comando con su resultado esperado | Obligatorio |
| **Eliminación** | Los pasos para eliminar el entorno. | Instructivo | Apelativa | Texto paso a paso; infraestructura como código | Condicional: el entorno es temporal |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Entorno** | Despliegue (modelo) | Nombra el entorno y los nodos del Despliegue (modelo) que crea. |
| **Requisitos previos** | Despliegue (modelo) | Quien crea el entorno tiene todos los accesos antes del primer paso. |
| **Creación** | Despliegue (modelo); GuíaConfiguración | Quien no conoce el sistema crea el entorno siguiendo los pasos, sin preguntar, y el resultado coincide con el modelo. |
| **Verificación** | Despliegue (modelo) | Un comando confirma que cada nodo y cada dependencia responden. |
| **Eliminación** | Bloque Creación | No deja recursos huérfanos. |

## Reglas propias

- **La infraestructura como código es la fuente.** Cuando el entorno se crea con código, la guía lo invoca y explica lo que el código no dice.
- **Coincide con el modelo.** Lo que la guía crea coincide con el Despliegue (modelo); una diferencia se informa a Arquitectura.
- **Los secretos quedan fuera.** Un paso que necesita una credencial dice dónde se obtiene.
- **Un agente crea un entorno productivo solo con autorización.** Lo hace con la autorización explícita de una persona con autoridad sobre Despliegue.

## Ejemplo

```markdown
## Entorno

Entorno de prueba: los nodos `app` y `db` del Despliegue (modelo) DM-01.

## Requisitos previos

- Docker 27 o posterior en el servidor de prueba.
- Acceso al registro de imágenes de la organización.

## Creación

1. `docker compose -f deploy/test.yml up -d`
2. `docker compose -f deploy/test.yml exec db psql -f /init/schema.sql`

## Verificación

`curl -f http://localhost:8080/health` responde `ok`.
```

## Referencias

- *The Twelve-Factor App*: <https://12factor.net/>
