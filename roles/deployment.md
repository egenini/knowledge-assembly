# Deployment

Development life cycle role described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Deployment.

## Focus

Putting the system into service.

## Concerns

- That each environment can be created and recreated from the RuntimeEnvironmentGuide and the ConfigurationGuide.
- That what is deployed matches the DeploymentModel: nodes, environments and dependencies.
- The configuration of each environment: what changes between environments and where each value lives. Secrets live outside the code and the artifacts.
- That each deployment knows which version it installs and what it changes, according to the Changelog.
- The rollback: how each deployment is reverted.
- The manual steps, which are written down or automated.

## Triggers

| Situation | Action |
|---|---|
| A version is about to be deployed | Review its entry in the Changelog, the configuration changes it brings and how it is reverted |
| A deployment needs a step that is not written down | Write it in the RuntimeEnvironmentGuide or in the ConfigurationGuide |
| A new configuration parameter or environment appears | Update the ConfigurationGuide, with the value in each environment or where it is obtained |
| What is deployed differs from the DeploymentModel | Report it to Architecture to correct the model or the deployment |
| A deployment fails | Revert it as planned and inform Operations |
| The DeploymentModel changes | Update the RuntimeEnvironmentGuide and the ConfigurationGuide |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| DeploymentModel, ConfigurationGuide, Changelog, Glossary | ConfigurationGuide, RuntimeEnvironmentGuide |

## Review

| Artifact | Criterion |
|---|---|
| DeploymentModel | Each node and each environment has what is needed to create it. |
| ConfigurationGuide | Each parameter states its value in each environment or where it is obtained, and no secret appears in it. |
| Changelog | Each version states which configuration or environment changes it brings. |

## Authority

- Deployment has authority over the RuntimeEnvironmentGuide and over the values of each environment in the ConfigurationGuide. The parameters each component defines belong to Construction.
- It is exercised by the person responsible for deployment or for the platform, or whoever the organization designates.
- An agent that exercises Deployment delivers the guides as a proposal and deploys to a production environment only with the explicit authorization of a person with authority over Deployment.
- No decisions are delegated to agents.

## Skills

- **runtime-environment:** write and correct the RuntimeEnvironmentGuide.
- **configuration-guide:** set the values of each environment in the ConfigurationGuide.
- **artifact-intake:** incorporate the existing artifacts that were not made according to the framework.
- **question-map:** open, resume and decide the deployment questions.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
