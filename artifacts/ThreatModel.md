# ThreatModel

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up; know the limits |
| **Recipients** | Person and agent |
| **Providing role** | Security |
| **Requiring roles** | Analysis, Architecture, QA |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: the change exposes personal or sensitive data through a new entry point or to a new recipient, or a regulation requires a risk analysis |
| **Scope** | System |
| **Life cycle** | Accumulative. It is reviewed with each change that modifies what is exposed. |
| **Medium** | Markdown with a YAML header, a file `threat-model.md` in the project folder `security/`, with the diagram in Mermaid or in the organization's threat modeling tool. It is sensitive: it is kept where the organization defines |
| **Structure** | Defined by the sheet |
| **Origin** | Written |

## Description

The ThreatModel describes the assets of the system, the threats that affect them and the controls that protect them. It starts from a data flow diagram with its trust boundaries and walks each element with STRIDE. Its controls reach the other roles as NonFunctionalRequirement, which Analysis derives, and as constraints for Architecture and Design.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Scope** | The part of the system the model covers and the version of the system it describes. | Descriptive | Informative | Text | Mandatory |
| **Assets** | The data and the functions the system protects, with their sensitivity. | Descriptive | Informative | Table | Mandatory |
| **Data flow** | The processes, the stores, the external actors, the flows between them and the trust boundaries. | Descriptive | Informative | Data flow diagram | Mandatory |
| **Threats** | Each threat with the element it affects, its STRIDE category, its likelihood and its impact. | Descriptive | Informative | Threat table | Mandatory |
| **Controls** | Each control with the threats it mitigates, its status (implemented, pending, accepted as a risk) and the requirement or the decision that expresses it. | Descriptive | Informative | Table | Mandatory |
| **Accepted risks** | The threats without a control, with who accepted the risk and until when. | Descriptive | Declarative | Table | Conditional: there are accepted risks |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Scope** | DeploymentModel; ArchitectureDecision | Whoever reads it knows which part of the system and which version the model covers. |
| **Assets** | DataModel; NonFunctionalRequirement | Each sensitive data item of the DataModel appears as an asset, with its sensitivity. |
| **Data flow** | DeploymentModel; API; SharedResource | Each API, each SharedResource and each external actor appears in the diagram, and each flow that crosses a trust boundary is marked. |
| **Threats** | Data flow block | Each element of the diagram was walked with the six STRIDE categories, and each threat has likelihood and impact. |
| **Controls** | ArchitectureDecision; NonFunctionalRequirement | Each threat has a control or appears as an accepted risk, and each control with system behavior has its NonFunctionalRequirement. |
| **Accepted risks** | Conversation with whoever has authority over the risk | Each accepted risk names the person who accepted it and its review date. |

## Own rules

- **The model is sensitive.** It is kept and shared through the channels the organization defines; an agent does not copy it to external services.
- **It is reviewed with each change of what is exposed.** An API, a SharedResource, an external actor or a change in the DeploymentModel triggers its review.
- **Each control reaches whoever implements it.** Controls with system behavior go to Analysis as NonFunctionalRequirement; structural ones go to Architecture as ArchitectureDecision.
- **Accepting a risk is a person's decision.** An agent proposes; a person with authority over Security records the acceptance of a risk.

## Example

~~~markdown
---
id: MA-01
title: Threat model of the delivery note query
system-version: 1.2
---

## Assets

| Asset | Sensitivity |
|---|---|
| Delivery notes of each customer | Confidential |

## Data flow

```mermaid
flowchart LR
  C[Customer system] -- query --> A[API-03]
  A --> DB[(Delivery note database)]
  subgraph Trust boundary
    A
    DB
  end
```

## Threats

| # | Element | STRIDE | Threat | Likelihood | Impact |
|---|---|---|---|---|---|
| T1 | API-03 | Information disclosure | A customer queries the delivery notes of another customer | Medium | High |

## Controls

| Control | Mitigates | Status | Expressed in |
|---|---|---|---|
| Filter by the customer of the token | T1 | Implemented | RF-112, RNF-009 |
~~~

## References

- Loren Kohnfelder and Praerit Garg, *The threats to our products*, Microsoft, 1999: STRIDE.
- Adam Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014.
- OWASP, *Threat Modeling Cheat Sheet*: <https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html>
