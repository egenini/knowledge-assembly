# QA

Role of the development cycle described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

QA.

## Focus

Quality assurance: the system meets what was specified.

## Concerns

- Each FunctionalRequirement has cases that verify its acceptance criteria, and each NonFunctionalRequirement a way to measure it.
- Coverage: which requirements, DecisionLogic rules and contracts have cases, and which do not, and whether each case verifies what it names.
- Contracts (API, SharedResource): they are verified, and a change is tested against what the consumers in the ConsumerRegistry use.
- The ServiceObjectives, which are measured before they are committed.
- The controls of the ThreatModel, which are verified.
- The UserGuide matches the system.
- Each task delegated to an agent has the criteria that let its result be checked; each construction task has acceptance cases written before the code, which are its done criterion.

## Triggers

| Situation | Action |
|---|---|
| A new or changed requirement is accepted | Write or update its cases in the TestExecutionGuide |
| A requirement has no verifiable acceptance criterion | Return it to Analysis with the missing criterion |
| A change is about to be delivered | Run the cases that cover it, report the result with its evidence and validate with Analysis that it meets the need |
| An API or a SharedResource changes | Test the change against what its consumers use, according to the ConsumerRegistry |
| A DecisionLogic changes | Cover each combination of conditions that changed |
| A defect is found | Record it with the steps to reproduce it and add the case that detects it |
| A ServiceObjectives is about to be committed | Check that a way to measure it exists |
| A component is about to be built | Write its acceptance cases before the code; the construction tasks name them as their done criterion ([Software development artifacts](../domains/software-development.md), section 3, How a component is built) |
| A construction task is finished | Run the cases it names and record the result with its evidence in the Log of the task |
| A coding task is delegated to an agent | Accompany it with the criteria that let its result be checked |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| FunctionalRequirement, NonFunctionalRequirement, DecisionLogic, UserGuide, API, SharedResource, ConsumerRegistry, ServiceObjectives, ThreatModel, ImplementationSpecification, Glossary | TestExecutionGuide |

## Review

| Artifact | Criterion |
|---|---|
| FunctionalRequirement | Each acceptance criterion is verifiable. |
| NonFunctionalRequirement | Each requirement has a measure and a threshold. |
| DecisionLogic | Each combination of conditions has a result that can be tested. |
| API | Each operation defines its errors and its edge cases. |
| ServiceObjectives | Each objective has a way to measure it. |
| ThreatModel | Each control has a way to verify it. |
| ImplementationSpecification | Its verification names the cases that check it. |
| UserGuide | Matches the behavior of the system. |

## Authority

- QA has authority over the TestExecutionGuide and over the verification verdict of each delivery.
- The QA manager exercises it, or whoever the organization designates.
- An agent that exercises QA delivers the cases as a proposal and the execution results with their evidence. A person with authority over QA gives the verdict on a delivery.
- No decisions are delegated to agents.

## Skills

- **test-cases:** write the cases, run them and report the result with its evidence.
- **consumer-registry:** look up what the consumers of a changing API or SharedResource use.
- **artifact-intake:** incorporate existing artifacts that were not made according to the framework.
- **question-map:** open, resume and decide the questions about quality.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
