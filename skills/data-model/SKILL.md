---
name: data-model
description: Drafts, generates and checks the data model (DataModel) - what the system persists: tables or collections, fields with type, constraints, meaning and sensitivity, keys, relations with cardinality and retention of personal data - against the database schema or migrations when they exist. Use when the system persists new information or changes what it stores, when sensitive or personal data must be marked, when retention must be defined, or when the data model must be checked against the schema.
metadata:
  version: "1.1"
  derived-from: artifacts/DataModel.md
---

# Data model

The DataModel describes what the system persists: tables or collections, fields with type and constraints, keys and relations. It marks sensitive data for Security. When migrations or the database schema exist, they are the source: generate the model from them or check it against them. When the organization models in a tool (for example Enterprise Architect or another UML/BPMN tool), the model lives there and the text follows its identifiers. Without a tool, each model is a Markdown file with a YAML header and a Mermaid diagram in the folder `models/` of the project, named `DAT-NN-title.md`.

## Authority

Whoever drafts acts in the Design role; the design-role skill says when Design steps in and with what authority. You deliver every model and every change as a proposal; a person with authority over Design accepts it.

## Draft or update a model

1. Gather the sources: the domain model, the non-functional requirements, the architecture decisions, the database schema or migrations, and the external sources that set retention periods.
2. Find out whether the organization models in a tool. If it does, work in the tool or through its adapter and keep its identifiers; otherwise take the next free id DAT-NN (look at `models/`) and create `models/DAT-NN-title.md`.
3. Draw the diagram in an entity-relationship or class diagram (Mermaid `erDiagram` in text), and describe its elements in the tables of the structure below.
4. Use the terms of the glossary (Glossary) for every business concept; add the missing ones with the glossary skill.
5. Give every table its key and every relation its cardinality.
6. Mark each personal or sensitive field with its sensitivity, and give each personal datum its retention period and deletion method.
7. Relate the model by id to the artifacts it comes from and the ones that use it.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `scope` | The title and scope say which part of the system it models. | Yes |
| Diagram | `mermaid` `erDiagram`, or the tool's diagram | Each table has its key, and each relation its cardinality. | Yes |
| Fields | `## Campos` / `## Fields`, one subsection per table | Each field has a type and constraints, and each sensitive datum is marked. | Yes |
| Retention | `## Retención` / `## Retention` | Each personal datum has its period and deletion method. | When there is personal data or retention periods |
| Access | `## Acceso` / `## Access` | Each role has only the access it needs, and each table with sensitive data says who reads it. | When the store separates access by role or holds sensitive data |
| Initial data | `## Datos iniciales` / `## Initial data` | Whoever installs the system knows which data to load, apart from the sample data. | When the system starts from loaded data |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The schema and the model disagree | The schema rules for what exists; report the difference to Design and Construction. |
| The model is read from a SQL schema | Fields come from the columns, constraints and comments; Access, from `GRANT` and `REVOKE`; Initial data, from the `INSERT` of the system's values. The engine and what must exist before running it go to the RuntimeEnvironmentGuide, a rule of states in a trigger to the StateModel, and sample data to the TestExecutionGuide. |
| A required source does not exist | Model with what exists and report the missing source; do not invent it. |
| The project has no `models/` folder and no modeling tool | Create the folder with the first model. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
