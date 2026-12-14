---
name: artifact-index
description: Indexes the artifacts of a project (requirements, decisions, rules, contracts, models, test guides, questions) and the relations between them, answers two queries - the context an element needs to work on it, and the impact of changing it (what references it, transitively through the relations that propagate, plus the consumers of other systems) - and validates the artifacts (broken references, currency, catalog, mandatory fields and blocks, requirements no test verifies, acceptance criteria, rules and operations without a case). Use before working on an artifact or coding a component (to gather the rules, decisions and constraints that apply), before changing an artifact, an API or a shared resource (to know what must be reviewed), when asked what references, uses or depends on an element, when asked which identifiers are referenced but do not exist, or before delivering a change or adopting the framework in a project, to check the artifacts.
license: MIT (scripts) and CC-BY-4.0 (text); see LICENSE and LICENSE-CC-BY-4.0.txt
compatibility: Requires Python 3.8 or later (standard library only).
metadata:
  version: "0.5"
---

# Artifact index

The index reads the artifacts of a project and the relations written in them, answers two queries and validates the artifacts:

- **context**: what an element needs to work on it. Its outgoing relations (the rules it applies, its origin, what it gathers), the chain of replacement up to the current artifact and the incoming constraints (for example, the architecture decisions and the non-functional requirements related to it).
- **impact**: what must be reviewed if an element changes. The artifacts that reference it, transitively and grouped by distance, with the relation through which each one was reached; the relations that do not propagate, such as `related`, only at distance 1; the loose mentions apart, as a weaker signal; and the components of other systems that consume it, from the consumer registry.

- **check**: validates the graph, the currency, the catalog, the structure of each artifact against the rules of its type, the gross coverage and the fine coverage, and reports each finding as an error or a warning.

The queries show only what is current: an obsolete artifact reached appears with its replacement, and an obsolete artifact that references the element does not need to change. They report the identifiers referenced by a typed relation that do not exist.

The script `scripts/artifact_index.py` (in this skill's folder) computes the index on each query by reading the files; it keeps no database. It holds the rules only: `file_store.py` reads the files, and another support (a modeling tool, a database) gets its own store with the same methods.

```
python <skill folder>/scripts/artifact_index.py [--lang en|es] context ID|PATH [ID|PATH ...] [--depth N] [--content] [--json]
python <skill folder>/scripts/artifact_index.py [--lang en|es] impact ID|PATH [--depth N] [--content] [--json]
python <skill folder>/scripts/artifact_index.py [--lang en|es] check [ID|PATH ...] [--json]
python <skill folder>/scripts/artifact_index.py [--lang en|es] summary [--json]
```

Run it from the project root, or pass `--root`. Pass `--lang` with the language of the conversation.

## Configuration

The index needs a configuration that says which identifier prefixes exist, where the artifacts of each type are and which relations to read. It looks for it in this order: `--config FILE`, the file named by the `ARTIFACT_INDEX_CONFIG` environment variable, and `artifact-index.json` at the project root.

A project usually extends the configuration of its domain and adds what is its own:

```json
{
  "format": "artifact-index/1",
  "extends": "../knowledge-assembly/domains/software-development.index.json",
  "registry": { "path": "../architecture-registry/components", "component": "CMP-04" }
}
```

The format is described in `references/configuration.md`; a small configuration for another domain is in `references/example-config.json`. When the project has no configuration, propose one built from the folders and the identifiers that the project already uses, and let the person confirm it before writing it.

## Queries

### Context

Use it before working on an element: writing or changing an artifact, coding a component, answering a question about it.

1. Run `context` with the identifiers of the element (`context RF-112`) or with a path. A path to a file that is an artifact gives that artifact; a path to a code file gives the component whose folder has the implementation specification.
2. Read the artifacts it lists before working. Use `--content` to receive their text in the same output instead of opening each file.
3. When the element was obsolete, work on the current one the output names, and say so.
4. Use `--depth 2` or more when one step falls short, for example to reach the rules of the requirements a component gathers.

### Impact

Use it before changing an element, and to answer "what uses this?" or "what breaks if this changes?".

1. Run `impact` with the identifier of the element.
2. Present the result by distance: distance 1 must be reviewed; farther distances are reviewed if the change reaches them through the relation shown.
3. Present the loose mentions apart: a mention in a text may need an update of the wording, but it is not a dependency.
4. When the element is an interface (API or shared resource), the consumers of other systems come from the consumer registry, with the operations or resources they use. If the output says the registry is not configured, say that the consumers of other systems are unknown.
5. Use `--depth` to limit the distance when the result is too large.
6. When the element is obsolete, the result says so and names its current replacement: it serves to find who still uses the obsolete one, and each artifact at distance 1 is marked with the replacement it must move to. To change the replacement, ask for its impact.

### Check

Use it before delivering a change, after adopting the framework in a project, and when asked whether the artifacts are in order.

1. Run `check` for the whole project, or `check ID|PATH ...` for the artifacts of a change and what they reference directly.
2. It reports five families of findings:
   - **graph**: typed references to identifiers that do not exist, identifiers of a type the relation does not accept (read as mentions), replacements that do not exist, replacement cycles, the same identifier in two types, references and mentions of obsolete artifacts from current ones;
   - **currency**: obsolete artifacts that must name a replacement and do not, chains of replacement that reach no current artifact, invalid dates, retirement dates passed in artifacts still referenced;
   - **catalog**: artifacts that are not in the catalog, catalog locations that do not exist, a currency in the catalog that contradicts the header, obsolete rows without replacement;
   - **structure**: header fields, status values and mandatory blocks that the configuration declares for the type, and the identifier at the start of the file name;
   - **coverage**: current requirements that no current test case verifies; and, with `coverage.fine`, each acceptance criterion, rule or operation that the coverage of its test cases does not name. Whether each case verifies what it names is reviewed by an agent with the test-cases skill (C-040).
3. Errors are defects to correct; warnings deserve a look. It exits with 1 when there are errors, so it can run in continuous integration or in a hook.
4. Present the findings grouped by artifact, and propose each correction through the skill of the artifact; do not correct on your own.
5. An obsolete artifact keeps its content as history: its structure is not checked.
6. Whether each acceptance criterion, each condition of a rule and each operation of a contract has its own test case is not checked here: that needs reading the cases, with the test-cases skill.

### Summary

`summary` shows what the index read: artifacts by type, relations by name, every typed reference to an identifier that does not exist, the exclusions applied with the files they left out, and the warnings (files without an identifier, an identifier used by two types). Run it after writing or changing the configuration, and when a query does not find an artifact that exists: it may be inside a folder that `exclude` leaves out (see `references/configuration.md`).

## Reading the output

- Each artifact appears as `**ID** · type · title (status) — location`. The relation comes first, with where it is written (file, block or header field, line).
- The identifiers referenced that do not exist are listed at the end; propose creating the artifact or correcting the reference, without editing on your own.
- A loose identifier that does not exist is not reported: loose text can match the pattern by chance (an example customer `C-01`, a delivery note number).
- `--json` gives the same result for other tools.

## Rules

- The index reads; it does not change any artifact. A change that the queries suggest goes through the skill of the artifact and the role that owns it.
- Reference artifacts by identifier when talking about them, with their title so the person can read it.
- An identifier with a project path in front (`product/C-003`) belongs to another project and is not read as a local reference.
