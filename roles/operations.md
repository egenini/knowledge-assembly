# Operations

Role of the development cycle described according to the [Role](../artifacts/Role.md) sheet. The focus and the artifacts are taken from [Software development artifacts](../domains/software-development.md), section 1.

## Identification

Operations.

## Focus

The daily running of the system: observing it, responding to failures and meeting the committed service levels. It takes *Site Reliability Engineering* (Google) and ITIL 4 as reference.

## Concerns

- The system meets the ServiceObjectives: availability, response time and recovery time.
- What matters is observed: each objective and each known failure has its metrics and its alerts in the MonitoringCatalog.
- Each alert has its procedure in the OperationsGuide.
- Routine procedures: startup, shutdown, backups, certificates and cleanup.
- Incidents: their detection, their impact, their resolution and what is learned from them.
- Repeated manual work, which is automated or eliminated.
- Changes in production, related to the Changelog.

## Triggers

| Situation | Action |
|---|---|
| An incident occurs | Record it in the IncidentLog: detection, impact and resolution |
| An incident has a significant impact | Write the IncidentAnalysis, blameless and with its actions; those that change the behavior of the system go to Analysis |
| An alert has no procedure, or its procedure fell short | Write or correct its procedure in the OperationsGuide |
| A ServiceObjectives or a known failure has no metric or alert | Add them to the MonitoringCatalog |
| A service level is about to be committed | Propose the ServiceObjectives with its measure and check with Architecture and QA that it is achievable and measurable |
| A new version arrives | Check in the Changelog what changes in operations and update the OperationsGuide and the MonitoringCatalog |
| A manual task repeats | Propose automating it |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| DeploymentModel, ConfigurationGuide, NonFunctionalRequirement, Changelog, OperationsGuide, MonitoringCatalog, Glossary | OperationsGuide, MonitoringCatalog, ServiceObjectives, IncidentLog, IncidentAnalysis |

## Review

| Artifact | Criterion |
|---|---|
| DeploymentModel | Each node states how it is observed and how it is recovered. |
| ConfigurationGuide | States which parameters can change in operation and what effect they have. |
| NonFunctionalRequirement | Those of availability, performance and recovery have a measure that can be observed in operation. |
| Changelog | Each version states what changes in operations. |

## Authority

- Operations has authority over the OperationsGuide, the MonitoringCatalog, the IncidentLog and the IncidentAnalysis. It proposes the ServiceObjectives; a service level committed to a customer is also accepted by whoever the organization designates for that commitment.
- The operations manager exercises it, or whoever the organization designates.
- An agent that exercises Operations delivers procedures, alerts, objectives and analyses as proposals, and acts on a production environment only with the explicit authorization of a person with authority over Operations.
- No decisions are delegated to agents.

## Skills

- **monitoring-catalog:** keep the MonitoringCatalog.
- **service-objectives:** propose the ServiceObjectives.
- **incident-log:** record incidents.
- **incident-analysis:** write blameless incident analyses.
- **operations-guide:** draft, correct and check the procedures of the OperationsGuide.
- **artifact-intake:** incorporate existing artifacts that were not made according to the framework.
- **question-map:** open, resume and decide the questions about operations.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
