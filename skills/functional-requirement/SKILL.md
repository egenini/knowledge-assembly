---
name: functional-requirement
description: Drafts, replaces and checks functional requirements (FunctionalRequirement) - one capability the system offers per file, with its need and origin, behavior, rules by reference to the decision logic, Given/When/Then acceptance criteria, scope and relations. Use when a new or changed need comes up (someone asks for a feature or an adjustment or says how the system should behave), when a requirement must be written, split, replaced or reviewed, when acceptance criteria are missing or not verifiable, or when the requirements of a project must be validated.
metadata:
  version: "1.1"
  derived-from: artifacts/FunctionalRequirement.md
---

# Functional requirement

A FunctionalRequirement states one capability the system offers: what it does, for whom and with what result. Each one is a Markdown file with a YAML header in the folder `requirements/` of the project, named `RF-NNN-title.md`, with an id unique in the project. When the organization keeps requirements in a requirements or modeling tool, the requirement lives there with the same id.

## Authority

Whoever drafts acts in the Analysis role; the analysis-role skill says when Analysis steps in and with what authority. You deliver every requirement with `status: proposed` as a proposal; a person with authority over Analysis accepts it.
Only a person with authority over Analysis moves it to `accepted`, `superseded` or `discarded`; the framework's authority hook asks the person to confirm it.

## Draft a requirement

1. Gather the sources: what the person with the need said, the glossary (Glossary), the decision logic from external sources, the user guide (UserGuide) and incident analyses that reveal the need, and the existing requirements.
2. Check that it is a single capability. Two capabilities are two requirements, related to each other.
3. Take the next free id RF-NNN (look at `requirements/`) and create `requirements/RF-NNN-title.md` with `status: proposed` and `source`.
4. Write the blocks in order, meeting their acceptance criteria. Say what the system does, not how. Put every rule that depends on conditions in a DecisionLogic (decision-logic skill) and reference it by id.
5. Write acceptance criteria as Given/When/Then scenarios that QA can verify, covering the behavior and its error cases.
6. Use each term with its definition in the Glossary; add the missing ones with the glossary skill.
7. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the unconfirmed assumptions.
8. Before the person accepts it, run the recipient check with the recipient-check skill (Architecture, Design, QA) and give the person its report with the proposal. The check writes `recipient-check` and `recipient-roles` in the header; the authority hook warns when it moves to `accepted` without them.

## Change an accepted requirement

The content of an accepted requirement is kept. A change is a new one that replaces it: create it with `replaces: RF-NNN` in its header and draft it as above. When the person accepts the new one, set it to `accepted`, and set the replaced one to `superseded` with `replaced-by` pointing to the new one. Change nothing else in the replaced one.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title` | The title names the capability with the terms of the Glossary and is understood on its own. | Yes |
| Status | `status`: `proposed`, `accepted`, `superseded`, `discarded`; `replaced-by` | Only a person sets anything but `proposed`. | Yes |
| Need | `## Necesidad` / `## Need`, `source` | Names an actor, a capability and a benefit, and cites who raised it. | Yes |
| Behavior | `## Comportamiento` / `## Behavior` | Describes a single behavior, without saying how it is implemented, with the terms of the Glossary. | Yes |
| Rules | `## Reglas` / `## Rules` | Each rule with conditions is in a DecisionLogic, referenced by id. | When the behavior depends on conditions |
| Acceptance criteria | `## Criterios de aceptación` / `## Acceptance criteria` | Each criterion is verifiable by QA with an observable result, and together they cover the behavior and the error cases. | Yes |
| Scope | `## Alcance` / `## Scope` | The reader knows what the requirement does not ask for, and each assumption is confirmed or marked as unconfirmed. | When there are exclusions or assumptions |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Optional |
| Recipient check | `recipient-check` (date), `recipient-roles` | The date of the last check; the requiring roles that found no open lack (recipient-check skill). | Before `accepted` |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

When the project runs Gherkin scenarios (Cucumber, SpecFlow, Behave or similar), write the acceptance criteria so they can become `.feature` files without changes; QA owns the test files.

## Special cases

| Situation | What to do |
|---|---|
| The need can be read in more than one way | Ask the person, or open a question with the question-map skill; do not choose a reading silently. |
| The request describes a solution ("add a button that…") | Write the need behind it and leave the solution to Design; keep the suggestion in the conversation. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `requirements/` folder | Create it with the first requirement. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
