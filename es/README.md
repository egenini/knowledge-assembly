<!-- source: README.md | source-hash: sha256:0890259332f847e1953829db455cfbe6775e2c4f1f932fd8ea860da72c03501c -->
# Knowledge Assembly

Permite que personas y agentes de IA trabajen sobre el mismo sistema de software con el mismo conocimiento: cada requisito, decisión, contrato, modelo y guía se escribe para que los dos puedan encontrarlo, entenderlo y actuar con él, y solo las personas toman las decisiones.

## El problema

Un equipo construye un sistema con ayuda de agentes de IA. El conocimiento del sistema está disperso: una parte en documentos que nadie actualiza, otra en tickets, otra en la cabeza de las personas y otra en conversaciones viejas con un agente. Cada sesión de un agente empieza de cero; el agente supone lo que no encuentra, escribe lo que produce cada vez con otra forma y a veces "decide" cosas que nadie aprobó. Las personas, por su lado, no saben qué está vigente ni qué va a romper un cambio.

## Cómo se ve

> **Vos:** Los clientes necesitan consultar un remito por su número.
>
> **Agente (como Análisis):** Redacté RF-112, *Consultar un remito por su número*, como propuesto: la necesidad y quién la tiene, el comportamiento, los criterios de aceptación y la regla de visibilidad que aplica, LD-04. "Remito" todavía no está en el diccionario; propuse su definición. ¿Aceptás el requisito?
>
> **Vos:** Sí.
>
> **Agente (como QA):** Escribí los casos de prueba que verifican RF-112, uno por criterio de aceptación.

Cada artefacto de comunicación (un requisito, una regla, un contrato, un modelo, una guía, en el soporte que sea: un documento, una especificación formal, un diagrama) sigue una ficha que dice qué debe contener y cómo verificarlo, así que la persona o el agente que viene después encuentra la misma estructura; el requisito espera tu aceptación antes de que se construya algo sobre él.

## Qué podés hacer

- **Hacer que el agente redacte y revise cada tipo de artefacto** como lo haría una persona, a partir de una ficha con sus bloques y criterios de aceptación: requisitos, reglas de negocio, decisiones de arquitectura, contratos de API, modelos de datos y de estados, modelos de amenazas, guías de prueba, de despliegue, de configuración y de operación, registros de incidentes, registros de cambios y más.
- **Trabajar con un agente en un rol**: Análisis, Arquitectura, Diseño, Construcción, QA, Seguridad, Gestión de configuración y cambios, Despliegue, Operación. Cada rol sabe qué vigila, cuándo interviene y qué revisa de los demás.
- **Dejar las decisiones en manos de las personas**: un agente propone; un hook le impide llevar un artefacto a un estado aceptado.
- **Comprobar, antes de aceptar un artefacto, que se puede actuar con él**: un agente de cada rol que lo recibe dice qué haría con él y qué le falta, y el hook avisa cuando se acepta un requisito, una regla o una decisión de arquitectura sin esa prueba.
- **Saber qué artefactos necesita un sistema**, quién provee cada uno y quién lo usa.
- **Entregar un pedido con sus archivos**, en cualquier formato, dejándolos en una carpeta o pasándole las rutas a cualquier agente: el pedido recibe su número, lo que no es texto plano recibe una transcripción que cualquiera puede leer, y los requisitos citan de dónde salieron. La carpeta `requests/` del proyecto explica cómo.
- **Incorporar lo que ya tenés** (documentos, páginas de wiki, diagramas), clasificándolo y evaluando cada pieza contra su ficha.
- **Conocer el contexto de un cambio y su impacto** antes de hacerlo, y verificar los artefactos en busca de referencias rotas, partes faltantes, y criterios de aceptación, reglas y operaciones sin caso de prueba.
- **Dejar temas y retomarlos** entre sesiones, y llevar como tareas el trabajo que queda.
- **Mejorar el marco con el uso**: cada cambio a una ficha, un rol o una skill registra la señal que lo disparó y el efecto que debería tener, y ese efecto se comprueba después.

## Qué no hace

- No impone un proceso ni una metodología: los roles y los artefactos se aplican cuando el trabajo los pide.
- No reemplaza tus herramientas: los gestores de tickets, las herramientas de modelado y las wikis pueden contener los artefactos; las fichas dicen qué deben contener.
- No decide: los agentes proponen y las personas aceptan.
- Por ahora cubre el desarrollo de software; el marco en sí es general, y con él se pueden aplicar otros dominios.
- Es una primera versión (0.1.0), probada en proyectos reales y todavía en evolución.

## Cómo empezar

1. Clonar el repositorio e instalar las skills y los subagentes en Claude Code como enlaces a la fuente (Python 3.8 o posterior):

   ```
   git clone https://github.com/egenini/knowledge-assembly
   cd knowledge-assembly
   python skills/catalog.py --install
   ```

2. Si querés, registrar el hook de autoridad (ver Referencia).
3. En tu proyecto, contale al agente una necesidad: *"Los clientes necesitan consultar un remito por su número."* Para lo que ya tenés: *"Incorporá lo que hay en docs/."*

## Funciona con

Estas skills forman parte del marco y también se publican solas, porque no dependen de él:

- **[question-map](https://github.com/egenini/question-map)**: lleva los temas de la conversación, para dejarlos y retomarlos sin perder lo decidido.
- **[task-map](https://github.com/egenini/task-map)**: lleva el trabajo como tareas con su disparador, su avance y su evidencia.
- **[artifact-index](https://github.com/egenini/artifact-index)**: responde el contexto que necesita un artefacto y el impacto de cambiarlo, y verifica los artefactos; el marco publica la configuración de su dominio de desarrollo de software en [`domains/software-development.index.json`](../domains/software-development.index.json).

## Referencia

### Contenido

- **El marco** ([knowledge-assembly.md](knowledge-assembly.md)) es el método para construir el ensamble de conocimiento de un sistema, el compuesto de todos sus artefactos de comunicación. Clasifica los artefactos según cuatro ejes: su propósito, su configuración textual, su función textual y el rol que los origina. Cada artefacto se compone de bloques; cada configuración textual prescribe técnicas, y cada artefacto privilegia soportes.
- **El dominio del desarrollo de software** ([domains/software-development.md](domains/software-development.md)) aplica el marco: qué artefactos necesita un sistema de software, qué rol provee cada uno y qué roles lo requieren.
- **Fichas de artefacto** ([artifacts/](artifacts/)): una ficha por tipo de artefacto, con sus bloques y el criterio de aceptación de cada bloque.
- **Roles** ([roles/](roles/)): qué provee, requiere y vigila cada rol.
- **Skills** ([skills/](../skills/)): una [Agent Skill](https://agentskills.io/) por artefacto y por rol, derivada de su ficha. La lista completa está en [skill-catalog.md](skill-catalog.md).
- **Subagentes** ([agents/](../agents/)): un subagente de Claude Code por rol, que devuelve hallazgos y propuestas para que una persona los acepte.
- **Hook de autoridad** ([hooks/](../hooks/)): deja las decisiones en manos de las personas, y avisa cuando un artefacto se acepta sin su prueba del receptor; `python hooks/tests/run_cases.py` corre sus casos.
- **Explicaciones de apoyo**: [question-driven-conversations.md](question-driven-conversations.md) y [retrieval-and-composition.md](retrieval-and-composition.md).
- **Diccionario** ([glossary.md](glossary.md)): los términos del marco en inglés y en castellano.

### Detalles de instalación

`python skills/catalog.py --install` enlaza cada skill en `~/.claude/skills` y cada subagente en `~/.claude/agents` (una unión de directorio en Windows, un enlace simbólico en los demás sistemas) y regenera el catálogo. Otros agentes que admiten Agent Skills leen las mismas carpetas de skills.

Para aplicar las reglas de autoridad, registrar el hook en `~/.claude/settings.json`, con la ruta del clon:

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Edit|Write|NotebookEdit|Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "python \"<clon>/hooks/authority_guard.py\" --lang es", "timeout": 15 }] }
    ],
    "PostToolUse": [
      { "matcher": "Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "python \"<clon>/hooks/authority_guard.py\" --lang es", "timeout": 15 }] }
    ]
  }
}
```

### Idiomas

El inglés es la fuente. La traducción al castellano está en [es/](.), con las mismas rutas; cada archivo traducido registra el hash de su fuente, y `python skills/translation_status.py check` informa qué traducciones están desactualizadas.

### Versión y licencia

Versión 0.1.0.

- Scripts (`*.py`): [MIT](../LICENSE).
- Texto (el marco, las fichas, los roles, las skills, los subagentes, este README): [CC BY 4.0](../LICENSE-CC-BY-4.0.txt).
