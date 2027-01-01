# ArchitectureDecision

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Explanation |
| **Composition** | Simple |
| **Need** | Understand |
| **Recipients** | Person and agent |
| **Providing role** | Architecture |
| **Requiring roles** | Architecture, Design, Construction, Security, Configuration and Change Management |
| **Predominant text type** | Argumentative |
| **Predominant text function** | Declarative |
| **Obligation** | Optional: an architecture decision must be read apart from the questions, such as by other teams |
| **Scope** | Event |
| **Life cycle** | By states: proposed, accepted, deprecated, superseded (in the file: `proposed`, `accepted`, `deprecated`, `superseded`) |
| **Medium** | Markdown with a YAML header and ADR structure, one file per decision in the project's `architecture-decisions/` folder, named `DA-NN-title.md` |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The ArchitectureDecision records a decision that affects the structure of the system, its boundaries or its relation to other systems. It states the decision and justifies it. Its content is kept: a change of decision is recorded in a new ArchitectureDecision that supersedes the previous one.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Title** | Short statement of the decision. | Descriptive | Declarative | Statement | Mandatory |
| **Status** | Proposed, accepted, deprecated or superseded, with the reference to the decision that supersedes it. | Descriptive | Declarative | Value from a closed list | Mandatory |
| **Context** | The situation and the forces that lead to the decision: needs, constraints, non-functional requirements. | Argumentative | Informative | Context/Explanation | Mandatory |
| **Considered options** | The alternatives evaluated, with their advantages and disadvantages. | Descriptive | Informative | Comparison table | Conditional: there is more than one viable option |
| **Decision** | The chosen option, stated directly. | Descriptive | Declarative | Statement | Mandatory |
| **Rationale** | Why the chosen option answers the context best. | Argumentative | Informative | ADR structure | Mandatory |
| **Consequences** | What the decision enables, what it restricts and what it requires of other roles. | Expository | Informative | List | Mandatory |
| **Relations** | Decisions it supersedes, decisions that supersede it, or decisions it relates to. | Descriptive | Informative | List of links | Conditional: related decisions exist |

## Correspondence with formats

| Block | Markdown with YAML header |
|---|---|
| **Title** | Field `title` of the header and heading `# DA-NN · title` |
| **Status** | Field `status`: `proposed`, `accepted`, `deprecated` or `superseded` |
| **Context** | Section `## Context` |
| **Considered options** | Section `## Considered options` |
| **Decision** | Section `## Decision` |
| **Rationale** | Section `## Rationale` |
| **Consequences** | Section `## Consequences` |
| **Relations** | Fields `replaces`, `replaced-by` and `related` of the header |
| **Recipient check** | Fields `recipient-check`, with the date, and `recipient-roles`, with the requiring roles that found no open lack |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Title** | The decision | States the decision taken and is understood on its own. |
| **Status** | The approval of a person with authority over Architecture | Takes a value from the list; if it is "superseded", it references by identifier the decision that supersedes it. |
| **Context** | What Architecture requires: FunctionalRequirement, NonFunctionalRequirement, DomainModel, ThreatModel, ServiceObjectives, current ArchitectureDecision. Conversation between the roles. | Names each force that conditions the decision and cites the artifact it comes from; someone who did not take part in the conversation understands why a decision was needed. |
| **Considered options** | Conversation between the roles | Each option is viable in the context and is evaluated with the same criteria. |
| **Decision** | Considered options block; conversation between the roles | It is a single affirmative sentence, verifiable in the system. |
| **Rationale** | Context and Considered options blocks | Relates the decision to each force of the context. |
| **Consequences** | Roles that require the artifact: Architecture, Design, Construction, Security, Configuration and Change Management | Each consequence states which role it affects; it includes those that restrict, in addition to those that enable. |
| **Relations** | What Architecture requires: ArchitectureDecision | Each relation uses the identifier of the related decision. |

## Own rules

- One decision per artifact. Two decisions taken together are two related artifacts.
- The content of an accepted decision is kept. A change is recorded in a new decision, which supersedes the previous one.
- Any actor who exercises the Architecture role proposes the decision, and the decision acquires authority when a person with authority over that role approves it. The framework's authority hook (`hooks/authority-rules.json`) asks the person for confirmation to move it to `accepted`, `deprecated` or `superseded`, and denies that change to subagents.
- The architecture-decision skill creates, lists and validates the decisions.
- Before it moves to `accepted`, one actor of each requiring role, who did not write it, checks that it can act on it (Knowledge Assembly, section 6). The recipient-check skill runs it; the authority hook warns when an artifact moves to `accepted` without `recipient-check`.

## Example

> **Title:** The integration between Billing and Collections uses asynchronous messaging.
>
> **Status:** Accepted.
>
> **Context:** Collections needs to know each invoice issued (FunctionalRequirement RF-112). Billing issues peaks of ten thousand invoices per hour at month end, and its response time to users is two seconds at most (ServiceObjectives OS-03). Collections has weekly maintenance windows.
>
> **Considered options:**
>
> | Option | Decoupling under unavailability | Impact on Billing response time | Operational complexity |
> |---|---|---|---|
> | Synchronous call to a Collections API | Low | High | Low |
> | Asynchronous messaging with a broker | High | Low | Medium |
>
> **Decision:** Billing publishes an event for each invoice issued, and Collections consumes it from a queue.
>
> **Rationale:** Asynchronous messaging keeps the Billing response time during the peaks and absorbs the Collections maintenance windows.
>
> **Consequences:** Design defines the event in AsyncAPI. Construction incorporates the messaging broker. Operations monitors the queue depth. Collections works with eventual consistency: an invoice can appear with a delay of a few seconds.
>
> **Relations:** Relates to DA-07, which adopts the organization's messaging broker.

## References

- Michael Nygard, *Documenting Architecture Decisions*, 2011: <https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions>
- *MADR — Markdown Architectural Decision Records*, which adds the considered options block: <https://adr.github.io/madr/>
