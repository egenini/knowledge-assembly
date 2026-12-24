# Configuration of the artifact index

Format `artifact-index/1`. The configuration is a JSON file. Its format is a contract between the skill and whoever publishes a configuration (a framework for its domain, a project): the number after the slash changes only when a configuration written for the previous version stops being read the same way.

## Fields

| Field | Content |
|---|---|
| `format` | `artifact-index/1`. Mandatory. |
| `extends` | Path of another configuration that this one extends, relative to this file. Optional. |
| `exclude` | Glob patterns, relative to the project root, of files the index does not read. Optional. |
| `types` | The types of artifact, each with its prefix and where its artifacts are. |
| `status` | The header field that carries the status and the values that make an artifact obsolete. |
| `replacement` | Name of the relation that says that an artifact replaces another one (new → old). Default `replaces`. |
| `relations` | The relations the index reads, each from a header field, from a block, or from both. |
| `constraints` | Prefixes or type names whose incoming relations the context query shows as constraints. |
| `mentions` | `true` to read the identifiers written loose in the text as `mentions`. Default `true`. |
| `code` | Links with the code: the file name of the implementation specification of a component. |
| `catalog` | Location and columns of the artifact catalog, when the project has one. |
| `coverage` | Which types the check command expects to be verified, with which statuses and through which relations. |
| `registry` | Folder of the consumer registry and the component identifier of this project. |

Every path inside `types`, `exclude`, `catalog` and `registry` is relative to the project root.

## Exclusions

The index never reads the `.git` folder. Every other exclusion is declared in `exclude`: a file that a pattern of `paths` finds and that matches a pattern of `exclude` is left out, unless a pattern that starts with `!` brings it back. In the patterns, `**` crosses folders and `*` and `?` do not, as in `paths`.

```json
"exclude": ["**/.*/**", "**/node_modules/**", "**/tests/fixtures/**", "vendor/**"]
```

- `**/.*/**` leaves out every folder whose name starts with a dot (`.github`, `.vscode`).
- A pattern that starts with `!` brings back the files it matches, even when another pattern excludes them. A project uses it to read a folder that the configuration it extends excludes, for example `"!.docs/**"` to keep artifacts in `.docs`.
- A catalog entry that locates an artifact inside an excluded folder is kept, with the location the catalog gives: the catalog registers it on purpose.
- `summary` lists the patterns applied and the files they left out, so that an exclusion too wide shows.

## Types

Each element of `types` is one of these:

| Kind | Fields | Example |
|---|---|---|
| One file per artifact | `prefix`, `type`, `paths` (glob patterns); optional `id-in` | `{"prefix": "RF", "type": "FunctionalRequirement", "paths": ["requirements/RF-*.md"]}` |
| Rows of a table | `prefix`, `type`, `paths`, `"rows": true`; optional `row-relation` | `{"prefix": "OS", "type": "ServiceObjectives", "paths": ["docs/service-objectives.md"], "rows": true}` |
| A single artifact without identifier | `id` (fixed), `type`, `paths` | `{"id": "CHANGELOG", "type": "Changelog", "paths": ["CHANGELOG.md"]}` |
| Identifiers of another system | `prefix`, `type`, `"external": true` | `{"prefix": "CMP", "type": "Component", "external": true}` |

- The identifier of a file is, in this order: the `id` field of its YAML header; the identifier written after the key named by `id-in` (`x-artifact-id: API-03` in OpenAPI or AsyncAPI, `// x-artifact-id: API-03` in Protocol Buffers, a line in the `documentation` of a WSDL); the identifier at the start of the file name; for a `.dmn` file, the `id` of its `decision`.
- The title is the `title`, `question` or `name` field of the header, `info.title` in a contract, the name of a DMN decision, or the first level-one heading without the identifier.
- A row artifact has its identifier in the first cell and its title in the second. The other identifiers of the row are relations named by `row-relation.name` (default `mentions`); with `"reverse": true` they go from the other identifier to the row (`EXT-02` in a row whose Used by column says `RNF-007` gives `RNF-007 relies-on EXT-02`).
- An external identifier is never reported as missing.
- A type with an empty `paths` list reads nothing; a project uses it to switch off a type of the configuration it extends.

### Structure rules for the check command

A type can declare what the check command verifies in each of its artifacts. Every field is optional.

| Field | Content |
|---|---|
| `required-fields` | Header fields that must be present and not empty, in Markdown artifacts. |
| `statuses` | Valid values of the status field. |
| `required-blocks` | Blocks that must appear as a heading, each with its title per language; `when-status` limits a block to some statuses. |
| `date-fields` | Header fields that must be dates in YYYY-MM-DD format. |
| `id-in-file-name` | `false` when the file name does not have to start with the identifier. Default `true`. |

```json
{
  "prefix": "C", "type": "Question", "paths": ["questions/C-*.md"],
  "required-fields": ["id", "question", "status"],
  "statuses": ["open", "waiting", "proposed", "decided", "discarded"],
  "date-fields": ["created"],
  "required-blocks": [
    { "en": "Context", "es": "Contexto" },
    { "en": "Current state", "es": "Estado actual", "when-status": ["open", "waiting"] },
    { "en": "Log", "es": "Registro" }
  ]
}
```

The implementation specifications of the components take the same rules from `code.component-rules`.

## Status

```json
"status": {
  "field": "status",
  "current": ["proposed", "accepted"],
  "obsolete": ["superseded", "deprecated", "discarded"]
}
```

Two optional fields serve the check command: `needs-replacement`, the statuses whose artifacts must name a replacement (`superseded`, but not `discarded`), and `retirement-field`, the header field with the retirement date of an artifact, which is an error when it has passed and current artifacts still reference the artifact.

An artifact is obsolete when its status is one of `obsolete` (case-insensitive) or when the catalog lists it among the obsolete ones. Every other artifact is current, also one without status; `current` lists the known values for whoever reads the configuration. The replacement of an obsolete artifact comes from the relation named by `replacement`, written in either direction (`replaces` in the new one, `replaced-by` in the old one, as `inverse-field`), or from the catalog.

## Relations

```json
{ "name": "replaces", "field": "replaces", "inverse-field": "replaced-by", "same-type": true }
{ "name": "applies-rule", "block": { "en": "Rules", "es": "Reglas" }, "in-types": ["RF"], "target-types": ["LD"] }
{ "name": "verifies", "field": "covers", "block": { "en": "Coverage", "es": "Cobertura" }, "in-types": ["GEC"] }
```

- `field`: every identifier in that header field (scalar, list, or list of mappings) is a relation from the artifact to it.
- `inverse-field`: every identifier in that header field is a relation from it to the artifact.
- `block`: every identifier inside a section whose heading is one of the titles, with its subsections, is a relation from the artifact to it. The titles are given per language, because the artifacts of a project are written in its language.
- `in-types`: prefixes, fixed ids or type names where the relation is read; empty or absent means every type.
- `target-types`: prefixes or type names the relation accepts as its target; absent means every type. A target of another type is read as a mention, with its location, and `check` warns with the type expected, also when the target does not exist.
- `same-type`: `true` when the target must be of the same type as the source, as in a replacement. The replacements the catalog declares are not restricted: an incorporated artifact can be replaced by an artifact of another type.
- `propagates`: `false` when the impact query follows the relation only from the element asked for, at distance 1: what it reaches appears, and the walk does not go on from it. Absent or `true`, the walk goes on. Criterion: a relation propagates when it expresses a dependency, that is, the source was built on the content of the target, so a change of the target can force a change of the source and of what depends on it (`applies-rule`, `verifies`, `origin`, `evolves-from`, `depends-on`). It does not propagate when it only says that two elements share a topic (`related`) or records history (`arises-from`, `recorded-in`). The configuration of the domain sets the value of each relation; a project overrides it in its own configuration, and an override that repeats across projects is a signal to change the domain.
- An identifier outside the known blocks is a `mentions` relation, with the heading and the line where it appears, unless the artifact already has a typed relation to it.
- The relations are stored in the direction they are written; the impact query walks them backwards.
- When two configurations are merged, a relation replaces the one with the same name.

## Code

```json
"code": { "component-spec": "implementation-spec.md", "component-type": "ImplementationSpecification", "component-relation": "gathers" }
```

Each file with the name `component-spec` is the artifact of its component; its identifier is the path of the component folder (`services/notes`). Every identifier written in it is a `gathers` relation, except inside known blocks. A query with the path of a file inside that folder resolves to the component.

## Catalog

```json
"catalog": {
  "path": "docs/artifact-catalog.md",
  "entries": { "en": "Entries", "es": "Entradas" },
  "obsolete": { "en": "Obsolete", "es": "Obsoletos" },
  "columns": {
    "id": { "en": "Id", "es": "Id" }, "type": { "en": "Type", "es": "Tipo" },
    "title": { "en": "Title", "es": "Título" }, "location": { "en": "Location", "es": "Ubicación" },
    "currency": { "en": "Currency", "es": "Vigencia" }, "replacement": { "en": "Replacement", "es": "Reemplazo" },
    "date": { "en": "Date", "es": "Fecha" }
  }
}
```

An entry of an artifact that the paths did not find (one that lives in a tool or a wiki) is added with the location the catalog gives. An entry of an artifact that was found completes its title and, when its header has no status, its currency. A row of the obsolete block marks the artifact obsolete and gives its replacement; a row whose replacement cell is empty or a dash is an error of the check command, and any other text (such as "none") says that it has none.

## Coverage

```json
"coverage": { "types": ["RF", "RNF"], "statuses": ["accepted"], "relations": ["verifies"] }
```

The check command warns about each current artifact of those types (prefixes or type names), with one of those statuses when `statuses` is given, that no current artifact reaches through one of those relations.

`fine` adds fine coverage: each element of an artifact (an acceptance criterion, a rule, an operation) must be named in the coverage of a current artifact that reaches it through one of the `relations`. The coverage read is the block of that relation (`Coverage` for `verifies`), and an element is named when a line has the identifier of the artifact and the name of the element; a line that lists it as not covered counts too.

```json
"fine": [
  { "types": ["RF"], "element": { "en": "acceptance criterion", "es": "criterio de aceptación" },
    "block": { "en": "Acceptance criteria", "es": "Criterios de aceptación" }, "from": "subheadings", "statuses": ["accepted"] },
  { "types": ["LD"], "element": { "en": "rule", "es": "regla" }, "block": { "en": "Rules", "es": "Reglas" },
    "from": "table-column", "column": "#", "name-pattern": "(?:rule|regla|#)\\s*{name}", "statuses": ["accepted"] },
  { "types": ["API"], "element": { "en": "operation", "es": "operación" }, "from": "pattern",
    "pattern": "operationId[\"']?\\s*:\\s*[\"']?([A-Za-z0-9_.-]+)" }
]
```

- `types`, `statuses`: which artifacts are checked, as in gross coverage; without `statuses`, every current one.
- `element`: the name of the element in the messages, per language.
- `from`: how the elements are read. `subheadings`: the headings of the first level inside `block`, and the `Scenario:` lines of a Gherkin block. `table-column`: the values of `column` in the tables of `block`, or the row number when the table has no such column. `pattern`: the first group of the regular expression `pattern` over the whole artifact, such as the operationId of each operation of an OpenAPI contract.
- `name-pattern`: how the coverage names an element, a regular expression where `{name}` is the name; by default, the name itself, without distinguishing case.
- An artifact that no current artifact reaches gets no fine warnings when gross coverage already warns about it.

## Registry

```json
"registry": { "path": "../architecture-registry/components", "component": "CMP-04", "interfaces": ["API", "RC"] }
```

`path` is the folder with one Markdown file per component, whose header lists the interfaces it `requires` (`producer`, `interface`, `uses`). `component` is the identifier of this project in the registry, or a list when the project has several components. The impact of an artifact whose prefix is in `interfaces`, or that reaches one, lists the components that require it. Without `path` and `component`, the impact says that the consumers of other systems are unknown.

## Merging

A configuration with `extends` starts from the one it names and overrides it: the elements of `types` replace the ones with the same prefix (or fixed id), the elements of `relations` replace the ones with the same name, the mappings (`status`, `code`, `catalog`, `registry`, `coverage`) are merged by key, the patterns of `exclude` are added to the ones inherited, and the rest is replaced.
