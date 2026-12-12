---
name: sequence-model
description: Drafts and updates sequence models (SequenceModel) - an interaction between several components or systems as a UML sequence diagram, with the messages in order, the replies, the alternatives and the error paths, each message between systems linked to its API operation or shared resource. Use when a use case involves several components or systems, when an integration flow must be designed or explained, or when a sequence model must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/SequenceModel.md
---

# Sequence model

The SequenceModel describes an interaction between several participants, components or systems, in the order the messages occur, with alternatives and errors. When the organization models in a tool (for example Enterprise Architect or another UML/BPMN tool), the model lives there and the text follows its identifiers. Without a tool, each model is a Markdown file with a YAML header and a Mermaid diagram in the folder `models/` of the project, named `SEC-NN-title.md`.

## Authority

Whoever drafts acts in the Design role; the design-role skill says when Design steps in and with what authority. You deliver every model and every change as a proposal; a person with authority over Design accepts it.

## Draft or update a model

1. Gather the sources: the functional requirements, the activity models, the API and SharedResource involved, the deployment model and the implementation specifications.
2. Find out whether the organization models in a tool. If it does, work in the tool or through its adapter and keep its identifiers; otherwise take the next free id SEC-NN (look at `models/`) and create `models/SEC-NN-title.md`.
3. Draw the diagram in a UML sequence diagram (Mermaid `sequenceDiagram` in text), and describe its elements in the tables of the structure below.
4. Use the terms of the glossary (Glossary) for every business concept; add the missing ones with the glossary skill.
5. Name the participants as the deployment model and the implementation specifications name them.
6. Give each message a reply or mark it explicitly as asynchronous, give the errors their path, and link each message between systems to its operation or resource by id.
7. Relate the model by id to the artifacts it comes from and the ones that use it.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `scope` | The title and scope say which part of the system it models. | Yes |
| Diagram | `mermaid` `sequenceDiagram`, or the tool's diagram | Each participant is a component or system of the model, each message has a reply or is explicitly asynchronous, and errors have their path. | Yes |
| Messages | `## Mensajes` / `## Messages` | Each message between systems refers to its operation or resource by id. | When messages cross component or system boundaries |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A required source does not exist | Model with what exists and report the missing source; do not invent it. |
| The project has no `models/` folder and no modeling tool | Create the folder with the first model. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
