# UIModel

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
| **Obligation** | Conditional: the system has a user interface |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | The organization's modeling tool, with the model's identifier; without one, Markdown with a YAML header and a Mermaid diagram, one file per model in the project's `models/` folder, named `UI-NN-title.md` |
| **Structure** | Defined by the sheet; in the tool, by its notation |
| **Origin** | Written |

## Description

The UIModel describes the user interface: the screens, what each one shows and allows, the navigation between them and the messages to the user. It is expressed as a prototype or mockup, in the organization's design tool or in text with the description of each screen.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier UI-NN, title and scope of the model. | Descriptive | Informative | Statement | Mandatory |
| **Navigation** | The screens and how one moves from one to another. | Descriptive | Informative | Navigation diagram | Mandatory |
| **Screens** | Each screen with its purpose, its data, its actions, its validations and the requirement that asks for it; with its mockup when there is one. | Descriptive | Informative | Prototype or mockup; table per screen | Mandatory |
| **Messages** | The messages to the user: confirmations, errors and help texts, in each language of the interface. | Descriptive | Informative | Table | Mandatory |
| **Relations** | The artifacts the model comes from and the ones that use it, by identifier. | Descriptive | Informative | List of references | Mandatory |

## Correspondence with formats

| Block | Markdown with a YAML header | Modeling tool |
|---|---|---|
| **Identification** | Fields `id`, `title` and `scope` | Name and identifier of the diagram or the package |
| **Navigation** | `mermaid` block with `flowchart` | Flow or screen map of the design tool |
| **Screens** | Section `## Screens`, one subsection per screen, with a link to the mockup | Frames or screens of the prototype |
| **Messages** | Section `## Messages` | Texts of the prototype |
| **Relations** | Field `related` | Traceability relations of the model |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Diagram block | The title and the scope state which part of the system it models. |
| **Navigation** | FunctionalRequirement; ActivityModel | Each screen is reachable and each path of the process has its route. |
| **Screens** | FunctionalRequirement; DomainModel; DecisionLogic | Each datum uses a term of the Glossary, each action answers a requirement and each validation refers to its rule. |
| **Messages** | FunctionalRequirement; DecisionLogic | Each error the user can cause has its message, which states what happened and what to do, in each language of the interface. |
| **Relations** | Existing artifacts | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **The interface texts are internationalized.** Each message appears in each language of the interface.
- **Accessibility is part of the model.** Each screen meets the accessibility level that a NonFunctionalRequirement sets, such as WCAG 2.2 AA.
- **The tool rules when it exists.** When the organization models in a tool, the model lives in it and the text follows its identifiers; without a tool, the diagram goes in Mermaid inside the file.
- **The terms are those of the Glossary.** Each element that names a business concept uses its term.

## Example

~~~markdown
---
id: UI-02
title: Delivery note query
scope: Customer portal
related: [RF-112]
---

```mermaid
flowchart LR
  B[Delivery note search] --> D[Delivery note detail]
```

## Screens

### Delivery note search

| Element | Detail |
|---|---|
| Purpose | Find a delivery note by its number (RF-112) |
| Data | Delivery note number |
| Actions | Search |
| Validations | Format R-NNNNNNNN |

## Messages

| Key | Español | English |
|---|---|---|
| delivery-note.not-found | No existe un remito con ese número. | No delivery note with that number exists. |
~~~

## References

- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*: <https://www.w3.org/TR/WCAG22/>
