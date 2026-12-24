---
name: api-specification
description: Drafts, changes and checks the specification of an API the system exposes to other systems (API) - an OpenAPI, AsyncAPI, Protocol Buffers or WSDL contract with its stable identifier, errors, security, usage rules, versioning and examples. Use when the system is about to expose an interface to another system, when an API contract (openapi.yaml, asyncapi.yaml, .proto, .wsdl) is drafted, changed or reviewed, when a change may break the consumers of an API, or when an API must be validated.
metadata:
  version: "1.2"
  derived-from: artifacts/API.md
---

# API specification

The API is the contract the system offers to other systems: the system commits to what it states, and its consumers rely on it. Its source is a machine-readable specification: OpenAPI for request-response interfaces, AsyncAPI for events and messages, Protocol Buffers for gRPC, WSDL for SOAP. Each API has a stable identifier, API-NN, unique in the project.

## Authority

Whoever drafts acts in the Design role; the design-role skill says when Design steps in and with what authority. You deliver every contract and every change as a proposal; a person with authority over Design accepts it. An incompatible change also needs Architecture's impact analysis (architecture-role skill).

## Draft an API

1. Gather the sources: the functional requirements (FunctionalRequirement) the API serves, the domain model (DomainModel), the decision logic (DecisionLogic), the architecture decisions in force (ArchitectureDecision), the activity models (ActivityModel) of the use cases, and what the consumers said in the conversation.
2. Choose the format by the kind of interface: OpenAPI, AsyncAPI, Protocol Buffers or WSDL. When the project generates the specification from the code, write the blocks in the annotations or comments the generator reads.
3. Give it the next free identifier API-NN of the project and write it where the format says (Structure, below).
4. Write the blocks in order, meeting their acceptance criteria. Cite in each operation the requirement it answers.
5. Validate the contract with the tool of its format (Tools, below) and fix every error.
6. Apply `references/writing-rules.md`.
7. Deliver it as a proposal, with the sources used, the validation result and the gaps.

## Change an API

1. List its consumers with the consumer-registry skill, by its API-NN.
2. Make the change in the specification.
3. Compare the new version with the previous one with the comparison tool of its format, or by reading both when there is none, and decide whether the change is compatible according to the Versioning and compatibility block.
4. A compatible change raises the minor or patch version. An incompatible one raises the major version and goes to Architecture with the list of affected consumers before it is accepted.
5. Validate, and deliver the change as a proposal with the comparison result. The change goes into the change log (Changelog) of the version that ships it.

## Structure

| Block | OpenAPI / AsyncAPI / Protocol Buffers / WSDL 1.1 | Acceptance criterion | Required |
|---|---|---|---|
| General description | `info.title`, `info.description`, `info.contact` / same / file and service comments / `documentation` of `definitions` and `service` | Someone who does not know the system understands what the API offers and to whom, and knows whom to ask. | Yes |
| Identifier | `info.x-artifact-id` / same / comment `// x-artifact-id: API-NN` / line `x-artifact-id: API-NN` in the `documentation` of `definitions` | API-NN, unique in the project, unchanged when the title or the file changes. | Yes |
| Contract | `servers`, `paths`, `components.schemas` / `servers`, `channels`, `operations`, `components.messages` / `service`, `rpc`, `message` / `types`, `message`, `portType`, `binding`, `service` | Each operation answers a FunctionalRequirement, each schema uses the entities and terms of the DomainModel, the contract passes the validator of its format, and the consumer knows the address of each environment. | Yes |
| Errors | 4xx and 5xx responses / error reply messages / gRPC status codes and error details / `fault` of each operation with a reply, and its `documentation` | Each operation declares its errors, and the consumer knows what to do with each one. | Yes |
| Security | `components.securitySchemes`, `security` / same / associated documentation / WS-Policy policies with `wsp:PolicyReference`, or associated documentation | Each operation declares its authentication and authorization. | When the API identifies its consumer |
| Usage rules | `description` of operations, extensions / same / comments / `documentation` of the operations | The consumer knows the rate limits, idempotency and pagination without asking. | When the API imposes conditions |
| Versioning and compatibility | `info.version` and the description / same / version in the package name / version in the `targetNamespace` and `documentation` of `definitions` | Given a concrete change, one can decide whether it breaks consumers. | Yes |
| Interactions | `links` / `reply` / streaming methods / associated documentation | Each use case that combines operations shows their order. | When a use case combines operations |
| Examples | `examples` / message `examples` / comments / associated documentation | Each main operation has a full request and response, valid against its schema. | Yes |
| Quick start | `externalDocs` / same / associated documentation / associated documentation | A first-time consumer makes a successful call by following the steps. | Optional |

A complete example is in `references/example.md`.

## Tools

Each format has its own tools. Use the one the project already has installed and say which one you used. Installing or downloading a tool is the person's decision: when none is available, propose one and deliver the contract saying it was not validated.

| Format | Validate | Detect incompatible changes |
|---|---|---|
| OpenAPI | Redocly CLI (`redocly lint`), Spectral (`spectral lint`) | oasdiff (`oasdiff breaking`) |
| AsyncAPI | AsyncAPI CLI (`asyncapi validate`) | AsyncAPI CLI (`asyncapi diff`) |
| Protocol Buffers | buf (`buf lint`) | buf (`buf breaking`) |
| WSDL | Apache CXF (`wsdlvalidator`) | None listed: read both versions |

## Special cases

| Situation | What to do |
|---|---|
| What another system consumes has no interface: a file, a table or a copied element | It is not an API: describe it in a SharedResource. |
| A required source does not exist (for example, no FunctionalRequirement for an operation) | Write the operation with what exists and report the missing source; do not invent the requirement. |
| The specification is generated from the code | The code is the source: change the annotations, regenerate and validate the result. |
| The consumers are not registered | Tell Architecture: it registers them with the consumer-registry skill before an incompatible change is decided. |
| The organization models the API in a modeling tool | The model rules; the specification follows its identifiers. |
| An operation, message or field will be withdrawn | Mark it obsolete first: `deprecated: true` with `x-deprecated-since`, `x-retirement-date`, `x-replaced-by` (`none` when it has no replacement) and a note in its description; in Protocol Buffers, `option deprecated = true;` in the rpc or `[deprecated = true]` in a field, with comments `// x-deprecated-since:`, `// x-retirement-date:` and `// x-replaced-by:`; in WSDL, the lines `deprecated: true`, `x-deprecated-since:`, `x-retirement-date:` and `x-replaced-by:` in the `documentation` of the operation or message, or in the `xs:documentation` of the field. The consumer-registry check warns each consumer that uses it. Remove it when the retirement date passes. List its consumers with the consumer-registry skill and review what relates to it before. |
| A new version will stay current next to the previous one | It is another API: give it its own API-NN and declare `x-evolves-from` with the original. A version that replaces the current one keeps the identifier. |
| A version is still being prepared | Declare its state and keep it apart from the current one; never publish it as current. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
