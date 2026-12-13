# Presentation

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Explanation |
| **Composition** | Simple |
| **Need** | Understand: what the system is for and whether it serves the reader, and how to start |
| **Recipients** | Person who does not know the system; an agent asked about it |
| **Providing role** | Analysis |
| **Requiring roles** | Any person who arrives at the system: a possible user, a new member of the team, whoever decides to adopt it |
| **Predominant text type** | Expository |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: the system is used or adopted by people who did not build it |
| **Scope** | System |
| **Life cycle** | Accumulative. It is reviewed with each version that adds, changes or removes a capability. |
| **Medium** | Markdown, the file `README.md` at the root of the repository of the system, which the hosting service shows on entering |
| **Structure** | Defined by the sheet |
| **Origin** | Written from the FunctionalRequirement artifacts, the UserGuide and the Glossary |

## Description

The Presentation tells a person who knows nothing about the system what problem it solves, how it looks in use, what they can do with it, what it does not do and how to start. It is the entry to the system: whoever reads it decides whether the system serves them, and then goes to the guides and the reference.

It speaks in the terms of the reader's situation, not in those of the mechanism. The mechanism goes at the end, as reference, or in the artifacts that explain it. For an agent, the entry is its own: the description of a Skill, or the ArtifactCatalog in the form of AGENTS.md; the Presentation and that entry name the same capabilities.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Name and summary** | The name of the system and one sentence with what it is for. | Descriptive | Informative | Title and statement | Mandatory |
| **Problem** | The situation of the reader that the system solves, told as it happens to them. | Narrative | Informative | Short scenario | Mandatory |
| **Example** | A short use of the system, from what the person says or does to what they get. | Narrative | Informative | Dialogue or sequence of steps with its result | Mandatory |
| **Capabilities** | What the person can do with the system, each one in their terms. | Descriptive | Informative | List of actions | Mandatory |
| **Limits** | What the system does not do, and what to use for it when something else covers it. | Descriptive | Informative | List | Mandatory |
| **Getting started** | What is needed, how to install it and the first thing to do or say. | Instructive | Appellative | Step-by-step text with commands | Mandatory |
| **Combinations** | Other systems it works with, and what each combination adds. | Descriptive | Informative | List | Conditional: the system is designed to work with others |
| **Reference** | Commands, files, design, version and license, or links to the artifacts that hold them. | Descriptive | Informative | Lists and links | Mandatory |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Name and summary** | FunctionalRequirement | A person who reads only this sentence knows whether to keep reading. |
| **Problem** | FunctionalRequirement (need) | It describes a situation the reader recognizes, without terms of the system. |
| **Example** | UserGuide; FunctionalRequirement | It shows the use and its result in less than a screen; whoever reads it can picture doing it. |
| **Capabilities** | FunctionalRequirement; Glossary | Each capability is an action of the person, with the terms of the Glossary, and has a FunctionalRequirement behind it. |
| **Limits** | FunctionalRequirement (scope) | Each limit states what the system leaves out, so that the reader does not expect it. |
| **Getting started** | UserGuide | Whoever follows it gets to the result of the Example. |
| **Combinations** | FunctionalRequirement | Each combination names the other system and what the reader gains by using both. |
| **Reference** | The rest of the knowledge assembly | Each link leads to an existing artifact. |

## Own rules

- **The reader knows nothing.** Each term of the system is explained the first time or replaced by the reader's words.
- **Situation first, mechanism last.** The blocks go in the order of the sheet; the design and the internal structure go in Reference.
- **One example, real and short.** It is taken from an actual use, abridged.
- **The same capabilities everywhere.** The Presentation, the description of the Skill or the AGENTS.md, and the UserGuide name the same capabilities.
- **It changes with the capabilities.** A version that adds, changes or removes a capability reviews the Presentation.

## Example

```markdown
# question-map

Keeps track of the topics of a long conversation with an AI agent, so you can switch topics and come back without losing what was decided.

## The problem

You are working with an agent on a project. Halfway through a topic, another one comes up, and then another. Two days later you no longer know what was decided, what was left half done or what was waiting for what, and the agent does not know either: each session starts from scratch.

## What it looks like

> **You:** Where were we?
> **Agent:** We left the API versioning question waiting for the decision on the authentication method, which is now decided. Shall we resume versioning?

Each topic is a file in `questions/` with what was decided and where it was left; a map shows how the topics relate.

## What you can do

- Open a topic and branch off another without losing the first one.
- Resume where you left off, without remembering names or numbers.
- Ask what is pending.
- Accept or discard the decisions the agent proposes; only you decide.

## What it does not do

- It does not keep tasks or progress: task-map does.
- It does not decide: the agent proposes and you accept.

## Getting started

1. Copy the folder of the skill into `~/.claude/skills/question-map`.
2. In a project, tell the agent: "Let's open a question about how we version the API."

## Works with

- **task-map**: the work that comes out of a decision becomes a task with its progress.

## Reference

Commands, file format and design: [SKILL.md](SKILL.md). License: MIT for the scripts, CC BY 4.0 for the text.
```

## References

- Daniele Procida, *Diátaxis*: <https://diataxis.fr/>
- GitHub, *About READMEs*: <https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes>
- Richard Litt and others, *Standard Readme*: <https://github.com/RichardLitt/standard-readme>
