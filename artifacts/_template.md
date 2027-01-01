# Artifact template

Each artifact of [Software development artifacts](../domains/software-development.md) has a file with this structure, based on [Knowledge Assembly](../knowledge-assembly.md). The file describes what the artifact contains, how each of its blocks is classified, where its content comes from and how to check that it is right. It is the specification of the artifact: it guides whoever writes it, a person or an agent, and tells whoever reads it what to expect from it. The rules common to all artifacts are in [Writing rules](_writing-rules.md).

---

# ArtifactName

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Tutorial, HowToGuide, Reference, Specification, Explanation, ArtifactCatalog, Glossary, Example or Record |
| **Composition** | Simple or composite |
| **Need** | The recipient's need it covers (section 2 of the framework) |
| **Recipients** | Person, agent or both |
| **Providing role** | The role that provides it according to the table of artifacts by role (section 1 of the application to software development) |
| **Requiring roles** | The roles that require it according to the same table; each one takes the recipient check (section 6 of the framework) |
| **Predominant text type** | The text type that predominates among its blocks |
| **Predominant text function** | The text function that predominates among its blocks |
| **Obligation** | By default, conditional (with its condition) or optional (with where the problem that asks for it usually appears) |
| **Scope** | Work unit, system or event |
| **Life cycle** | Integrated, accumulative or by states (with its states) |
| **Medium** | Media it favors |
| **Structure** | Defined by the sheet, or defined by the format of the medium |
| **Origin** | Written, or generated from a source (with the source and the tool) |

## Description

What the artifact is and what it is for, in one or two paragraphs.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **BlockName** | What the block contains | Text type | Text function | Technique used to build it | Mandatory, conditional (with its condition) or optional |

The blocks are listed in the order in which they appear in the artifact.

## Correspondence with formats

Section for artifacts whose medium has a format with its own structure: it states which element of each format represents each block.

| Block | Format A | Format B |
|---|---|---|
| **BlockName** | Element of format A | Element of format B |

## Sources and acceptance criteria

The sources of each block are taken from the table of artifacts by role of the application to software development:

- **What the role that provides the artifact requires.** Each block takes from there the artifacts it needs.
- **The roles that require the artifact.** They are the source of the blocks that describe effects on other roles, such as the consequences.

In addition, a block can take content from other blocks of the same artifact and from the conversation between the roles. Each artifact listed as the source of a block is also listed in the table, and that correspondence is verified automatically.

| Block | Sources | Acceptance criterion |
|---|---|---|
| **BlockName** | Artifacts, roles or conversations its content comes from | Condition the block meets when it is well written |

Besides the acceptance criterion of each block, the whole artifact passes the recipient check of the framework (section 6) with its requiring roles, when the application to the domain says so for its type. The Correspondence with formats says where the artifact records it.

## Own rules

Writing rules of the artifact type, added to the common rules.

## Example

A well-written artifact of this type, complete or abridged.

## Artifacts it gathers

Section only for composite artifacts: it lists the artifacts it gathers and the relation of each one to the whole.

## References

Standards and techniques on which the artifact is based.
