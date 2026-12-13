---
name: incident-log
description: Records incidents in the incident log (IncidentLog) while they happen - one file per incident in incidents/INC-NNN-title.md, or in the organization's incident tool - with severity and status, detection (the alert or report), impact on users and error budget, a timestamped timeline of facts and actions, and the resolution. Use when an incident starts or is reported, while it is being handled, when it is resolved, or when the incident log must be checked.
metadata:
  version: "1.1"
  derived-from: artifacts/IncidentLog.md
---

# Incident log

The IncidentLog tells, in order, each incident: detection, impact, what was done and how it was resolved. Each incident is a Markdown file with a YAML header in the folder `incidents/` of the project, named `INC-NNN-title.md`, or lives in the organization's incident tool with the same id.

## Authority

Whoever drafts acts in the Operations role; the operations-role skill says when Operations steps in and with what authority. You deliver every record as a proposal; a person with authority over Operations accepts it.
Acting on production to resolve an incident needs the explicit authorization of that person.

## Record an incident

1. Open it as soon as it starts: next free id INC-NNN, title, severity (on the organization's scale) and `status: open`.
2. Write the detection: the alert by its id in the MonitoringCatalog, or who reported it and when.
3. Fill the timeline while it happens: one fact per entry, with its time, naming the runbook procedure used.
4. Write the impact: who was affected, what they could not do, for how long, and whether it consumed error budget.
5. When it is solved, write the resolution and how it was verified, and set `status: resolved`.
6. If the impact is significant, propose an incident analysis (incident-analysis skill).
7. Apply `references/writing-rules.md`.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `severity`, `status` (`open`, `resolved`, `analyzed`, in English in every language) | The severity follows the organization's scale. | Yes |
| Detection | `## Detección` / `## Detection` | Names the alert by its id, or who reported it and when. | Yes |
| Impact | `## Impacto` / `## Impact` | States who was affected, what they could not do and how long it lasted; says whether it consumed error budget. | Yes |
| Timeline | `## Línea de tiempo` / `## Timeline` | Each entry has its time and a single fact, and names the procedure used. | Yes |
| Resolution | `## Resolución` / `## Resolution` | States which action solved the incident and how it was verified. | When it is resolved |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The incident involves customer data or secrets | Do not copy them into the record; describe them without identifying anyone, and tell Security. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
