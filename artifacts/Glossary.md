# Glossary

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Glossary |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Analysis |
| **Requiring roles** | Architecture, Design, Construction, QA, Security, Configuration and Change Management, Deployment and Operations, to use each term with its definition |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Informative |
| **Obligation** | Optional: a term is understood in different ways |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | Markdown, one `glossary.md` file at the root of the folder that holds the project's artifacts, with a glossary as a table |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The Glossary defines the business terms the system uses, with the meaning they have in it. It is the common language of the roles and the agents: each artifact uses each term with the definition of the Glossary. It corresponds to the ubiquitous language of domain-driven design (Evans, 2003).

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Terms** | Each term with its definition, the synonyms to avoid, its source and the related terms. | Descriptive | Informative | Glossary as a table, in alphabetical order | Mandatory |

## Correspondence with formats

| Block | Markdown |
|---|---|
| **Terms** | Table with the columns Term, Definition, Avoid, Source and Related; one row per term |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Terms** | Conversation with whoever has the need; UserGuide; DecisionLogic from external sources | Each definition names the genus and the difference of the term, is understood without knowing the system and does not use the defined term. Each term has a single meaning, and each synonym to avoid points to the term in use. |

## Own rules

- **One term, one meaning.** When a term has two meanings in the business, two distinct terms are recorded.
- **Definition by genus and difference.** The definition states what kind of thing the term is and what distinguishes it from the others of its kind, according to Aristotle, *Topics*.
- **Synonyms point to the term.** The synonym to avoid appears in the Avoid column of the term in use.
- **The DomainModel uses the terms of the Glossary.** Each entity of the DomainModel has its term.
- **What comes from an external source keeps its source.** A term defined by a norm or an agreement cites the source.

## Example

```markdown
| Term | Definition | Avoid | Source | Related |
|---|---|---|---|---|
| Delivery note | Document that accompanies a delivery and details the goods delivered to a customer. | Waybill, dispatch note | Logistics | Delivery, Invoice |
| Delivery | Transfer of goods to the customer, documented with one or more delivery notes. | Shipment | Logistics | Delivery note |
```

## References

- Eric Evans, *Domain-Driven Design*, Addison-Wesley, 2003: ubiquitous language.
- ISO 704:2022, *Terminology work — Principles and methods*.
- Aristotle, *Topics*.
