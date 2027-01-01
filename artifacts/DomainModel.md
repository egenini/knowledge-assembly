# DomainModel

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Analysis, for the analysis domain; Design, for the design domain |
| **Requiring roles** | Architecture, Design |
| **Predominant text type** | Expository |
| **Predominant text function** | Informative |
| **Obligation** | Optional: the business concepts are confused, or the code does not show how they relate |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | The organization's modeling tool, with the model's identifier; without it, Markdown with a YAML header and a Mermaid diagram, one file per model in the project's `models/` folder, named `DOM-NN-title.md` |
| **Structure** | Defined by the sheet; in the tool, by its notation |
| **Origin** | Written |

## Description

The DomainModel describes the business concepts the system handles, their attributes and the relations between them, as a class diagram. It takes part in Analysis, which models the concepts as the business uses them, and in Design, which refines them to solve the system. It uses the terms of the Glossary.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier DOM-NN, title and scope of the model. | Descriptive | Informative | Statement | Mandatory |
| **Diagram** | The entities, their main attributes and their relations with their multiplicity. | Expository | Informative | Class diagram | Mandatory |
| **Entities** | Each entity with its term from the Glossary, its short definition and the system that owns its data. | Descriptive | Informative | Table | Mandatory |
| **Invariants** | The rules the domain always meets, such as uniqueness or cardinality. | Descriptive | Declarative | List | Conditional: there are rules the diagram does not express |
| **Relations** | The artifacts the model comes from and the ones that use it, by identifier. | Descriptive | Informative | List of references | Mandatory |

## Correspondence with formats

| Block | Markdown with YAML header | Modeling tool |
|---|---|---|
| **Identification** | Fields `id`, `title` and `scope` | Name and identifier of the diagram or the package |
| **Diagram** | `mermaid` block with `classDiagram` | UML class diagram |
| **Entities** | Section `## Entities` | Notes or documentation of each class |
| **Invariants** | Section `## Invariants` | Constraints of the model |
| **Relations** | Field `related` | Traceability relations of the model |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Diagram block | The title and the scope say which part of the system it models. |
| **Diagram** | FunctionalRequirement; Glossary | Each relation has its multiplicity, and the diagram shows no implementation details in the analysis domain. |
| **Entities** | Glossary; ArchitectureDecision | Each entity uses a term of the Glossary and belongs to a single system, the owner of its data. |
| **Invariants** | FunctionalRequirement; DecisionLogic | Each invariant can be checked in the data. |
| **Relations** | Existing artifacts | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **The analysis domain is not implemented.** It shows the business concepts, without technical keys or technology types.
- **Each entity has an owner.** A single system maintains the data of each entity; the others consume it.
- **The tool rules when it exists.** When the organization models in a tool, the model lives in it and the text follows its identifiers; without a tool, the diagram goes in Mermaid inside the file.
- **The terms are those of the Glossary.** Each element that names a business concept uses its term.

## Example

~~~markdown
---
id: DOM-01
title: Deliveries domain
scope: Delivery notes, deliveries and customers
related: [RF-112]
---

```mermaid
classDiagram
  Customer "1" -- "*" Delivery
  Delivery "1" -- "1..*" DeliveryNote
  class DeliveryNote {
    number
    date
    status
  }
```

## Entities

| Entity | Definition | Owner |
|---|---|---|
| Delivery note | Document that accompanies a delivery | Sales |
~~~

## References

- Eric Evans, *Domain-Driven Design*, Addison-Wesley, 2003.
- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
