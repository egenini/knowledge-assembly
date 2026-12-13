# Knowledge Assembly

A framework that classifies the artifacts that communicate knowledge about a system — requirements, models, contracts, guides, records — for two kinds of recipient: **people** and **agents**. It comes with an application to software development, with its artifact sheets, roles, Agent Skills and subagents.

Version 0.1.0. The framework is evolving: this first public version is an approximation, tested on real projects.

## What it is

- **The framework** ([knowledge-assembly.md](knowledge-assembly.md)) classifies artifacts along four axes: their purpose, their text type, their text function and the role that originates them. Each artifact is made of blocks; each text type prescribes techniques, and each artifact favors media.
- **The software development domain** ([domains/software-development.md](domains/software-development.md)) applies the framework: which artifacts a software system needs, which role provides each one and which roles require it.
- **Artifact sheets** ([artifacts/](artifacts/)): one sheet per artifact type (FunctionalRequirement, DecisionLogic, ArchitectureDecision, API, ThreatModel, OperationsGuide…), with its blocks and the acceptance criterion of each block.
- **Roles** ([roles/](roles/)): Analysis, Architecture, Design, Construction, QA, Security, Configuration and Change Management, Deployment, Operations and Method Management — what each one provides, requires and watches.
- **Skills** ([skills/](skills/)): one [Agent Skill](https://agentskills.io/) per artifact and per role, derived from its sheet, so an agent drafts, updates and checks each artifact the same way a person would. The full list is in [skill-catalog.md](skill-catalog.md).
- **Subagents** ([agents/](agents/)): one Claude Code subagent per role, which returns findings and proposals for a person to accept.
- **Authority hook** ([hooks/](hooks/)): a Claude Code hook that keeps decisions with people — an agent proposes, and only a person moves an artifact into an accepted state.
- **Supporting explanations**: [question-driven-conversations.md](question-driven-conversations.md) (how conversations are organized by questions so topics can be left and resumed) and [retrieval-and-composition.md](retrieval-and-composition.md) (how an agent retrieves and composes artifacts).
- **Glossary** ([glossary.md](glossary.md)): the framework's terms in English and Spanish.

## Languages

English is the source. The Spanish translation is in [es/](es/), with the same paths; each translated file records the hash of its source, and `python skills/translation_status.py check` reports which translations are outdated.

## Install

Clone the repository anywhere and install the skills and subagents into Claude Code as links to the source, so there is a single copy:

```
git clone https://github.com/egenini/knowledge-assembly
cd knowledge-assembly
python skills/catalog.py --install
```

The script links each skill into `~/.claude/skills` and each subagent into `~/.claude/agents` (a directory junction on Windows, a symbolic link elsewhere) and regenerates the catalog. Other agents that support Agent Skills read the same skill folders. Python 3.8 or later, standard library only.

To enforce the authority rules, register the hook in `~/.claude/settings.json`, with the path of your clone:

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Edit|Write|NotebookEdit|Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "python \"<clone>/hooks/authority_guard.py\" --lang en", "timeout": 15 }] }
    ],
    "PostToolUse": [
      { "matcher": "Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "python \"<clone>/hooks/authority_guard.py\" --lang en", "timeout": 15 }] }
    ]
  }
}
```

## Use

Work with the agent as usual; the skills apply when the work calls for them: a new need becomes a functional requirement, a rule with several conditions becomes decision logic, a structural choice becomes an architecture decision, an incident gets its log and its analysis. Existing documents that were not made with the framework are incorporated with the artifact-intake skill.

## Related

[question-map](https://github.com/egenini/question-map) — the skill that keeps a project's question map — is part of this framework (`skills/question-map/`) and is also published on its own, because it does not depend on the framework.

artifact-index — the skill that answers the context an artifact needs and the impact of changing it — is part of this framework (`skills/artifact-index/`) and does not depend on it either: the framework publishes the configuration of its software development domain in [`domains/software-development.index.json`](domains/software-development.index.json).

## License

- Scripts (`*.py`): [MIT](LICENSE).
- Text (the framework, sheets, roles, skills, subagents, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
