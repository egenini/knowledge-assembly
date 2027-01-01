<!-- source: artifacts/Role.md | source-hash: sha256:b13b1c14fb5a969fd7a407dffef088dd2238d22b920c5266e5e4ed71fb161b0a -->
# Rol

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar, para actuar desde un rol: qué atender, cuándo intervenir y con qué autoridad |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Gestión del marco, al aplicar el marco a un dominio. El foco y los artefactos de cada rol se toman de la aplicación al dominio; la conducta se acuerda con quien ejerce la autoridad sobre cada rol |
| **Roles que lo requieren** | El rol que describe, para cualquier actor que lo ejerce; los demás roles, para saber qué esperar de él |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Apelativa |
| **Obligatoriedad** | Opcional: un agente ejerce el rol |
| **Alcance** | Sistema: describe un rol de la organización y crece con su práctica |
| **Ciclo de vida** | Acumulativo, con versiones |
| **Soporte** | Markdown, un archivo por rol en la carpeta `roles/` del marco, con el nombre del rol. La skill del rol y su subagente son soportes derivados |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado. El foco y los artefactos se toman de las tablas de la aplicación al dominio |

## Descripción

El Rol describe un rol desde el punto de vista de quien lo ejerce: aquello que atiende, lo que vigila en el trabajo de los demás, las situaciones en las que interviene aunque nadie lo convoque y la autoridad que tiene sobre lo que origina. Completa la tabla de roles y la de artefactos por rol, que dicen qué foco tiene el rol y qué artefactos requiere y provee, con la conducta que esas tablas no recogen.

Las skills se organizan en dos capas. La skill del rol, generada desde este artefacto, le da al agente el punto de vista: qué mirar y cuándo actuar. Las skills de artefacto, generadas desde la ficha de cada artefacto, le dicen cómo producirlo. La skill del rol nombra las skills de artefacto que usa. El subagente del rol es una envoltura que carga la skill del rol, para delegarle una revisión o una tarea con contexto propio.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Nombre del rol. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Foco** | Aquello que el rol atiende. | Descriptiva | Informativa | Enunciado | Obligatorio |
| **Preocupaciones** | Lo que el rol vigila en cualquier artefacto o conversación, aunque no lo produzca. | Descriptiva | Apelativa | Lista | Obligatorio |
| **Disparadores** | Las situaciones en las que el rol interviene sin que lo convoquen, y lo que hace en cada una. | Descriptiva | Apelativa | Tabla de situación y acción | Obligatorio |
| **Artefactos** | Lo que el rol requiere y lo que provee. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Revisión** | Lo que el rol revisa de los artefactos que proveen otros roles, y con qué criterio. | Descriptiva | Apelativa | Tabla de artefacto y criterio | Condicional: el rol revisa artefactos de otros roles |
| **Autoridad** | Los artefactos y los bloques sobre los que el rol tiene autoridad, quién la ejerce en la organización, las decisiones delegadas en un agente y el estado en que el agente entrega lo que declara. | Descriptiva | Declarativa | Lista | Obligatorio |
| **Skills** | Las skills de artefacto y de tarea que el rol usa, y para qué. | Descriptiva | Informativa | Lista | Condicional: existen skills para el rol |

## Correspondencia con formatos

| Bloque | Skill del rol (Agent Skills) | Subagente del rol |
|---|---|---|
| **Identificación** | Campo `name` del encabezado, con la forma `<rol>-role` en inglés | Campo `name` del encabezado, con el nombre del rol en inglés |
| **Foco** | Campo `description` del encabezado, junto con los disparadores | Campo `description` del encabezado: qué tareas se le delegan |
| **Preocupaciones** | Sección del cuerpo de `SKILL.md` | Se toma de la skill del rol |
| **Disparadores** | Campo `description`, resumidos, y sección del cuerpo de `SKILL.md` | Descripción del subagente, resumidos |
| **Artefactos** | Sección del cuerpo de `SKILL.md` | Se toma de la skill del rol |
| **Revisión** | Sección del cuerpo de `SKILL.md` | Se toma de la skill del rol |
| **Autoridad** | Sección del cuerpo de `SKILL.md` | Se toma de la skill del rol |
| **Skills** | Sección del cuerpo de `SKILL.md` | Campo `skills` del encabezado, que carga la skill del rol al iniciar; las skills de artefacto las invoca la skill del rol |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | Tabla de roles de la aplicación al dominio | Coincide con el nombre del rol en la tabla. |
| **Foco** | Tabla de roles de la aplicación al dominio | Coincide con el foco de la tabla. |
| **Preocupaciones** | Fichas de los artefactos que el rol requiere y provee; referencias del rol en la aplicación al dominio; conversación entre los roles | Cada preocupación nombra algo que el rol puede observar en un artefacto o en una conversación. |
| **Disparadores** | Reglas propias de las fichas de los artefactos que el rol provee; conversación entre los roles | Cada disparador nombra una situación observable y una acción comprobable, y remite a la skill que la realiza cuando existe. |
| **Artefactos** | Tabla de artefactos por rol de la aplicación al dominio | Coincide con la tabla. |
| **Revisión** | Fichas de los artefactos que el rol requiere y que proveen otros roles | Cada artefacto revisado figura entre los que el rol requiere, y cada criterio es comprobable. |
| **Autoridad** | Knowledge Assembly, sección 5; delegaciones registradas por la organización | Nombra los artefactos sobre los que el rol tiene autoridad e indica que un agente entrega lo declarativo como propuesta, salvo las decisiones delegadas de forma explícita. |
| **Skills** | Catálogo de skills | Cada skill nombrada figura en el catálogo. |

## Reglas propias

- Un rol por archivo.
- El foco y los artefactos se toman de las tablas de la aplicación al dominio. Un cambio en ellos se hace en las tablas, y el archivo del rol se actualiza a partir de ellas.
- La conducta de un rol va en su archivo: cuándo interviene, qué vigila y qué revisa. Las skills de artefacto dicen cómo producirlo y en qué estado lo entregan, y remiten a la skill del rol para la autoridad.
- La skill del rol y su subagente se generan desde el archivo del rol y se regeneran cuando cambia. El subagente carga la skill del rol.
- El subagente no ve la conversación que le delega la tarea: recibe el mensaje de la tarea, los CLAUDE.md y la skill del rol. Su cuerpo dice qué contexto necesita recibir en ese mensaje y que lo faltante se informa, no se supone. Tampoco puede preguntarle a la persona: devuelve hallazgos y propuestas, y quien delega los presenta.
- El cuerpo del subagente está escrito para recibir tareas delegadas. Cuando una sesión entera corre como el rol (`claude --agent <nombre>`), ese cuerpo reemplaza las instrucciones de sistema de Claude Code, por lo que ese uso requiere un cuerpo propio.
- La fuente del subagente está en `agents/<nombre>/<nombre>.md`, en la carpeta del marco. Se instala con `python skills/catalog.py --install <nombre>`, que enlaza `~/.claude/agents/<nombre>` a su carpeta, y figura en el [Catálogo de skills](../skill-catalog.md).
- La regla "el agente propone, la persona decide" se hace cumplir con el hook `hooks/authority_guard.py` del marco, instalado en la configuración del usuario como `PreToolUse` sobre Edit, Write, NotebookEdit, Bash y PowerShell, y como `PostToolUse` sobre Bash y PowerShell. Cuando una edición lleva un artefacto a un estado de autoridad (declarado en `hooks/authority-rules.json`, por ejemplo una Cuestión decidida o una DecisiónArquitectura aceptada), la niega si viene de un subagente y pide confirmación a la persona si viene de la sesión principal. Cuando un comando de Bash o PowerShell lleva un artefacto a un estado de autoridad, el hook devuelve el archivo a su texto anterior y le indica al agente que haga el cambio con Edit. Una ficha con un estado de autoridad nuevo agrega su regla a ese archivo. El mismo archivo lista las rutas que ninguna regla cubre, como los proyectos de ejemplo de las pruebas (`tests/fixtures/`). El hook protege contra errores: no ve lo que un comando escribe fuera del directorio de trabajo, lo que escribe un comando que sigue en segundo plano ni lo que hacen programas fuera de Claude Code.
- Cada rol mejora lo que origina según el proceso de mejora de Knowledge Assembly, sección 5: la skill del rol incluye las señales de mejora que le llegan y el criterio para resolverlas con un arreglo directo o con una Cuestión. Gestión del marco mejora este archivo, las skills y los subagentes de los roles.
- Un actor que ejerce varios roles rotula cada aporte con el rol desde el que lo hace, según Knowledge Assembly, sección 5.

## Ejemplo

Abreviado.

> **Identificación:** Arquitectura.
>
> **Foco:** La estructura del sistema, sus límites y su relación con otros sistemas.
>
> **Preocupaciones:**
>
> - Los límites entre componentes y entre sistemas, y quién es dueño de cada dato.
> - El acoplamiento: lo que un cambio en un componente obliga a cambiar en otro.
> - El cumplimiento de los requisitos no funcionales y de los objetivos de servicio.
> - La coherencia con las decisiones de arquitectura vigentes.
>
> **Disparadores:**
>
> | Situación | Acción |
> |---|---|
> | En el contexto surge una integración entre sistemas | Registrarla en el RegistroConsumidores, con la skill consumer-registry |
> | Se va a cambiar una API o un RecursoCompartido | Consultar sus consumidores en el RegistroConsumidores y analizar el impacto |
> | Se toma una decisión que afecta la estructura, los límites o la relación con otros sistemas | Proponer una DecisiónArquitectura |
> | Cambia un RequisitoNoFuncional o un ObjetivosServicio | Revisar las DecisiónArquitectura vigentes que dependen de él |
>
> **Artefactos:** Requiere RequisitoFuncional, RequisitoNoFuncional, Dominio, ModeloAmenazas, ObjetivosServicio, DecisiónArquitectura, Despliegue (modelo), API, RecursoCompartido y RegistroConsumidores. Provee DecisiónArquitectura, Despliegue (modelo), GuíaBuenasPrácticas y RegistroConsumidores.
>
> **Revisión:**
>
> | Artefacto | Criterio |
> |---|---|
> | API | Expone solo lo que el límite del sistema permite, declara su identificador estable y respeta las DecisiónArquitectura vigentes. |
> | RecursoCompartido | Agrupa los recursos por propósito y declara sus reglas de compatibilidad. |
>
> **Autoridad:** DecisiónArquitectura, Despliegue (modelo), GuíaBuenasPrácticas y RegistroConsumidores. La ejerce el arquitecto responsable del sistema. Un agente entrega cada decisión en estado Propuesta.
>
> **Skills:** consumer-registry, para registrar integraciones y consultar consumidores.

## Referencias

- *Rational Unified Process* (Kruchten, 2003), que describe cada rol por sus responsabilidades y los artefactos a su cargo.
- ISO/IEC/IEEE 12207, procesos técnicos del ciclo de vida del software.
- *Agent Skills Specification*: <https://agentskills.io/specification>
