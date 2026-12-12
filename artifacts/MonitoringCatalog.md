# MonitoringCatalog

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Operations |
| **Requiring roles** | Operations |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: the system is in production |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | Markdown, a file `docs/monitoring-catalog.md` in the repository of the system, with a table of metrics, one of logs and one of alerts; the alert rules as code when the monitoring tool supports it |
| **Structure** | Defined by the sheet |
| **Origin** | Written; the alert rules can be generated from the configuration of the monitoring tool |

## Description

The MonitoringCatalog describes what is observed of the system: the metrics, the logs and the alerts, with their meaning and their thresholds. Each alert refers to the procedure of the OperationsGuide that handles it, and each ServiceObjectives has the metrics that measure it.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Metrics** | Each metric with its name, its meaning, its unit, its origin and the objective it measures. | Descriptive | Informative | Table | Mandatory |
| **Logs** | The logs that the system emits, their main fields and where they are queried. | Descriptive | Informative | Table | Mandatory |
| **Alerts** | Each alert with its identifier ALR-NN, its condition, its threshold, its severity, whom it notifies and its procedure in the OperationsGuide. | Descriptive | Informative | Table | Mandatory |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Metrics** | NonFunctionalRequirement; DeploymentModel | Each ServiceObjectives and each NonFunctionalRequirement with an observable measure has its metric, with its unit and its origin. |
| **Logs** | DeploymentModel; ConfigurationGuide | Whoever investigates a failure knows where to look without asking. |
| **Alerts** | NonFunctionalRequirement; OperationsGuide | Each alert has a condition, a threshold, a severity and a procedure; no alert notifies about something that requires no action. |

## Own rules

- **Each alert asks for an action.** An alert with no possible action is noise: it is removed or becomes a metric to look up.
- **Each alert has its procedure.** And each procedure that responds to an alert names it.
- **What a service objective measures is observed.** Each ServiceObjectives has its metrics in the catalog.

## Example

```markdown
## Metrics

| Metric | Meaning | Unit | Origin | Measures |
|---|---|---|---|---|
| delivery_notes_latency_p95 | 95th percentile of the response time of API-03 | ms | delivery-notes-api | RNF-007, OS-03 |

## Alerts

| Id | Condition | Threshold | Severity | Notifies | Procedure |
|---|---|---|---|---|---|
| ALR-12 | Use of the /data disk | > 85 % for 10 min | Warning | Operations on-call | GO-07 |
```

## References

- Betsy Beyer et al. (eds.), *Site Reliability Engineering*, Google, 2016, chapter 6, *Monitoring Distributed Systems*: <https://sre.google/books/>
