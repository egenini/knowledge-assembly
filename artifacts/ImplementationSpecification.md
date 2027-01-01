# ImplementationSpecification

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Specification |
| **Composition** | Composite: it gathers the artifacts that specify a component, with blocks of its own |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Design |
| **Requiring roles** | Construction, QA |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Declarative |
| **Obligation** | Optional: whoever codes a component needs to gather what several artifacts say about it |
| **Scope** | System, per component |
| **Life cycle** | Accumulative, with versions. Each work unit updates its coverage. |
| **Medium** | Markdown with references by identifier to the artifacts it gathers, one file per component in the component's folder, named `implementation-spec.md` unless the project sets another name |
| **Structure** | Defined by the sheet |
| **Origin** | Written; the Coverage block is generated from the analysis of what exists |

## Description

The ImplementationSpecification gathers everything whoever codes a component needs, a person or an agent. It applies to any component: a service, an internal component, a user interface, an agent.

It is built in three steps:

1. **Define the target artifact.** This sheet defines the blocks and the artifacts it gathers.
2. **Analyze what exists.** For each block and each gathered artifact, determine whether it is already solved or missing.
3. **Identify the sources.** For each gap, this sheet and the sheet of the missing artifact state which sources it comes from.

The component is coded from the complete specification. An agent can propose code with gaps, as long as it reports them.

## Analysis of what exists

The result of the analysis depends on the starting point:

| Starting point | Solved | Missing |
|---|---|---|
| There is generated code | What the generator covers and its generated tests verify | The spaces the generator leaves to complete |
| There is a contract | The contracts the component exposes | Everything the contract leaves open: what the component does inside |
| There is nothing | No block | Every mandatory block and artifact |

A generated part counts as solved when its generated tests verify it.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Name of the component, system it belongs to and type of component. | Descriptive | Informative | Table | Mandatory |
| **Purpose** | What the component does and which need it meets within the system. | Expository | Informative | Text | Mandatory |
| **Coverage** | The status of each block and each gathered artifact: solved, with its origin (generated, existing), or missing, with its sources. | Descriptive | Informative | Table | Mandatory |

## Artifacts it gathers

Each artifact is gathered by its identifier, in its current version.

| Artifact | What it contributes | Obligation |
|---|---|---|
| **API** it exposes | The operations, messages and errors the component offers | Conditional: the component exposes an interface |
| **API** it consumes | What the component uses from other systems or components | Conditional: the component consumes other interfaces |
| **FunctionalRequirement** | What the component must do, with acceptance criteria | Mandatory |
| **NonFunctionalRequirement** | The quality conditions the component meets | Mandatory |
| **DomainModel** | The concepts the component handles | Mandatory |
| **DataModel** | What the component persists | Conditional: the component persists information |
| **StateModel** | The states of the entities the component changes | Conditional: entities with relevant states |
| **DecisionLogic** | The rules the component applies | Conditional: decisions that depend on conditions |
| **ActivityModel** and **SequenceModel** | The order in which the component carries out a use case and whom it interacts with | Conditional: use cases with several steps or participants |
| **UIModel** | The user interface | Conditional: the component has a user interface |
| **ArchitectureDecision** | The current decisions that constrain the component | Mandatory |
| **ThreatModel** | The threats and controls that apply to the component | Conditional: the component handles sensitive data or is exposed |
| **GoodPracticesGuide** | The practices of the component's technology | Mandatory |
| **TestExecutionGuide** | How the component is verified | Mandatory |
| **Example** | Similar components that are well solved | Conditional: agents work on it |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | ArchitectureDecision; DeploymentModel | The component is identified with the same name as in the architecture. |
| **Purpose** | FunctionalRequirement; ArchitectureDecision | States in one paragraph what the component does, so that it is distinguished from the other components of the system. |
| **Coverage** | The analysis of what exists: generator log, contracts, existing artifacts | Each mandatory block and artifact has a status; each gap states its sources. |

Each gathered artifact meets the acceptance criteria of its own sheet and is current.

## Own rules

- One ImplementationSpecification per component.
- The gathered artifacts are referenced by identifier; their content lives in the source artifact.
- Each gap of the Coverage block is resolved by the role that provides the missing artifact; the construction tasks that need it wait until it is resolved. A gap found while coding reaches that role as a [Signal](Signal.md).
- The component's TODO.md file, when the project uses it, is a view generated from the open work of the component, not a list of its own. The component's README describes what the component is.
- The component is built in construction tasks that cover every acceptance criterion, rule and operation of the specification ([Software development artifacts](../domains/software-development.md), section 3, How a component is built).

## Example

> **Identification**
>
> | Component | System | Type |
> |---|---|---|
> | Invoice service | Billing | Service |
>
> **Purpose:** Issues the invoices of confirmed sales and publishes each issued invoice for Collections.
>
> **Coverage**
>
> | Block or artifact | Status | Origin or sources |
> |---|---|---|
> | API it exposes (API-14) | Solved | Generated: routes, errors, security, persistence and mappings, verified by the generated tests |
> | API it consumes: invoice issued event (API-21) | Solved | Generated |
> | FunctionalRequirement RF-112 | Solved | Existing |
> | DecisionLogic for the tax calculation | Missing | Analysis: current tax regulations |
> | StateModel of the invoice | Missing | Analysis and Design: FunctionalRequirement RF-112, ArchitectureDecision DA-12 |
> | Service logic for issuing | Missing | Space reserved by the generator; specified with DecisionLogic and StateModel |
> | ArchitectureDecision DA-12 | Solved | Existing |

## References

- Cyrille Martraire, *Living Documentation: Continuous Knowledge Sharing by Design*, Addison-Wesley, 2019.
