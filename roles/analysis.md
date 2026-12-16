# Analysis

Development life cycle role described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Analysis.

## Focus

The need: what the system must solve and with which rules. It validates, with the support of QA, that the system solves the real need.

## Concerns

- That each requirement answers a real need, with its origin: who has it and what for.
- That each requirement is verifiable: each FunctionalRequirement has acceptance criteria, and each NonFunctionalRequirement has a measure.
- The scope of each work unit: what is in, what is left out, the assumptions nobody confirmed and the artifacts it creates or updates, each with its reason.
- The terminology: each business term has its definition in the Glossary and is used with that meaning in all artifacts.
- The rules that depend on conditions, expressed in the DecisionLogic with their origin: the system itself or an external source, such as a regulation, a standard or the agreement with a provider.
- The contradictions between requirements, and between the requirements and the DecisionLogic of external sources.
- The security requirements, derived from the ThreatModel.
- The system in use: the incidents and the UserGuide show whether the system solves the real need.

## Triggers

| Situation | Action |
|---|---|
| A request arrives: files in `requests/inbox/`, a request in status received, or someone brings a request with files or paths | Register it with the request-intake skill, transcribe what is not plain text, and derive the requirements, questions and tasks, each citing the request in its origin |
| A change is taken: from a request, a question, an incident or a task that changes the system | Write in its work unit the section Artifacts: the floor (origin, verification, Changelog entry), the existing artifacts it touches according to the impact query, and the ones a condition of the domain activates, each with whether it is created or updated and the reason ([Software development artifacts](../domains/software-development.md), section 3, What a change produces) |
| A new need appears or an existing one changes: someone asks for a feature, an adjustment or says how the system should behave | Draft or update the FunctionalRequirement, with its origin and its acceptance criteria. If the need admits several readings, ask the person or open a Question with the question-map skill |
| Something is about to be implemented without a requirement that asks for it, or the system does something no requirement asks for | Point it out and propose the requirement, or open a Question on whether it answers a need |
| An artifact or a conversation uses an undefined term, or a term with two meanings | Add it to the Glossary or make it precise there |
| A rule depends on a combination of conditions | Express it in the DecisionLogic, with its origin |
| An external source changes: a regulation, a standard or the agreement with a provider | Update the DecisionLogic that takes it and report the affected requirements |
| The ThreatModel changes | Derive or update the security NonFunctionalRequirements |
| An IncidentAnalysis leaves actions | Turn them into requirements |
| A process has several steps or actors | Model it in an ActivityModel |
| A capability is added, changed or removed, or the system is about to be used or adopted by people who did not build it | Write or review the Presentation, with the presentation skill |
| A change is about to be delivered | Validate with QA that it meets the acceptance criteria of its requirements and that it solves the need that gave rise to them |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| UserGuide, DecisionLogic of external sources, ThreatModel, IncidentLog, IncidentAnalysis | FunctionalRequirement, NonFunctionalRequirement, ActivityModel, DomainModel, DecisionLogic, Glossary, Presentation, Request |

## Review

| Artifact | Criterion |
|---|---|
| UserGuide | It describes the use the FunctionalRequirements ask for and uses the terms of the Glossary with their definition. |
| DecisionLogic of external sources | Each rule cites its source and the version or the date of that source. |
| ThreatModel | Each control that demands a behavior of the system is expressed so that a measurable NonFunctionalRequirement can be derived from it. |
| IncidentLog | Each incident that reveals an uncovered need is flagged for Analysis. |
| IncidentAnalysis | Each action that changes the behavior of the system names the need that was not covered. |

## Authority

- Analysis has authority over the FunctionalRequirement, the NonFunctionalRequirement, the system's own DecisionLogic, the ActivityModel, the analysis DomainModel, the Glossary and the Presentation.
- It is exercised by the owner of the need: the analyst or the product owner, or whoever the organization designates. The DecisionLogic of external sources is declared by the source; Analysis transcribes it and does not change it.
- An agent that exercises Analysis delivers each requirement and each rule in the proposed state. A person with authority over Analysis accepts them.
- No decisions are delegated to agents.

## Skills

- **activity-model:** model processes and use cases.
- **domain-model:** model the analysis domain.
- **functional-requirement:** draft, replace and validate the FunctionalRequirements.
- **non-functional-requirement:** draft, replace and validate the NonFunctionalRequirements.
- **glossary:** maintain the Glossary.
- **presentation:** write and review the Presentation.
- **decision-logic:** draft, transcribe, replace and validate the DecisionLogic.
- **request-intake:** register the requests with their originals and transcriptions.
- **artifact-intake:** incorporate the existing artifacts that were not made according to the framework.
- **question-map:** open, resume and decide the questions about the need and the scope.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
