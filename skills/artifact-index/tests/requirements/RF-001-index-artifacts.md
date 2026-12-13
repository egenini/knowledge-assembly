---
id: RF-001
title: Index the artifacts of a project from a configuration
status: proposed
source: C-032, C-034, C-035, C-037, C-042, C-043
related: [RF-002, RF-003, RF-004]
---

# RF-001 · Index the artifacts of a project from a configuration

## Need

As a person or an agent working on a project, I want the artifacts and the relations written in them read from the project files so that the context, impact and check queries work on what is written, without keeping a database.

## Behavior

1. The index takes its configuration from `--config FILE`, else from the file named by `ARTIFACT_INDEX_CONFIG`, else from `artifact-index.json` at the project root. A configuration with `extends` adds its own declarations to the one it extends.
2. It finds the artifacts by the path patterns of each type, leaving out .git and the files that match a pattern of `exclude` (unless a pattern that starts with `!` brings them back), and, when the configuration names an ArtifactCatalog that exists, also by the locations and the Obsolete block of the catalog.
3. The identifier of an artifact comes from its header field `id`, from `x-artifact-id` in an API contract, or from the folder of an ImplementationSpecification.
4. It reads the relations from the header fields and from the blocks the configuration declares, each with its relation name; a target whose type the relation does not accept (`target-types`, `same-type`) is read as a mention, and the loose identifiers of the text as `mentions`, with file, block and line.
5. An identifier preceded by a project path (`product/C-003`) belongs to another project and is not a local reference.
6. `summary` lists the artifacts by type, the relations by name, every typed reference to an identifier that does not exist, the exclusions applied with the files they left out, and the warnings (file without identifier, identifier used by two types).
7. With `extends`, the patterns of `exclude` are added to the inherited ones.
8. In `summary`, an artifact known only by a row of the catalog, without type, is counted as "only in the catalog, without type".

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

### Target of another type

Given the block Rules of RF-112 names C-002, a Question, and applies-rule accepts only DecisionLogic
When the index is computed
Then RF-112 does not apply C-002, and C-002 appears among the loose mentions of RF-112

### Replacement declared by the catalog

Given the catalog declares that the incorporated document DOC-07 is replaced by RF-112
When the index is computed
Then RF-112 replaces DOC-07 with no warning about the type

### Artifact only in the catalog

Given an obsolete row of the catalog for DOC-08, which no file holds
When summary runs
Then DOC-08 is counted as only in the catalog, without type

### Exclusion of the project

Given a contract under tests/fixtures/ and a project configuration that excludes `**/tests/fixtures/**`
When the index is computed
Then the contract is not in the index

### Exclusion of the domain added to the one of the project

Given a contract under .github/, a domain configuration that excludes `**/.*/**` and a project configuration that extends it with its own exclusion
When the index is computed
Then the contract is not in the index and both patterns apply

### Exclusions in summary

Given two contracts left out by exclusions
When summary runs
Then it lists the patterns applied and the two files, with their count

### Without the exclusion

Given a contract under tests/fixtures/ and no pattern that excludes it
When the index is computed
Then the contract is in the index

### Bring back an excluded folder

Given the domain excludes `**/.*/**` and the project adds `!.github/**`
When the index is computed
Then the contract under .github/ is in the index

## Scope

- Out of scope: persistence of the index between queries (C-036) and stores for modeling tools (a store with the same methods).
- Assumption, confirmed in the code: the catalog adds locations; it does not limit the search to its entries. The wording of the decision of C-037 ("by the catalog when it exists and by the paths if not") says otherwise.
