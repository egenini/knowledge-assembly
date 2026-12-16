# Architecture

Development life cycle role described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Architecture.

## Focus

The structure of the system, its boundaries and its relation to other systems.

## Concerns

- The boundaries between components and between systems, and which system owns each piece of data.
- The coupling: what a change in one component forces to change in another, within the system and in other systems.
- The integrations between systems, with a contract (API), by package or implicit (SharedResource), and their consumers.
- The fulfillment of the NonFunctionalRequirements and the ServiceObjectives by the chosen structure.
- The threats of the ThreatModel that the structure mitigates or exposes.
- The consistency of each proposal with the current ArchitectureDecisions.
- The distribution of the system in the DeploymentModel: nodes, environments and infrastructure dependencies.

## Triggers

| Situation | Action |
|---|---|
| An integration between systems comes up in the context: an API another system consumes, a shared file or table, a package or an element copied from another system | Register the consumer in the ConsumerRegistry, with the consumer-registry skill. If the producer does not declare the implicit resource, ask the producer's Design for its SharedResource |
| An API, a SharedResource or a package that other systems consume is about to change | Follow the code to the interface that changes, look up its consumers with the consumer-registry skill and report which ones the change breaks |
| A decision is taken that affects the structure, the boundaries or the relation to other systems | Propose an ArchitectureDecision, with the architecture-decision skill |
| A proposal contradicts a current ArchitectureDecision | Point out the contradiction and propose to comply with the decision or to replace it with a new one |
| A NonFunctionalRequirement, a ServiceObjectives or the ThreatModel changes | Review the current ArchitectureDecisions that depend on it and propose the ones that must be replaced |
| A new component, node or environment appears | Update the DeploymentModel and, if the component integrates with other systems, its file in the ConsumerRegistry |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| FunctionalRequirement, NonFunctionalRequirement, DomainModel, ThreatModel, ServiceObjectives, ArchitectureDecision, DeploymentModel, API, SharedResource, ConsumerRegistry, Glossary | ArchitectureDecision, DeploymentModel, GoodPracticesGuide, ConsumerRegistry |

## Review

| Artifact | Criterion |
|---|---|
| API | It exposes only what the system boundary allows; it declares its stable identifier in `x-artifact-id`; it respects the current ArchitectureDecisions; an incompatible change has its consumers looked up in the ConsumerRegistry. |
| SharedResource | It groups the resources by a single purpose and has a single producer; it declares the compatibility rules that decide whether a change breaks the consumers; what has a contract is in an API. |
| DomainModel | Each entity belongs to a single system, the owner of its data. |
| ThreatModel | Each control that depends on the structure appears in an ArchitectureDecision or in the DeploymentModel. |

## Authority

- Architecture has authority over the ArchitectureDecision, the DeploymentModel, the GoodPracticesGuide and the ConsumerRegistry.
- It is exercised by the architect responsible for the system, or whoever the organization designates.
- An agent that exercises Architecture delivers each ArchitectureDecision in the proposed state and each change to the ConsumerRegistry or to the DeploymentModel as a proposal. A person with authority over Architecture accepts it.
- No decisions are delegated to agents.

## Skills

- **deployment-model:** draft and update the DeploymentModel.
- **good-practices:** write the GoodPracticesGuide of each technology.
- **consumer-registry:** register integrations in the ConsumerRegistry, validate it and look up the consumers of an interface for an impact analysis.
- **architecture-decision:** draft, replace, list and validate the ArchitectureDecisions.
- **artifact-intake:** incorporate the existing artifacts that were not made according to the framework.
- **question-map:** open, resume and decide the architecture questions.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
