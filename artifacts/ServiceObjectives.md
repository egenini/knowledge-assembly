# ServiceObjectives

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up; know the limits |
| **Recipients** | Person and agent |
| **Providing role** | Operations |
| **Requiring roles** | Architecture, QA |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Binding |
| **Obligation** | Conditional: there are committed service levels |
| **Scope** | System |
| **Life cycle** | Accumulative. It changes through a new agreement. |
| **Medium** | Markdown, a file `docs/service-objectives.md` in the repository of the system, with one row per objective; in OpenSLO format when the monitoring tool supports it |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The ServiceObjectives set the committed service levels: the indicators (SLI), the internal objectives (SLO) and the agreements with customers (SLA), on availability, response time and recovery time. Architecture uses them to decide the structure, QA to measure them and Operations to observe them.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Objectives** | Each objective with its identifier OS-NN, its indicator, its target, its measurement window and its error budget. | Descriptive | Binding | Table | Mandatory |
| **Agreements** | The agreements with customers that rely on the objectives, with their consequence if they are not met. | Descriptive | Binding | Table | Conditional: there are agreements with customers |
| **Error budget policy** | What is done when the error budget runs out. | Descriptive | Appellative | List | Optional |

## Correspondence with formats

| Block | Markdown | OpenSLO |
|---|---|---|
| **Objectives** | Section `## Objectives` | `SLO` with its `SLI`, `objectives` and `timeWindow` |
| **Agreements** | Section `## Agreements` | Associated documentation |
| **Error budget policy** | Section `## Error budget policy` | `AlertPolicy` |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Objectives** | NonFunctionalRequirement; MonitoringCatalog; conversation with Architecture and QA | Each objective has an indicator that the MonitoringCatalog measures, a target and a window, and is achievable according to Architecture. |
| **Agreements** | Conversation with whoever the organization designates for the commitment | Each agreement names the objective it relies on and its consequence. |
| **Error budget policy** | Conversation with the organization | It states what is done and who decides when the budget runs out. |

## Own rules

- **An objective without a measured indicator is not an objective.** Each objective has its metric in the MonitoringCatalog.
- **The agreement is looser than the objective.** The SLA with the customer leaves margin over the internal SLO.
- **Committing a service level is a person's decision.** Operations proposes; an agreement with a customer is also accepted by whoever the organization designates.

## Example

```markdown
## Objectives

| Id | Indicator | Target | Window | Error budget |
|---|---|---|---|---|
| OS-03 | Queries to API-03 answered in less than 300 ms | 99% | 28 days | 1% |
| OS-04 | Availability of API-03 | 99.9% | 28 days | 40 min |

## Agreements

| Agreement | Relies on | Target | Consequence |
|---|---|---|---|
| Customer logistics SLA | OS-04 | 99.5% monthly | 5% credit |
```

## References

- Betsy Beyer et al. (eds.), *Site Reliability Engineering*, Google, 2016, chapter 4, *Service Level Objectives*.
- *OpenSLO*: <https://openslo.com/>
