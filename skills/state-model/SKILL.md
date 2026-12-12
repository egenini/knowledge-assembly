---
name: state-model
description: Drafts and updates state models (StateModel) - the life cycle of an entity as a UML state machine, with its states, the events that change them, the condition and action of each transition, and checks that every state is reachable and the transitions do not overlap. Use when an entity has relevant states, when a requirement changes how an entity evolves, or when a state model must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/StateModel.md
---

# State model

The StateModel describes the life cycle of one entity: its states, the events that change it, the conditions of each transition and the actions that go with it. When the organization models in a tool (for example Enterprise Architect or another UML/BPMN tool), the model lives there and the text follows its identifiers. Without a tool, each model is a Markdown file with a YAML header and a Mermaid diagram in the folder `models/` of the project, named `EST-NN-title.md`.

## Authority

Whoever drafts acts in the Design role; the design-role skill says when Design steps in and with what authority. You deliver every model and every change as a proposal; a person with authority over Design accepts it.

## Draft or update a model

1. Gather the sources: the functional requirements, the domain model, the decision logic and the glossary.
2. Find out whether the organization models in a tool. If it does, work in the tool or through its adapter and keep its identifiers; otherwise take the next free id EST-NN (look at `models/`) and create `models/EST-NN-title.md`.
3. Draw the diagram in a UML state machine (Mermaid `stateDiagram-v2` in text), and describe its elements in the tables of the structure below.
4. Use the terms of the glossary (Glossary) for every business concept; add the missing ones with the glossary skill.
5. Check that every state is reachable from the initial one and every non-final state has an exit.
6. Check that the transitions leaving a state with the same event have conditions that do not overlap.
7. Relate the model by id to the artifacts it comes from and the ones that use it.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `scope` | The title and scope say which part of the system it models. | Yes |
| Diagram | `mermaid` `stateDiagram-v2`, or the tool's diagram | Each state is reachable from the initial one, and each non-final state has an exit. | Yes |
| Transitions | `## Transiciones` / `## Transitions` | Each transition has an event and a target state, and transitions leaving a state with the same event do not overlap. | Yes |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A required source does not exist | Model with what exists and report the missing source; do not invent it. |
| The project has no `models/` folder and no modeling tool | Create the folder with the first model. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
