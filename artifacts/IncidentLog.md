# IncidentLog

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Record |
| **Composition** | Simple |
| **Need** | Know what happened |
| **Recipients** | Person and agent |
| **Providing role** | Operations |
| **Requiring roles** | Analysis |
| **Predominant text type** | Narrative |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: the system is in production |
| **Scope** | Event |
| **Life cycle** | By states: open, resolved, analyzed. |
| **Medium** | Markdown with a YAML header, one file per incident in the project's `incidents/` folder, named `INC-NNN-title.md`; or the organization's incident management tool, with the same identifier |
| **Structure** | Defined by the sheet |
| **Origin** | Written during the incident |

## Description

The IncidentLog tells each incident in order: how it was detected, its impact, what was done and how it was resolved. It is written while the incident happens and feeds the IncidentAnalysis when the impact is significant.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier INC-NNN, title, severity and status. | Descriptive | Informative | Header | Mandatory |
| **Detection** | When and how it was detected: the alert, the complaint or the observation. | Narrative | Informative | Text with a reference to the MonitoringCatalog | Mandatory |
| **Impact** | Who was affected, what they could not do and for how long. | Descriptive | Informative | Text | Mandatory |
| **Timeline** | What was observed and done, in order, with its time. | Narrative | Informative | Dated entries | Mandatory |
| **Resolution** | What resolved the incident and when. | Narrative | Informative | Text | Conditional: the incident is resolved |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | MonitoringCatalog | The severity follows the organization's scale. |
| **Detection** | MonitoringCatalog | Names the alert by its identifier, or who reported it and when. |
| **Impact** | ServiceObjectives | States who was affected, what they could not do and how long it lasted; states whether it consumed error budget. |
| **Timeline** | Conversation during the incident; OperationsGuide | Each entry has its time and a single fact, and names the procedure used. |
| **Resolution** | Timeline | States which action resolved the incident and how it was verified. |

## Own rules

- **It is written while it happens.** The timeline is filled in during the incident, not from memory.
- **Facts, not blame.** Each entry tells what happened and what was done, without judging people.
- **Sensitive data stays out.** Whatever identifies customers or exposes secrets is not copied into the record.
- **The status is written in English.** The `status` field of the header takes `open`, `resolved` or `analyzed`, in every language of the project, so tools read it the same way.

## Example

```markdown
---
id: INC-031
title: The delivery note query responds with errors
severity: High
status: resolved
---

## Detection

2026-11-03 09:12, alert ALR-05 (error rate of API-03 greater than 5 %).

## Impact

The customers' logistics systems could not query delivery notes for 38 minutes; it consumed 95 % of the error budget of OS-04.

## Timeline

- 09:12 ALR-05 fires.
- 09:20 The /data disk is at 100 %; GO-07 is applied.
- 09:50 The error rate returns to 0 %.

## Resolution

Freeing space in /data with GO-07; ALR-05 was closed at 09:55.
```

## References

- Betsy Beyer et al. (eds.), *Site Reliability Engineering*, Google, 2016, ch. 14, *Managing Incidents*.
