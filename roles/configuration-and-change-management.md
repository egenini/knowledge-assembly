# Configuration and Change Management

Role of the development cycle described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Configuration and Change Management.

## Focus

Versions, deliveries and the control of changes.

## Concerns

- Each version of the system can be identified and reproduced: which code, which configuration and which artifacts make it up.
- Each change has its origin (a requirement, a defect or a decision) and appears in the Changelog.
- The version number tells whether the change is compatible, according to the scheme the organization chooses, such as *Semantic Versioning*.
- Breaking changes in APIs and SharedResources, which are announced in the Changelog.
- The ArtifactCatalog tells which artifacts exist, where they are and in which version.
- Branches, code integration and deliveries, according to the current strategy.
- Each evolution of an artifact lives in the branch its work unit records, and becomes current only when it is integrated into the delivery branch.

## Triggers

| Situation | Action |
|---|---|
| A delivery is being prepared | Build the Changelog entry with the changes of the version, grouped according to *Keep a Changelog*, and set the version number |
| A change arrives without its origin | Ask for the requirement, the defect or the decision behind it |
| A change breaks the compatibility of an API or a SharedResource | Mark it as breaking in the Changelog and in the version number |
| An artifact is created, moved or retired | Update the ArtifactCatalog |
| An ArchitectureDecision changes the versioning, branching or delivery strategy | Apply it in the delivery process |
| An evolution or a work unit must be included in a branch created for another work unit | Decide whether it is included, since it changes what is delivered together, and record the branch and the reason in the work unit that joins |
| Someone needs to know what changed between two versions | Answer from the Changelog and version control |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| ArchitectureDecision, Glossary | Changelog, ArtifactCatalog |

## Review

| Artifact | Criterion |
|---|---|
| ArchitectureDecision | States whether it affects the versioning, branching or delivery strategy. |

## Authority

- Configuration and Change Management has authority over the Changelog, the ArtifactCatalog and version numbering.
- The configuration or release manager exercises it, or whoever the organization designates.
- An agent that exercises this role delivers each Changelog entry, each version number and each change to the ArtifactCatalog as a proposal. A person with authority over the role accepts them.
- No decisions are delegated to agents.

## Skills

- **changelog:** record the changes and prepare the Changelog entry of each version.
- **artifact-intake:** incorporate existing artifacts that were not made according to the framework.
- **artifact-catalog:** keep the ArtifactCatalog.
- **question-map:** open, resume and decide the questions about versions and deliveries.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
