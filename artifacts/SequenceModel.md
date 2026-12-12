# SequenceModel

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Design |
| **Requiring roles** | Construction |
| **Predominant text type** | Narrative |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: interactions between several participants |
| **Scope** | Work unit |
| **Life cycle** | Integrated into the Reference when delivered. |
| **Medium** | The organization's modeling tool, with the model's identifier; without one, Markdown with a YAML header and a Mermaid diagram, one file per model in the project's `models/` folder, named `SEC-NN-title.md` |
| **Structure** | Defined by the sheet; in the tool, by its notation |
| **Origin** | Written |

## Description

The SequenceModel describes an interaction between several participants, components or systems, in the order in which the messages occur, with the alternatives and the errors, as a sequence diagram.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier SEC-NN, title and scope of the model. | Descriptive | Informative | Statement | Mandatory |
| **Diagram** | The participants, the messages in order, the replies, the alternatives and the errors. | Narrative | Informative | Sequence diagram | Mandatory |
| **Messages** | Each message with the API operation or the resource it uses. | Descriptive | Informative | Table | Conditional: the messages cross boundaries between components or systems |
| **Relations** | The artifacts the model comes from and the ones that use it, by identifier. | Descriptive | Informative | List of references | Mandatory |

## Correspondence with formats

| Block | Markdown with a YAML header | Modeling tool |
|---|---|---|
| **Identification** | Fields `id`, `title` and `scope` | Name and identifier of the diagram or the package |
| **Diagram** | `mermaid` block with `sequenceDiagram` | UML sequence diagram |
| **Messages** | Section `## Messages` | Properties of each message |
| **Relations** | Field `related` | Traceability relations of the model |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Diagram block | The title and the scope state which part of the system it models. |
| **Diagram** | FunctionalRequirement; ActivityModel; API | Each participant is a component or system of the model, each message has a reply or is explicitly asynchronous, and the errors have their path. |
| **Messages** | API; SharedResource | Each message between systems refers to its operation or its resource by identifier. |
| **Relations** | Existing artifacts | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **One use case, one sequence.** Minor variants go as alternatives within the same diagram.
- **The participants are those of the architecture.** They are named as in the DeploymentModel and in the ImplementationSpecification.
- **The tool rules when it exists.** When the organization models in a tool, the model lives in it and the text follows its identifiers; without a tool, the diagram goes in Mermaid inside the file.
- **The terms are those of the Glossary.** Each element that names a business concept uses its term.

## Example

~~~markdown
---
id: SEC-05
title: Query of a delivery note
scope: Customer system, delivery note API and delivery note database
related: [RF-112, API-03]
---

```mermaid
sequenceDiagram
  participant C as Customer system
  participant A as Delivery note API
  participant B as Delivery note database
  C->>A: GET /delivery-notes/{number}
  A->>B: find the customer's delivery note
  alt exists
    B-->>A: delivery note
    A-->>C: 200 delivery note
  else does not exist
    A-->>C: 404
  end
```
~~~

## References

- OMG, *Unified Modeling Language (UML)*, interactions: <https://www.omg.org/spec/UML/>
