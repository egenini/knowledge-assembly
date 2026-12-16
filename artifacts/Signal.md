# Signal

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Record |
| **Composition** | Simple |
| **Need** | Know what happened, to improve the artifacts and the framework |
| **Recipients** | Person and agent |
| **Providing role** | Any role that finds a problem in an artifact that another role provides |
| **Requiring roles** | The role that provides the artifact, which resolves it; Framework Management, which counts the ones that repeat |
| **Predominant text type** | Narrative |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: a role finds a problem in an artifact of another role and does not resolve it in the moment |
| **Scope** | Event |
| **Life cycle** | By states: open, resolved, discarded. It is kept after it is resolved or discarded. |
| **Medium** | Markdown with a YAML header, one file per signal in the `signals/` folder of the project, named `S-NNN-title.md`; or an issue of the organization's tool with labels for its kind, its artifact and its role |
| **Structure** | Defined by the sheet |
| **Origin** | Written by the role that finds the problem; the resolution, by the role that resolves it |

## Description

The Signal records what a role finds in an artifact that another role provides: a gap, a contradiction, an error, a part that no longer describes the system (Knowledge Assembly, section 5, Improvement). It is addressed to the role that provides the artifact, which resolves it; the role that finds it does not change the artifact of another role. While it is open, the task that needs it waits for it.

It is kept after it is resolved. Each signal is resolved on its own, and only the kept signals show that the same kind of problem repeats in the artifacts of a type, of a role or of a project: that repetition is the signal for Framework Management that the problem is in a sheet, a role or a skill.

Each role consults the signals addressed to it when its work starts; nobody is notified. Notifications (a chat, a mail, the issue tool) can be added later as one more reader of the same signals, without changing them.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier S-NNN, title, status and creation date. | Descriptive | Informative | Header | Mandatory |
| **Classification** | The kind of signal, from the table of section 5; the artifact and its block; the role that resolves it and, when the organization assigns one, the person; the role that found it and the task it was working on. | Descriptive | Informative | Header | Mandatory |
| **Observed** | What is missing or wrong, and where it was needed. | Narrative | Informative | Paragraph | Mandatory |
| **Resolution** | How it was resolved (a direct fix, a task, a question) with the identifier, or why it was discarded. | Narrative | Informative | Paragraph | Mandatory when it is resolved or discarded |
| **Log** | Dated entries: creation, resolution or discard. | Narrative | Informative | Dated entries | Mandatory |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | The script, at creation | The identifier was assigned by the script, and the title says what was found. |
| **Classification** | The artifact and the work where the problem appeared | The kind is one of the table; the artifact is named by its identifier or its path; the role that resolves it is the one that provides the artifact, named as the domain names it. |
| **Observed** | The work where the problem appeared | The role that resolves it can act without asking: it knows what is missing or wrong and what needed it. |
| **Resolution** | The role that resolves it | A resolved signal names its fix, task or question; a discarded one says why. |
| **Log** | Creation and resolution | Each entry has its date and a single fact. |

## Own rules

- **One problem per signal.** Two problems in the same artifact are two signals, because each one may be resolved in a different way.
- **The role that provides the artifact resolves it.** It chooses between a direct fix, a task of its own, a question or a discard, as section 5 says. A person with authority over the role accepts the fix of a declarative block and the discard.
- **The task waits for the signal.** The task that cannot go on without it stops with its cause and names the signal as what releases it.
- **Signals are kept.** A resolved or discarded signal is not deleted: the count of repetitions needs them.
- **Kinds and statuses are written in English.** The `kind` field takes correction, not-found, contradiction, validation, review, outdated, incident, repeated, missing-type, private-memory, external-change or periodic, and `status` takes open, resolved or discarded, in every language of the project, so tools read them the same way.
- **The roles are those of the project.** The role names are the ones the domain gives them, as the project declares them with the people who exercise each one.

## Example

```markdown
---
id: S-004
title: The state model has no transition for a cancelled delivery note
status: resolved
kind: not-found
artifact: EM-03
block: Transitions
role: Design
found-by: Construction
task: T-012
resolution: task T-015
created: 2026-12-16
---

# S-004 · The state model has no transition for a cancelled delivery note

## Observed

T-012 codes the rule 3 of LD-09 (a delivery note with a claim is billed apart). EM-03 has no transition from Billed when the note is cancelled after billing, and RF-121 does not say what happens to the invoice. The code needs it to decide whether a credit note is issued.

## Resolution

Design adds the transition Billed → Cancelled with the action "issue credit note" in T-015.

## Log

- 2026-12-16: Found by Construction; addressed to Design.
- 2026-12-16: Design: resolved with T-015.
```

## References

- ITIL 4, *Continual improvement* practice: the improvement register.
- ISO/IEC/IEEE 12207:2017, *Life cycle model management process*: the assessment of the processes from what their use shows.
