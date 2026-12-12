---
name: domain-model
description: Drafts and updates the domain model (DomainModel) - the business concepts the system handles, their attributes and relations with multiplicity, the system that owns each entity's data and the invariants, as a UML class diagram using the terms of the glossary. Use when a requirement introduces or changes a business concept, when entities, their relations or their owner must be defined, when the analysis domain is refined for design, or when the domain model must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/DomainModel.md
---

# Domain model

The DomainModel describes the business concepts the system handles, their attributes and their relations. Analysis models them as the business uses them; Design refines them to solve the system. When the organization models in a tool (for example Enterprise Architect or another UML/BPMN tool), the model lives there and the text follows its identifiers. Without a tool, each model is a Markdown file with a YAML header and a Mermaid diagram in the folder `models/` of the project, named `DOM-NN-title.md`.

## Authority

Analysis keeps the analysis domain (analysis-role skill) and Design the design domain (design-role skill); act in the role that owns the part you change. You deliver every model and every change as a proposal; a person with authority over that role accepts it.

## Draft or update a model

1. Gather the sources: the functional requirements, the glossary, the decision logic and the architecture decisions on which system owns which data.
2. Find out whether the organization models in a tool. If it does, work in the tool or through its adapter and keep its identifiers; otherwise take the next free id DOM-NN (look at `models/`) and create `models/DOM-NN-title.md`.
3. Draw the diagram in a UML class diagram (Mermaid `classDiagram` in text), and describe its elements in the tables of the structure below.
4. Use the terms of the glossary (Glossary) for every business concept; add the missing ones with the glossary skill.
5. Give every relation its multiplicity; keep technical keys and technology types out of the analysis domain.
6. Name the single system that owns each entity's data.
7. Relate the model by id to the artifacts it comes from and the ones that use it.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `scope` | The title and scope say which part of the system it models. | Yes |
| Diagram | `mermaid` `classDiagram`, or the tool's diagram | Each relation has its multiplicity; the analysis domain shows no implementation details. | Yes |
| Entities | `## Entidades` / `## Entities` | Each entity uses a term of the Glossary and belongs to a single system, the owner of its data. | Yes |
| Invariants | `## Invariantes` / `## Invariants` | Each invariant can be checked in the data. | When there are rules the diagram does not express |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A required source does not exist | Model with what exists and report the missing source; do not invent it. |
| The project has no `models/` folder and no modeling tool | Create the folder with the first model. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
