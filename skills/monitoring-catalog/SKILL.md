---
name: monitoring-catalog
description: Keeps the monitoring catalog (MonitoringCatalog) in docs/monitoring-catalog.md - the metrics with meaning, unit, origin and the objective they measure, the logs and where to query them, and the alerts with id, condition, threshold, severity, who is notified and their runbook procedure - with alert rules as code when the monitoring tool allows it. Use when a service objective or a known failure has no metric or alert, when an alert has no procedure or fires without requiring action, when a new version changes what is observed, or when the catalog must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/MonitoringCatalog.md
---

# Monitoring catalog

The MonitoringCatalog describes what is observed of the system: metrics, logs and alerts, with their meaning and thresholds. It is `docs/monitoring-catalog.md` in the system's repository; when the monitoring tool keeps alert rules as code, that code is the source and the catalog references it.

## Authority

Whoever drafts acts in the Operations role; the operations-role skill says when Operations steps in and with what authority. You deliver every metric, log entry and alert as a proposal; a person with authority over Operations accepts it.

## Add or change an entry

1. Gather the sources: the service objectives (ServiceObjectives), the non-functional requirements with an observable measure, the deployment model, the configuration guide and the runbook procedures (OperationsGuide).
2. For each objective and each observable requirement, make sure a metric measures it, with its unit and origin.
3. Write each alert with its id ALR-NN, condition, threshold, severity, who is notified and its procedure. An alert that requires no action is noise: drop it or make it a metric to consult.
4. Link both ways with the OperationsGuide (operations-guide skill): the alert names its procedure and the procedure names the alert.
5. Apply `references/writing-rules.md` and deliver it as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Metrics | `## Métricas` / `## Metrics` | Each service objective and each non-functional requirement with an observable measure has its metric, with unit and origin. | Yes |
| Logs | `## Registros` / `## Logs` | Whoever investigates a failure knows where to look without asking. | Yes |
| Alerts | `## Alertas` / `## Alerts` | Each alert has condition, threshold, severity and procedure; no alert fires for something that requires no action. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

Use the project's monitoring tool (for example Prometheus alert rules, Grafana, Datadog monitors); installing or configuring one is the person's decision.

## Special cases

| Situation | What to do |
|---|---|
| An alert has no procedure yet | Propose the procedure with the operations-guide skill in the same delivery. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
