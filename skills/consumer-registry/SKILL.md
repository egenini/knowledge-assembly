---
name: consumer-registry
description: Keeps the consumer registry (ConsumerRegistry), which records which component consumes which interface of another system (an API, a SharedResource or a package) and which operations or resources it uses, and answers who consumes an interface for an impact analysis. Use when an integration between systems comes up in the work, when an interface or a shared resource is about to change and its consumers are needed, when registering, changing or removing a consumer, or when validating the registry.
compatibility: Requires Python 3.8 or later (standard library only).
metadata:
  version: "1.4"
  derived-from: artifacts/ConsumerRegistry.md
---

# Consumer registry

The registry is the folder `components/` of a repository shared by Architecture, with one Markdown file per component, `CMP-NN-name.md`. Its YAML front matter lists the interfaces the component requires. When the organization models its systems (for example in Enterprise Architect), the model is the registry: required interfaces linked to the provided ones, with a tagged value for what is used; the text view is generated from it and is not edited by hand.

The script `scripts/consumer_registry.py` (in this skill's folder) validates the registry and lists the consumers of an interface. Run it from the root of the registry repository. It needs Python 3.8 or later and uses only the standard library. It holds the rules only: `file_store.py` reads `components/` and the producer repositories, and another support (the model, the relation graph, a database) gets its own store with the same methods.

```
python <skill folder>/scripts/consumer_registry.py check [--repos-root DIR] [--lang en|es]
python <skill folder>/scripts/consumer_registry.py consumers CMP-NN INTERFACE [--uses NAME] [--lang en|es]
```

`--repos-root` is the folder with the local clones of the producer repositories; it defaults to the parent folder of the registry. Pass `--lang` in the language of the conversation.

## Authority

Whoever uses the skill acts in the Architecture role; when Architecture steps in and with what authority is in the architecture-role skill. An agent proposes each change to the registry and a person accepts it.

## Register an integration

1. Identify the consumer component and the producer component. Look for their files in `components/`; a component without a file gets one, with the next free CMP-NN and `requires: []`.
2. Identify the interface by its stable identifier in the producer: `API-NN` (declared in the specification as `x-artifact-id`), `RC-NN` (a SharedResource in `shared-resources/`) or a package with its version.
3. List what the consumer uses: `operationId` values of an OpenAPI, operations of an AsyncAPI, `rpc` names of a gRPC service, operations of the `portType` of a WSDL, or resource names of a SharedResource.
4. Add the entry to the `requires` list of the consumer, with `origin: registered` and today's date.
5. Run `check` and fix every error.
6. Propose the change to the person, with the output of `check`.

## Warn about obsolete parts

`check` compares what each consumer uses with what is current in the producer, and warns about each used operation or resource that the producer marked obsolete, with since when, its retirement date and its replacement. An entry that does not list what it uses gets a warning with every obsolete part of the interface. It reads:

| Interface | Obsolete part |
|---|---|
| OpenAPI, AsyncAPI 3 | `deprecated: true` in the operation, with `x-deprecated-since`, `x-retirement-date` and `x-replaced-by` (`none`: no replacement) |
| Protocol Buffers | `option deprecated = true;` in the rpc, with `// x-deprecated-since:`, `// x-retirement-date:` and `// x-replaced-by:` comments above it or inside it |
| WSDL 1.1 | The lines `deprecated: true`, `x-deprecated-since:`, `x-retirement-date:` and `x-replaced-by:` in the `documentation` of the operation of the `portType` |
| SharedResource | `deprecated: true`, `deprecated-since`, `retirement-date` and `replaced-by` in the entry of the resource |

For each warning, tell the consumer's owner what it uses, until when and what replaces it, and review with Architecture what else relates to it (Knowledge Assembly, section 6, Review of what is related).

## Answer who consumes an interface

During an impact analysis, once the code has been followed up to the interface that changes:

1. Run `consumers CMP-NN INTERFACE`, with `--uses NAME` when the change touches one operation or resource. A consumer that does not list what it uses always appears.
2. For a SharedResource, read its Compatibility block to tell whether the change breaks each consumer.
3. Report the consumers found and, for each one, whether the change breaks it.

## Structure of each file

| Block | In the file | Acceptance criterion |
|---|---|---|
| Component | `id`, `name`, `system`, `repository` | The id (CMP-NN) is unique and starts the file name; the repository exists. |
| Required interfaces | `requires`: `producer`, `interface`, `uses`, `origin` (`registered`, `model`, `manifest`), `date` | Each reference points to a component of the registry and to an identifier that exists in its repository; each used name exists in that interface. |
| Notes | Body of the file | Each note refers to an interface of the list. Optional. |

An interface is identified by the pair producer and identifier (`CMP-02` and `RC-03`): artifact identifiers are unique within a project, not across projects. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The producer repository is not cloned locally | `check` warns and skips that interface; clone it under `--repos-root` to check it. |
| The interface is a package | `check` lists it as not checked locally; its entries come from the manifests (`origin: manifest`). |
| An integration is retired | Remove the entry; the history stays in version control. |
| A name changes | Change only `name`; identifiers never change and are never reused. |

## Writing rules

- Reference by stable identifier, never by name; a name only accompanies an identifier so it can be read.
- One file per component, including producers that consume nothing, so they can be referenced.
- State things positively: each note says what something is or does.
