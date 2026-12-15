# FunctionalRequirement

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Analysis |
| **Requiring roles** | Architecture, Design, QA |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Declarative |
| **Obligation** | Conditional: the change adds or modifies a capability. A fix of a behavior that an accepted requirement already asks for cites that requirement and adds the missing test case |
| **Scope** | Work unit |
| **Life cycle** | By states: proposed, accepted, superseded, discarded. Integrated into the Specification when delivered. |
| **Medium** | Markdown with a YAML header, one file per requirement in the project's `requirements/` folder, named `RF-NNN-title.md`. When the organization uses a requirements or modeling tool, the requirement lives in it with the same identifier |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The FunctionalRequirement states one capability the system offers: what it does, for whom and with what result. It answers a need with a known origin and is verified with its acceptance criteria. It is the unit with which Analysis defines the work, and with which Design, Construction and QA trace what they do.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier RF-NNN and a title that names the capability. | Descriptive | Informative | Statement | Mandatory |
| **Need** | Who has the need, what capability they ask for and what for. | Descriptive | Informative | User story: "As a … I want … so that …" | Mandatory |
| **Behavior** | What the system does: inputs, result and effects. | Descriptive | Declarative | Text; numbered list when there are steps | Mandatory |
| **Rules** | The rules the behavior applies, by reference to the DecisionLogic. | Descriptive | Declarative | List of references by identifier | Conditional: the behavior depends on conditions |
| **Acceptance criteria** | The conditions the system meets for the requirement to be considered satisfied. | Descriptive | Declarative | "Given … When … Then …" scenarios (Gherkin) | Mandatory |
| **Scope** | What is left out of the requirement and the assumptions that condition it. | Descriptive | Informative | List | Conditional: there are exclusions or assumptions |
| **Relations** | The requirements, ActivityModel, DomainModel entities and NonFunctionalRequirement it relates to. | Descriptive | Informative | List of references by identifier | Optional |

## Correspondence with formats

| Block | Markdown with a YAML header |
|---|---|
| **Identification** | Fields `id` and `title`; the identifier is also the start of the file name |
| **Status** | Field `status`: `proposed`, `accepted`, `superseded`, `discarded`; `replaced-by` when it is superseded |
| **Need** | Section `## Need`; field `source` with who raised it |
| **Behavior** | Section `## Behavior` |
| **Rules** | Section `## Rules` |
| **Acceptance criteria** | Section `## Acceptance criteria`, one scenario per subsection or a `gherkin` block |
| **Scope** | Section `## Scope` |
| **Relations** | Field `related` |
| **Recipient check** | Fields `recipient-check`, with the date, and `recipient-roles`, with the requiring roles that found no open lack |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Need block | The title names the capability with the terms of the Glossary and is understood on its own. |
| **Need** | Request; conversation with whoever has the need; UserGuide; IncidentAnalysis | Names an actor, a capability and a benefit, and cites who raised it or the Request it comes from. |
| **Behavior** | Conversation with whoever has the need; DecisionLogic from external sources | Describes a single behavior, without saying how it is implemented, with the terms of the Glossary. |
| **Rules** | DecisionLogic from external sources; conversation | Each rule with conditions is in a DecisionLogic, referenced by identifier. |
| **Acceptance criteria** | Behavior block; Rules block | Each criterion is verifiable by QA with an observable result, and together they cover the behavior and the error cases. |
| **Scope** | Conversation with whoever has the need | The reader knows what the requirement does not ask for, and each assumption is confirmed or marked as unconfirmed. |
| **Relations** | Existing requirements; ThreatModel | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **One requirement, one capability.** Two capabilities are two requirements, related to each other.
- **The what, not the how.** The requirement states what the system does; how it does it belongs to Design.
- **Verifiable.** A requirement without a verifiable acceptance criterion goes back to Analysis before it is designed.
- **Changes do not rewrite an accepted requirement.** A change to an accepted requirement is a new requirement that supersedes it; the superseded one moves to `superseded` with `replaced-by`.
- **An agent delivers the requirement as proposed.** Only a person with authority over Analysis moves it to accepted, superseded or discarded.
- **Recipient check before acceptance.** Before it moves to `accepted`, one actor of each requiring role, who did not write it, checks that it can act on it (Knowledge Assembly, section 6). The recipient-check skill runs it; the authority hook warns when an artifact moves to `accepted` without `recipient-check`.

## Example

```markdown
---
id: RF-112
title: Query a delivery note by its number
status: proposed
source: Customer logistics, meeting of 2026-11-20
related: [RF-110, LD-04, RNF-007]
---

## Need

As a customer's logistics system, I want to query a delivery note by its number so that I can reconcile the deliveries received.

## Behavior

The system returns the delivery note with its number, its date and its status, only if the delivery note belongs to the customer making the query.

## Acceptance criteria

### Delivery note of the customer

Given a delivery note R-00012345 issued for customer C-01
When C-01 queries delivery note R-00012345
Then it receives the number, the date and the status of the delivery note

### Delivery note of another customer

Given a delivery note R-00012345 issued for customer C-01
When C-02 queries delivery note R-00012345
Then the system responds that the delivery note does not exist

## Scope

- Out of scope: the query by date range (RF-110).
```

## References

- ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*.
- Mike Cohn, *User Stories Applied*, Addison-Wesley, 2004.
- Cucumber, *Gherkin Reference*: <https://cucumber.io/docs/gherkin/reference/>
