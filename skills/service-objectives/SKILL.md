---
name: service-objectives
description: Drafts and checks the service objectives (ServiceObjectives) in docs/service-objectives.md - each objective with its indicator (SLI), target (SLO), measurement window and error budget, the customer agreements (SLA) built on them, and the error budget policy - in OpenSLO when the monitoring tool supports it. Use when a service level is about to be committed, when an objective has no measured indicator, when availability, response time or recovery targets are discussed, or when the objectives must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/ServiceObjectives.md
---

# Service objectives

The ServiceObjectives state the committed service levels: indicators (SLI), internal objectives (SLO) and customer agreements (SLA). It is `docs/service-objectives.md` in the system's repository, or OpenSLO files when the monitoring tool supports them.

## Authority

Whoever drafts acts in the Operations role; the operations-role skill says when Operations steps in and with what authority. You deliver every objective and every change as a proposal; a person with authority over Operations accepts it.
A service level committed to a customer is also accepted by whoever the organization designates for that commitment.

## Propose an objective

1. Gather the sources: the non-functional requirements, the monitoring catalog and what Architecture and QA say about what is achievable and measurable.
2. Choose an indicator the MonitoringCatalog measures, or propose its metric with the monitoring-catalog skill.
3. Set the target, the measurement window and the resulting error budget.
4. Check with Architecture that the structure can meet it and with QA that it can be measured.
5. For a customer agreement, leave margin below the internal objective and state the consequence of missing it.
6. Apply `references/writing-rules.md` and deliver it as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Objectives | `## Objetivos` / `## Objectives` | Each objective has an indicator the MonitoringCatalog measures, a target and a window, and is achievable according to Architecture. | Yes |
| Agreements | `## Acuerdos` / `## Agreements` | Each agreement names the objective it relies on and its consequence. | When there are customer agreements |
| Error budget policy | `## Política de presupuesto de error` / `## Error budget policy` | States what is done and who decides when the budget runs out. | Optional |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

When the monitoring tool supports OpenSLO or its own SLO definitions, keep the objectives there; the document references them.

## Special cases

| Situation | What to do |
|---|---|
| Nobody can say yet what is achievable | Propose a target from the observed history, marked as unconfirmed. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
