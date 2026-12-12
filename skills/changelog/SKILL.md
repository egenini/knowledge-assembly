---
name: changelog
description: Keeps the change log of the system (Changelog) in CHANGELOG.md following Keep a Changelog - an Unreleased section that accumulates changes, and one entry per version with its number and date, the changes grouped by type with their origin, the breaking changes with what consumers must do, and the impact on deployment and operations. Use when a delivery is being prepared, when a change must be recorded, when a change breaks the compatibility of an API or shared resource, when the version number must be set, or when someone asks what changed between two versions.
metadata:
  version: "1.0"
  derived-from: artifacts/Changelog.md
---

# Change log

The Changelog tells, in order, the changes of each version of the system, following Keep a Changelog. It is the file `CHANGELOG.md` at the root of the system's repository.

## Authority

Whoever drafts acts in the Configuration and change management role; the configuration-management-role skill says when Configuration and change management steps in and with what authority. You deliver every entry and every version number as a proposal; a person with authority over Configuration and change management accepts it.

## Record a change

Add it under `## [Unreleased]`, in its type (Added, Changed, Deprecated, Removed, Fixed, Security), described by its effect for people and with its origin by id: the requirement, the defect or the decision.

## Prepare a version

1. Gather the sources: the Unreleased section, the version control history since the last version, the requirements, incident analyses and decisions behind the changes, and the ConsumerRegistry for the breaking ones.
2. Check that every change since the last version is there, with its origin; ask for the origin of those without one.
3. Set the version number with the scheme in force (for example Semantic Versioning): a breaking change raises the major version.
4. Move the Unreleased entries to `## [x.y.z] - YYYY-MM-DD` and leave Unreleased empty.
5. Mark each breaking change, naming the interface, what breaks and what the consumer does.
6. Add the impact on deployment and operations: new or changed configuration parameters, environment changes, procedures.
7. Apply `references/writing-rules.md` and deliver the entry and the number as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Unreleased | `## [Unreleased]` | Every change made since the last version is there, with its origin. | Yes |
| Version | `## [x.y.z] - YYYY-MM-DD` | The number follows the versioning scheme in force and shows whether there are breaking changes. | Yes |
| Changes | `### Added`, `### Changed`, `### Deprecated`, `### Removed`, `### Fixed`, `### Security` | Each change is understood without reading the code and cites its origin by id. | Yes |
| Breaking changes | Entries marked **BREAKING** within their type | Each one names the interface, what breaks and what the consumer does. | When the version breaks compatibility |
| Impact on deployment and operations | Own subsection of the version | Deployment and Operations know what to change without reading the code. | When the version changes configuration, environment or operations |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

When commit messages follow a convention such as Conventional Commits, a generator can draft the entries; review them so each one describes the effect for people and cites its origin.

## Special cases

| Situation | What to do |
|---|---|
| A published entry is wrong | Do not rewrite it: add a note in the next version. |
| The project has no CHANGELOG.md | Create it with the Keep a Changelog header and an Unreleased section. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
