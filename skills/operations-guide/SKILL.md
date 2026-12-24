---
name: operations-guide
description: Drafts, corrects and checks the procedures of the operations guide (OperationsGuide, runbook) - one procedure per situation, with its trigger (an alert of the monitoring catalog, a symptom or a periodic task), prerequisites, steps, escalation, verification, rollback and a real example. Use when an alert has no procedure or its procedure fell short, when a routine operations task (start, stop, backup, certificate renewal, cleanup) is not written down, when an incident analysis leaves the action of writing or fixing a procedure, or when the runbooks must be validated.
metadata:
  version: "1.1"
  derived-from: artifacts/OperationsGuide.md
---

# Operations guide

The OperationsGuide (runbook) gathers the procedures to operate the system. Each procedure solves one situation and is used on its own. Each one is a Markdown file with a YAML header in the folder `runbooks/` of the project, named `GO-NN-action.md`, with an id unique in the project.

## Authority

Whoever drafts acts in the Operations role; the operations-role skill says when Operations steps in and with what authority. You deliver every procedure and every correction as a proposal; a person with authority over Operations accepts it.
Following a procedure on a production environment needs the explicit authorization of that person.

## Draft a procedure

1. Gather the sources: the alert or symptom in the monitoring catalog (MonitoringCatalog), the deployment model (Despliegue), the configuration guide (ConfigurationGuide), the non-functional requirements (NonFunctionalRequirement) that set the thresholds, and what Construction and Deployment know of the components involved.
2. Check that it is a single situation. Two situations are two procedures.
3. Take the next free id GO-NN of the project (look at the files in `runbooks/`) and create `runbooks/GO-NN-action.md`.
4. Write the blocks in order, meeting their acceptance criteria. Each step has its command or screen and its expected result; mark as parameters the values that change on each run.
5. Check that no secret appears: a step that needs a credential says where to get it.
6. Link both ways: the alert of the MonitoringCatalog names the procedure, and the procedure names the alert.
7. Apply `references/writing-rules.md`.
8. Deliver it as a proposal, with the sources used and the gaps. When you could run the steps on a non-production environment, include the results as the Example.

## Correct a procedure

When an incident shows that a procedure was missing or fell short, the incident analysis (IncidentAnalysis) leaves the action. Fix the steps that failed, add what was missing and replace the Example with the run that showed it. A procedure that runs often becomes a script that the guide invokes.

## Structure

| Block | Acceptance criterion | Required |
|---|---|---|
| Title (`title`) | Someone looking for what to do in a situation finds the procedure by its title. | Yes |
| Trigger (`trigger` and section) | Names the alert by its id in the MonitoringCatalog, the observable symptom or the periodicity of the task. | Yes |
| Prerequisites | Whoever runs it has every access, permission and tool before the first step. | Yes |
| Risk and authorization | Whoever authorizes knows what is lost, what is interrupted and for how long, and whoever runs it knows from whom to get the authorization and before which step. | When it interrupts the service, loses data or needs authorization |
| Procedure | Each step is an action with its command or screen and its expected result; someone who does not know the system runs it without asking. | Yes |
| Escalation decision | Each combination of conditions has whom to escalate to, with their channel and their hours. | When escalation depends on conditions |
| Escalation process | Each actor knows what they receive, what they do and to whom they hand over. | When several actors take part |
| Verification | States what to observe and what value confirms the situation is solved. | Yes |
| Rollback | Returns the system to its state before the procedure. | When the procedure changes the system |
| Example | Shows the commands with their values and results, without secrets. | When agents work with it |
| Related artifacts | Each reference uses the id of the artifact. | Optional |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The alert does not exist in the MonitoringCatalog | Write the procedure with the symptom as trigger and propose the alert to Operations. |
| A step needs a decision that depends on several conditions | Write it in the Escalation decision as a decision table. |
| The procedure cannot be tested outside production | Deliver it saying it was not run, and mark the steps that change the system. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `runbooks/` folder | Create it with the first procedure. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
