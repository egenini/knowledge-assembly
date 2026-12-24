# DataModel

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Design |
| **Requiring roles** | Construction, Security |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: the system persists information |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | The organization's modeling tool, with the model's identifier; without it, Markdown with a YAML header and a Mermaid diagram, one file per model in the project's `models/` folder, named `DAT-NN-title.md` |
| **Structure** | Defined by the sheet; in the tool, by its notation |
| **Origin** | Written, or generated from the database schema or the migrations |

## Description

The DataModel describes what the system persists: the tables or collections, their fields with type and constraints, the keys and the relations. It is expressed as an entity-relationship diagram or a class diagram, or as the database schema. It marks sensitive data for Security.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier DAT-NN, title and scope of the model. | Descriptive | Informative | Statement | Mandatory |
| **Diagram** | The tables or collections, their keys and their relations. | Descriptive | Informative | Entity-relationship or class diagram | Mandatory |
| **Fields** | Each field with its type, its constraints, its meaning and its sensitivity. | Descriptive | Informative | One table per table or collection | Mandatory |
| **Retention** | How long each datum is kept and how it is deleted. | Descriptive | Declarative | Table | Conditional: there is personal data or data with retention periods |
| **Access** | Which role or component reads and writes each table or field. | Descriptive | Appellative | Table of roles by table | Conditional: the store separates access by role, or it holds sensitive data |
| **Initial data** | The values the system needs loaded in order to work, such as its catalogs. | Descriptive | Informative | Table or load script | Conditional: the system starts from loaded data |
| **Relations** | The artifacts the model comes from and the ones that use it, by identifier. | Descriptive | Informative | List of references | Mandatory |

## Correspondence with formats

| Block | Markdown with YAML header | Modeling tool | SQL schema |
|---|---|---|---|
| **Identification** | Fields `id`, `title` and `scope` | Name and identifier of the diagram or the package | Header comment; the identifier, in the ArtifactCatalog |
| **Diagram** | `mermaid` block with `erDiagram` | Entity-relationship or class diagram | `CREATE TABLE` with its `PRIMARY KEY` and its `REFERENCES` |
| **Fields** | Section `## Fields`, one subsection per table | Attributes of each entity | Columns with their type, their constraints and their comments (`COMMENT ON`, where the engine has it) |
| **Retention** | Section `## Retention` | Properties or notes of the model | Comments of the tables |
| **Access** | Section `## Access` | Properties or notes of the model | `GRANT`, `REVOKE` and row policies |
| **Initial data** | Section `## Initial data` | Notes of the model | `INSERT` of the values of the system |
| **Relations** | Field `related` | Traceability relations of the model | Header comment |

A SQL schema usually holds parts of other types: the engine, its version and what must exist before running it belong to the RuntimeEnvironmentGuide; a rule of states in a trigger, to the StateModel; the sample data, to the TestExecutionGuide. The indexes and the technical functions belong to the schema and stay in it.

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Diagram block | The title and the scope say which part of the system it models. |
| **Diagram** | DomainModel; ArchitectureDecision | Each table has its key, and each relation its cardinality. |
| **Fields** | DomainModel; NonFunctionalRequirement | Each field has a type and constraints, and each sensitive datum is marked. |
| **Retention** | NonFunctionalRequirement; DecisionLogic from external sources | Each personal datum has its period and its deletion method. |
| **Access** | NonFunctionalRequirement; conversation with Security; database schema | Each role has only the access it needs, and each table with sensitive data says who reads it. |
| **Initial data** | DecisionLogic; Glossary; database schema | Whoever installs the system knows which data to load, apart from the sample data. |
| **Relations** | Existing artifacts | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **The schema is the source when it exists.** When the migrations or the database schema define the structure, the model is generated from them or checked against them.
- **Sensitive data is marked.** Each personal or sensitive datum carries its sensitivity, for Security.
- **The tool rules when it exists.** When the organization models in a tool, the model lives in it and the text follows its identifiers; without a tool, the diagram goes in Mermaid inside the file.
- **The terms are those of the Glossary.** Each element that names a business concept uses its term.

## Example

~~~markdown
---
id: DAT-04
title: Billing data
scope: Billing database
related: [DOM-01]
---

```mermaid
erDiagram
  CUSTOMER ||--o{ INVOICE : receives
  INVOICE {
    string number PK
    date date
    decimal amount
    string customer_id FK
  }
```

## Fields

### INVOICE

| Field | Type | Constraints | Meaning | Sensitivity |
|---|---|---|---|---|
| number | Text | Unique, format F-NNNNNNNN | Invoice identifier | Public |
| amount | Decimal | Greater than zero | Total invoiced | Confidential |
~~~

## References

- Peter Chen, "The Entity-Relationship Model", *ACM TODS*, 1976.
