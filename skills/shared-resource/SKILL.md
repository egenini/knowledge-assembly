---
name: shared-resource
description: Drafts, changes and checks the description of resources a system shares with other systems without an interface contract (SharedResource) - files exchanged, shared database tables or elements another project copies, such as a catalog - grouped by purpose, with their location, producer, schema, exchange rules, compatibility and synchronization. Use when another system reads a file or table of this system or copies one of its elements, when such a resource is about to change, when Architecture asks the producer for its SharedResource, or when shared resources must be validated.
metadata:
  version: "1.1"
  derived-from: artifacts/SharedResource.md
---

# Shared resource

A SharedResource is the producer's commitment about resources other systems consume without an interface contract: files, shared tables or copied elements. It groups the resources shared for one purpose. Each one is a Markdown file with a YAML header in the folder `shared-resources/` of the producer's project, named `RC-NN-purpose.md`, with an id unique in the project. Its consumers are not in it: Architecture registers them in the ConsumerRegistry (consumer-registry skill).

## Authority

Whoever drafts acts in the Design role; the design-role skill says when Design steps in and with what authority. You deliver every SharedResource and every change as a proposal; a person with authority over Design accepts it.
An incompatible change also needs Architecture's impact analysis.

## Draft a SharedResource

1. Gather the sources: the functional requirements (FunctionalRequirement) and architecture decisions (ArchitectureDecision) behind the exchange, the domain (DomainModel) and data models, what Construction knows of where the resources live, and what the consumers said in the conversation.
2. Decide the purpose. One purpose, one artifact: a resource is in a single SharedResource, and the artifact has a single producer. If the purpose already has a SharedResource, add the resource to it.
3. Take the next free id RC-NN of the project (look at the files in `shared-resources/`) and create `shared-resources/RC-NN-purpose.md`, the purpose in lowercase with hyphens.
4. Write the header and the sections in order, meeting the acceptance criteria. When another artifact already defines a structure (for example the data model), reference it by id instead of copying it.
5. Apply `references/writing-rules.md`.
6. Tell Architecture which consumers use which resources, so it registers them.
7. Deliver it as a proposal, with the sources used and the gaps.

## Change a SharedResource

1. List its consumers with the consumer-registry skill, by its RC-NN.
2. Decide with the Compatibility block whether the change breaks them.
3. An incompatible change goes to Architecture with the list of affected consumers before it is accepted, and goes into the change log (Changelog) of the version that ships it.
4. A resource or field that will be withdrawn is marked obsolete first in its entry (`deprecated: true`, `deprecated-since`, `retirement-date`, `replaced-by` or `replaced-by: none`, and a note), and removed when the retirement date passes; review its consumers and what relates to it before.
5. A new version that stays current next to the previous one is another SharedResource, with its own RC-NN and `evolves-from` toward the original.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identifier | `id` (RC-NN), also the start of the file name | Unique in the project. | Yes |
| General description | `title` and `## Descripción general` / `## General description` | Someone who does not know the resources understands what they are shared for, and every resource serves that purpose. | Yes |
| Resources | `resources` list: `name`, `kind` (`file`, `table`, `copy` or other), `location` | The location of each resource is enough to find it without asking. | Yes |
| Producer | `producer` | Names a single system. | Yes |
| Schema or format | `## Esquema o formato`, one subsection per resource | Each resource has its schema; each field has a type and valid values, or the block references the artifact that defines them. | Yes |
| Exchange rules | `## Reglas de intercambio` | A new consumer knows when to read each resource and what it may do with it. | When the exchange has conditions |
| Compatibility | `## Compatibilidad` | Given a concrete change, one can decide whether it breaks consumers. | Yes |
| Synchronization | `## Sincronización` | Whoever keeps the copy can update it by following the steps. | When a resource is a copied element |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The resource is exchanged through a specified interface (OpenAPI, AsyncAPI, Protocol Buffers, WSDL) | It is not a SharedResource: use the api-specification skill. |
| The consumer copied an element and the producer never declared it | Draft the SharedResource from what the consumer copied and confirm it with the producer's Design role. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `shared-resources/` folder | Create it with the first SharedResource. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
