---
name: activity-model
description: Drafts and updates activity models (ActivityModel) - a business process or use case as a UML activity diagram or BPMN process, with its steps, the actor of each one, the decisions that change the path (resolved by decision logic) and their results. Use when a process has several steps or actors, when a requirement describes a flow, when a process changes, or when an activity model must be checked.
metadata:
  version: "1.1"
  derived-from: artifacts/ActivityModel.md
---

# Activity model

The ActivityModel describes a business process or a use case: its steps, who performs each one, the decisions that change the path and what is produced. When the organization models in a tool (for example Enterprise Architect or another UML/BPMN tool), the model lives there and the text follows its identifiers. Without a tool, each model is a Markdown file with a YAML header and a Mermaid diagram in the folder `models/` of the project, named `ACT-NN-title.md`.

## Authority

Whoever drafts acts in the Analysis role; the analysis-role skill says when Analysis steps in and with what authority. You deliver every model and every change as a proposal; a person with authority over Analysis accepts it.

## Draft or update a model

1. Gather the sources: the functional requirements, the decision logic, the glossary and what the person with the need said.
2. Find out whether the organization models in a tool. If it does, work in the tool or through its adapter and keep its identifiers; otherwise take the next free id ACT-NN (look at `models/`) and create `models/ACT-NN-title.md`.
3. Draw the diagram in a UML activity diagram or BPMN (Mermaid `flowchart` in text), and describe its elements in the tables of the structure below.
4. Use the terms of the glossary (Glossary) for every business concept; add the missing ones with the glossary skill.
5. Check that the process has a start and at least one end, every path reaches an end and each actor has its lane.
6. Link each decision that depends on conditions to its DecisionLogic.
7. Relate the model by id to the artifacts it comes from and the ones that use it.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `scope` | The title and scope say which part of the system it models. | Yes |
| Diagram | `mermaid` `flowchart`, or the tool's diagram | Has a start and at least one end, every path reaches an end, each actor has its lane, and each wait has its deadline or says that it has none. Shows the error paths and the messages with external participants. | Yes |
| Steps | `## Pasos` / `## Steps` | Each step has an actor and a result, and answers a requirement. | Yes |
| Decisions | `## Decisiones` / `## Decisions` | Each decision that depends on conditions refers to a DecisionLogic. | When the process has decisions |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

When the organization uses a BPMN or UML tool, model there; BPMN processes can link their gateways to DMN decisions.

## Special cases

| Situation | What to do |
|---|---|
| A required source does not exist | Model with what exists and report the missing source; do not invent it. |
| The model is read from a BPMN file | Follow the correspondence of the sheet (`artifacts/ActivityModel.md`). Move the rules written in conditions, documentation or annotations to a DecisionLogic, as a proposal, and refer to it from the gateway. |
| The project has no `models/` folder and no modeling tool | Create the folder with the first model. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
