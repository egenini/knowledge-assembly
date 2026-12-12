---
name: deployment-model
description: Drafts and updates the deployment model (Despliegue) - the physical distribution of the system: nodes, environments, the components each node runs, the connections with their protocols, trust boundaries, and how each node is observed and recovered - from infrastructure as code when it exists. Use when a component, node or environment appears or changes, when what is deployed differs from the model, when Security or Operations need the deployment view, or when the deployment model must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/DeploymentModel.md
---

# Deployment model

The Despliegue model describes the physical distribution of the system: nodes, environments, the components each node runs, the connections between them and the infrastructure dependencies. When infrastructure as code exists, generate the model from it or check the model against it. When the organization models in a tool (for example Enterprise Architect or another UML/BPMN tool), the model lives there and the text follows its identifiers. Without a tool, each model is a Markdown file with a YAML header and a Mermaid diagram in the folder `models/` of the project, named `DM-NN-title.md`.

## Authority

Whoever drafts acts in the Architecture role; the architecture-role skill says when Architecture steps in and with what authority. You deliver every model and every change as a proposal; a person with authority over Architecture accepts it.

## Draft or update a model

1. Gather the sources: the architecture decisions, the non-functional requirements, the service objectives, the infrastructure as code and the runtime environment guide.
2. Find out whether the organization models in a tool. If it does, work in the tool or through its adapter and keep its identifiers; otherwise take the next free id DM-NN (look at `models/`) and create `models/DM-NN-title.md`.
3. Draw the diagram in a UML deployment diagram (or a C4 deployment view) (Mermaid `flowchart` in text), and describe its elements in the tables of the structure below.
4. Use the terms of the glossary (Glossary) for every business concept; add the missing ones with the glossary skill.
5. Place every component of the system on a node and give every connection between nodes its protocol; mark trust boundaries and exposed connections for Security.
6. For each node, state what it runs, how it is observed and how it is recovered (its runbook procedure).
7. Relate the model by id to the artifacts it comes from and the ones that use it.
8. Apply `references/writing-rules.md` and deliver it as a proposal, with the sources and the gaps.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title`, `scope` | The title and scope say which part of the system it models. | Yes |
| Diagram | `mermaid` `flowchart` with one subgraph per node, or the tool's diagram | Each component of the system is on a node, and each connection between nodes has its protocol. | Yes |
| Nodes | `## Nodos` / `## Nodes` | Each node states what it runs, how it is observed and how it is recovered. | Yes |
| Environments | `## Entornos` / `## Environments` | Whoever deploys knows what changes between environments without reading the configuration. | Yes |
| Relations | `related` | Each relation uses the id of an artifact that exists. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| What is deployed differs from the model | Report it; the model or the deployment is corrected, and Architecture decides which. |
| A required source does not exist | Model with what exists and report the missing source; do not invent it. |
| The project has no `models/` folder and no modeling tool | Create the folder with the first model. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
