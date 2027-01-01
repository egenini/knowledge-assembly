# StateModel

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Design |
| **Requiring roles** | Construction |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: the change touches an entity whose state limits what can be done with it |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | The organization's modeling tool, with the model's identifier; without it, Markdown with a YAML header and a Mermaid diagram, one file per model in the project's `models/` folder, named `EST-NN-title.md` |
| **Structure** | Defined by the sheet; in the tool, by its notation |
| **Origin** | Written |

## Description

The StateModel describes the life cycle of an entity: the states it goes through, the events that make it change, the conditions of each transition and the actions that accompany it, as a state diagram.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier EST-NN, title and scope of the model. | Descriptive | Informative | Statement | Mandatory |
| **Diagram** | The states, the initial and final ones, and the transitions with their event. | Descriptive | Informative | State diagram | Mandatory |
| **Transitions** | Each transition with its source state, its event, its condition, its action and its target state. | Descriptive | Declarative | Table | Mandatory |
| **Relations** | The artifacts the model comes from and the ones that use it, by identifier. | Descriptive | Informative | List of references | Mandatory |

## Correspondence with formats

| Block | Markdown with YAML header | Modeling tool |
|---|---|---|
| **Identification** | Fields `id`, `title` and `scope` | Name and identifier of the diagram or the package |
| **Diagram** | `mermaid` block with `stateDiagram-v2` | UML state machine |
| **Transitions** | Section `## Transitions` | Properties of each transition |
| **Relations** | Field `related` | Traceability relations of the model |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Diagram block | The title and the scope say which part of the system it models. |
| **Diagram** | FunctionalRequirement; DomainModel | Each state is reachable from the initial one, and each non-final state has an exit. |
| **Transitions** | FunctionalRequirement; DecisionLogic | Each transition has an event and a target state, and the conditions of the transitions that leave a state with the same event do not overlap. |
| **Relations** | Existing artifacts | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **One entity, one model.** Each entity with relevant states has its own model.
- **State names are those of the business.** They use terms of the Glossary.
- **The tool rules when it exists.** When the organization models in a tool, the model lives in it and the text follows its identifiers; without a tool, the diagram goes in Mermaid inside the file.
- **The terms are those of the Glossary.** Each element that names a business concept uses its term.

## Example

~~~markdown
---
id: EST-03
title: Delivery note states
scope: Delivery note entity (DOM-01)
related: [RF-112, DOM-01]
---

```mermaid
stateDiagram-v2
  [*] --> issued
  issued --> delivered: delivery confirmation
  issued --> cancelled: cancellation
  delivered --> [*]
  cancelled --> [*]
```

## Transitions

| Source | Event | Condition | Action | Target |
|---|---|---|---|---|
| issued | cancellation | The delivery has not left the warehouse | Releases the stock | cancelled |
~~~

## References

- OMG, *Unified Modeling Language (UML)*, state machines: <https://www.omg.org/spec/UML/>
