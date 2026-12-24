# ActivityModel

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Analysis |
| **Requiring roles** | Design |
| **Predominant text type** | Narrative |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: processes with several steps or actors |
| **Scope** | Work unit |
| **Life cycle** | Integrated into the Reference when delivered. |
| **Medium** | The modeling tool of the organization, with the identifier of the model; without one, Markdown with a YAML header and a Mermaid diagram, one file per model in the `models/` folder of the project, named `ACT-NN-title.md` |
| **Structure** | Defined by the sheet; in the tool, by its notation |
| **Origin** | Written |

## Description

The ActivityModel describes a business process or a use case: the steps, who performs them, the decisions that change the path and what is produced. It is expressed as a UML activity diagram or as a BPMN process.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier ACT-NN, title and scope of the model. | Descriptive | Informative | Statement | Mandatory |
| **Diagram** | The steps, the lanes of each actor, the decisions, the forks, the start, intermediate and end events with their deadlines, the error paths and the messages exchanged with external participants. | Narrative | Informative | Activity diagram or BPMN | Mandatory |
| **Steps** | Each step with its actor, its input, its result and the requirement that asks for it. | Descriptive | Informative | Table | Mandatory |
| **Decisions** | Each decision of the diagram, with the DecisionLogic that resolves it. | Descriptive | Informative | List of references | Conditional: the process has decisions |
| **Relations** | The artifacts the model comes from and the ones that use it, by identifier. | Descriptive | Informative | List of references | Mandatory |

## Correspondence with formats

| Block | Markdown with YAML header | Modeling tool | BPMN file |
|---|---|---|---|
| **Identification** | Fields `id`, `title` and `scope` | Name and identifier of the diagram or the package | `id`, `name` and `documentation` of the `process`; the identifier, in the ArtifactCatalog |
| **Diagram** | `mermaid` block with `flowchart` | UML activity diagram or BPMN process | `participant`, `lane`, tasks, gateways, events (`timerEventDefinition`, `errorEventDefinition`), `sequenceFlow` and `messageFlow` |
| **Steps** | Section `## Steps` | Properties of each activity or task | Each task with its `lane`, its kind (a person, a service or a rule does it), its data associations and its `documentation` |
| **Decisions** | Section `## Decisions` | Gateways, with a reference to the DMN decision | Exclusive and inclusive gateways, and `businessRuleTask`, with the DecisionLogic they refer to |
| **Relations** | Field `related` | Traceability relations of the model | `documentation` of the `process` |

A rule written inside a BPMN file (a `conditionExpression`, a `documentation` or an annotation) belongs to a DecisionLogic: it is moved there, and the gateway refers to it. The drawing (`BPMNDiagram`) belongs to the format.

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Diagram block | The title and the scope say which part of the system it models. |
| **Diagram** | FunctionalRequirement; conversation with whoever has the need | The process has a start and at least one end, every path reaches an end, each actor has its lane, and each wait has its deadline or says that it has none. |
| **Steps** | FunctionalRequirement | Each step has an actor and a result, and answers a requirement. |
| **Decisions** | DecisionLogic | Each decision that depends on conditions refers to a DecisionLogic. |
| **Relations** | Existing artifacts | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **One process, one model.** A subprocess that repeats in several processes is a separate model, referenced.
- **What the business does, not the screen.** The steps describe what is done, not how it looks in the interface.
- **The tool rules when it exists.** When the organization models in a tool, the model lives in it and the text follows its identifiers; without a tool, the diagram goes in Mermaid inside the file.
- **The terms are those of the Glossary.** Each element that names a business concept uses its term.

## Example

~~~markdown
---
id: ACT-02
title: Reconciliation of customer deliveries
scope: From the receipt of the goods to the claim
related: [RF-112, LD-04]
---

```mermaid
flowchart TD
  A([Receives goods]) --> B[Looks up the delivery note]
  B --> C{Does it match?}
  C -- Yes --> D([Reconciled])
  C -- No --> E[Records claim] --> F([Claim open])
```

## Steps

| Step | Actor | Result | Requirement |
|---|---|---|---|
| Looks up the delivery note | Customer logistics | Delivery note with its status | RF-112 |
~~~

## References

- OMG, *Business Process Model and Notation (BPMN) 2.0*: <https://www.omg.org/spec/BPMN/>
- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
