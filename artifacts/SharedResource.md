# SharedResource

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Design, of the system that produces the resources |
| **Requiring roles** | Architecture, Construction, QA, Security |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Binding |
| **Obligation** | Conditional: the change touches a resource shared with other systems without an interface contract, such as a file, a table or an element that others copy |
| **Scope** | System |
| **Life cycle** | Accumulative. Each change that breaks the consumers is recorded in the Changelog. |
| **Medium** | Markdown with a YAML header, one file per SharedResource in the folder `shared-resources/` of the producer project, named `RC-NN-purpose.md` |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The SharedResource describes the resources that one system produces and others consume without an interface contract that specifies them: files that are exchanged, shared tables in a database or elements that another project copies, such as a catalog. It groups the resources that are shared for the same purpose, just as an API groups related operations. It is the producer's commitment about those resources, just as the API is the commitment about an interface.

The consumers do not appear in the artifact: they are in the ConsumerRegistry, where Architecture records which component consumes which resources and which part of each one it uses. The producer looks up that registry to know its consumers, and the impact analysis requested for a change follows the code to the resources and looks up the same registry.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **General description** | The purpose that brings the resources together and what the consumers use them for. | Expository | Informative | Text | Mandatory |
| **Resources** | Each resource with its name, its kind (file, table, copied element or other) and its location: path, database and table, or repository and element. | Descriptive | Informative | YAML header | Mandatory |
| **Producer** | The system that writes the resources or that keeps the originals. | Descriptive | Declarative | YAML header | Mandatory |
| **Schema or format** | The structure of each resource: fields, types and valid values. When another artifact already defines it, such as the DataModel, the block references it. | Descriptive | Binding | Table; reference by identifier; JSON Schema or similar schema | Mandatory |
| **Exchange rules** | Time and frequency of the exchange, who creates and who deletes, encoding and locks. | Descriptive | Appellative | List | Conditional: the exchange has conditions that the consumers respect |
| **Compatibility** | The changes that keep compatibility with the consumers and those that break it, common to all the resources or specific to one. | Descriptive | Binding | Table | Mandatory |
| **Synchronization** | How a change of the original is carried to the copy and who does it. | Instructive | Appellative | Step-by-step text | Conditional: some resource is a copied element |

## Correspondence with formats

The YAML header carries the data that is cross-checked with the consumer registry. The other blocks are sections of the body.

| Block | Markdown with YAML header |
|---|---|
| **Identifier** | Field `id`, with the prefix RC (for example, RC-03); it is also the start of the file name (`RC-03-daily-collection-files.md`) |
| **General description** | Field `title` and section `## General description` |
| **Resources** | List `resources`; each element with the fields `name`, `kind` (`file`, `table`, `copy` or other) and `location` |
| **Producer** | Field `producer` |
| **Schema or format** | Section `## Schema or format`, with one subsection per resource |
| **Exchange rules** | Section `## Exchange rules` |
| **Compatibility** | Section `## Compatibility` |
| **Synchronization** | Section `## Synchronization` |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **General description** | Conversation with the consumers; FunctionalRequirement | Whoever does not know the resources understands what they are shared for, and all the resources serve that purpose. |
| **Resources** | ArchitectureDecision; conversation with Construction | The location of each resource is enough to find it without asking. |
| **Producer** | ArchitectureDecision | It names a single system. |
| **Schema or format** | DomainModel; Resources block | Each resource has its schema; each field has a type and valid values, or the block references the artifact that defines them. |
| **Exchange rules** | Conversation with the consumers | A new consumer knows when to read each resource and what it may do with it. |
| **Compatibility** | Schema or format block; conversation with the consumers | Given a concrete change, one can decide whether it breaks the consumers. |
| **Synchronization** | Resources block | Whoever keeps the copy can update it by following the steps. |

## Own rules

- **One purpose, one artifact.** Each SharedResource groups the resources that the producer shares for the same purpose, just as an OpenAPI specification groups related operations. A system has as many SharedResource artifacts as purposes (for example, one for delivery notes and another for invoices). A resource appears in a single SharedResource, and the artifact has a single producer.
- **One file per SharedResource.** Each one lives in its own file inside `shared-resources/`, named `RC-NN-purpose.md`: the identifier and the purpose in lowercase, separated by hyphens. The identifier is unique in the project.
- **The producer writes it; Architecture records the consumers.** The producer maintains the artifact. When an integration comes up, Architecture records the consumer in the ConsumerRegistry, with the identifier of the SharedResource and the resources it uses.
- **Reference the schema that already exists.** When the DataModel or another artifact defines the structure, the Schema or format block references it by identifier.
- **Resources with a contract use their artifact.** What is exchanged through an interface specified in OpenAPI, AsyncAPI, Protocol Buffers or WSDL is described in the API.
- **A resource is retired through obsolescence.** A resource or a field that will be withdrawn is first marked obsolete in its entry, with since when, its retirement date, its replacement or the statement that it has none, and a note for the consumer (Knowledge Assembly, section 6): in the `resources` list, the fields `deprecated: true`, `deprecated-since`, `retirement-date` and `replaced-by` (`none` when it has none); it is removed when its retirement date passes, and its consumers are reviewed before (ConsumerRegistry). A version that coexists with the previous one is another SharedResource, with its own identifier and `evolves-from` toward the original.

## Example

```markdown
---
id: RC-03
title: Daily collection files
producer: Collections
resources:
  - name: payments
    kind: file
    location: sftp://exchange/collections/payments/YYYYMMDD.csv
  - name: rejections
    kind: file
    location: sftp://exchange/collections/rejections/YYYYMMDD.csv
---

## General description

Every day Collections leaves the movements of the previous day so that Accounting records the journal entries: the payments received and the payments rejected by the bank.

## Schema or format

Both files are CSV with a header, separated by semicolons and encoded in UTF-8.

### payments

| Field | Type | Valid values |
|---|---|---|
| payment_date | Date | YYYY-MM-DD |
| invoice_number | Text | Invoice identifier (DataModel, DAT-04) |
| amount | Decimal | Greater than zero, two decimals |
| method | Text | TRANSFER, CARD, CASH |

### rejections

| Field | Type | Valid values |
|---|---|---|
| rejection_date | Date | YYYY-MM-DD |
| invoice_number | Text | Invoice identifier (DataModel, DAT-04) |
| reason | Text | Rejection code of the bank |

## Exchange rules

- Collections publishes the two files before 06:00.
- The consumers read the files and do not modify or delete them.
- Collections keeps each file for 90 days.

## Compatibility

| Change | Resource | Effect |
|---|---|---|
| Add a field at the end | Both | Compatible |
| Change the separator, the order or the name of a field | Both | Breaks |
| Add a value to `method` | payments | Breaks: the consumers validate the list |
```

In the ConsumerRegistry, Accounting (CMP-07) appears as a consumer of the two resources of RC-03.

## References

- Gregor Hohpe and Bobby Woolf, *Enterprise Integration Patterns*, Addison-Wesley, 2003: patterns *File Transfer* and *Shared Database*.
