# ConfigurationGuide

## Sheet

| Attribute | Value |
|---|---|
| **General type** | HowToGuide |
| **Composition** | Simple |
| **Need** | Accomplish a task; look up |
| **Recipients** | Person and agent |
| **Providing role** | Construction, for the parameters each component defines; Deployment, for the values of each environment |
| **Requiring roles** | Deployment, Operations |
| **Predominant text type** | Instructive |
| **Predominant text function** | Appellative |
| **Obligation** | Conditional: the system requires configuration |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | Markdown, a file `docs/configuration.md` in the system's repository, with a table of parameters; commented configuration file |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The ConfigurationGuide sets the parameters that configure the system and the steps to configure it: what each parameter means, which values it accepts, which value it has in each environment or where it is obtained, and whether it can change in operation. Construction declares the parameters each component defines; Deployment, the values of each environment.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Parameters** | Each parameter with its name, its meaning, its type, its valid values, its default value, the component that defines it and whether it can change in operation, with its effect. | Descriptive | Informative | Table | Mandatory |
| **Values per environment** | The value of each parameter in each environment, or where it is obtained. | Descriptive | Informative | Table | Mandatory |
| **Configuration steps** | How the configuration is applied and how a value is changed. | Instructive | Appellative | Step-by-step text | Mandatory |
| **Verification** | How to check that the system took the configuration. | Instructive | Appellative | Command with its expected result | Mandatory |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Parameters** | ImplementationSpecification; DeploymentModel | Each parameter the code reads is listed, with its meaning, its type and its valid values. |
| **Values per environment** | DeploymentModel; Changelog | Each parameter has its value or its source in each environment, and no secret appears in the guide. |
| **Configuration steps** | DeploymentModel | Whoever deploys applies or changes a value by following the steps. |
| **Verification** | Parameters block | A command confirms the value the system took. |

## Own rules

- **Secrets stay out.** A secret appears by its name and by the place it is obtained from, such as a secrets vault.
- **Configuration outside the code.** What changes between environments is read from the configuration, according to *The Twelve-Factor App*.
- **Each new parameter enters the guide with the change that adds it.** The Changelog of the version announces it.
- **Two owners, one guide.** Construction keeps the Parameters table; Deployment, the Values per environment table.

## Example

```markdown
## Parameters

| Parameter | Meaning | Type | Values | Default | Component | Changes in operation |
|---|---|---|---|---|---|---|
| `DELIVERY_NOTES_MAX_RPS` | Requests per second the delivery note API accepts | Integer | 1 to 500 | 50 | Delivery note service | Yes: when it is lowered, the excess receives 429 |
| `DB_PASSWORD` | Password of the delivery note database | Secret | — | — | Delivery note service | No |

## Values per environment

| Parameter | Test | Production |
|---|---|---|
| `DELIVERY_NOTES_MAX_RPS` | 20 | 50 |
| `DB_PASSWORD` | Vault, `test/delivery-notes/db` | Vault, `prod/delivery-notes/db` |
```

## References

- *The Twelve-Factor App*, III. Config: <https://12factor.net/config>
