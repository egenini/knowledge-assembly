# Knowledge Assembly

Lets people and AI agents work on the same software system with the same knowledge: each requirement, decision, contract, model and guide is written so that both can find it, understand it and act on it, and only people make the decisions.

## The problem

A team builds a system with the help of AI agents. The knowledge of the system is scattered: some of it is in documents nobody updates, some in tickets, some in people's heads and some in old conversations with an agent. Each agent session starts from nothing; the agent guesses what it does not find, writes what it produces each time in a different shape, and sometimes "decides" things nobody approved. People, for their part, cannot tell what is current, or what a change will break.

## What it looks like

> **You:** Customers need to look up a delivery note by its number.
>
> **Agent (as Analysis):** I drafted RF-112, *Look up a delivery note by its number*, as proposed: the need and who has it, the behavior, the acceptance criteria, and the visibility rule it applies, LD-04. "Delivery note" is not in the glossary yet; I proposed its definition. Do you accept the requirement?
>
> **You:** Yes.
>
> **Agent (as QA):** I wrote the test cases that verify RF-112, one per acceptance criterion.

Each communication artifact (a requirement, a rule, a contract, a model, a guide, in whatever medium: a document, a formal specification, a diagram) follows a sheet that says what it must contain and how to check it, so the next person or agent finds the same structure; the requirement waits for your acceptance before anything is built on it.

## What you can do

- **Have the agent write and review each kind of artifact** the way a person would, from a sheet with its blocks and acceptance criteria: requirements, business rules, architecture decisions, API contracts, data and state models, threat models, test guides, deployment, configuration and operations guides, incident logs, change logs and more.
- **Work with an agent in a role**: Analysis, Architecture, Design, Construction, QA, Security, Configuration and change management, Deployment, Operations. Each role knows what it watches, when it steps in and what it reviews of the others.
- **Keep decisions with people**: an agent proposes; a hook stops it from moving an artifact into an accepted state.
- **Check that an artifact can be acted on before accepting it**: an agent of each role that receives it says what it would do with it and what it lacks, and the hook warns when a requirement, a rule or an architecture decision is accepted without that check.
- **Know which artifacts a system needs**, who provides each one and who uses it.
- **Hand over a request with its files**, in any format, by leaving them in a folder or giving their paths to any agent: the request gets its number, what is not plain text gets a transcription anyone can read, and the requirements cite where they came from. The folder `requests/` of the project explains how.
- **Bring in what you already have** (documents, wiki pages, diagrams), classifying it and evaluating each piece against its sheet.
- **Know the context of a change and its impact** before making it, and check the artifacts for broken references, missing parts, and acceptance criteria, rules and operations without a test case.
- **Leave topics and resume them** across sessions, and keep the work that remains as tasks.
- **Improve the framework from use**: each change to a sheet, a role or a skill records the signal that triggered it and the effect it should have, and that effect is checked later.

## What it does not do

- It does not impose a process or a methodology: the roles and artifacts apply when the work calls for them.
- It does not replace your tools: issue trackers, modeling tools and wikis can hold the artifacts; the sheets say what they must contain.
- It does not decide: agents propose and people accept.
- It covers software development for now; the framework itself is general, and other domains can be applied with it.
- It is a first version (0.1.0), tested on real projects and still evolving.

## Getting started

1. Clone the repository and install the skills and subagents into Claude Code as links to the source (Python 3.8 or later):

   ```
   git clone https://github.com/egenini/knowledge-assembly
   cd knowledge-assembly
   python skills/catalog.py --install
   ```

2. Optionally, register the authority hook (see Reference).
3. In your project, tell the agent about a need: *"Customers need to look up a delivery note by its number."* For what you already have: *"Incorporate what is in docs/."*

## Works with

These skills are part of the framework and are also published on their own, because they do not depend on it:

- **[question-map](https://github.com/egenini/question-map)**: keeps the topics of the conversation, so they can be left and resumed without losing what was decided.
- **[task-map](https://github.com/egenini/task-map)**: keeps the work as tasks with their trigger, progress and evidence.
- **[artifact-index](https://github.com/egenini/artifact-index)**: answers the context an artifact needs and the impact of changing it, and checks the artifacts; the framework publishes the configuration of its software development domain in [`domains/software-development.index.json`](domains/software-development.index.json).

## Reference

### Contents

- **The framework** ([knowledge-assembly.md](knowledge-assembly.md)) is the method to build the knowledge assembly of a system, the composite of all its communication artifacts. It classifies artifacts along four axes: their purpose, their text type, their text function and the role that originates them. Each artifact is made of blocks; each text type prescribes techniques, and each artifact favors media.
- **The software development domain** ([domains/software-development.md](domains/software-development.md)) applies the framework: which artifacts a software system needs, which role provides each one and which roles require it.
- **Artifact sheets** ([artifacts/](artifacts/)): one sheet per artifact type, with its blocks and the acceptance criterion of each block.
- **Roles** ([roles/](roles/)): what each role provides, requires and watches.
- **Skills** ([skills/](skills/)): one [Agent Skill](https://agentskills.io/) per artifact and per role, derived from its sheet. The full list is in [skill-catalog.md](skill-catalog.md).
- **Subagents** ([agents/](agents/)): one Claude Code subagent per role, which returns findings and proposals for a person to accept.
- **Authority hook** ([hooks/](hooks/)): keeps decisions with people, and warns when an artifact is accepted without its recipient check; `python hooks/tests/run_cases.py` runs its cases.
- **Supporting explanations**: [question-driven-conversations.md](question-driven-conversations.md) and [retrieval-and-composition.md](retrieval-and-composition.md).
- **Glossary** ([glossary.md](glossary.md)): the framework's terms in English and Spanish.

### Install details

`python skills/catalog.py --install` links each skill into `~/.claude/skills` and each subagent into `~/.claude/agents` (a directory junction on Windows, a symbolic link elsewhere) and regenerates the catalog. Other agents that support Agent Skills read the same skill folders.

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

### Languages

English is the source. The Spanish translation is in [es/](es/), with the same paths; each translated file records the hash of its source, and `python skills/translation_status.py check` reports which translations are outdated.

### Version and license

Version 0.1.0.

- Scripts (`*.py`): [MIT](LICENSE).
- Text (the framework, sheets, roles, skills, subagents, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
