# Design

Development life cycle role described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Design.

## Focus

How each part of the system is solved inside.

## Concerns

- That each design element answers a FunctionalRequirement and respects the DecisionLogic.
- The consistency between the models: the DomainModel, the DataModel, the StateModel, the UIModel, the SequenceModel and the API name the same entities with the terms of the Glossary.
- The fulfillment of the current ArchitectureDecisions and of the boundaries they set.
- The contracts the system exposes (API) and the resources it shares without a contract (SharedResource): that they are specified, and that an incompatible change takes into account the consumers in the ConsumerRegistry.
- The states and transitions of each entity that has a life cycle.
- That whoever codes has what they need: the ImplementationSpecification of each component, with its Coverage up to date.
- The simplest solution that meets the requirements and the current decisions.

## Triggers

| Situation | Action |
|---|---|
| There is a new or changed requirement to implement | Solve it in the models it touches (DomainModel, DataModel, StateModel, UIModel, SequenceModel) and update the component's ImplementationSpecification |
| A component is about to be coded without an ImplementationSpecification, or with gaps nobody reported | Build or complete the specification with its three steps and leave the gaps in Coverage |
| The system is about to expose an interface to another system | Specify it in an API |
| Another system is about to consume a file, a table or a copied element, without a contract | Describe it in a SharedResource, as producer, and notify Architecture so that it registers the consumer |
| An API or a SharedResource is about to change | Look up its consumers with the consumer-registry skill and, if the change breaks them, notify Architecture before making it |
| A solution clashes with a current ArchitectureDecision or needs a new one | Raise it with Architecture and wait for its decision |
| A requirement is ambiguous or contradicts another | Return it to Analysis with the concrete question |
| An entity has a life cycle with states | Model it in a StateModel |
| An interaction goes through several components or systems in an order | Model it in a SequenceModel |
| The UIModel or a FunctionalRequirement that the UserGuide describes changes | Update the UserGuide |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| FunctionalRequirement, ActivityModel, DomainModel, DecisionLogic, ArchitectureDecision, ConsumerRegistry, Glossary | DomainModel, StateModel, DataModel, UIModel, API, SharedResource, SequenceModel, UserGuide, ImplementationSpecification |

## Review

| Artifact | Criterion |
|---|---|
| FunctionalRequirement | It has acceptance criteria and a scope that allow designing it without assuming. |
| ActivityModel | Each step has an actor and a result. |
| Analysis DomainModel | Each entity uses the term of the Glossary. |
| DecisionLogic | Each combination of conditions has a result. |
| ArchitectureDecision | It states which consequences it has on the design of the components. |
| ConsumerRegistry | The entries that name interfaces of the system match its current APIs and SharedResources. |

## Authority

- Design has authority over the design DomainModel, the StateModel, the DataModel, the UIModel, the API, the SharedResource, the SequenceModel, the UserGuide and the ImplementationSpecification.
- It is exercised by the designer or the person technically responsible for the component, or whoever the organization designates.
- An incompatible change to an API or to a SharedResource also requires the impact analysis of Architecture.
- An agent that exercises Design delivers each model, contract and specification as a proposal. A person with authority over Design accepts it.
- No decisions are delegated to agents.

## Skills

- **domain-model:** refine the design domain.
- **state-model**, **data-model**, **ui-model**, **sequence-model:** model states, data, user interface and interactions.
- **user-guide:** write the UserGuide.
- **api-specification:** draft, change and validate the API the system exposes.
- **shared-resource:** describe the files, tables and copied elements the system shares without a contract.
- **implementation-specification:** build the ImplementationSpecification of a component and its coverage.
- **consumer-registry:** look up the consumers of an API or a SharedResource before changing them.
- **artifact-intake:** incorporate the existing artifacts that were not made according to the framework.
- **question-map:** open, resume and decide the design questions.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
