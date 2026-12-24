# IntakeReport

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Record |
| **Composition** | Simple |
| **Need** | Know what happened |
| **Recipients** | Person and agent |
| **Providing role** | The role that provides the incorporated artifacts |
| **Requiring roles** | Configuration and Change Management, for the ArtifactCatalog; Framework Management, for what fits no sheet |
| **Predominant text type** | Narrative |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: artifacts that were not made according to the framework are incorporated |
| **Scope** | Event |
| **Life cycle** | By states: in progress, closed. It is not rewritten: later changes are added as dated entries. |
| **Medium** | Markdown with a YAML header, one file per intake in the project folder `docs/intake/`, named `INT-NN-scope.md` |
| **Structure** | Defined by the sheet |
| **Origin** | Written during the intake |

## Description

The IntakeReport records an intake of existing artifacts that were not made according to the framework (Knowledge Assembly, section 5, Intake of existing artifacts): what was reviewed, how each artifact was classified and evaluated against the sheet of its type, what was decided for each one and why, and who confirmed what was already approved outside the framework. It is the trace of the provenance of what was incorporated: the ArtifactCatalog refers to it from each artifact it brought in.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier INT-NN, title, date, role and status. | Descriptive | Informative | Header | Mandatory |
| **Scope** | What was reviewed (folders, wiki spaces, tools), what was left out and why. | Descriptive | Informative | List | Mandatory |
| **Artifacts** | Each artifact with its original source (location and version or date), its type or its types by part, the summary of its evaluation, the decision, its reason and the identifier it receives. An artifact that the person decides to treat as external carries the decision External source and its identifier EXT-NN. | Descriptive | Informative | Table | Mandatory |
| **Evaluation** | For each artifact, the status of each block of its sheet (solved, solved in another format, missing, not current) with its evidence. | Descriptive | Informative | Table per artifact | Mandatory |
| **Confirmations** | The declarative content approved outside the framework: what it is, where and when it had been approved, who confirmed it and when. | Descriptive | Informative | Table | Conditional: there is declarative content approved outside the framework |
| **Signals** | What fits no sheet, and each part that someone needs in order to act and fits no block of any sheet, reported to Framework Management. | Descriptive | Informative | List | Conditional: there is an artifact without a sheet or a needed part without a block |
| **Log** | Dated entries: start, decisions, confirmations and close. | Narrative | Informative | Dated entries | Mandatory |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Conversation with the person who requests the intake | The title names the scope, and the role is the one that provides the incorporated artifacts. |
| **Scope** | Conversation with the person; inventory | Whoever reads it knows what was reviewed and what was not without asking. |
| **Artifacts** | The existing artifacts; the domain table and the sheets | Each artifact has its original source with version or date, a decision and a reason, and the decision is one of those of the process or External source. |
| **Evaluation** | Sheet of the type of each artifact; the system (code, configuration, deployment) | Each mandatory block of the sheet has its status and its evidence, or appears as not verified. |
| **Confirmations** | Conversation with the person with authority over the role | Each confirmation names the person and its date; nothing declarative becomes accepted without one. |
| **Signals** | Artifacts block | Each signal says what was found and why it does not fit. |
| **Log** | The intake work | Each entry has its date and a single fact. |

## Own rules

- **It is a record.** It is not rewritten; a later correction is added as a dated entry.
- **Confirmation comes from a person.** The agent lists what needs confirmation; the person confirms, and the report records who and when.
- **The catalog refers to the report.** Each incorporated artifact appears in the ArtifactCatalog with its original source and the identifier of the report.
- **Sensitive data stays out.** What exposes secrets or identifies people is not copied into the report.
- **The status is written in English.** The `status` field of the header takes `in-progress` or `closed`, in every language of the project, so tools read it the same way.

## Example

```markdown
---
id: INT-01
title: Existing artifacts about delivery notes
date: 2026-12-12
role: Analysis
status: closed
---

## Scope

Wiki space Sales/Delivery notes and folder api/ of the repository. The space Sales/History is left out: it describes a retired system.

## Artifacts

| Artifact | Original source | Type | Evaluation | Decision | Reason | Id |
|---|---|---|---|---|---|---|
| Functional specification of delivery notes v2 | Wiki, Sales/Delivery notes, revision of 2026-10-14 | FunctionalRequirement | 3 solved in another format, 1 missing | Keep in its format, with gaps | It is kept in the wiki; the acceptance criteria are missing | DOC-07 |
| api/delivery-notes.yaml | Repository, version 2.3.0 | API | All solved | Incorporate as is | It meets the sheet | API-03 |

## Evaluation

### DOC-07

| Block | Status | Evidence |
|---|---|---|
| Need | Solved in another format | Section 1, Objective |
| Acceptance criteria | Missing | There are no verifiable criteria |

## Confirmations

| Content | Approved | Confirmed by | Date |
|---|---|---|---|
| Rules of section 3 of DOC-07 | Sales Committee, 2026-10-14 | Analysis lead | 2026-12-12 |

## Log

- 2026-12-12: The intake starts.
- 2026-12-12: Analysis confirms the rules of DOC-07. The intake is closed.
```

## References

- ISO/IEC/IEEE 15289:2019, *Content of life-cycle information items (documentation)*.
