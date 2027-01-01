# Knowledge Assembly

Keeps what was decided and why, what is left to do and how each change is verified in files of your project, so that any AI agent or person can continue the work on a software system without the conversation that started it. You say what you need and decide; the agents write.

## The problem

You build a system with the help of AI agents. What was decided, and why, stays in old conversations, in tickets and in people's heads. Each agent session starts from nothing: the agent asks again, or guesses what it does not find. A month later someone changes something that had been decided on purpose, and nobody notices. Sometimes the agent "decides" things nobody approved. And when another person or another agent takes over the work, they do not know what is done, what is left or what a change can break.

## What it looks like

An illustrative exchange:

> **You:** Customers need to look up a delivery note by its number.
>
> **Agent:** One earlier decision applies: a customer sees only their own delivery notes, because they show prices agreed with each one. Something is not decided: what to answer when the number belongs to another customer. I propose "not found", so that nobody learns that it exists. Do you accept it?
>
> **You:** Yes.
>
> **Agent:** I recorded the decision with its reason and opened the task, with two cases: a delivery note of the customer, and one of another. The delivery note carries the name and address of whoever receives it, which are personal data: I propose showing only the city. Shall I go ahead?

The next agent that touches the search, in a clean session, finds the decision, its reason, the task and the cases, and does not ask you again.

## What you can do

With the core, which every project uses from the first change:

- **Leave a topic and resume it** without losing what was decided or depending on a long conversation: each topic is a question with its decision, its reason and where it was left (see [question-driven conversations](question-driven-conversations.md)).
- **Know what is left to do and what can start now**: each piece of work is a task with its progress, what it waits for and the evidence that it is done.
- **Find out, before a change, which decisions it affects**, and be told when it contradicts one.
- **Verify each change of behavior** with at least one executable case.
- **Know which regulations the system has to consider**, and be warned when a change handles personal or sensitive data (see [regulations and sensitive data](knowledge-assembly.md#obligation)).
- **Keep the decisions with people**: what an agent writes stays proposed until a person accepts it (see [authority](knowledge-assembly.md#authority)).

When the change needs it:

- **Describe what is easy to misread in prose**: the states of an entity, a result that depends on several conditions, a contract with another system, the threats to data that become exposed.

When a real problem asks for it:

- **Add other [communication artifacts](knowledge-assembly.md)**: requirements, a glossary, architecture decisions, operations guides, incident analyses and more. Each type has a sheet that says what it must contain and how to check it, so that whoever receives it can act on it. Roles, an inbox for requests and an index of artifacts are added in the same way (see [add a part](docs/add-parts.md)).

## What it does not do

- It does not ask for documents in advance: an artifact enters when its condition is met or when a problem shows it was missing.
- It is not a method: it asks for no phases, sprints, ceremonies or meetings. It fits the way your team already works.
- It does not replace your tools: an issue tracker, a modeling tool or a wiki can hold the tasks and the artifacts.
- It does not decide: agents propose and people accept. The rule is written for the agents and the checks report what breaks it; whether an agent can be stopped from breaking it depends on the agent.
- It does not guarantee that a regulation is met nor replace legal advice: it helps not to miss one for not knowing it.
- It covers software development for now; the [framework](knowledge-assembly.md) itself is general, and other domains can be applied with it.
- It is a first version (0.1.0). The questions and the tasks are used to develop the framework itself; adopting the core in a real project, with an agent that follows the whole guide, is not tested yet.

## Getting started

You need an AI agent that can read your repository and run commands, Python 3.8 or later and Git.

1. Clone the framework: `git clone https://github.com/egenini/knowledge-assembly`.
2. Copy the block of the [adoption guide](docs/adopt.md#2-tell-your-agents) into the `AGENTS.md` of your project, the file AI agents read first in a repository.
3. Start a session and tell the agent what you need: *"Customers need to look up a delivery note by its number."*

[Adopt the framework in a project](docs/adopt.md) goes through it step by step, with the regulations, where to keep the memory of the project and how to check that it works.

## Works with

These skills are part of the framework and are also published on their own, because they do not depend on it:

- **[question-map](https://github.com/egenini/question-map)**: keeps the topics of the conversation, so they can be left and resumed without losing what was decided.
- **[task-map](https://github.com/egenini/task-map)**: keeps the work as tasks with their trigger, progress and evidence.
- **[artifact-index](https://github.com/egenini/artifact-index)**: answers the context an artifact needs and the impact of changing it, and checks the artifacts; the framework publishes the configuration of its software development domain in [`domains/software-development.index.json`](domains/software-development.index.json).

## Reference

### In your project

The core adds to your repository `AGENTS.md` with the block of the framework, `questions/` and `tasks/`; the cases go with the tests of the project. Each part you add brings its own folder, such as `models/` or `requirements/`. The framework stays in its own clone.

### Contents

- **The framework** ([knowledge-assembly.md](knowledge-assembly.md)) explains what a communication artifact is and how it is built: who it is for and what for (section 2), the blocks it is made of and the kind of text each one holds (sections 3 and 4), the role that provides it (section 5), and when it must exist and how it evolves (section 6). The set of all the artifacts of a system is its knowledge assembly.
- **The software development domain** ([domains/software-development.md](domains/software-development.md)) applies the framework to software: which artifacts a software system can need, which are used by default, by condition or when a problem asks for them, and which role provides each one.
- **Artifact sheets** ([artifacts/](artifacts/)): one sheet per artifact type, with its blocks and how to check each one.
- **Roles** ([roles/](roles/)): what each role provides, requires and watches.
- **Skills** ([skills/](skills/)): one [Agent Skill](https://agentskills.io/) per artifact and per role, derived from its sheet, with the scripts the agents run. The full list is in [skill-catalog.md](skill-catalog.md).
- **Adoption guide** ([docs/adopt.md](docs/adopt.md)): how to adopt the core in a project, step by step. **Adding a part** ([docs/add-parts.md](docs/add-parts.md)): which part solves each problem, and how to start it.
- **Integrations** ([agents/](agents/), [hooks/](hooks/)): one subagent per role and a hook that keeps decisions with people, for the agents that support them; the adoption guide says how to install them.
- **Supporting explanations**: [question-driven-conversations.md](question-driven-conversations.md) and [retrieval-and-composition.md](retrieval-and-composition.md).
- **Glossary** ([glossary.md](glossary.md)): the framework's terms in English and Spanish.

### Languages

English is the source. The Spanish translation is in [es/](es/), with the same paths; each translated file records the hash of its source, and `python skills/translation_status.py check` reports which translations are outdated.

### Version and license

Version 0.1.0.

- Scripts (`*.py`): [MIT](LICENSE).
- Text (the framework, sheets, roles, skills, subagents, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
