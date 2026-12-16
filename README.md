# Knowledge Assembly

Turns the documentation of a software system into [communication artifacts](knowledge-assembly.md): each requirement, decision, contract, model and guide follows a sheet, the specification of its type, that tells an AI agent what to write and gives whoever reads it, agent or person, a clear frame to interpret it. You say what you need and decide; the agents write.

## The problem

A team builds a system with the help of AI agents. The knowledge of the system is scattered: some of it is in documents nobody updates, some in tickets, some in people's heads and some in old conversations with an agent. Each agent session starts from nothing. The agent guesses what it does not find and writes what it produces each time in a different shape; when it reads what others wrote, it cannot tell a rule to apply from an example, nor what is current from what was only proposed and still waits for someone to accept it. Sometimes it "decides" things nobody approved. People, for their part, cannot tell what is current, or what a change will break.

## What it looks like

> **You:** Customers need to look up a delivery note by its number.
>
> **Agent (as Analysis):** I drafted RF-112, *Look up a delivery note by its number*, as proposed: the need and who has it, the behavior, the acceptance criteria, and the visibility rule it applies, LD-04. "Delivery note" is not in the glossary yet; I proposed its definition. Do you accept the requirement and the definition?
>
> **You:** Yes.
>
> **Agent (as QA):** I wrote the test cases that verify RF-112, one per acceptance criterion.

You did not write the requirement: you said what was needed and accepted it. The agent wrote it following the sheet of its type, so the next agent that reads RF-112 knows where the need is, which part is a rule to apply and which a criterion to verify, and that it is accepted, not only proposed.

A communication artifact is any piece that carries knowledge of the system to someone who has to act with it, a person or an agent: a requirement, a contract, a diagram, a guide. Each type has a sheet that lists its blocks, the parts it must have (for a requirement: the need, the behavior, the rules it applies and the acceptance criteria), and how to check each one. Each block holds one kind of text, so whoever reads it knows whether it is reading a rule, a step or an explanation. The framework explains how artifacts are built in [knowledge-assembly.md](knowledge-assembly.md#3-text-type-blocks-and-techniques).

## What you can do

- **Say what you need and let the agents write.** You do not fill templates: you answer what the agent asks and accept or reject what it proposes. When you want to write or fix an artifact yourself, its sheet tells you what it must contain.
- **Have every kind of artifact written and reviewed from its sheet**, with its blocks and the acceptance criterion of each: requirements, business rules, architecture decisions, API contracts, data and state models, threat models, test guides, deployment, configuration and operations guides, incident logs, change logs and more.
- **Give the agents a clear frame to read.** Each artifact says what it is, each block what kind of text it holds (a rule to apply, a step to follow, a criterion to verify, an explanation), and each artifact whether it is current, obsolete or proposed, which means it waits for a person to accept it (see [blocks and text types](knowledge-assembly.md#3-text-type-blocks-and-techniques) and [currency](knowledge-assembly.md#currency)).
- **Work with an agent in a role**: Analysis, Architecture, Design, Construction, QA, Security, Configuration and change management, Deployment, Operations. Each role knows what it watches, when it steps in and what it reviews of the others (see [roles](knowledge-assembly.md#5-role)).
- **Keep decisions with people**: what an agent writes stays proposed until a person accepts it (see [authority](knowledge-assembly.md#authority)).
- **Check that an artifact can be acted on before accepting it**: an agent of each role that receives it says what it would do with it and what it lacks (see [recipient check](knowledge-assembly.md#recipient-check)).
- **Produce for each change only what its scope asks for**: a small fix carries its origin, a test case and a change log entry; a broad change adds what its conditions activate, and the list stays written in its task for you to review (see [what a change produces](knowledge-assembly.md#obligation)).
- **Hand over a request with its files**, in any format, by leaving them in a folder or giving their paths to the agent: the request gets its number, what is not plain text gets a transcription anyone can read, and the requirements cite where they came from (see [requests](knowledge-assembly.md#requests)).
- **Bring in what you already have** (documents, wiki pages, diagrams), classifying it and evaluating each piece against its sheet (see [intake of existing artifacts](knowledge-assembly.md#intake-of-existing-artifacts)).
- **Know the context of a change and its impact** before making it, and check the artifacts for broken references, missing parts, and acceptance criteria, rules and operations without a test case.
- **Keep a memory outside the conversation.** Questions hold each topic with what was decided and where it was left; tasks hold the work with its progress and what it waits for. The agent does not depend on a long context nor on the history of a session to know what was decided or what is left, and both put the work in order: one topic at a time, left and resumed without losing anything, and the tasks with what can be started next (see [question-driven conversations](question-driven-conversations.md)).
- **Improve the framework from use**: each change to a sheet, a role or a skill records the signal that triggered it and the effect it should have, and that effect is checked later (see [improvement](knowledge-assembly.md#improvement)).

## What it does not do

- It is not a method: there is no sequence of steps to follow, and it asks for no phases, sprints, ceremonies or meetings. It fits the way your team already works: the roles and artifacts apply when the work calls for them.
- It does not replace your tools: issue trackers, modeling tools and wikis can hold the artifacts; the sheets say what they must contain.
- It does not decide: agents propose and people accept. The rule is written for the agents and the checks report what breaks it; whether an agent can be stopped from breaking it depends on the agent.
- It covers software development for now; the [framework](knowledge-assembly.md) itself is general, and other domains can be applied with it.
- It is a first version (0.1.0), built while developing the framework itself; its first test on a real project of a team is pending.

## Getting started

You need an AI agent that can read your repository and run commands, Python 3.8 or later and Git.

1. Clone the framework: `git clone https://github.com/egenini/knowledge-assembly`.
2. Add to the `AGENTS.md` of your project, the file AI agents read first in a repository, the block that tells the agents where the framework is and what to run at the start of a session.
3. Tell the agent about a need: *"Customers need to look up a delivery note by its number."* For what you already have: *"Incorporate what is in docs/."*

[Adopt the framework in a project](docs/adopt.md) goes through it step by step: the `AGENTS.md` block, how to prepare a new project or one with documentation, and a first request and a first change.

## Works with

These skills are part of the framework and are also published on their own, because they do not depend on it:

- **[question-map](https://github.com/egenini/question-map)**: keeps the topics of the conversation, so they can be left and resumed without losing what was decided.
- **[task-map](https://github.com/egenini/task-map)**: keeps the work as tasks with their trigger, progress and evidence.
- **[artifact-index](https://github.com/egenini/artifact-index)**: answers the context an artifact needs and the impact of changing it, and checks the artifacts; the framework publishes the configuration of its software development domain in [`domains/software-development.index.json`](domains/software-development.index.json).

## Reference

### In your project

Using the framework adds to your repository only what your work produces: `AGENTS.md` with the block of the framework, `artifact-index.json`, `requests/` for the requests and their files, `docs/artifact-catalog.md`, `questions/` and `tasks/`, the memory of the conversation and of the work, and the folders of the artifacts as they appear (`requirements/`, `test-cases/`, `architecture-decisions/`, `models/` and the rest that the software development domain lists). The framework stays in its own clone.

### Contents

- **The framework** ([knowledge-assembly.md](knowledge-assembly.md)) explains what a communication artifact is and how it is built: who it is for and what for (section 2), the blocks it is made of and the kind of text each one holds (sections 3 and 4), the role that provides it (section 5), and when it must exist and how it evolves (section 6). The set of all the artifacts of a system is its knowledge assembly.
- **The software development domain** ([domains/software-development.md](domains/software-development.md)) applies the framework to software: which artifacts a software system needs, which role provides each one and which roles require it.
- **Artifact sheets** ([artifacts/](artifacts/)): one sheet per artifact type, with its blocks and how to check each one.
- **Roles** ([roles/](roles/)): what each role provides, requires and watches.
- **Skills** ([skills/](skills/)): one [Agent Skill](https://agentskills.io/) per artifact and per role, derived from its sheet, with the scripts the agents run. The full list is in [skill-catalog.md](skill-catalog.md).
- **Adoption guide** ([docs/adopt.md](docs/adopt.md)): how to adopt the framework in a project, step by step.
- **Integrations** ([agents/](agents/), [hooks/](hooks/)): one subagent per role and a hook that keeps decisions with people, for the agents that support them; the adoption guide says how to install them.
- **Supporting explanations**: [question-driven-conversations.md](question-driven-conversations.md) and [retrieval-and-composition.md](retrieval-and-composition.md).
- **Glossary** ([glossary.md](glossary.md)): the framework's terms in English and Spanish.

### Languages

English is the source. The Spanish translation is in [es/](es/), with the same paths; each translated file records the hash of its source, and `python skills/translation_status.py check` reports which translations are outdated.

### Version and license

Version 0.1.0.

- Scripts (`*.py`): [MIT](LICENSE).
- Text (the framework, sheets, roles, skills, subagents, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
