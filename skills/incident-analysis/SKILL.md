---
name: incident-analysis
description: Writes the blameless incident analysis (IncidentAnalysis, postmortem) of an incident with significant impact - summary, timeline taken from the incident log, the chain of causes down to conditions that can change, what worked and what did not, and actions each with the artifact or system it changes, its role and status - and routes each action to its role. Use after a significant incident is resolved, when an incident log is marked for analysis, or when the actions of an analysis must be followed up.
metadata:
  version: "1.1"
  derived-from: artifacts/IncidentAnalysis.md
---

# Incident analysis

The IncidentAnalysis (postmortem) explains why an incident happened and what changes to prevent it, with the blameless approach of Site Reliability Engineering. Each analysis is a Markdown file with a YAML header in the folder `incidents/`, named `AI-NNN-title.md`, next to the record it analyzes.

## Authority

Whoever drafts acts in the Operations role; the operations-role skill says when Operations steps in and with what authority. You deliver the analysis and its actions as a proposal; a person with authority over Operations accepts it.

## Write the analysis

1. Open the analysis as `incidents/AI-NNN-title.md` with `id`, `title`, `incident` (the INC-NNN it analyzes) and `status: in-analysis`.
2. Gather the sources: the incident record (IncidentLog), the deployment model, the runbook procedures used and what the participants say.
3. Copy the timeline from the record and write the summary: what happened, its impact and its cause.
4. Build the chain of causes, each one backed by a fact of the timeline, down to conditions that can change (five whys or a cause diagram). No cause is a person.
5. List what helped and what hindered detection and resolution.
6. Give each cause at least one action, naming the artifact or system it changes and the role that does it: behavior of the system to Analysis as requirements, procedures and alerts to Operations, other artifacts to the role that provides them.
7. Close the analysis when every action has a role and a status: set its `status` to `closed` and the record to `analyzed`.
8. Apply `references/writing-rules.md` and deliver it as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `incident`, `status` (`in-analysis`, `closed`, in English in every language) | The incident exists in the IncidentLog. | Yes |
| Summary | `## Resumen` / `## Summary` | Someone who was not there understands what happened, its impact and its cause. | Yes |
| Timeline | `## Línea de tiempo` / `## Timeline` | Matches the IncidentLog. | Yes |
| Causes | `## Causas` / `## Causes` | Each cause rests on a fact of the timeline, the chain reaches conditions that can change, and no cause is a person. | Yes |
| What worked and what did not | `## Lo que funcionó y lo que no` / `## What worked and what did not` | Each point names a concrete fact. | Yes |
| Actions | `## Acciones` / `## Actions` | Each cause has at least one action, and each action names its artifact or system, its role and its status. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A cause points at a person's mistake | Look for the condition that let the mistake happen and turn it into the cause. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
