# ArtifactCatalog

## Sheet

| Attribute | Value |
|---|---|
| **General type** | ArtifactCatalog |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Configuration and Change Management |
| **Requiring roles** | All roles, to find the artifacts of the system |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: agents work on the system |
| **Scope** | System |
| **Life cycle** | Accumulative. It is updated with each artifact that is new, moved, incorporated or retired. |
| **Medium** | Markdown, a file `docs/artifact-catalog.md` in the repository of the system, with a table; a derived machine-readable medium, such as AGENTS.md or llms.txt, that references it |
| **Structure** | Defined by the sheet |
| **Origin** | Written; the entries of the artifacts with their own medium can be generated from their headers |

## Description

The ArtifactCatalog says which artifacts the system has, where each one is, what type it is, who provides it and whether it is current. It is the entry point for a person or an agent to find what they need without walking the repository. It also records the incorporated artifacts that were not made according to the framework, with the correspondence that says where each block is, and the external sources that the system uses without being able to modify them, with the hash that shows whether they changed.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Entries** | Each artifact with its identifier, its type, its title, its location, the role that provides it, its currency and its origin (made according to the framework or incorporated). For an incorporated artifact, also its original source (where it was, with its version or date) and the intake report INT-NN that brought it in. | Descriptive | Informative | Table | Mandatory |
| **Correspondences** | For each artifact incorporated in another format, where each block of its sheet is and what is missing. | Descriptive | Informative | Table per artifact | Conditional: there are artifacts incorporated in another format |
| **Obsolete** | The artifacts that are not current, with their replacement and the date. | Descriptive | Informative | Table | Conditional: there are obsolete artifacts |
| **External sources** | Each external artifact with its identifier EXT-NN, its title, its owner, its location, the hash of its content, the date of the query, its verification (before use, or accepted as is, by whom and when) and the own artifacts that rely on it. | Descriptive | Informative | Table | Conditional: the system uses external artifacts |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Entries** | The artifacts of the repository and of the tools; the intake reports | Each artifact of the system appears once, and its location is enough to find it without asking. Each incorporated artifact names its original source and its intake report. |
| **Correspondences** | Sheet of the artifact's type | Each mandatory block of the sheet has its location in the artifact or appears as missing. |
| **Obsolete** | Changelog | Each obsolete artifact names its replacement by identifier, or says that it has none. |
| **External sources** | The citations of the own artifacts; the decision of the person; the script of the skill | Each source has an owner, a location, a hash and a date; the Used by column matches the citations of the own artifacts; each source accepted as is names the person and the date. |

## Own rules

- **One artifact, one entry.** The identifier is the same one the artifact uses.
- **It is updated with the change.** Creating, moving, incorporating or retiring an artifact updates the catalog in the same delivery.
- **What is incorporated keeps its provenance.** Each incorporated artifact names its original source and the intake report that brought it in.
- **What is external is referenced.** An external artifact is neither corrected nor completed: it is registered, verified by its hash, and transcribed or cited.
- **Accepting a source as is is a decision of a person.** The agent does not mark it; it records who decided it and when.
- **The medium for agents is derived.** AGENTS.md or llms.txt point to the catalog and are regenerated when it changes.

## Example

```markdown
## Entries

| Id | Type | Title | Location | Provides | Currency | Origin | Original source | Intake |
|---|---|---|---|---|---|---|---|---|
| RF-112 | FunctionalRequirement | Look up a delivery note by its number | requirements/RF-112-look-up-delivery-note.md | Analysis | Current | Framework | — | — |
| API-03 | API | Delivery notes API | api/delivery-notes.yaml | Design | Current | Incorporated | api/delivery-notes.yaml, version 2.3.0 | INT-01 |
| DOC-07 | FunctionalRequirement | Functional specification of delivery notes v2 | Wiki, Sales/Delivery notes | Analysis | Current | Incorporated, in another format | Wiki, Sales/Delivery notes, revision of 2026-10-14 | INT-01 |

## Correspondences

### DOC-07

| Block of the sheet | Where it is | Status |
|---|---|---|
| Need | Section 1, Objective | Solved |
| Acceptance criteria | — | Missing |

## External sources

| Id | Source | Owner | Location | Hash | Queried | Verification | Used by |
|---|---|---|---|---|---|---|---|
| EXT-01 | Data retention policy | Legal | `policies/data-retention.md` | `sha256:6e86ad91…` | 2026-12-12 | Before use | RNF-010, DAT-04 |
| EXT-02 | ISO/IEC 25010:2023 | ISO | Standards library | `sha256:91c0e2ab…` | 2026-12-12 | Accepted as is (Analysis lead, 2026-12-12) | RNF-007 |
```

## References

- *AGENTS.md*: <https://agents.md/>
- *llms.txt*: <https://llmstxt.org/>
