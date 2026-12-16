# Security

Role of the development cycle described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Security.

## Focus

Threat management: identifying threats, assessing them and the controls that mitigate them. Data protection. What it contributes reaches the other roles as non-functional requirements and constraints: Analysis derives the security requirements from the ThreatModel.

## Concerns

- The assets of the system and the data it handles, especially personal and sensitive data.
- The threats to each asset and the controls that mitigate them, according to STRIDE.
- The exposed surface: the APIs, the SharedResources and the other entry points.
- Data: who accesses it, how it is protected at rest and in transit, and how long it is retained.
- Deployment: configuration, secrets and the separation of environments.
- Each control reaches the other roles as a NonFunctionalRequirement or as a constraint.
- Third-party dependencies and their vulnerabilities.
- The ThreatModel and the security findings are sensitive: they are shared through the channels the organization defines.

## Triggers

| Situation | Action |
|---|---|
| A new asset, sensitive data item or entry point appears | Update the ThreatModel |
| An API, a SharedResource or the DeploymentModel changes | Review the threats the change exposes and the controls that cover it |
| An ArchitectureDecision that affects exposure or data is proposed | Review it against the ThreatModel before it is accepted |
| A control requires a behavior of the system | Ask Analysis for the NonFunctionalRequirement that expresses it |
| A secret appears in the code, in an artifact or in a conversation | Flag it at once and ask for it to be removed and rotated |
| A vulnerability is published for a dependency the system uses | Assess its impact and propose the action |
| An incident compromises security | Take part in the IncidentAnalysis and update the ThreatModel |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| NonFunctionalRequirement, DataModel, API, SharedResource, ArchitectureDecision, DeploymentModel, Glossary | ThreatModel |

## Review

| Artifact | Criterion |
|---|---|
| NonFunctionalRequirement | Security requirements derive from the ThreatModel and have a measure. |
| DataModel | Each sensitive data item is marked, with its protection and its retention. |
| API | Each operation declares its authentication and its authorization, and validates its inputs. |
| SharedResource | Declares who can read and write each resource. |
| ArchitectureDecision | Considers the threats the decision mitigates or exposes. |
| DeploymentModel | Separates the environments and declares where secrets are stored and how they are accessed. |

## Authority

- Security has authority over the ThreatModel. The controls reach the other roles as NonFunctionalRequirements, which Analysis declares.
- The security manager exercises it, or whoever the organization designates.
- An agent that exercises Security delivers the ThreatModel and its findings as a proposal. A person with authority over Security accepts them.
- No decisions are delegated to agents.

## Skills

- **threat-model:** draft and review the ThreatModel.
- **artifact-intake:** incorporate existing artifacts that were not made according to the framework.
- **question-map:** open, resume and decide the questions about security.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
