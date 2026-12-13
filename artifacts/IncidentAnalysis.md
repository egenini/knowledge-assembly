# IncidentAnalysis

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Explanation |
| **Composition** | Simple |
| **Need** | Understand |
| **Recipients** | Person and agent |
| **Providing role** | Operations |
| **Requiring roles** | Analysis |
| **Predominant text type** | Argumentative |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: incidents with significant impact |
| **Scope** | Event |
| **Life cycle** | By states: in analysis, closed. Its actions return to Analysis as requirements. |
| **Medium** | Markdown with a YAML header, one file per analysis in the `incidents/` folder of the project, named `AI-NNN-title.md`, next to the IncidentLog it analyzes |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The IncidentAnalysis, known as a *postmortem*, explains why an incident happened and what changes to prevent it, with the blameless approach of *Site Reliability Engineering*. Its actions return to the roles that provide the affected artifacts: to Analysis as requirements, to Operations as procedures and alerts, and to the other roles as improvements to their artifacts.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Summary** | What happened, its impact and its cause, in one paragraph. | Expository | Informative | Text | Mandatory |
| **Timeline** | The facts of the incident, taken from the IncidentLog. | Narrative | Informative | Timeline | Mandatory |
| **Causes** | The chain of causes that led to the incident and the conditions that allowed it. | Argumentative | Informative | Text; five whys; cause diagram | Mandatory |
| **What worked and what did not** | What helped to detect and resolve it, and what hindered it. | Expository | Informative | List | Mandatory |
| **Actions** | Each action with the artifact or system it changes, the role that performs it and its status. | Descriptive | Appellative | Table | Mandatory |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Summary** | IncidentLog | Someone who was not in the incident understands what happened, its impact and its cause. |
| **Timeline** | IncidentLog | Matches the IncidentLog. |
| **Causes** | IncidentLog; DeploymentModel; OperationsGuide | Each cause rests on a fact of the timeline, and the chain reaches conditions that can change; no cause is a person. |
| **What worked and what did not** | Conversation with the participants | Each point names a concrete fact. |
| **Actions** | Causes block | Each cause has at least one action, and each action names its artifact or system, its role and its status. |

## Own rules

- **Blameless.** The analysis looks for conditions to change, not for people to point at.
- **Each action reaches its role.** The actions that change the behavior of the system go to Analysis as requirements; those about procedures and alerts, to Operations; those about other artifacts, to the role that provides them.
- **It closes when its actions have an owner.** The analysis moves to closed when each action has a role and a status.
- **The status is written in English.** The `status` field of the header takes `in-analysis` or `closed`, in every language of the project, so tools read it the same way.

## Example

```markdown
---
id: AI-012
title: Analysis of INC-031, errors in the delivery note lookup
incident: INC-031
status: closed
---

## Summary

For 38 minutes the delivery notes API responded with errors because the /data disk filled up with unrotated logs.

## Timeline

- 2026-11-03 09:12 ALR-05 fires: error rate of API-03 greater than 5 % (INC-031).
- 09:20 The /data disk is at 100 %; GO-07 is applied.
- 09:50 The error rate returns to 0 %.
- 09:55 ALR-05 is closed.

## Causes

1. The disk filled up with logs (timeline, 09:20).
2. Log rotation was not configured on the app node.
3. The RuntimeEnvironmentGuide did not include the rotation.

## What worked and what did not

- Worked: ALR-05 detected the errors 8 minutes after they started, before any customer reported them.
- Worked: GO-07 had the steps to free space in /data, and applying it took 30 minutes.
- Did not work: no alert warned that the disk was filling up; the problem showed only when the API was already failing.
- Did not work: the RuntimeEnvironmentGuide did not mention log rotation, so the app node was installed without it.

## Actions

| Action | Changes | Role | Status |
|---|---|---|---|
| Configure log rotation | RuntimeEnvironmentGuide | Deployment | Done |
| Alert at 85 % of the disk | MonitoringCatalog, ALR-12 | Operations | Done |
```

## References

- Betsy Beyer et al. (eds.), *Site Reliability Engineering*, Google, 2016, chapter 15, *Postmortem Culture: Learning from Failure*.
