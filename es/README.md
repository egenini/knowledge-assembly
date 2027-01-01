<!-- source: README.md | source-hash: sha256:7b9bd2e9cd74be3c60d12717459d87420c15e2425a0185f4bf4f7c3797f6ab30 -->
# Knowledge Assembly

Guarda en archivos de tu proyecto qué se decidió y por qué, qué falta hacer y cómo se verifica cada cambio, para que cualquier agente de IA o persona pueda seguir el trabajo en un sistema de software sin la conversación que lo empezó. Vos decís qué necesitás y decidís; los agentes escriben.

## El problema

Construís un sistema con ayuda de agentes de IA. Lo que se decidió, y por qué, queda en conversaciones viejas, en tickets y en la cabeza de las personas. Cada sesión de un agente empieza de cero: vuelve a preguntar, o supone lo que no encuentra. Un mes después alguien cambia algo que se había decidido a propósito, y nadie se da cuenta. A veces el agente "decide" cosas que nadie aprobó. Y cuando otra persona u otro agente sigue el trabajo, no sabe qué está hecho, qué falta ni qué puede romper un cambio.

## Cómo se ve

Un diálogo ilustrativo:

> **Vos:** Los clientes necesitan consultar un remito por su número.
>
> **Agente:** Hay una decisión anterior que aplica: un cliente ve solo sus remitos, porque muestran precios acordados con cada uno. Algo no está decidido: qué responder cuando el número es de otro cliente. Propongo "no encontrado", para que nadie se entere de que existe. ¿La aceptás?
>
> **Vos:** Sí.
>
> **Agente:** Registré la decisión con su motivo y abrí la tarea, con dos casos: un remito del cliente y uno de otro. El remito lleva el nombre y la dirección de quien recibe, que son datos personales: propongo mostrar solo la ciudad. ¿Sigo?

El próximo agente que toque la búsqueda, en una sesión limpia, encuentra la decisión, su motivo, la tarea y los casos, y no te vuelve a preguntar.

## Qué podés hacer

Con el núcleo, que todo proyecto usa desde el primer cambio:

- **Dejar un tema y retomarlo** sin perder lo decidido ni depender de una conversación larga: cada tema es una cuestión con su decisión, su motivo y dónde quedó (ver [conversaciones guiadas por cuestiones](question-driven-conversations.md)).
- **Saber qué falta hacer y qué se puede empezar ahora**: cada trabajo es una tarea con su avance, lo que espera y la evidencia de que está hecho.
- **Averiguar, antes de un cambio, a qué decisiones afecta**, y que te avisen cuando contradice una.
- **Verificar cada cambio de comportamiento** con al menos un caso ejecutable.
- **Saber qué regulaciones tiene que considerar el sistema**, y que te avisen cuando un cambio trata datos personales o sensibles (ver [regulaciones y datos sensibles](knowledge-assembly.md#obligatoriedad)).
- **Dejar las decisiones en manos de las personas**: lo que escribe un agente queda propuesto hasta que una persona lo acepta (ver [autoridad](knowledge-assembly.md#autoridad)).

Cuando el cambio lo necesita:

- **Describir lo que en prosa se entiende mal**: los estados de una entidad, un resultado que depende de varias condiciones, un contrato con otro sistema, las amenazas a los datos que quedan expuestos.

Cuando un problema real lo pide:

- **Sumar otros [artefactos de comunicación](knowledge-assembly.md)**: requisitos, un diccionario, decisiones de arquitectura, guías de operación, análisis de incidentes y más. Cada tipo tiene una ficha que dice qué tiene que contener y cómo verificarlo, para que quien lo recibe pueda actuar con él. Los roles, una bandeja de pedidos y un índice de artefactos se suman de la misma manera (ver [sumar una parte](docs/add-parts.md)).

## Qué no hace

- No pide documentos por adelantado: un artefacto entra cuando se cumple su condición o cuando un problema muestra que faltaba.
- No es un método: no pide fases, sprints, ceremonias ni reuniones. Se adapta a la forma en que tu equipo ya trabaja.
- No reemplaza tus herramientas: un gestor de tickets, una herramienta de modelado o una wiki pueden contener las tareas y los artefactos.
- No decide: los agentes proponen y las personas aceptan. La regla está escrita para los agentes y los chequeos informan lo que la rompe; que a un agente se le pueda impedir romperla depende del agente.
- No garantiza que se cumpla una norma ni reemplaza el asesoramiento legal: ayuda a no pasar por alto una por desconocerla.
- Por ahora cubre el desarrollo de software; el [marco](knowledge-assembly.md) en sí es general, y con él se pueden aplicar otros dominios.
- Es una primera versión (0.1.0). Las cuestiones y las tareas se usan para desarrollar el propio marco; adoptar el núcleo en un proyecto real, con un agente que siga la guía completa, todavía no se probó.

## Cómo empezar

Necesitás un agente de IA que pueda leer tu repositorio y correr comandos, Python 3.8 o posterior y Git.

1. Cloná el marco: `git clone https://github.com/egenini/knowledge-assembly`.
2. Copiá el bloque de la [guía de adopción](docs/adopt.md#2-contarles-a-tus-agentes) en el `AGENTS.md` de tu proyecto, el archivo que los agentes de IA leen primero en un repositorio.
3. Empezá una sesión y contale al agente qué necesitás: *"Los clientes necesitan consultar un remito por su número."*

[Adoptar el marco en un proyecto](docs/adopt.md) lo recorre paso a paso, con las regulaciones, dónde guardar la memoria del proyecto y cómo comprobar que funciona.

## Funciona con

Estas skills forman parte del marco y también se publican solas, porque no dependen de él:

- **[question-map](https://github.com/egenini/question-map)**: lleva los temas de la conversación, para dejarlos y retomarlos sin perder lo decidido.
- **[task-map](https://github.com/egenini/task-map)**: lleva el trabajo como tareas con su disparador, su avance y su evidencia.
- **[artifact-index](https://github.com/egenini/artifact-index)**: responde el contexto que necesita un artefacto y el impacto de cambiarlo, y verifica los artefactos; el marco publica la configuración de su dominio de desarrollo de software en [`domains/software-development.index.json`](../domains/software-development.index.json).

## Referencia

### En tu proyecto

El núcleo agrega a tu repositorio `AGENTS.md` con el bloque del marco, `questions/` y `tasks/`; los casos van con las pruebas del proyecto. Cada parte que sumás trae su carpeta, como `models/` o `requirements/`. El marco queda en su propio clon.

### Contenido

- **El marco** ([knowledge-assembly.md](knowledge-assembly.md)) explica qué es un artefacto de comunicación y cómo se construye: para quién es y para qué (sección 2), los bloques que lo componen y el tipo de texto de cada uno (secciones 3 y 4), el rol que lo provee (sección 5), y cuándo debe existir y cómo evoluciona (sección 6). El conjunto de todos los artefactos de un sistema es su ensamble de conocimiento.
- **El dominio del desarrollo de software** ([domains/software-development.md](domains/software-development.md)) aplica el marco al software: qué artefactos puede necesitar un sistema de software, cuáles se usan por omisión, por una condición o cuando un problema los pide, y qué rol provee cada uno.
- **Fichas de artefacto** ([artifacts/](artifacts/)): una ficha por tipo de artefacto, con sus bloques y cómo verificar cada uno.
- **Roles** ([roles/](roles/)): qué provee, requiere y vigila cada rol.
- **Skills** ([skills/](../skills/)): una [Agent Skill](https://agentskills.io/) por artefacto y por rol, derivada de su ficha, con los scripts que corren los agentes. La lista completa está en [skill-catalog.md](skill-catalog.md).
- **Guía de adopción** ([docs/adopt.md](docs/adopt.md)): cómo adoptar el núcleo en un proyecto, paso a paso. **Sumar una parte** ([docs/add-parts.md](docs/add-parts.md)): qué parte resuelve cada problema, y cómo empezarla.
- **Integraciones** ([agents/](../agents/), [hooks/](../hooks/)): un subagente por rol y un hook que deja las decisiones en manos de las personas, para los agentes que los admiten; la guía de adopción dice cómo instalarlos.
- **Explicaciones de apoyo**: [question-driven-conversations.md](question-driven-conversations.md) y [retrieval-and-composition.md](retrieval-and-composition.md).
- **Diccionario** ([glossary.md](glossary.md)): los términos del marco en inglés y en castellano.

### Idiomas

El inglés es la fuente. La traducción al castellano está en [es/](.), con las mismas rutas; cada archivo traducido registra el hash de su fuente, y `python skills/translation_status.py check` informa qué traducciones están desactualizadas.

### Versión y licencia

Versión 0.1.0.

- Scripts (`*.py`): [MIT](../LICENSE).
- Texto (el marco, las fichas, los roles, las skills, los subagentes, este README): [CC BY 4.0](../LICENSE-CC-BY-4.0.txt).
