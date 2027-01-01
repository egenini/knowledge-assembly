# DevelopmentEnvironmentGuide

## Sheet

| Attribute | Value |
|---|---|
| **General type** | HowToGuide |
| **Composition** | Simple |
| **Need** | Accomplish a task |
| **Recipients** | Person and agent |
| **Providing role** | Construction |
| **Requiring roles** | Construction |
| **Predominant text type** | Instructive |
| **Predominant text function** | Appellative |
| **Obligation** | Optional: preparing the development environment takes steps that no script or file of the repository carries out |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | Markdown, a file `docs/development-environment.md` in the system's repository; executable script or development container definition (*Dev Container*) when the procedure can be automated |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The DevelopmentEnvironmentGuide sets how an environment to work on the system is prepared, local or remote: the tools, their versions, the code, the dependencies and the local services, up to building, testing and running. A person who joins the project follows it, and so does an agent that works in a new environment.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Prerequisites** | The tools, with their versions, and the accesses needed. | Descriptive | Informative | Table | Mandatory |
| **Preparation** | The steps to get the code, install the dependencies and start the local services. | Instructive | Appellative | Step-by-step text; executable script | Mandatory |
| **Usual commands** | How to build, test, run and check the style of the code. | Instructive | Appellative | Table of task and command | Mandatory |
| **Verification** | How to check that the environment is ready. | Instructive | Appellative | Command with its expected result | Mandatory |
| **Frequent problems** | The usual errors when preparing the environment and their solution. | Descriptive | Appellative | Table of symptom and solution | Optional |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Prerequisites** | GoodPracticesGuide; ArchitectureDecision | Each tool has its version, and whoever starts has every access before the first step. |
| **Preparation** | RuntimeEnvironmentGuide; ImplementationSpecification | Someone who does not know the project gets the environment ready by following the steps, without asking. |
| **Usual commands** | ImplementationSpecification | The commands are copied and run as they are. |
| **Verification** | TestExecutionGuide | A command confirms that the environment builds and passes the tests. |
| **Frequent problems** | Conversation with Construction | Each symptom has a solution that can be applied. |

## Own rules

- **What can be automated is automated.** A script or a development container replaces the manual steps, and the guide invokes it.
- **Explicit versions.** Each tool and each dependency declares its version.
- **Secrets stay out.** A step that needs a credential states where it is obtained.
- **It is corrected with each new environment.** Whoever prepares an environment and finds a step that is missing or fails corrects it in the guide.

## Example

```markdown
## Prerequisites

| Tool | Version |
|---|---|
| Node.js | 22 LTS |
| Docker | 27 or later |

## Preparation

1. `git clone git@git.example.com:sales/delivery-notes.git && cd delivery-notes`
2. `npm ci`
3. `docker compose up -d db` starts the local database with test data.

## Usual commands

| Task | Command |
|---|---|
| Test | `npm test` |
| Run | `npm run dev` |

## Verification

`npm test` finishes without errors.
```

## References

- *Development Container Specification*: <https://containers.dev/>
