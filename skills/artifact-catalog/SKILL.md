---
name: artifact-catalog
description: Keeps the artifact catalog of the system (ArtifactCatalog) in docs/artifact-catalog.md - one entry per artifact with id, type, title, location, providing role, currency and origin (made per the framework or incorporated, with the original source and the intake report INT-NN), the block correspondence of incorporated artifacts in other formats, the obsolete ones with their replacement, and the external sources the system uses but does not own, with a content hash checked before use - and the AGENTS.md or llms.txt that points to it. Use when an artifact is created, moved, incorporated or retired, when someone or an agent needs to find the artifacts of a system, or when an external source (a policy, a standard, another system's document) is used or must be verified, or when the catalog must be checked against the repository.
metadata:
  version: "1.2"
  derived-from: artifacts/ArtifactCatalog.md
---

# Artifact catalog

The ArtifactCatalog says which artifacts the system has, where each one is, its type, who provides it and whether it is current. It is `docs/artifact-catalog.md` in the system's repository; AGENTS.md or llms.txt point to it for agents.

## Authority

Whoever drafts acts in the Configuration and change management role; the configuration-management-role skill says when Configuration and change management steps in and with what authority. You deliver every entry and every change as a proposal; a person with authority over Configuration and change management accepts it.

## Update the catalog

1. When an artifact is created, moved, incorporated or retired, add or change its entry in the same delivery: id, type, title, location, providing role, currency and origin. For an incorporated artifact, add its original source (where it was, with its version or date) and the intake report (INT-NN) that brought it in.
2. For an artifact incorporated in another format, write its correspondence: where each block of its sheet is, and what is missing (artifact-intake skill).
3. For an obsolete artifact, name its replacement by id and the date.
4. Regenerate the AGENTS.md or llms.txt section that points to the catalog.
5. Apply `references/writing-rules.md` and deliver it as a proposal.

## External sources

An external artifact has another owner: an organization policy, a standard, another system's document (Knowledge Assembly, section 5, Fuentes externas; decided in its question C-030). You propose treating an artifact as external when it has another owner, even if it could be edited; the person decides. External sources are referenced, never corrected or completed.

1. **Register.** Add a row to the external sources block: next id EXT-NN, title, owner, location (path or URL), the hash from `python scripts/external_sources.py hash LOCATION`, the query date, verification `Antes de usar` / `Before use`, and the own artifacts that rely on it. Each own artifact cites the source by its id.
2. **Use.** Transcribe what the source imposes into own artifacts (a non-functional requirement, decision logic, a good-practice rule) with its origin; cite what it explains. Reference it by default; keep a fixed read-only copy, with its origin, only when the source may disappear or access is restricted.
3. **Verify before use.** Run `python scripts/external_sources.py check docs/artifact-catalog.md` (add `--update` to refresh the date of unchanged sources). It hashes HTML on its extracted text, so markup changes do not count.
   - `CHANGED`: a changed hash means review, not invalid. Tell the roles of the artifacts that rely on it; after the review, a person accepts the new hash.
   - `NO ACCESS`: if the source must be verified before use, tell the person; they provide access or a copy, whose hash becomes the reference. Never store credentials in any artifact.
   - `SKIPPED`: the person accepted the source as is. Only the person sets `Dada por buena (person, date)` / `Accepted as is (person, date)`; you never set it.

## Check the catalog

Walk the artifact folders and the headers of the artifacts, and report the artifacts without an entry, the entries whose location no longer exists the ids used twice, the incorporated artifacts without original source or intake report, and the external sources whose Used by column does not match the citations of the own artifacts.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Entries | `## Entradas` / `## Entries` | Each artifact of the system appears once, and its location is enough to find it without asking. Each incorporated artifact names its original source and its intake report. | Yes |
| Correspondences | `## Correspondencias` / `## Correspondences`, one subsection per artifact | Each required block of the sheet has its location in the artifact or appears as missing. | When there are incorporated artifacts in another format |
| Obsolete | `## Obsoletos` / `## Obsolete` | Each obsolete artifact names its replacement by id, or says it has none. | When there are obsolete artifacts |
| External sources | `## Fuentes externas` / `## External sources`, columns Id, Fuente/Source, Dueño/Owner, Ubicación/Location, Hash, Consultada/Queried, Verificación/Verification, Usada por/Used by | Each source has owner, location, hash and date; Used by matches the citations; each source accepted as is names the person and the date. | When the system uses external artifacts |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The project has no catalog | Create it by walking the artifact folders; incorporate what does not follow the framework with the artifact-intake skill. |
| A required source does not exist | Write the entry with what exists and report what is missing; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
