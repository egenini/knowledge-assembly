<!-- source: README.md | source-hash: sha256:c473ae0dd5a238b2195b1558fab10593f7174fc315e898d16b5f4a0109107e0f -->
# Knowledge Assembly

Convierte la documentación de un sistema de software en [artefactos de comunicación](knowledge-assembly.md): cada requisito, decisión, contrato, modelo y guía sigue una ficha, la especificación de su tipo, que le dice a un agente de IA qué escribir y le da a quien lo lee, agente o persona, un marco claro para interpretarlo. Vos decís qué necesitás y decidís; los agentes escriben.

## El problema

Un equipo construye un sistema con ayuda de agentes de IA. El conocimiento del sistema está disperso: una parte en documentos que nadie actualiza, otra en tickets, otra en la cabeza de las personas y otra en conversaciones viejas con un agente. Cada sesión de un agente empieza de cero. El agente supone lo que no encuentra y escribe lo que produce cada vez con otra forma; cuando lee lo que escribieron otros, no distingue una regla que hay que aplicar de un ejemplo, ni lo vigente de lo que solo se propuso y todavía espera que alguien lo acepte. A veces "decide" cosas que nadie aprobó. Las personas, por su lado, no saben qué está vigente ni qué va a romper un cambio.

## Cómo se ve

> **Vos:** Los clientes necesitan consultar un remito por su número.
>
> **Agente (como Análisis):** Redacté RF-112, *Consultar un remito por su número*, como propuesto: la necesidad y quién la tiene, el comportamiento, los criterios de aceptación y la regla de visibilidad que aplica, LD-04. "Remito" todavía no está en el diccionario; propuse su definición. ¿Aceptás el requisito y la definición?
>
> **Vos:** Sí.
>
> **Agente (como QA):** Escribí los casos de prueba que verifican RF-112, uno por criterio de aceptación.

No escribiste el requisito: dijiste qué hacía falta y lo aceptaste. El agente lo escribió siguiendo la ficha de su tipo, así que el próximo agente que lea RF-112 sabe dónde está la necesidad, qué parte es una regla que aplicar y cuál un criterio que verificar, y que está aceptado, no solo propuesto.

Un artefacto de comunicación es cualquier pieza que lleva conocimiento del sistema a alguien que tiene que actuar con él, persona o agente: un requisito, un contrato, un diagrama, una guía. Cada tipo tiene una ficha que lista sus bloques, las partes que tiene que tener (en un requisito: la necesidad, el comportamiento, las reglas que aplica y los criterios de aceptación), y cómo verificar cada uno. Cada bloque contiene un solo tipo de texto, así quien lo lee sabe si está leyendo una regla, un paso o una explicación. El marco explica cómo se construyen los artefactos en [knowledge-assembly.md](knowledge-assembly.md#3-configuración-textual-bloques-y-técnicas).

## Qué podés hacer

- **Decir qué necesitás y dejar que los agentes escriban.** No llenás plantillas: respondés lo que el agente pregunta y aceptás o rechazás lo que propone. Si querés escribir o corregir un artefacto vos, su ficha te dice qué tiene que contener.
- **Hacer que cada tipo de artefacto se redacte y se revise a partir de su ficha**, con sus bloques y el criterio de aceptación de cada uno: requisitos, reglas de negocio, decisiones de arquitectura, contratos de API, modelos de datos y de estados, modelos de amenazas, guías de prueba, de despliegue, de configuración y de operación, registros de incidentes, registros de cambios y más.
- **Darles a los agentes un marco claro para leer.** Cada artefacto dice qué es, cada bloque qué tipo de texto contiene (una regla que aplicar, un paso que seguir, un criterio que verificar, una explicación), y cada artefacto si está vigente, obsoleto o propuesto, es decir, esperando que una persona lo acepte (ver [bloques y configuraciones](knowledge-assembly.md#3-configuración-textual-bloques-y-técnicas) y [vigencia](knowledge-assembly.md#vigencia)).
- **Trabajar con un agente en un rol**: Análisis, Arquitectura, Diseño, Construcción, QA, Seguridad, Gestión de configuración y cambios, Despliegue, Operación. Cada rol sabe qué vigila, cuándo interviene y qué revisa de los demás (ver [roles](knowledge-assembly.md#5-rol)).
- **Dejar las decisiones en manos de las personas**: lo que escribe un agente queda propuesto hasta que una persona lo acepta (ver [autoridad](knowledge-assembly.md#autoridad)).
- **Comprobar, antes de aceptar un artefacto, que se puede actuar con él**: un agente de cada rol que lo recibe dice qué haría con él y qué le falta (ver [prueba del receptor](knowledge-assembly.md#prueba-del-receptor)).
- **Producir en cada cambio solo lo que pide su alcance**: un arreglo chico lleva su origen, un caso de prueba y una entrada en el registro de cambios; un cambio amplio suma lo que activan sus condiciones, y la lista queda escrita en su tarea para que la revises (ver [qué produce un cambio](knowledge-assembly.md#obligatoriedad)).
- **Entregar un pedido con sus archivos**, en cualquier formato, dejándolos en una carpeta o pasándole las rutas al agente: el pedido recibe su número, lo que no es texto plano recibe una transcripción que cualquiera puede leer, y los requisitos citan de dónde salieron (ver [pedidos](knowledge-assembly.md#pedidos)).
- **Incorporar lo que ya tenés** (documentos, páginas de wiki, diagramas), clasificándolo y evaluando cada pieza contra su ficha (ver [incorporación de artefactos existentes](knowledge-assembly.md#incorporación-de-artefactos-existentes)).
- **Conocer el contexto de un cambio y su impacto** antes de hacerlo, y verificar los artefactos en busca de referencias rotas, partes faltantes, y criterios de aceptación, reglas y operaciones sin caso de prueba.
- **Llevar una memoria fuera de la conversación.** Las cuestiones guardan cada tema con lo que se decidió y dónde quedó; las tareas guardan el trabajo con su avance y lo que esperan. El agente no depende de un contexto largo ni del historial de una sesión para saber qué se decidió o qué falta, y las dos ordenan el trabajo: un tema por vez, que se deja y se retoma sin perder nada, y las tareas con lo que se puede empezar (ver [conversaciones guiadas por cuestiones](question-driven-conversations.md)).
- **Mejorar el marco con el uso**: cada cambio a una ficha, un rol o una skill registra la señal que lo disparó y el efecto que debería tener, y ese efecto se comprueba después (ver [mejora](knowledge-assembly.md#mejora)).

## Qué no hace

- No es un método: no hay una serie de pasos que seguir, ni pide fases, sprints, ceremonias o reuniones. Se adapta a la forma en que tu equipo ya trabaja: los roles y los artefactos se aplican cuando el trabajo los pide.
- No reemplaza tus herramientas: los gestores de tickets, las herramientas de modelado y las wikis pueden contener los artefactos; las fichas dicen qué deben contener.
- No decide: los agentes proponen y las personas aceptan. La regla está escrita para los agentes y los chequeos informan lo que la rompe; que a un agente se le pueda impedir romperla depende del agente.
- Por ahora cubre el desarrollo de software; el [marco](knowledge-assembly.md) en sí es general, y con él se pueden aplicar otros dominios.
- Es una primera versión (0.1.0), construida mientras se desarrollaba el propio marco; su primera prueba en un proyecto real de un equipo está pendiente.

## Cómo empezar

Necesitás un agente de IA que pueda leer tu repositorio y correr comandos, Python 3.8 o posterior y Git.

1. Cloná el marco: `git clone https://github.com/egenini/knowledge-assembly`.
2. Agregá al `AGENTS.md` de tu proyecto, el archivo que los agentes de IA leen primero en un repositorio, el bloque que les dice a los agentes dónde está el marco y qué correr al empezar una sesión.
3. Contale al agente una necesidad: *"Los clientes necesitan consultar un remito por su número."* Para lo que ya tenés: *"Incorporá lo que hay en docs/."*

[Adoptar el marco en un proyecto](docs/adopt.md) lo recorre paso a paso: el bloque de `AGENTS.md`, cómo preparar un proyecto nuevo o uno con documentación, y un primer pedido y un primer cambio.

## Funciona con

Estas skills forman parte del marco y también se publican solas, porque no dependen de él:

- **[question-map](https://github.com/egenini/question-map)**: lleva los temas de la conversación, para dejarlos y retomarlos sin perder lo decidido.
- **[task-map](https://github.com/egenini/task-map)**: lleva el trabajo como tareas con su disparador, su avance y su evidencia.
- **[artifact-index](https://github.com/egenini/artifact-index)**: responde el contexto que necesita un artefacto y el impacto de cambiarlo, y verifica los artefactos; el marco publica la configuración de su dominio de desarrollo de software en [`domains/software-development.index.json`](../domains/software-development.index.json).

## Referencia

### En tu proyecto

Usar el marco agrega a tu repositorio solo lo que produce tu trabajo: `AGENTS.md` con el bloque del marco, `artifact-index.json`, `requests/` para los pedidos y sus archivos, `docs/artifact-catalog.md`, `questions/` y `tasks/`, la memoria de la conversación y del trabajo, y las carpetas de los artefactos a medida que aparecen (`requirements/`, `test-cases/`, `architecture-decisions/`, `models/` y las demás que lista el dominio del desarrollo de software). El marco queda en su propio clon.

### Contenido

- **El marco** ([knowledge-assembly.md](knowledge-assembly.md)) explica qué es un artefacto de comunicación y cómo se construye: para quién es y para qué (sección 2), los bloques que lo componen y el tipo de texto de cada uno (secciones 3 y 4), el rol que lo provee (sección 5), y cuándo debe existir y cómo evoluciona (sección 6). El conjunto de todos los artefactos de un sistema es su ensamble de conocimiento.
- **El dominio del desarrollo de software** ([domains/software-development.md](domains/software-development.md)) aplica el marco al software: qué artefactos necesita un sistema de software, qué rol provee cada uno y qué roles lo requieren.
- **Fichas de artefacto** ([artifacts/](artifacts/)): una ficha por tipo de artefacto, con sus bloques y cómo verificar cada uno.
- **Roles** ([roles/](roles/)): qué provee, requiere y vigila cada rol.
- **Skills** ([skills/](../skills/)): una [Agent Skill](https://agentskills.io/) por artefacto y por rol, derivada de su ficha, con los scripts que corren los agentes. La lista completa está en [skill-catalog.md](skill-catalog.md).
- **Guía de adopción** ([docs/adopt.md](docs/adopt.md)): cómo adoptar el marco en un proyecto, paso a paso.
- **Integraciones** ([agents/](../agents/), [hooks/](../hooks/)): un subagente por rol y un hook que deja las decisiones en manos de las personas, para los agentes que los admiten; la guía de adopción dice cómo instalarlos.
- **Explicaciones de apoyo**: [question-driven-conversations.md](question-driven-conversations.md) y [retrieval-and-composition.md](retrieval-and-composition.md).
- **Diccionario** ([glossary.md](glossary.md)): los términos del marco en inglés y en castellano.

### Idiomas

El inglés es la fuente. La traducción al castellano está en [es/](.), con las mismas rutas; cada archivo traducido registra el hash de su fuente, y `python skills/translation_status.py check` informa qué traducciones están desactualizadas.

### Versión y licencia

Versión 0.1.0.

- Scripts (`*.py`): [MIT](../LICENSE).
- Texto (el marco, las fichas, los roles, las skills, los subagentes, este README): [CC BY 4.0](../LICENSE-CC-BY-4.0.txt).
