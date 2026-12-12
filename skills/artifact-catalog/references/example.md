# Example

An ArtifactCatalog that meets the acceptance criteria. The content is in the language of the project.

```markdown
## Entries

| Id | Type | Title | Location | Provides | Currency | Origin | Original source | Intake |
|---|---|---|---|---|---|---|---|---|
| RF-112 | FunctionalRequirement | Look up a delivery note by its number | requirements/RF-112-look-up-delivery-note.md | Analysis | Current | Framework | — | — |
| API-03 | API | Delivery notes API | api/delivery-notes.yaml | Design | Current | Incorporated | api/delivery-notes.yaml, version 2.3.0 | INT-01 |
| DOC-07 | FunctionalRequirement | Functional specification of delivery notes v2 | Wiki, Sales/Delivery notes | Analysis | Current | Incorporated, in another format | Wiki, Sales/Delivery notes, revision of 2026-10-14 | INT-01 |

## Correspondences

### DOC-07

| Block of the sheet | Where it is | Status |
|---|---|---|
| Need | Section 1, Objective | Solved |
| Acceptance criteria | — | Missing |

## External sources

| Id | Source | Owner | Location | Hash | Queried | Verification | Used by |
|---|---|---|---|---|---|---|---|
| EXT-01 | Data retention policy | Legal | `policies/data-retention.md` | `sha256:6e86ad91…` | 2026-12-12 | Before use | RNF-010, DAT-04 |
| EXT-02 | ISO/IEC 25010:2023 | ISO | Standards library | `sha256:91c0e2ab…` | 2026-12-12 | Accepted as is (Analysis lead, 2026-12-12) | RNF-007 |
```
