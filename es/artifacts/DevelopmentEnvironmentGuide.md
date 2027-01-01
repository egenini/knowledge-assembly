<!-- source: artifacts/DevelopmentEnvironmentGuide.md | source-hash: sha256:d6ed675001f30de0256f82c059ee2c8f2aa63da9408b0637166809cda74b02d6 -->
# GuíaEntornoDesarrollo

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaPráctica |
| **Composición** | Simple |
| **Necesidad** | Resolver una tarea |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Construcción |
| **Roles que lo requieren** | Construcción |
| **Configuración predominante** | Instructivo |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Opcional: preparar el entorno de desarrollo lleva pasos que ningún script ni archivo del repositorio ejecuta |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | Markdown, un archivo `docs/development-environment.md` en el repositorio del sistema; script ejecutable o definición de contenedor de desarrollo (*Dev Container*) cuando el procedimiento es automatizable |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

La GuíaEntornoDesarrollo establece cómo se prepara un entorno para trabajar en el sistema, local o remoto: las herramientas, sus versiones, el código, las dependencias y los servicios locales, hasta compilar, probar y ejecutar. Lo sigue una persona que se suma al proyecto y lo sigue un agente que trabaja en un entorno nuevo.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Requisitos previos** | Las herramientas, con sus versiones, y los accesos necesarios. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Preparación** | Los pasos para obtener el código, instalar las dependencias y levantar los servicios locales. | Instructivo | Apelativa | Texto paso a paso; script ejecutable | Obligatorio |
| **Comandos habituales** | Cómo compilar, probar, ejecutar y verificar el estilo del código. | Instructivo | Apelativa | Tabla de tarea y comando | Obligatorio |
| **Verificación** | Cómo comprobar que el entorno quedó listo. | Instructivo | Apelativa | Comando con su resultado esperado | Obligatorio |
| **Problemas frecuentes** | Los errores habituales al preparar el entorno y su solución. | Descriptiva | Apelativa | Tabla de síntoma y solución | Opcional |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Requisitos previos** | GuíaBuenasPrácticas; DecisiónArquitectura | Cada herramienta tiene su versión, y quien empieza tiene todos los accesos antes del primer paso. |
| **Preparación** | GuíaEntornoEjecución; EspecificaciónImplementación | Quien no conoce el proyecto deja el entorno listo siguiendo los pasos, sin preguntar. |
| **Comandos habituales** | EspecificaciónImplementación | Los comandos se copian y se ejecutan tal cual. |
| **Verificación** | GuíaEjecuciónCasos | Un comando confirma que el entorno compila y pasa las pruebas. |
| **Problemas frecuentes** | Conversación con Construcción | Cada síntoma tiene una solución que se puede aplicar. |

## Reglas propias

- **Lo que se automatiza, se automatiza.** Un script o un contenedor de desarrollo reemplaza los pasos manuales, y la guía lo invoca.
- **Versiones explícitas.** Cada herramienta y cada dependencia declaran su versión.
- **Los secretos quedan fuera.** Un paso que necesita una credencial dice dónde se obtiene.
- **Se corrige con cada entorno nuevo.** Quien prepara un entorno y encuentra un paso que falta o falla lo corrige en la guía.

## Ejemplo

```markdown
## Requisitos previos

| Herramienta | Versión |
|---|---|
| Node.js | 22 LTS |
| Docker | 27 o posterior |

## Preparación

1. `git clone git@git.example.com:ventas/remitos.git && cd remitos`
2. `npm ci`
3. `docker compose up -d db` levanta la base local con datos de prueba.

## Comandos habituales

| Tarea | Comando |
|---|---|
| Probar | `npm test` |
| Ejecutar | `npm run dev` |

## Verificación

`npm test` termina sin errores.
```

## Referencias

- *Development Container Specification*: <https://containers.dev/>
