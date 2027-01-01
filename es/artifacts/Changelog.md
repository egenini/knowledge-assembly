<!-- source: artifacts/Changelog.md | source-hash: sha256:3339addd59a1c95cac2dea51baa7156055ad430c95cd162ffb632b0b3cf31b59 -->
# RegistroCambios

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Registro |
| **Composición** | Simple |
| **Necesidad** | Conocer lo sucedido |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Gestión de configuración y cambios |
| **Roles que lo requieren** | Despliegue, Operación |
| **Configuración predominante** | Narrativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Opcional: otros usan las versiones del sistema y necesitan saber qué cambió |
| **Alcance** | Evento |
| **Ciclo de vida** | Por estados: cada versión agrega su entrada; la sección Sin publicar acumula los cambios hasta la entrega. |
| **Soporte** | Markdown, un archivo `CHANGELOG.md` en la raíz del repositorio del sistema, según *Keep a Changelog* |
| **Estructura** | Definida por el formato del soporte |
| **Origen** | Redactado; puede generarse a partir de los mensajes de commit cuando siguen una convención como *Conventional Commits* |

## Descripción

El RegistroCambios relata en orden los cambios de cada versión del sistema, según la convención *Keep a Changelog*: una entrada por versión, con su número y su fecha, y los cambios agrupados por tipo. Despliegue lo lee para saber qué instala, y Operación, para saber qué cambia en la operación.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Sin publicar** | Los cambios hechos desde la última versión. | Narrativa | Informativa | Entradas agrupadas por tipo | Obligatorio |
| **Versión** | Número de versión y fecha de la entrega. | Descriptiva | Informativa | Encabezado de la entrada | Obligatorio |
| **Cambios** | Los cambios de la versión, agrupados en Agregado, Cambiado, Obsoleto, Eliminado, Corregido y Seguridad, cada uno con su origen. | Narrativa | Informativa | Lista por tipo | Obligatorio |
| **Cambios incompatibles** | Los cambios que rompen a consumidores, con lo que tienen que hacer. | Narrativa | Apelativa | Lista | Condicional: la versión rompe la compatibilidad |
| **Impacto en despliegue y operación** | Cambios de configuración, de entorno o de procedimientos que trae la versión. | Descriptiva | Apelativa | Lista | Condicional: la versión cambia la configuración, el entorno o la operación |

## Correspondencia con formatos

| Bloque | Keep a Changelog |
|---|---|
| **Sin publicar** | Sección `## [Unreleased]` |
| **Versión** | Sección `## [x.y.z] - AAAA-MM-DD` |
| **Cambios** | Subsecciones `### Added`, `### Changed`, `### Deprecated`, `### Removed`, `### Fixed`, `### Security`, con los nombres en el idioma del proyecto si así se decide |
| **Cambios incompatibles** | Entradas marcadas **BREAKING** dentro de su tipo |
| **Impacto en despliegue y operación** | Subsección propia de la versión |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Sin publicar** | Historial del control de versiones | Cada cambio hecho desde la última versión figura, con su origen. |
| **Versión** | DecisiónArquitectura (estrategia de versiones) | El número sigue el esquema de versiones vigente y dice si hay cambios incompatibles. |
| **Cambios** | Historial del control de versiones; RequisitoFuncional; AnálisisIncidente | Cada cambio se entiende sin leer el código y cita su origen: el requisito, el defecto o la decisión, por identificador. |
| **Cambios incompatibles** | API; RecursoCompartido; RegistroConsumidores | Cada cambio incompatible nombra la interfaz, lo que rompe y lo que hace el consumidor. |
| **Impacto en despliegue y operación** | GuíaConfiguración; GuíaOperación | Despliegue y Operación saben qué cambiar sin leer el código. |

## Reglas propias

- **Para personas, no para máquinas.** Cada entrada describe el efecto del cambio, no el commit.
- **Cada cambio con su origen.** Requisito, defecto o decisión, por identificador.
- **Lo incompatible se anuncia.** Un cambio incompatible se marca y sube la versión mayor.
- **Las entradas publicadas no se reescriben.** Una corrección a una entrada publicada se agrega como nota en la versión siguiente.
- **Un agente entrega la entrada propuesta.** El número de versión y la entrada los acepta una persona con autoridad sobre Gestión de configuración y cambios.

## Ejemplo

```markdown
## [Unreleased]

## [1.2.0] - 2026-12-01

### Added

- Consulta de un remito por su número (RF-112, API-03).

### Fixed

- El cargo de envío al interior aplicaba el umbral de CABA (LD-04, defecto D-231).

### Impacto en despliegue y operación

- Nuevo parámetro `REMITOS_MAX_RPS` (GuíaConfiguración, GC-02).
```

## Referencias

- Olivier Lacan, *Keep a Changelog*: <https://keepachangelog.com/>
- *Semantic Versioning*: <https://semver.org/>
- *Conventional Commits*: <https://www.conventionalcommits.org/>
