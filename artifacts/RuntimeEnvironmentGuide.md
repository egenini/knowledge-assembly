# RuntimeEnvironmentGuide

## Sheet

| Attribute | Value |
|---|---|
| **General type** | HowToGuide |
| **Composition** | Simple |
| **Need** | Accomplish a task |
| **Recipients** | Person and agent |
| **Providing role** | Deployment |
| **Requiring roles** | Construction |
| **Predominant text type** | Instructive |
| **Predominant text function** | Appellative |
| **Obligation** | Optional: creating the runtime environment takes steps that no script or file of the repository carries out |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | Markdown, a file `docs/runtime-environment.md` in the system's repository; infrastructure as code (Docker Compose, Terraform, Helm or another) when the procedure can be automated |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The RuntimeEnvironmentGuide sets how an environment where the system runs is created, local or remote: the infrastructure, the base software, such as the database, and the services it depends on. If services or other resources are used, a ConfigurationGuide complements it.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Environment** | Which environment the guide creates and how it corresponds to the DeploymentModel. | Descriptive | Informative | Text with a reference to the model | Mandatory |
| **Prerequisites** | The infrastructure, the accesses and the tools needed. | Descriptive | Informative | List | Mandatory |
| **Creation** | The steps to create the environment and its base software. | Instructive | Appellative | Step-by-step text; infrastructure as code | Mandatory |
| **Verification** | How to check that the environment is ready to receive the system. | Instructive | Appellative | Command with its expected result | Mandatory |
| **Removal** | The steps to remove the environment. | Instructive | Appellative | Step-by-step text; infrastructure as code | Conditional: the environment is temporary |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Environment** | DeploymentModel | Names the environment and the nodes of the DeploymentModel it creates. |
| **Prerequisites** | DeploymentModel | Whoever creates the environment has every access before the first step. |
| **Creation** | DeploymentModel; ConfigurationGuide | Someone who does not know the system creates the environment by following the steps, without asking, and the result matches the model. |
| **Verification** | DeploymentModel | A command confirms that each node and each dependency responds. |
| **Removal** | Creation block | Leaves no orphan resources. |

## Own rules

- **Infrastructure as code is the source.** When the environment is created with code, the guide invokes it and explains what the code does not say.
- **It matches the model.** What the guide creates matches the DeploymentModel; a difference is reported to Architecture.
- **Secrets stay out.** A step that needs a credential states where it is obtained.
- **An agent creates a production environment only with authorization.** It does so with the explicit authorization of a person with authority over Deployment.

## Example

```markdown
## Environment

Test environment: the nodes `app` and `db` of the DeploymentModel DM-01.

## Prerequisites

- Docker 27 or later on the test server.
- Access to the organization's image registry.

## Creation

1. `docker compose -f deploy/test.yml up -d`
2. `docker compose -f deploy/test.yml exec db psql -f /init/schema.sql`

## Verification

`curl -f http://localhost:8080/health` responds `ok`.
```

## References

- *The Twelve-Factor App*: <https://12factor.net/>
