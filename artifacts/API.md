# API

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up |
| **Recipients** | Person and agent |
| **Providing role** | Design |
| **Requiring roles** | Architecture, Construction, QA, Security |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Binding |
| **Obligation** | Conditional: the system exposes an interface to other systems |
| **Scope** | System |
| **Life cycle** | Accumulative. Each version is recorded in the Changelog. |
| **Medium** | Machine-readable specification: OpenAPI, AsyncAPI, Protocol Buffers |
| **Structure** | Defined by the format of the medium |
| **Origin** | Written, or generated from a model |

## Description

The API specifies the interface that the system exposes to other systems. It is a contract: the system commits to meet what the API states, and its consumer relies on that commitment. Its variants are RESTful and SOAP.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **General description** | What the API offers and to whom it is addressed. | Expository | Informative | Text | Mandatory |
| **Contract** | Operations, messages, parameters and data schemas. | Descriptive | Binding | OpenAPI, AsyncAPI or Protocol Buffers specification | Mandatory |
| **Errors** | The possible errors, their meaning and the response expected from the consumer. | Descriptive | Binding | Table; schema inside the contract | Mandatory |
| **Security** | Authentication and authorization required for each operation. | Descriptive | Appellative | Security scheme inside the contract | Conditional: the API needs to identify its consumer |
| **Usage rules** | Rate limits, idempotency, pagination and other conditions that the consumer respects. | Descriptive | Appellative | List | Conditional: the API imposes usage conditions |
| **Versioning and compatibility** | How the API is versioned and which changes keep compatibility. | Descriptive | Binding | Text | Mandatory |
| **Interactions** | The order in which the operations combine to complete a use case. | Narrative | Informative | Sequence diagram | Conditional: a use case combines several operations |
| **Examples** | Complete requests and responses for the main operations. | Descriptive | Informative | Examples inside the contract | Mandatory |
| **Quick start** | The first steps to consume the API. | Instructive | Appellative | Step-by-step text with code | Optional |

## Correspondence with formats

| Block | OpenAPI | AsyncAPI | Protocol Buffers (gRPC) |
|---|---|---|---|
| **General description** | `info.title` and `info.description` | `info.title` and `info.description` | Comments of the file and of the service |
| **Contract** | `paths` and `components.schemas` | `channels`, `operations` and `components.messages` | `service`, `rpc` and `message` |
| **Errors** | 4xx and 5xx responses of each operation | Error reply messages | gRPC status codes and error details |
| **Security** | `components.securitySchemes` and `security` | `components.securitySchemes` and `security` of servers and operations | Associated documentation |
| **Usage rules** | `description` of operations and extensions | `description` of operations and extensions | Comments |
| **Versioning and compatibility** | `info.version` | `info.version` | Version in the package name |
| **Interactions** | `links` | `reply` of the operations | Streaming methods |
| **Examples** | `examples` | `examples` of the messages | Comments |
| **Quick start** | `externalDocs` | `externalDocs` | Associated documentation |

The associated documentation is a separate artifact, registered in the ArtifactCatalog.

The stable identifier of the API (API-NN) goes in the `info.x-artifact-id` field of OpenAPI and AsyncAPI, and in a comment `// x-artifact-id: API-NN` of the Protocol Buffers file. The ConsumerRegistry and the impact analysis reference the API by that identifier, even when the title or the file of the specification changes.

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **General description** | FunctionalRequirement; conversation with the consumers | Someone who does not know the system understands what the API offers and to whom it is addressed. |
| **Contract** | FunctionalRequirement; DomainModel; DecisionLogic | Each operation answers a FunctionalRequirement, each schema uses the entities and terms of the DomainModel, and the contract passes the validator of its format. |
| **Errors** | DecisionLogic; FunctionalRequirement | Each operation declares its errors, and the consumer knows what to do with each one. |
| **Security** | ArchitectureDecision; conversation with Security | Each operation declares its authentication and its authorization. |
| **Usage rules** | ArchitectureDecision; conversation with the consumers | The consumer knows the rate limits, the idempotency and the pagination without asking. |
| **Versioning and compatibility** | ArchitectureDecision; ConsumerRegistry | Given a concrete change, one can decide whether it breaks the consumers. |
| **Interactions** | ActivityModel | Each use case that combines operations shows their order. |
| **Examples** | Contract block | Each main operation has a complete request and response, valid against its schema. |
| **Quick start** | Contract and Security blocks | A first-time consumer makes a successful call by following the steps. |

## Own rules

- **One API per specification.** Each specification has its stable identifier API-NN, unique in the project, in the place that the correspondence with formats states.
- **What has no contract goes in another artifact.** Files, tables and copied elements that another system consumes without a specified interface are described in a SharedResource.
- **The tool of the format validates the contract.** Each format has its own validators: Redocly CLI or Spectral for OpenAPI, AsyncAPI CLI for AsyncAPI and buf for Protocol Buffers. A contract that did not go through a validator is delivered with a statement that it was not validated.
- **An incompatible change is decided with the consumers in view.** Before an incompatible change, the consumers are looked up in the ConsumerRegistry and Architecture analyzes the impact. The comparison tools (oasdiff for OpenAPI, `buf breaking` for Protocol Buffers) detect the incompatible changes between two versions. The change raises the major version and is recorded in the Changelog.
- **An element is retired through obsolescence.** An operation, a message or a field that will be withdrawn is first marked obsolete, with since when, its retirement date, its replacement or the statement that it has none, and a note for the consumer (Knowledge Assembly, section 6). It goes in the medium: `deprecated: true` with the extensions `x-deprecated-since`, `x-retirement-date` and `x-replaced-by` (`none` when it has no replacement) in OpenAPI and AsyncAPI; in Protocol Buffers, `option deprecated = true;` in the rpc, or `[deprecated = true]` in a field, with comments `// x-deprecated-since:`, `// x-retirement-date:` and `// x-replaced-by:` carrying the same data. The element is removed when its retirement date passes, and its consumers are reviewed before (ConsumerRegistry).
- **A version that coexists is another API.** A new version that is prepared apart and stays current next to the previous one takes its own identifier API-NN and declares `x-evolves-from` with the identifier of the original. A version that replaces the current one keeps the identifier. A version in preparation declares its state and is never published as current.
- **Contract generated from the code.** When the specification is generated from the code, the code is the source: the blocks are written in the annotations or comments that the generator reads, and the generated specification is validated in the same way.

## Example

Abridged, in OpenAPI.

```yaml
openapi: 3.1.0
info:
  title: Delivery notes API
  description: Lookup of issued delivery notes, for the logistics systems of the customers.
  version: 1.2.0
  x-artifact-id: API-03
paths:
  /delivery-notes/{number}:
    get:
      summary: Get a delivery note by its number
      description: Answers RF-112. Returns only delivery notes of the authenticated customer.
      security:
        - oauth2: [delivery-notes.read]
      parameters:
        - name: number
          in: path
          required: true
          schema: { type: string, pattern: '^R-[0-9]{8}$' }
      responses:
        '200':
          description: The delivery note.
          content:
            application/json:
              schema: { $ref: '#/components/schemas/DeliveryNote' }
              examples:
                issued:
                  value: { number: R-00012345, date: '2026-11-30', status: issued }
        '404':
          description: No delivery note with that number exists for the customer. The consumer does not retry.
components:
  schemas:
    DeliveryNote:
      type: object
      required: [number, date, status]
      properties:
        number: { type: string }
        date: { type: string, format: date }
        status: { type: string, enum: [issued, delivered, voided] }
  securitySchemes:
    oauth2:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.example.com/token
          scopes: { delivery-notes.read: Read delivery notes }
```

## References

- OpenAPI Initiative, *OpenAPI Specification*: <https://spec.openapis.org/oas/latest.html>
- *AsyncAPI Specification*: <https://www.asyncapi.com/docs/reference/specification/latest>
- Google, *Protocol Buffers*: <https://protobuf.dev/>
- Redocly CLI: <https://redocly.com/docs/cli/>; Spectral: <https://github.com/stoplightio/spectral>; oasdiff: <https://github.com/oasdiff/oasdiff>; buf: <https://buf.build/docs/>
