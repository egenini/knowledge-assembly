---
name: non-functional-requirement
description: Drafts, replaces and checks non-functional requirements (NonFunctionalRequirement) - one measurable quality condition per file, classified by ISO/IEC 25010, written as a quality attribute scenario with a measure, a threshold and where it is observed, and with its origin (a request, a norm, a service agreement or a threat of the threat model). Use when a quality condition comes up (performance, availability, security, maintainability, usability), when the threat model changes and security requirements must be derived, when a requirement says 'fast' or 'secure' without a measure, or when the non-functional requirements must be validated.
metadata:
  version: "1.1"
  derived-from: artifacts/NonFunctionalRequirement.md
---

# Non-functional requirement

A NonFunctionalRequirement states one quality condition the system meets, with a measure and a threshold, so Architecture can decide the structure, QA can measure it, Security can check the controls and Operations can observe it. Each one is a Markdown file with a YAML header in the folder `requirements/` of the project, named `RNF-NNN-title.md`, with an id unique in the project.

## Authority

Whoever drafts acts in the Analysis role; the analysis-role skill says when Analysis steps in and with what authority. You deliver every requirement with `status: proposed` as a proposal; a person with authority over Analysis accepts it.
Only a person with authority over Analysis moves it to `accepted`, `superseded` or `discarded`; the framework's authority hook asks the person to confirm it.

## Draft a requirement

1. Gather the sources: what the person with the need said, the threat model (ThreatModel), norms and agreements (DecisionLogic from external sources), the service objectives under discussion with Operations, and the existing requirements.
2. Check that it is a single measurable condition. "Fast" or "secure" without a measure is not a requirement yet: ask for the measure.
3. Take the next free id RNF-NNN (look at `requirements/`) and create `requirements/RNF-NNN-title.md` with `status: proposed`.
4. Classify it with an ISO/IEC 25010 characteristic.
5. Write the scenario (source, stimulus, environment, affected part, response) and the measure (measure, threshold, where it is observed). State the condition, not how it is achieved.
6. For a security requirement, cite the threat or control of the ThreatModel it comes from.
7. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources.
8. Before the person accepts it, run the recipient check with the recipient-check skill (Architecture, QA, Security, Operations) and give the person its report with the proposal. The check writes `recipient-check` and `recipient-roles` in the header; the authority hook warns when it moves to `accepted` without them.

## Change an accepted requirement

The content of an accepted requirement is kept. A change is a new one that replaces it: create it with `replaces: RNF-NNN` in its header and draft it as above. When the person accepts the new one, set it to `accepted`, and set the replaced one to `superseded` with `replaced-by` pointing to the new one. Change nothing else in the replaced one.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title` | The title names the condition and the part of the system, and is understood on its own. | Yes |
| Status | `status`: `proposed`, `accepted`, `superseded`, `discarded`; `replaced-by` | Only a person sets anything but `proposed`. | Yes |
| Characteristic | `characteristic` | Uses an ISO/IEC 25010 characteristic. | Yes |
| Scenario | `## Escenario` / `## Scenario` | Names the stimulus, its source, the environment, the affected part and the response, without saying how it is achieved. | Yes |
| Measure | `## Medida` / `## Measure` | Has a measure, a threshold and a place to observe it; QA can check it and Operations can observe it. | Yes |
| Origin | `source`, `## Origen` / `## Origin` | Cites who asked for it, the norm or the threat, by id when there is one. | Yes |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Optional |
| Recipient check | `recipient-check` (date), `recipient-roles` | The date of the last check; the requiring roles that found no open lack (recipient-check skill). | Before `accepted` |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| Nobody knows the threshold yet | Propose a threshold with its reasoning and mark it as unconfirmed; ask the person. |
| The condition is a service level committed to a customer | Relate it to the ServiceObjectives of Operations; the commitment is accepted by whoever the organization designates. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `requirements/` folder | Create it with the first requirement. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
