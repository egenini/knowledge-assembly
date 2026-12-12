<!-- source: artifacts/ConfigurationGuide.md | source-hash: sha256:d9e52d3b248674156a703a24612be75d99e63620fcb74d357032b0df5329e014 -->
# GuíaConfiguración

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaPráctica |
| **Composición** | Simple |
| **Necesidad** | Resolver una tarea; consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Construcción, para los parámetros que define cada componente; Despliegue, para los valores de cada entorno |
| **Roles que lo requieren** | Despliegue, Operación |
| **Configuración predominante** | Instructivo |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Condicional: el sistema requiere configuración |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | Markdown, un archivo `docs/configuration.md` en el repositorio del sistema, con una tabla de parámetros; archivo de configuración comentado |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

La GuíaConfiguración establece los parámetros que configuran el sistema y los pasos para configurarlo: qué significa cada parámetro, qué valores admite, qué valor tiene en cada entorno o dónde se obtiene, y si se puede cambiar en operación. Construcción declara los parámetros que define cada componente; Despliegue, los valores de cada entorno.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Parámetros** | Cada parámetro con su nombre, su significado, su tipo, sus valores válidos, su valor por omisión, el componente que lo define y si se puede cambiar en operación, con su efecto. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Valores por entorno** | El valor de cada parámetro en cada entorno, o dónde se obtiene. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Pasos de configuración** | Cómo se aplica la configuración y cómo se cambia un valor. | Instructivo | Apelativa | Texto paso a paso | Obligatorio |
| **Verificación** | Cómo comprobar que el sistema tomó la configuración. | Instructivo | Apelativa | Comando con su resultado esperado | Obligatorio |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Parámetros** | EspecificaciónImplementación; Despliegue (modelo) | Cada parámetro que lee el código figura, con su significado, su tipo y sus valores válidos. |
| **Valores por entorno** | Despliegue (modelo); RegistroCambios | Cada parámetro tiene su valor o su fuente en cada entorno, y ningún secreto figura en la guía. |
| **Pasos de configuración** | Despliegue (modelo) | Quien despliega aplica o cambia un valor siguiendo los pasos. |
| **Verificación** | Bloque Parámetros | Un comando confirma el valor que tomó el sistema. |

## Reglas propias

- **Los secretos quedan fuera.** Un secreto figura por su nombre y por el lugar de donde se obtiene, como una bóveda de secretos.
- **La configuración fuera del código.** Lo que cambia entre entornos se lee de la configuración, según *The Twelve-Factor App*.
- **Cada parámetro nuevo entra a la guía con el cambio que lo agrega.** El RegistroCambios de la versión lo anuncia.
- **Dos dueños, una guía.** Construcción mantiene la tabla de Parámetros; Despliegue, la de Valores por entorno.

## Ejemplo

```markdown
## Parámetros

| Parámetro | Significado | Tipo | Valores | Por omisión | Componente | Cambia en operación |
|---|---|---|---|---|---|---|
| `REMITOS_MAX_RPS` | Consultas por segundo que acepta la API de remitos | Entero | 1 a 500 | 50 | Servicio de remitos | Sí: al bajarlo, el exceso recibe 429 |
| `DB_PASSWORD` | Contraseña de la base de remitos | Secreto | — | — | Servicio de remitos | No |

## Valores por entorno

| Parámetro | Prueba | Producción |
|---|---|---|
| `REMITOS_MAX_RPS` | 20 | 50 |
| `DB_PASSWORD` | Bóveda, `test/remitos/db` | Bóveda, `prod/remitos/db` |
```

## Referencias

- *The Twelve-Factor App*, III. Config: <https://12factor.net/config>
