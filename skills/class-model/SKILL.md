---
name: class-model
description: Generates or drafts the class model of a component (ClassModel) - the construction classes or modules with their main operations, responsibilities and dependencies as a UML class diagram - from the code when it exists, checking that dependencies respect the layers set by the architecture decisions. Use when the structure of a component must be explained or planned, when the code structure changes, or when the class model must be checked against the code.
metadata:
  version: "1.0"
  derived-from: artifacts/ClassModel.md
---

# Class model

The ClassModel describes the structure of a component's code: classes or modules, their responsibilities and dependencies. When the code exists, it is the source: generate the model from it or check the model against it. Show only the classes that explain the structure. When the organization models in a tool (for example Enterprise Architect or another UML/BPMN tool), the model lives there and the text follows its identifiers. Without a tool, each model is a Markdown file with a YAML header and a Mermaid diagram in the folder `models/` of the project, named `CLA-NN-title.md`.

## Authority

Whoever drafts acts in the Construction role; the construction-role skill says when Construction steps in and with what authority. You deliver every model and every change as a proposal; a person with authority over Construction accepts it.

## Draft or update a model

1. Gather the sources: the implementation specification, the domain model, the good-practice guide, the architecture decisions on layers, and the code.
2. Find out whether the organization models in a tool. If it does, work in the tool or through its adapter and keep its identifiers; otherwise take the next free id CLA-NN (look at `models/`) and create `models/CLA-NN-title.md`.
3. Draw the diagram in a UML class diagram (Mermaid `classDiagram` in text), and describe its elements in the tables of the structure below.
4. Use the terms of the glossary (Glossary) for every business concept; add the missing ones with the glossary skill.
5. Check the diagram against the code and the layers the architecture decisions set.
6. State each class's single responsibility in one sentence.
7. Relate the model by id to the artifacts it comes from and the ones that use it.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `scope` | The title and scope say which part of the system it models. | Yes |
| Diagram | `mermaid` `classDiagram`, or the diagram the tool generates from the code | Matches the code, and dependencies respect the layers the architecture decisions set. | Yes |
| Responsibilities | `## Responsabilidades` / `## Responsibilities` | Each class has a single responsibility, stated in one sentence. | Yes |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A required source does not exist | Model with what exists and report the missing source; do not invent it. |
| The project has no `models/` folder and no modeling tool | Create the folder with the first model. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
