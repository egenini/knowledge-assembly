# ConsumerRegistry

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Record |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Architecture |
| **Requiring roles** | Architecture, Design, Construction, QA |
| **Predominant text type** | *Descriptive* |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: there are integrations between systems |
| **Scope** | System: each file describes a component, and the registry gathers the components of all the systems of the organization |
| **Life cycle** | Accumulative. Each new integration adds an entry; an integration that is retired is removed, and the history stays in version control. |
| **Medium** | With a modeling tool, the model: components with required interfaces linked to the provided interfaces, and tagged values for what is used. Without a modeling tool, Markdown with a YAML header in a shared Architecture repository, one file per component in the folder `components/` |
| **Structure** | Defined by the sheet |
| **Origin** | Written by Architecture, or generated from the model and from the package manifests |

## Description

The ConsumerRegistry says which component consumes which interface of another system, and which operations or resources of it it uses. It is what a contract does not say: an OpenAPI specification describes what is offered, not who consumes it. The impact analysis, requested for a change, follows the code to the affected interface and looks up this registry to find its consumers.

Architecture provides it. When an integration between systems comes up in the work context, Architecture steps in and records the link. In a model, that link is the required interface of the consumer component, assigned to the interface that the producer provides. In text, the link is a reference by stable identifiers, which a script validates.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Component** | The stable identifier of the component (CMP-NN), its name, the system it belongs to and the repository where its code and its artifacts are. | Descriptive | Informative | YAML header | Mandatory |
| **Required interfaces** | Each interface the component consumes: the producer (CMP-NN), the identifier of the interface in the producer (API, SharedResource or package with its version), the operations or resources it uses, the origin of the entry and its date. | Descriptive | Informative | List in the YAML header | Conditional: the component consumes interfaces of other systems |
| **Notes** | What the list cannot say: a restriction of the use, a migration in progress. | Expository | Informative | Text | Optional |

## Correspondence with formats

| Block | Model (for example, Enterprise Architect) | Markdown with YAML header |
|---|---|---|
| **Component** | Component element, with its GUID | Fields `id`, `name`, `system` and `repository` |
| **Required interfaces** | Required interface of the component, linked to the provided interface; tagged value with the operations or resources used | List `requires`; each element with `producer`, `interface`, `uses`, `origin` (`registered`, `model` or `manifest`) and `date` |
| **Notes** | Notes of the component or of the link | Body of the file |

An interface is identified by the pair of producer and identifier (`CMP-02` and `RC-03`), because artifact identifiers are unique within each project, not across projects.

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Component** | ArchitectureDecision; DeploymentModel | The identifier is unique in the registry and the repository exists. |
| **Required interfaces** | API; SharedResource; conversation between the roles when the integration comes up | Each reference points to a component of the registry and to an identifier that exists in the repository of that producer; the operations or resources used exist in that interface. |
| **Notes** | Conversation between the roles | Each note refers to an interface of the list. |

## Own rules

- **Reference by stable identifier, never by name.** The names of systems, interfaces and resources change; the identifiers do not. The name accompanies the identifier only so that it can be read.
- **One file per component.** Each component has its file `components/CMP-NN-name.md`, with its required interfaces, just as in the model the component owns its required interfaces. A producer that consumes nothing also has its file, with the empty list: this way it can be referenced.
- **Validate on each change.** A script walks `components/` and checks that each reference exists, in the registry and in the repository of the producer. A broken reference is an error.
- **Validate with the consumer-registry skill.** Its script `consumer_registry.py` validates the registry in text (`check`) and lists the consumers of an interface (`consumers`).
- **The consumer learns of what becomes obsolete.** The check compares what each consumer uses with what is current in the producer, and warns about each operation or resource it uses that the producer marked obsolete, with since when, its retirement date and its replacement; an entry that does not list what it uses is warned about every obsolete part of the interface. Each warning starts the review of what is related (Knowledge Assembly, section 6).
- **The model rules when it exists.** If the organization models, the text view is generated from the model and is not edited by hand.

## Example

`components/CMP-07-accounting.md`:

```markdown
---
id: CMP-07
name: Accounting
system: Finance
repository: https://git.example.com/finance/accounting
requires:
  - producer: CMP-02
    interface: RC-03
    uses: [payments, rejections]
    origin: registered
    date: 2026-12-07
  - producer: CMP-04
    interface: API-14
    uses: [getInvoice, listInvoicesByDate]
    origin: registered
    date: 2026-11-20
  - producer: CMP-09
    interface: com.example:currencies@2.3
    uses: []
    origin: manifest
    date: 2026-12-01
---

Since 2026-12, reading `rejections` (CMP-02, RC-03) replaces the manual query to the bank.
```

`components/CMP-02-collections.md`:

```markdown
---
id: CMP-02
name: Collections
system: Finance
repository: https://git.example.com/finance/collections
requires: []
---
```

## References

- OMG, *Unified Modeling Language (UML)*: provided and required interfaces of components: <https://www.omg.org/spec/UML/>
