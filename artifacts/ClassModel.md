# ClassModel

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Construction |
| **Requiring roles** | Construction |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Informative |
| **Obligation** | Optional: the structure of a component is hard to follow in its code |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | The modeling tool of the organization, with the identifier of the model; without one, Markdown with a YAML header and a Mermaid diagram, one file per model in the `models/` folder of the project, named `CLA-NN-title.md` |
| **Structure** | Defined by the sheet; in the tool, by its notation |
| **Origin** | Generated from the code, or written before coding |

## Description

The ClassModel describes the structure of the code of a component: the classes, their responsibilities and their dependencies, as a construction class diagram. When the code exists, the model is generated from it.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier CLA-NN, title and scope of the model. | Descriptive | Informative | Statement | Mandatory |
| **Diagram** | The classes or modules, their main operations and their dependencies. | Descriptive | Informative | Class diagram | Mandatory |
| **Responsibilities** | The responsibility of each class or module. | Descriptive | Informative | Table | Mandatory |
| **Relations** | The artifacts the model comes from and the ones that use it, by identifier. | Descriptive | Informative | List of references | Mandatory |

## Correspondence with formats

| Block | Markdown with YAML header | Modeling tool |
|---|---|---|
| **Identification** | Fields `id`, `title` and `scope` | Name and identifier of the diagram or the package |
| **Diagram** | `mermaid` block with `classDiagram` | UML class diagram, or the one the tool generates from the code |
| **Responsibilities** | Section `## Responsibilities` | Documentation of each class |
| **Relations** | Field `related` | Traceability relations of the model |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Diagram block | The title and the scope say which part of the system it models. |
| **Diagram** | ImplementationSpecification; DomainModel; GoodPracticesGuide | It matches the code, and the dependencies respect the layers that the ArchitectureDecision records set. |
| **Responsibilities** | ImplementationSpecification | Each class has a single responsibility, stated in one sentence. |
| **Relations** | Existing artifacts | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **The code is the source.** When the code exists, the model is generated from it or checked against it.
- **Only what helps to understand.** The model shows the classes that explain the structure, not all of them.
- **The tool rules when it exists.** When the organization models in a tool, the model lives in it and the text follows its identifiers; without a tool, the diagram goes in Mermaid inside the file.
- **The terms are those of the Glossary.** Each element that names a business concept uses its term.

## Example

~~~markdown
---
id: CLA-07
title: Delivery notes service
scope: Component delivery-notes-api
related: [EST-03, SEC-05]
---

```mermaid
classDiagram
  DeliveryNoteController --> DeliveryNoteService
  DeliveryNoteService --> DeliveryNoteRepository
```

## Responsibilities

| Class | Responsibility |
|---|---|
| DeliveryNoteService | Applies the lookup rules for the delivery notes of the authenticated customer |
~~~

## References

- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
