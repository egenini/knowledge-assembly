# Changelog

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Record |
| **Composition** | Simple |
| **Need** | Know what happened |
| **Recipients** | Person and agent |
| **Providing role** | Configuration and Change Management |
| **Requiring roles** | Deployment, Operations |
| **Predominant text type** | Narrative |
| **Predominant text function** | Informative |
| **Obligation** | Optional: others use the versions of the system and need to know what changed |
| **Scope** | Event |
| **Life cycle** | By states: each version adds its entry; the Unreleased section accumulates the changes until the delivery. |
| **Medium** | Markdown, a file `CHANGELOG.md` at the root of the repository of the system, following *Keep a Changelog* |
| **Structure** | Defined by the format of the medium |
| **Origin** | Written; it can be generated from the commit messages when they follow a convention such as *Conventional Commits* |

## Description

The Changelog tells in order the changes of each version of the system, following the *Keep a Changelog* convention: one entry per version, with its number and its date, and the changes grouped by type. Deployment reads it to know what it installs, and Operations to know what changes in operation.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Unreleased** | The changes made since the last version. | Narrative | Informative | Entries grouped by type | Mandatory |
| **Version** | Version number and date of the delivery. | Descriptive | Informative | Header of the entry | Mandatory |
| **Changes** | The changes of the version, grouped in Added, Changed, Deprecated, Removed, Fixed and Security, each one with its origin. | Narrative | Informative | List by type | Mandatory |
| **Breaking changes** | The changes that break consumers, with what they have to do. | Narrative | Appellative | List | Conditional: the version breaks compatibility |
| **Impact on deployment and operations** | Changes of configuration, of environment or of procedures that the version brings. | Descriptive | Appellative | List | Conditional: the version changes the configuration, the environment or operations |

## Correspondence with formats

| Block | Keep a Changelog |
|---|---|
| **Unreleased** | Section `## [Unreleased]` |
| **Version** | Section `## [x.y.z] - YYYY-MM-DD` |
| **Changes** | Subsections `### Added`, `### Changed`, `### Deprecated`, `### Removed`, `### Fixed`, `### Security`, with the names in the language of the project if so decided |
| **Breaking changes** | Entries marked **BREAKING** within their type |
| **Impact on deployment and operations** | Own subsection of the version |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Unreleased** | Version control history | Each change made since the last version appears, with its origin. |
| **Version** | ArchitectureDecision (versioning strategy) | The number follows the current versioning scheme and shows whether there are breaking changes. |
| **Changes** | Version control history; FunctionalRequirement; IncidentAnalysis | Each change is understood without reading the code and cites its origin: the requirement, the defect or the decision, by identifier. |
| **Breaking changes** | API; SharedResource; ConsumerRegistry | Each breaking change names the interface, what it breaks and what the consumer does. |
| **Impact on deployment and operations** | ConfigurationGuide; OperationsGuide | Deployment and Operations know what to change without reading the code. |

## Own rules

- **For people, not for machines.** Each entry describes the effect of the change, not the commit.
- **Each change with its origin.** Requirement, defect or decision, by identifier.
- **Breaking changes are announced.** A breaking change is marked and raises the major version.
- **Published entries are not rewritten.** A correction to a published entry is added as a note in the next version.
- **An agent delivers the entry as proposed.** A person with authority over Configuration and Change Management accepts the version number and the entry.

## Example

```markdown
## [Unreleased]

## [1.2.0] - 2026-12-01

### Added

- Query of a delivery note by its number (RF-112, API-03).

### Fixed

- The shipping charge to the Interior applied the CABA threshold (LD-04, defect D-231).

### Impact on deployment and operations

- New parameter `DELIVERY_NOTES_MAX_RPS` (ConfigurationGuide, GC-02).
```

## References

- Olivier Lacan, *Keep a Changelog*: <https://keepachangelog.com/>
- *Semantic Versioning*: <https://semver.org/>
- *Conventional Commits*: <https://www.conventionalcommits.org/>
