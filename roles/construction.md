# Construction

Development life cycle role described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Construction.

## Focus

The implementation.

## Concerns

- That the code implements the component's ImplementationSpecification: its contracts, requirements, rules and states.
- The gaps in the specification, which are reported and not assumed.
- The fulfillment of the GoodPracticesGuide and the current ArchitectureDecisions.
- That the code respects the APIs and the SharedResources as they are specified, both the ones it exposes and the ones it consumes.
- That the development environment is reproduced with the DevelopmentEnvironmentGuide, and the configuration with the ConfigurationGuide.
- That the ClassModel reflects the code, when the component has one.

## Triggers

| Situation | Action |
|---|---|
| A component is about to be coded | Start from its ImplementationSpecification. If it does not exist or has gaps, ask Design for it or report the gaps on delivery |
| The code needs something the specification does not say | Report it as a gap and ask Design about it |
| The code is about to change an API or a SharedResource, or to consume one of another system | Notify Design and Architecture before the change: a new consumption is an integration that Architecture registers |
| The code copies an element of another system: a catalog, a table or a file | Notify Architecture: it is an implicit integration |
| A step to prepare the development environment is not written down | Write it in the DevelopmentEnvironmentGuide |
| A new configuration parameter appears | Document it in the ConfigurationGuide |
| An implementation is finished | Check the acceptance criteria that are verified locally and deliver with the list of gaps |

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
