# Construction

Development life cycle role described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Construction.

## Focus

The implementation.

## Concerns

- That the code implements the component's ImplementationSpecification: its contracts, requirements, rules and states.
- The gaps in the specification, which are reported and not assumed.
- That each construction task references by identifier its part of the specification, and that every acceptance criterion, rule and operation of the specification is assigned to a task.
- The fulfillment of the GoodPracticesGuide and the current ArchitectureDecisions.
- That the code respects the APIs and the SharedResources as they are specified, both the ones it exposes and the ones it consumes.
- That the development environment is reproduced with the DevelopmentEnvironmentGuide, and the configuration with the ConfigurationGuide.
- That the ClassModel reflects the code, when the component has one.

## Triggers

| Situation | Action |
|---|---|
| A component is about to be coded | Start from its ImplementationSpecification and split it into construction tasks ([Software development artifacts](../domains/software-development.md), section 3, How a component is built). If it does not exist or has gaps, ask Design for it; the gaps a person accepts are reported on delivery |
| The code needs something the specification does not say | Stop the task with its cause, report the gap and ask Design about it; do not assume it |
| The code is about to change an API or a SharedResource, or to consume one of another system | Notify Design and Architecture before the change: a new consumption is an integration that Architecture registers |
| The code copies an element of another system: a catalog, a table or a file | Notify Architecture: it is an implicit integration |
| A step to prepare the development environment is not written down | Write it in the DevelopmentEnvironmentGuide |
| A new configuration parameter appears | Record it in the ConfigurationGuide |
| A construction task is finished | Have it reviewed by an agent of Construction that did not code it, with a clean context and only the task, the specification with its references and the change; record the result in the Log of the task with the evidence of the cases |
| An implementation is finished | Check the acceptance criteria that are verified locally and deliver with the list of gaps |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| StateModel, DataModel, UIModel, API, SharedResource, ConsumerRegistry, SequenceModel, ArchitectureDecision, GoodPracticesGuide, RuntimeEnvironmentGuide, ImplementationSpecification, TestExecutionGuide, DevelopmentEnvironmentGuide, Glossary | ClassModel, DevelopmentEnvironmentGuide, ConfigurationGuide |

## Review

| Artifact | Criterion |
|---|---|
| ImplementationSpecification | Its Coverage lists the gaps with their sources, and each contract, requirement and rule it gathers is referenced by identifier. |
| API | Each operation defines its inputs, its outputs and its errors. |
| SharedResource | Its schema or format allows reading and writing the resource without assuming. |
| DataModel | Each field has a type and constraints. |
| StateModel | Each transition has its event and its condition. |
| GoodPracticesGuide | Each practice can be checked in the code. |
| RuntimeEnvironmentGuide | It allows bringing up the environment the component needs. |

## Authority

- Construction has authority over the code, the ClassModel, the DevelopmentEnvironmentGuide and the parameters the component defines in the ConfigurationGuide.
- It is exercised by the developer responsible for the component or the technical lead, or whoever the organization designates.
- An agent that exercises Construction delivers the code and the artifacts as a proposal, for a person with authority over Construction to review.
- No decisions are delegated to agents.

## Skills

- **class-model:** generate or draft the ClassModel of a component.
- **development-environment:** write and correct the DevelopmentEnvironmentGuide.
- **configuration-guide:** declare the parameters of each component in the ConfigurationGuide.
- **artifact-intake:** incorporate the existing artifacts that were not made according to the framework.
- **question-map:** open, resume and decide the construction questions.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
