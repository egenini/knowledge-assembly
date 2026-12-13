---
name: decision-logic
description: Drafts, transcribes, replaces and checks decision logic (DecisionLogic) - one decision question per file with its origin (the system itself or an external source such as a regulation, a standard or a provider agreement), inputs, a DMN decision table with its hit policy, outputs and examples. Use when a rule depends on a combination of conditions, when a requirement needs rules, when a regulation, standard or agreement must be transcribed or has changed, when rules may be incomplete or overlap, or when the decision logic must be validated.
metadata:
  version: "1.1"
  derived-from: artifacts/DecisionLogic.md
---

# Decision logic

A DecisionLogic states which result corresponds to each combination of conditions; the term comes from DMN (OMG). Each one answers one decision question. Each one is a Markdown file with a YAML header in the folder `decision-logic/` of the project, named `LD-NN-title.md`, with an id unique in the project. When the organization uses a DMN tool, the decision lives in a `.dmn` file with the same id.

## Authority

Whoever drafts acts in the Analysis role; the analysis-role skill says when Analysis steps in and with what authority. You deliver every decision with `status: proposed` as a proposal; a person with authority over Analysis accepts it.
Only a person with authority over Analysis moves it to `accepted`, `superseded` or `discarded`; the framework's authority hook asks the person to confirm it. Logic from an external source is declared by that source: transcribe it without changes.

## Draft a decision

1. Gather the sources: the requirements that need the decision, the external source when there is one (with its version or date), the glossary (Glossary) and the domain model (DomainModel).
2. Write the decision as one question. A decision that needs the result of another references it in Relations.
3. Take the next free id LD-NN (look at `decision-logic/`) and create `decision-logic/LD-NN-title.md` with `status: proposed`, `origin` and `source`.
4. List the inputs and outputs with their types and possible values, using the terms of the Glossary.
5. Write the rules as a DMN decision table and choose its hit policy: `U` unique, `F` first, `P` priority, `A` any, `C` collect. With one or two conditions, one sentence per rule is enough.
6. Check completeness and overlaps: every combination of input values has a result, and the hit policy resolves the rows that overlap. List the combinations without a result as gaps; do not fill them by guessing.
7. Write examples that cover the edges of each condition, and check that the rules give their result.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.
9. Before the person accepts it, run the recipient check with the recipient-check skill (Analysis for the logic of external sources, Design, QA) and give the person its report with the proposal. The check writes `recipient-check` and `recipient-roles` in the header; the authority hook warns when it moves to `accepted` without them.

## Transcribe an external source

Copy the logic as the source states it, cite the source with its version or date, and set `origin: external`. Point out what the source leaves ambiguous; do not resolve it. When the source changes, the new version replaces the decision.

## Change an accepted decision

The content of an accepted decision is kept. A change is a new one that replaces it: create it with `replaces: LD-NNN` in its header and draft it as above. When the person accepts the new one, set it to `accepted`, and set the replaced one to `superseded` with `replaced-by` pointing to the new one. Change nothing else in the replaced one.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title` (the question) | The question is answered with a result of the Outputs. | Yes |
| Status | `status`: `proposed`, `accepted`, `superseded`, `discarded`; `replaced-by` | Only a person sets anything but `proposed`. | Yes |
| Origin | `origin` (`system` or `external`), `source` | States whether it is its own or external; external cites the source with its version or date. | Yes |
| Inputs | `## Entradas` / `## Inputs` | Each input uses a term of the Glossary and declares its possible values. | Yes |
| Rules | `## Reglas` / `## Rules`, with the hit policy | Every combination of input values has a result, and the hit policy resolves overlaps. | Yes |
| Outputs | `## Salidas` / `## Outputs` | Each output declares its possible values, and each rule produces one of them. | Yes |
| Examples | `## Ejemplos` / `## Examples` | Each example gives the result the rules give, and the examples cover the edges of each condition. | When agents work with it |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Optional |
| Recipient check | `recipient-check` (date), `recipient-roles` | The date of the last check; the requiring roles that found no open lack (recipient-check skill). | Before `accepted` |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

When the project uses a DMN tool (for example Camunda Modeler, or a DMN engine with its tests), keep the decision in its `.dmn` file and run the examples as the tool's tests. Installing a tool is the person's decision.

## Special cases

| Situation | What to do |
|---|---|
| The external source is ambiguous or contradicts itself | Transcribe it as it is, point out the ambiguity and ask the person; do not choose a reading. |
| Two requirements need the same decision with different rules | They are two questions or a contradiction between requirements: report it to Analysis. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `decision-logic/` folder | Create it with the first decision. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
