<!-- source: artifacts/Tutorial.md | source-hash: sha256:ff10453eb854a99009d15e730af280ab711f785e210365ffbb9f415b2df86377 -->
# Tutorial

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Tutorial |
| **Composición** | Simple |
| **Necesidad** | Aprender: dar los primeros pasos con el sistema o con un tema de él, haciéndolos |
| **Receptores** | Persona que empieza con el sistema o el tema; un agente usa sus pasos y sus ejemplos |
| **Rol que lo provee** | Cualquier rol, sobre su propio tema (sección 1 de la aplicación al desarrollo de software) |
| **Roles que lo requieren** | Ningún rol fijo: quien empieza con el tema, por ejemplo alguien nuevo en el equipo o quien adopta el sistema |
| **Configuración predominante** | Instructiva |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Opcional: hay personas que tienen que aprender el sistema usándolo |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Se revisa cuando cambia un comando, una pantalla o un resultado de uno de sus pasos. |
| **Soporte** | Texto Markdown con comandos y código, en el repositorio del sistema (por ejemplo `docs/`) o en el sistema de ayuda de la organización |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado a partir de las guías y los artefactos de su tema, y probado siguiéndolo |

## Descripción

El Tutorial enseña haciendo: lleva a quien lee por un camino, paso a paso, desde donde está hasta un primer resultado que funciona, para que gane confianza y el conocimiento básico del tema. No cubre todos los casos ni explica todos los conceptos: elige un camino, muestra el resultado de cada paso y enlaza a la Explicación para los conceptos y a las guías y la referencia para el resto.

Se distingue de los otros artefactos que dan pasos. Una guía del dominio (la GuíaDeUso, la GuíaEntornoDesarrollo, la GuíaOperación) responde a una tarea que quien lee ya sabe que tiene que hacer; el Tutorial conduce a alguien que está empezando. La Presentación dice qué es el sistema y si le sirve; el Tutorial viene después, para quien decidió usarlo.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Título y objetivo** | Lo que quien lee habrá hecho y tendrá funcionando al final, y para quién es el tutorial. | Descriptiva | Informativa | Título y enunciado | Obligatorio |
| **Antes de empezar** | Lo que quien lee necesita: conocimientos, herramientas con sus versiones, accesos y cuánto lleva; las convenciones del texto, como los marcadores de los comandos. | Descriptiva | Informativa | Lista | Obligatorio |
| **Pasos** | El camino en orden, cada paso con lo que hay que hacer, el comando o la acción, y el resultado que quien lee ve. | Instructiva | Apelativa | Secciones numeradas con comandos y su salida esperada | Obligatorio |
| **Resultado** | Lo que quien lee tiene ahora, y cómo comprobarlo. | Descriptiva | Informativa | Lista o tabla | Obligatorio |
| **Siguiente** | Adónde ir desde acá: las guías para otras tareas, la Explicación de los conceptos y la referencia. | Descriptiva | Informativa | Lista de enlaces | Obligatorio |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Título y objetivo** | El tema; la Presentación | Quien lee solo el título y el objetivo sabe qué va a lograr y si el tutorial es para él. |
| **Antes de empezar** | GuíaEntornoDesarrollo; GuíaEntornoEjecución; GuíaConfiguración | Quien cumple lo que lista puede seguir todos los pasos; no le falta nada que un paso necesite. |
| **Pasos** | GuíaDeUso; GuíaEntornoDesarrollo; los artefactos del tema | Quien los sigue en un entorno limpio llega al resultado de cada paso sin ayuda; cada comando corre tal como está escrito. |
| **Resultado** | Los pasos | Nombra algo que quien lee puede ver o ejecutar. |
| **Siguiente** | El ensamble de conocimiento | Cada enlace lleva a un artefacto que existe. |

## Reglas propias

- **Un solo camino.** El tutorial elige una forma y la sigue; las alternativas van a las guías. Cuando el comienzo depende del entorno de quien lee (un sistema operativo, una herramienta), la bifurcación va antes de los pasos o en una sección corta, y los pasos vuelven a unirse.
- **Un resultado visible en cada paso.** Quien lee sabe después de cada paso que funcionó: una salida, un archivo, una pantalla.
- **Probado antes de publicarse.** Cada comando se corre tal como está escrito en un entorno limpio; lo que no se pudo probar queda marcado como no probado.
- **Los conceptos, por enlace.** El tutorial explica solo lo que el paso necesita, en una oración, y enlaza a la Explicación para el resto.
- **Ejemplos reales y chicos.** El ejemplo que construye quien lee es chico y se parece a un uso real; un agente aprende de él como de un Ejemplo.
- **Cambia con el sistema.** Un cambio en un comando, una pantalla o un resultado de uno de sus pasos revisa el tutorial.

## Ejemplo

```markdown
# Registrar tu primer pedido

Al final vas a tener un pedido con sus archivos registrado como REQ-001, listo para Análisis. Para quien trae pedidos a un proyecto que usa Knowledge Assembly.

## Antes de empezar

- Python 3.8 o posterior, y el marco clonado en <clon>.
- Un proyecto donde se corrió `request_map.py init`. Unos cinco minutos.

## 1. Dejar los archivos

Copiá los archivos en `requests/inbox/ventas/`. Después corré `python <clon>/skills/request-intake/scripts/request_map.py list`: muestra `- ventas` en la bandeja.

## 2. Registrarlo

Corré `python <clon>/skills/request-intake/scripts/request_map.py new "Consultar remitos" --from requests/inbox/ventas`. Responde `Creado REQ-001`, y la bandeja queda vacía.

## Resultado

La carpeta `requests/REQ-001-consultar-remitos/` tiene el registro y los originales con su hash.

## Siguiente

- Revisar una transcripción: la guía de uso de request-intake.
- Por qué los pedidos son artefactos: Knowledge Assembly, sección 5, Pedidos.
```

## Referencias

- Daniele Procida, *Diátaxis*, Tutorials: <https://diataxis.fr/tutorials/>
- Google, *Developer documentation style guide*, Procedures: <https://developers.google.com/style/procedures>
