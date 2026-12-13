---
id: RF-001
title: Index the artifacts of a project from a configuration
status: proposed
source: C-032, C-034, C-035, C-037
related: [RF-002, RF-003, RF-004]
---

# RF-001 · Index the artifacts of a project from a configuration

## Need

As a person or an agent working on a project, I want the artifacts and the relations written in them read from the project files so that the context, impact and check queries work on what is written, without keeping a database.

## Behavior

1. The index takes its configuration from `--config FILE`, else from the file named by `ARTIFACT_INDEX_CONFIG`, else from `artifact-index.json` at the project root. A configuration with `extends` adds its own declarations to the one it extends.
2. It finds the artifacts by the path patterns of each type and, when the configuration names an ArtifactCatalog that exists, also by the locations and the Obsolete block of the catalog.
3. The identifier of an artifact comes from its header field `id`, from `x-artifact-id` in an API contract, or from the folder of an ImplementationSpecification.
4. It reads the relations from the header fields and from the blocks the configuration declares, each with its relation name, and the loose identifiers of the text as `mentions`, with file, block and line.
5. An identifier preceded by a project path (`product/C-003`) belongs to another project and is not a local reference.
6. `summary` lists the artifacts by type, the relations by name, every typed reference to an identifier that does not exist and the warnings (file without identifier, identifier used by two types).

## Acceptance criteria

### Typed relation from a block

Given RF-112 has a block Rules that names LD-04
When the index is computed
Then it holds the relation applies-rule from RF-112 to LD-04, located at the block Rules with its line

### Loose mention

Given RF-120 names LD-03 in its block Behavior
When the index is computed
Then it holds the relation mentions from RF-120 to LD-03, with the block and the line

### Identifier from a contract

Given an OpenAPI file whose info has x-artifact-id API-03
When the index is computed
Then the artifact API-03 of type API is located at that file

### Broken typed reference

Given the implementation specification of services/notes gathers LD-77, which does not exist
When summary runs
Then LD-77 is listed among the typed references to identifiers that do not exist, with its location

### Broken loose mention

Given a text names an identifier that matches a prefix and does not exist
When summary runs
Then the identifier is not listed

### Configuration that extends another

Given a project configuration that extends the domain configuration and adds a registry
When the index is computed
Then the types of the domain and the registry of the project both apply

## Scope

- Out of scope: persistence of the index between queries (C-036) and stores for modeling tools (a store with the same methods).
- Assumption, confirmed in the code: the catalog adds locations; it does not limit the search to its entries. The wording of the decision of C-037 ("by the catalog when it exists and by the paths if not") says otherwise.
