# Configuration of the artifact index

Format `artifact-index/1`. The configuration is a JSON file. Its format is a contract between the skill and whoever publishes a configuration (a framework for its domain, a project): the number after the slash changes only when a configuration written for the previous version stops being read the same way.

## Fields

| Field | Content |
|---|---|
| `format` | `artifact-index/1`. Mandatory. |
| `extends` | Path of another configuration that this one extends, relative to this file. Optional. |
| `types` | The types of artifact, each with its prefix and where its artifacts are. |
| `status` | The header field that carries the status and the values that make an artifact obsolete. |
| `replacement` | Name of the relation that says that an artifact replaces another one (new → old). Default `replaces`. |
| `relations` | The relations the index reads, each from a header field, from a block, or from both. |
| `constraints` | Prefixes or type names whose incoming relations the context query shows as constraints. |
| `mentions` | `true` to read the identifiers written loose in the text as `mentions`. Default `true`. |
| `code` | Links with the code: the file name of the implementation specification of a component. |
| `catalog` | Location and columns of the artifact catalog, when the project has one. |
| `registry` | Folder of the consumer registry and the component identifier of this project. |

Every path inside `types`, `catalog` and `registry` is relative to the project root.

## Types

Each element of `types` is one of these:

| Kind | Fields | Example |
|---|---|---|
| One file per artifact | `prefix`, `type`, `paths` (glob patterns); optional `id-in` | `{"prefix": "RF", "type": "FunctionalRequirement", "paths": ["requirements/RF-*.md"]}` |
| Rows of a table | `prefix`, `type`, `paths`, `"rows": true`; optional `row-relation` | `{"prefix": "OS", "type": "ServiceObjectives", "paths": ["docs/service-objectives.md"], "rows": true}` |
| A single document without identifier | `id` (fixed), `type`, `paths` | `{"id": "CHANGELOG", "type": "Changelog", "paths": ["CHANGELOG.md"]}` |
| Identifiers of another system | `prefix`, `type`, `"external": true` | `{"prefix": "CMP", "type": "Component", "external": true}` |

- The identifier of a file is, in this order: the `id` field of its YAML header; the identifier written after the key named by `id-in` (`x-artifact-id: API-03` in OpenAPI or AsyncAPI, `// x-artifact-id: API-03` in Protocol Buffers); the identifier at the start of the file name; for a `.dmn` file, the `id` of its `decision`.
- The title is the `title`, `question` or `name` field of the header, `info.title` in a contract, the name of a DMN decision, or the first level-one heading without the identifier.
- A row artifact has its identifier in the first cell and its title in the second. The other identifiers of the row are relations named by `row-relation.name` (default `mentions`); with `"reverse": true` they go from the other identifier to the row (`EXT-02` in a row whose Used by column says `RNF-007` gives `RNF-007 relies-on EXT-02`).
- An external identifier is never reported as missing.
- A type with an empty `paths` list reads nothing; a project uses it to switch off a type of the configuration it extends.

## Status

```json
"status": {
  "field": "status",
  "current": ["proposed", "accepted"],
  "obsolete": ["superseded", "deprecated", "discarded"]
}
```

An artifact is obsolete when its status is one of `obsolete` (case-insensitive) or when the catalog lists it among the obsolete ones. Every other artifact is current, also one without status; `current` lists the known values for whoever reads the configuration. The replacement of an obsolete artifact comes from the relation named by `replacement`, written in either direction (`replaces` in the new one, `replaced-by` in the old one, as `inverse-field`), or from the catalog.

## Relations

```json
{ "name": "replaces", "field": "replaces", "inverse-field": "replaced-by" }
{ "name": "applies-rule", "block": { "en": "Rules", "es": "Reglas" }, "in-types": ["RF"] }
{ "name": "verifies", "field": "covers", "block": { "en": "Coverage", "es": "Cobertura" }, "in-types": ["GEC"] }
```

- `field`: every identifier in that header field (scalar, list, or list of mappings) is a relation from the artifact to it.
- `inverse-field`: every identifier in that header field is a relation from it to the artifact.
- `block`: every identifier inside a section whose heading is one of the titles, with its subsections, is a relation from the artifact to it. The titles are given per language, because the artifacts of a project are written in its language.
- `in-types`: prefixes, fixed ids or type names where the relation is read; empty or absent means every type.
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
    "currency": { "en": "Currency", "es": "Vigencia" }, "replacement": { "en": "Replacement", "es": "Reemplazo" }
  }
}
```

An entry of an artifact that the paths did not find (one that lives in a tool or a wiki) is added with the location the catalog gives. An entry of an artifact that was found completes its title and, when its header has no status, its currency. A row of the obsolete block marks the artifact obsolete and gives its replacement.

## Registry

```json
"registry": { "path": "../architecture-registry/components", "component": "CMP-04", "interfaces": ["API", "RC"] }
```

`path` is the folder with one Markdown file per component, whose header lists the interfaces it `requires` (`producer`, `interface`, `uses`). `component` is the identifier of this project in the registry, or a list when the project has several components. The impact of an artifact whose prefix is in `interfaces`, or that reaches one, lists the components that require it. Without `path` and `component`, the impact says that the consumers of other systems are unknown.

## Merging

A configuration with `extends` starts from the one it names and overrides it: the elements of `types` replace the ones with the same prefix (or fixed id), the elements of `relations` replace the ones with the same name, the mappings (`status`, `code`, `catalog`, `registry`) are merged by key, and the rest is replaced.
