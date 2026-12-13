<!-- source: README.md | source-hash: sha256:2c938af25bff3820c05d2076fb514d64245eccd2344762d6ccf7a9bd2d55cf9a -->
# Knowledge Assembly

Un marco que clasifica los artefactos que comunican el conocimiento sobre un sistema — requisitos, modelos, contratos, guías, registros — para dos tipos de receptor: **personas** y **agentes**. Incluye su aplicación al desarrollo de software, con sus fichas de artefacto, roles, Agent Skills y subagentes.

Versión 0.1.0. El marco está en evolución: esta primera versión pública es una aproximación, probada en proyectos reales.

## Qué es

- **El marco** ([knowledge-assembly.md](knowledge-assembly.md)) clasifica los artefactos según cuatro ejes: su propósito, su configuración textual, su función textual y el rol que los origina. Cada artefacto se compone de bloques; cada configuración textual prescribe técnicas, y cada artefacto privilegia soportes.
- **El dominio del desarrollo de software** ([domains/software-development.md](domains/software-development.md)) aplica el marco: qué artefactos necesita un sistema de software, qué rol provee cada uno y qué roles lo requieren.
- **Fichas de artefacto** ([artifacts/](artifacts/)): una ficha por tipo de artefacto (FunctionalRequirement, DecisionLogic, ArchitectureDecision, API, ThreatModel, OperationsGuide…), con sus bloques y el criterio de aceptación de cada bloque.
- **Roles** ([roles/](roles/)): Análisis, Arquitectura, Diseño, Construcción, QA, Seguridad, Gestión de configuración y cambios, Despliegue, Operación y Gestión del método — qué provee, requiere y vigila cada uno.
- **Skills** ([skills/](../skills/)): una [Agent Skill](https://agentskills.io/) por artefacto y por rol, derivada de su ficha, para que un agente redacte, actualice y verifique cada artefacto del mismo modo que una persona. La lista completa está en [skill-catalog.md](skill-catalog.md).
- **Subagentes** ([agents/](../agents/)): un subagente de Claude Code por rol, que devuelve hallazgos y propuestas para que una persona los acepte.
- **Hook de autoridad** ([hooks/](../hooks/)): un hook de Claude Code que deja las decisiones en manos de las personas — un agente propone, y solo una persona lleva un artefacto a un estado aceptado.
- **Explicaciones de apoyo**: [question-driven-conversations.md](question-driven-conversations.md) (cómo se organizan las conversaciones por cuestiones para dejar un tema y retomarlo) y [retrieval-and-composition.md](retrieval-and-composition.md) (cómo un agente recupera y compone artefactos).
- **Diccionario** ([glossary.md](glossary.md)): los términos del marco en inglés y en castellano.

## Idiomas

El inglés es la fuente. La traducción al castellano está en [es/](.), con las mismas rutas; cada archivo traducido registra el hash de su fuente, y `python skills/translation_status.py check` informa qué traducciones están desactualizadas.

## Instalación

Clonar el repositorio en cualquier carpeta e instalar las skills y los subagentes en Claude Code como enlaces a la fuente, de modo que haya una sola copia:

```
git clone https://github.com/egenini/knowledge-assembly
cd knowledge-assembly
python skills/catalog.py --install
```

El script enlaza cada skill en `~/.claude/skills` y cada subagente en `~/.claude/agents` (una unión de directorio en Windows, un enlace simbólico en los demás sistemas) y regenera el catálogo. Otros agentes que admiten Agent Skills leen las mismas carpetas de skills. Requiere Python 3.8 o posterior, solo la biblioteca estándar.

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

## Uso

Trabajar con el agente como siempre; las skills se aplican cuando el trabajo lo pide: una necesidad nueva se vuelve un requisito funcional, una regla con varias condiciones se vuelve lógica de decisión, una elección de estructura se vuelve una decisión de arquitectura, un incidente recibe su registro y su análisis. Los documentos existentes que no se hicieron con el marco se incorporan con la skill artifact-intake.

## Relacionado

[question-map](https://github.com/egenini/question-map) — la skill que mantiene el mapa de cuestiones de un proyecto — forma parte de este marco (`skills/question-map/`) y también se publica sola, porque no depende del marco.

artifact-index — la skill que responde el contexto que necesita un artefacto y el impacto de cambiarlo — forma parte de este marco (`skills/artifact-index/`) y tampoco depende de él: el marco publica la configuración de su dominio de desarrollo de software en [`domains/software-development.index.json`](../domains/software-development.index.json).

## Licencia

- Scripts (`*.py`): [MIT](../LICENSE).
- Texto (el marco, las fichas, los roles, las skills, los subagentes, este README): [CC BY 4.0](../LICENSE-CC-BY-4.0.txt).
