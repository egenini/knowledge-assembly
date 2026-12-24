---
name: artifact-intake
description: Incorporates existing artifacts that were not made according to the framework - requirement documents, specifications, wiki pages, diagrams, guides - by classifying each one under the framework's artifact types (splitting mixed artifacts by blocks), evaluating each block against the sheet of its type (solved, solved in another format, missing, not current), deciding whether to incorporate it as is, keep it in its format with a correspondence, incorporate it with its gaps, use it as a source, mark it obsolete, or register it as an external source when the person decides it has another owner, and recording it in a stored intake report (docs/intake/INT-NN) and in the artifact catalog with each artifact's original source. Use when a project starts using the framework with artifacts it already has, when an existing document, wiki or model is found, or when an artifact made outside the framework must be assessed.
metadata:
  version: "1.5"
  derived-from: knowledge-assembly.md
---

# Artifact intake

Incorporates artifacts that exist in a system but were not made according to the framework (Knowledge Assembly, section 5, Intake of existing artifacts). The decision that set this process is the question C-029 of the framework (`questions/C-029-como-se-incorporan-los-artefactos-que-existen-y-no.md` in Knowledge Assembly). Each intake is kept as an intake report (`docs/intake/INT-NN-scope.md`), and the artifact catalog (artifact-catalog skill) records each incorporated artifact with its original source and the report that brought it in.

## Authority

Each role incorporates the artifacts it provides; act in that role, with its role skill. Framework management defines this process and receives what fits no sheet. You deliver every classification, evaluation and decision as a proposal. Declarative content that was already approved outside the framework (requirements, decisions, rules) is not accepted by you: a person with authority over the role confirms it, and may confirm a whole set at once. Until then it stays `proposed`, with a note of where and when it was approved. The intake report records who confirmed it and when.

## Steps

1. **Inventory.** List the existing artifacts in the scope the person gives: folders, wiki spaces, tools. Read only what you can reach; list the rest as not reviewed.
2. **Own or external.** For each artifact, ask whether it is own (a role of the system provides it) or external (it has another owner: an organization policy, a standard, another system's artifact). Propose external when it has another owner, even if it could be edited; the person decides. An external artifact is not evaluated against a sheet: register it as an external source with the artifact-catalog skill (Knowledge Assembly, section 5, Fuentes externas) and record the decision "External source" with its EXT-NN id in the report.
3. **Classify.** Assign each artifact to the framework type it corresponds to, with the domain table (`domains/software-development.md`) and the sheets in `artifacts/`. An artifact that mixes types is split by blocks among several types; note which part goes to which type.
4. **Evaluate against the sheet.** For each block of the sheet, give its status:

   | Status | Meaning |
   |---|---|
   | Solved | The block is there and meets its acceptance criterion. |
   | Solved in another format | The content is there and meets the criterion, in another structure or support. |
   | Missing | The block is not there, or does not meet its criterion. |
   | Not current | The content no longer describes the system. |

   Check currency against the system (code, configuration, deployment) when you can; otherwise mark it as not verified.

   Then go through the artifact the other way, part by part, and classify each one: it enters a block of the sheet, it belongs to the sheet of another type (split it, step 3), it is data about currency or authorship (it goes to the catalog entry), or it belongs to the format. Judge by the Content of the block, without stretching it. A part that someone needs in order to act and that fits none of these goes to Signals.
5. **Decide per artifact:**

   | Result | Decision |
   |---|---|
   | Every required block solved | Incorporate as is: give it a stable id (in its header or in the catalog) and an entry in the catalog. |
   | Solved, in another format | Keep it where it is, with a correspondence in the catalog that says where each block is; propose migrating it to the framework's support only when it will be maintained there. |
   | Some blocks missing | Incorporate it with its gaps listed; the gaps are completed with the artifact's skill. |
   | Fits no sheet | Use it as a source for drafting framework artifacts, and report it to Framework management: a type may be missing. |
   | Not current | Record it as obsolete in the catalog, with its replacement when there is one, to know what happened. |
| External (decided by the person) | Register it as an external source: reference it, hash it, transcribe what it imposes into own artifacts and cite what it explains. |

6. **Authority.** For declarative content approved outside the framework, list it for the person to confirm, with where and when it was approved.
7. **Record.** Save the intake report as `docs/intake/INT-NN-scope.md` (next free number) and update the artifact catalog: each entry with its original source (where it was, with its version or date) and the report id, and each correspondence. When the person confirms approved content, add the confirmation to the report.

## Intake report

The report is an IntakeReport; its sheet is `artifacts/IntakeReport.md` in Knowledge Assembly. A Markdown file with a YAML header (`id: INT-NN`, `title`, `date`, `role`, `status: in-progress | closed`, in English in every language) and these sections. It is a record: it is not rewritten, and later changes go as dated entries.

| Section | Content | Acceptance criterion | Required |
|---|---|---|---|
| `## Alcance` / `## Scope` | What was reviewed (folders, wiki spaces, tools), what was left out and why. | The reader knows what was reviewed and what was not without asking. | Yes |
| `## Artefactos` / `## Artifacts` | One row per artifact, with the columns below. | Each artifact has its original source with version or date, a decision and a reason. | Yes |
| `## Evaluación` / `## Evaluation` | Per artifact, the status of each block of its sheet and the evidence. | Each required block has its status and evidence, or appears as not verified. | Yes |
| `## Confirmaciones` / `## Confirmations` | Approved content confirmed by a person: what, where and when it had been approved, who confirmed it and when. | Nothing declarative becomes accepted without one. | When there is declarative content approved outside the framework |
| `## Señales` / `## Signals` | What fits no sheet, and each part that someone needs in order to act and fits no block of any sheet, reported to Framework management. | Each signal says what was found and why it does not fit. | When there is an artifact without a sheet or a needed part without a block |
| `## Registro` / `## Log` | Dated entries: start, decisions, confirmations, close. | Each entry has its date and a single fact. | Yes |

| Artifact | Original source (location, version or date) | Type (or types, by part) | Blocks solved / other format / missing / not current | Decision | Gaps and their sources | Needs confirmation |
|---|---|---|---|---|---|---|

## Special cases

| Situation | What to do |
|---|---|
| The artifact lives in a tool you cannot read (a closed wiki, a modeling tool without access) | List it as not reviewed and ask for access or an export. |
| Two existing artifacts say different things about the same block | Report the contradiction to the role that provides the type; do not choose. |
| The artifact contains secrets or sensitive data | Do not copy them; tell Security. |
| A large body of existing artifacts | Agree the scope and order with the person first, by system or by type. |

## Writing rules

The report follows the rules of its sheet: it is a record and is not rewritten, and sensitive data stays out. Every artifact you draft from an incorporated source follows the rules of its own skill and the common rules of the framework (artifacts/_writing-rules.md).
