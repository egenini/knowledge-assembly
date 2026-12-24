# OperationsGuide

## Sheet

| Attribute | Value |
|---|---|
| **General type** | HowToGuide |
| **Composition** | Simple |
| **Need** | Accomplish a task |
| **Recipients** | Person and agent |
| **Providing role** | Operations |
| **Requiring roles** | Operations |
| **Predominant text type** | Instructive |
| **Predominant text function** | Appellative |
| **Obligation** | Conditional: the system is in production |
| **Scope** | System |
| **Life cycle** | Accumulative |
| **Medium** | Markdown with a YAML header, one file per procedure in the folder `runbooks/` of the project, named `GO-NN-action.md`; inside, step-by-step text, an activity diagram with conditions or an executable script |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The OperationsGuide, known as a *runbook*, gathers the procedures to operate the system: start it and stop it, respond to each alert, recover it from a failure and perform the periodic tasks, such as cleaning logs and temporary files, renewing SSL certificates and making backups. Each procedure is a unit used on its own, and each one is made of the following blocks.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Title** | The action the procedure solves, expressed as a question or as a short description. | Instructive | Appellative | Title text | Mandatory |
| **Trigger** | The situation that leads to using the procedure: the alert of the MonitoringCatalog, the symptom or the periodic task. | Descriptive | Informative | Text with a reference to the MonitoringCatalog | Mandatory |
| **Prerequisites** | Accesses, permissions and tools needed, with their version, and the state the environment must be in, such as the free space. | Descriptive | Informative | List | Mandatory |
| **Risk and authorization** | What the procedure interrupts or loses, how long it takes and who authorizes it. | Descriptive | Informative | Text or table | Conditional: the procedure interrupts the service, loses data or needs authorization |
| **Procedure** | The steps to solve the situation. | Instructive | Appellative | Step-by-step text; activity diagram or BPMN with conditions, loops or several actors | Mandatory |
| **Escalation decision** | To whom the situation is escalated according to its conditions, and how to reach them. | Descriptive | Declarative | DMN decision table; text with few conditions | Conditional: escalation depends on conditions |
| **Escalation process** | How the situation moves between the actors that take part. | Narrative | Informative | BPMN | Conditional: several actors take part |
| **Verification** | How to check that the procedure solved the situation. | Instructive | Appellative | Step-by-step text; executable script | Mandatory |
| **Rollback** | The steps to undo the procedure. | Instructive | Appellative | Step-by-step text; executable script | Conditional: the procedure changes the system |
| **Example** | A real case of applying the procedure, with its concrete values. | That of the procedure | Informative | Text with the commands and their results | Conditional: agents work with it |
| **Related artifacts** | References to the ConfigurationGuide, the MonitoringCatalog, the IncidentLog and the procedures to use instead of this one or after it. | Descriptive | Informative | List of links | Optional |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Title** | Trigger block | Someone looking for what to do in a situation finds the procedure by its title. |
| **Trigger** | MonitoringCatalog | Names the alert by its identifier in the MonitoringCatalog, the observable symptom or the periodicity of the task. |
| **Prerequisites** | DeploymentModel; ConfigurationGuide | Whoever runs it has every access, permission and tool before the first step. |
| **Risk and authorization** | ServiceObjectives; real executions of the procedure; conversation with the organization | Whoever authorizes knows what is lost, what is interrupted and for how long, and whoever runs it knows from whom to get the authorization and before which step. |
| **Procedure** | DeploymentModel; ConfigurationGuide; conversation with Construction and Deployment | Each step is an action with its command or its screen and its expected result; someone who does not know the system runs it without asking. |
| **Escalation decision** | NonFunctionalRequirement; conversation with the organization | Each combination of conditions has someone to escalate to, with their channel and their hours. |
| **Escalation process** | Conversation with the organization | Each actor knows what they receive, what they do and to whom they hand over. |
| **Verification** | MonitoringCatalog; NonFunctionalRequirement | States what to observe and which value confirms that the situation is solved. |
| **Rollback** | Procedure block | Returns the system to its state before the procedure. |
| **Example** | Real executions of the procedure | Shows the commands with their values and their results, without secrets. |
| **Related artifacts** | ConfigurationGuide; MonitoringCatalog | Each reference uses the identifier of the artifact. |

## Own rules

- **One procedure per situation.** Each procedure lives in its own file inside `runbooks/`, named `GO-NN-action.md`. The identifier is unique in the project.
- **Each alert has its procedure.** Each alert of the MonitoringCatalog names its procedure, and each procedure that responds to an alert names the alert.
- **Secrets stay out.** A step that needs a credential states where it is obtained.
- **The commands are copied and run as they are.** The values that change in each execution are marked as parameters.
- **The procedure is corrected with each use that fell short.** When an incident shows that a procedure was missing or fell short, the IncidentAnalysis records the action to write it or correct it.
- **What repeats is automated.** A procedure that runs often moves to a script, and the guide invokes it.
- **An agent acts on production only with authorization.** An agent that follows a procedure on a production environment does so with the explicit authorization of a person with authority over Operations.

## Example

```markdown
---
id: GO-07
title: The data disk of the application server exceeds 85 %
trigger: ALR-12
---

## Trigger

Alert ALR-12 of the MonitoringCatalog: usage of the disk /data above 85 % for 10 minutes.

## Prerequisites

- SSH access to the application server with the operations user.
- Write permission on /data/logs.

## Procedure

1. See the usage per folder: `du -sh /data/* | sort -h`. Expected result: /data/logs is the largest folder.
2. Compress the logs older than 7 days: `find /data/logs -name '*.log' -mtime +7 -exec gzip {} \;`.
3. Delete the compressed logs older than 30 days: `find /data/logs -name '*.gz' -mtime +30 -delete`.

## Escalation decision

| Usage after step 3 | Escalate to |
|---|---|
| Below 85 % | No one |
| 85 % or more | Platform owner |

## Verification

`df -h /data` shows a usage below 85 %, and the alert ALR-12 closes by itself within 10 minutes.

## Example

On 2026-11-03, `du` showed /data/logs with 41 GB; after step 3, `df -h /data` showed a usage of 62 %.

## Related artifacts

- MonitoringCatalog: ALR-12.
- ConfigurationGuide: GC-02, log retention.
```

## References

- Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (eds.), *Site Reliability Engineering*, Google, 2016: <https://sre.google/books/>
- Axelos, *ITIL 4*.
