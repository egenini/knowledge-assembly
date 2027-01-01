# NonFunctionalRequirement

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up; know the limits |
| **Recipients** | Person and agent |
| **Providing role** | Analysis |
| **Requiring roles** | Architecture, QA, Security, Operations |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Declarative |
| **Obligation** | Optional: a quality condition has to be met and measured |
| **Scope** | System |
| **Life cycle** | Accumulative. Each requirement goes through the states proposed, accepted, superseded and discarded. |
| **Medium** | Markdown with a YAML header, one file per requirement in the project's `requirements/` folder, named `RNF-NNN-title.md`. When the organization uses a requirements or modeling tool, the requirement lives in it with the same identifier |
| **Structure** | Defined by the sheet |
| **Origin** | Written; security requirements are derived from the ThreatModel |

## Description

The NonFunctionalRequirement states one quality condition the system meets: how fast, how available, how secure, how easy to maintain. It is expressed as a scenario with a measure and a threshold, so that Architecture uses it to decide the structure, QA measures it, Security checks the controls and Operations observes it in production.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier RNF-NNN and a title that names the condition. | Descriptive | Informative | Statement | Mandatory |
| **Characteristic** | The quality characteristic it belongs to. | Descriptive | Informative | ISO/IEC 25010 classification | Mandatory |
| **Scenario** | The stimulus, its source, the environment, the affected part of the system and the expected response. | Descriptive | Declarative | Quality attribute scenario, in a table | Mandatory |
| **Measure** | How the response is measured, the threshold it meets and where it is observed. | Descriptive | Declarative | Table | Mandatory |
| **Origin** | Where it comes from: whoever asked for it, a norm, a service agreement or a threat of the ThreatModel. | Descriptive | Informative | Text with references by identifier | Mandatory |
| **Relations** | The related functional requirements, ArchitectureDecision and ServiceObjectives. | Descriptive | Informative | List of references by identifier | Optional |

## Correspondence with formats

| Block | Markdown with a YAML header |
|---|---|
| **Identification** | Fields `id` and `title`; the identifier is also the start of the file name |
| **Status** | Field `status`: `proposed`, `accepted`, `superseded`, `discarded`; `replaced-by` when it is superseded |
| **Characteristic** | Field `characteristic` |
| **Scenario** | Section `## Scenario` |
| **Measure** | Section `## Measure` |
| **Origin** | Field `source` and section `## Origin` |
| **Relations** | Field `related` |
| **Recipient check** | Fields `recipient-check`, with the date, and `recipient-roles`, with the requiring roles that found no open lack |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Scenario block | The title names the condition and the part of the system, and is understood on its own. |
| **Characteristic** | ISO/IEC 25010 | Uses a characteristic of the standard. |
| **Scenario** | Conversation with whoever has the need; ThreatModel; DecisionLogic from external sources | Names the stimulus, its source, the environment, the affected part and the response, without saying how it is achieved. |
| **Measure** | Scenario block; conversation with Operations | Has a measure, a threshold and a place where it is observed; QA can check it and Operations can observe it. |
| **Origin** | Conversation; ThreatModel; DecisionLogic from external sources | Cites whoever asked for it, the norm or the threat, by identifier when there is one. |
| **Relations** | Existing requirements | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **One requirement, one measurable condition.** "Fast" or "secure" without a measure is not a requirement.
- **The condition, not the solution.** The requirement states what is met; how it is achieved belongs to Architecture and Design.
- **Security requirements are derived from the ThreatModel.** Each one cites the threat or the control it comes from.
- **Changes do not rewrite an accepted requirement.** A change is a new requirement that supersedes it; the superseded one moves to `superseded` with `replaced-by`.
- **An agent delivers the requirement as proposed.** Only a person with authority over Analysis moves it to accepted, superseded or discarded.
- **Recipient check before acceptance.** Before it moves to `accepted`, one actor of each requiring role, who did not write it, checks that it can act on it (Knowledge Assembly, section 6). The recipient-check skill runs it; the authority hook warns when an artifact moves to `accepted` without `recipient-check`.

## Example

```markdown
---
id: RNF-007
title: Response time of the delivery note query
status: proposed
characteristic: Performance efficiency
source: Service agreement with customer logistics
related: [RF-112, OS-03]
---

## Scenario

| Element | Value |
|---|---|
| Source | A customer's logistics system |
| Stimulus | Query of a delivery note by its number |
| Environment | Normal operation, up to 50 queries per second |
| Affected part | Delivery note API (API-03) |
| Response | The system returns the delivery note |

## Measure

| Measure | Threshold | Where it is observed |
|---|---|---|
| 95th percentile of the response time | Less than 300 ms | Latency metric of API-03 in the MonitoringCatalog |
```

## References

- ISO/IEC 25010:2023, *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model*.
- Len Bass, Paul Clements and Rick Kazman, *Software Architecture in Practice*, 4th ed., Addison-Wesley, 2021: quality attribute scenarios.
- ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*.
