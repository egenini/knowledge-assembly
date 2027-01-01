# DeploymentModel

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Architecture |
| **Requiring roles** | Architecture, Security, Deployment, Operations |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Informative |
| **Obligation** | Optional: the system runs on several nodes or environments |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | The organization's modeling tool, with the model's identifier; without it, Markdown with a YAML header and a Mermaid diagram, one file per model in the project's `models/` folder, named `DM-NN-title.md` |
| **Structure** | Defined by the sheet; in the tool, by its notation |
| **Origin** | Written, or generated from the infrastructure as code |

## Description

The DeploymentModel describes the physical distribution of the system: the nodes, the environments, the components each node runs, the connections between them and the infrastructure dependencies, as a deployment diagram.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier DM-NN, title and scope of the model. | Descriptive | Informative | Statement | Mandatory |
| **Diagram** | The nodes, the components deployed on each one and their connections, by environment. | Descriptive | Informative | Deployment diagram | Mandatory |
| **Nodes** | Each node with its type, its capacity, the components it runs and how it is observed and recovered. | Descriptive | Informative | Table | Mandatory |
| **Environments** | The environments and what changes between them. | Descriptive | Informative | Table | Mandatory |
| **Relations** | The artifacts the model comes from and the ones that use it, by identifier. | Descriptive | Informative | List of references | Mandatory |

## Correspondence with formats

| Block | Markdown with YAML header | Modeling tool |
|---|---|---|
| **Identification** | Fields `id`, `title` and `scope` | Name and identifier of the diagram or the package |
| **Diagram** | `mermaid` block with `flowchart` and subgraphs per node | UML deployment diagram |
| **Nodes** | Section `## Nodes` | Properties of each node |
| **Environments** | Section `## Environments` | Packages or views per environment |
| **Relations** | Field `related` | Traceability relations of the model |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Diagram block | The title and the scope say which part of the system it models. |
| **Diagram** | ArchitectureDecision; NonFunctionalRequirement | Each component of the system appears on a node, and each connection between nodes has its protocol. |
| **Nodes** | NonFunctionalRequirement; ServiceObjectives | Each node states what it runs, how it is observed and how it is recovered. |
| **Environments** | ArchitectureDecision | Whoever deploys knows what changes between environments without reading the configuration. |
| **Relations** | Existing artifacts | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **It matches what is deployed.** A difference between the model and what is deployed is corrected in one of the two.
- **The sensitive parts of the deployment are marked.** Trust boundaries and exposed connections are marked for Security.
- **The tool rules when it exists.** When the organization models in a tool, the model lives in it and the text follows its identifiers; without a tool, the diagram goes in Mermaid inside the file.
- **The terms are those of the Glossary.** Each element that names a business concept uses its term.

## Example

~~~markdown
---
id: DM-01
title: Delivery notes deployment
scope: Test and production environments
related: [DA-12]
---

```mermaid
flowchart LR
  subgraph app[App node]
    api[delivery-notes-api]
  end
  subgraph db[DB node]
    pg[(PostgreSQL 16)]
  end
  api -- TCP 5432 --> pg
```

## Nodes

| Node | Type | Runs | Observed through | Recovered by |
|---|---|---|---|---|
| app | Container | delivery-notes-api | /health and metrics | GO-03 |
| db | Virtual machine | PostgreSQL 16 | Database metrics | GO-04 |
~~~

## References

- OMG, *Unified Modeling Language (UML)*, deployment: <https://www.omg.org/spec/UML/>
- Simon Brown, *The C4 model*: <https://c4model.com/>
