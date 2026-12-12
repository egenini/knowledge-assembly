---
name: ui-model
description: Drafts and updates the user interface model (UIModel) - the navigation between screens, each screen with its purpose, data, actions, validations and requirement, and the messages to the user in every interface language - with mockups or prototypes from the design tool when they exist. Use when a requirement adds or changes a screen, when the navigation changes, when user messages or their translations are missing, or when the UIModel must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/UIModel.md
---

# User interface model

The UIModel describes the user interface: the screens, what each one shows and allows, the navigation between them and the messages to the user. Mockups or prototypes from the organization's design tool are linked from each screen. When the organization models in a tool (for example Enterprise Architect or another UML/BPMN tool), the model lives there and the text follows its identifiers. Without a tool, each model is a Markdown file with a YAML header and a Mermaid diagram in the folder `models/` of the project, named `UIModel-NN-title.md`.

## Authority

Whoever drafts acts in the Design role; the design-role skill says when Design steps in and with what authority. You deliver every model and every change as a proposal; a person with authority over Design accepts it.

## Draft or update a model

1. Gather the sources: the functional requirements, the activity models, the domain model, the decision logic, the glossary and the accessibility requirements.
2. Find out whether the organization models in a tool. If it does, work in the tool or through its adapter and keep its identifiers; otherwise take the next free id UIModel-NN (look at `models/`) and create `models/UI-NN-title.md`.
3. Draw the diagram in a navigation diagram plus mockups or a prototype (Mermaid `flowchart` in text), and describe its elements in the tables of the structure below.
4. Use the terms of the glossary (Glossary) for every business concept; add the missing ones with the glossary skill.
5. Check that every screen is reachable and every path of the process has its route.
6. Give every error the user can cause a message that says what happened and what to do, in every interface language.
7. Relate the model by id to the artifacts it comes from and the ones that use it.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `scope` | The title and scope say which part of the system it models. | Yes |
| Navigation | `mermaid` `flowchart`, or the design tool's flow | Each screen is reachable and each path of the process has its route. | Yes |
| Screens | `## Pantallas` / `## Screens`, one subsection per screen | Each datum uses a term of the Glossary, each action answers a requirement and each validation refers to its rule. | Yes |
| Messages | `## Mensajes` / `## Messages` | Each error the user can cause has its message, in every interface language. | Yes |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

When the organization designs in a tool (for example Figma or Penpot), link each screen to its frame; the tool rules for the visual design.

## Special cases

| Situation | What to do |
|---|---|
| A required source does not exist | Model with what exists and report the missing source; do not invent it. |
| The project has no `models/` folder and no modeling tool | Create the folder with the first model. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
