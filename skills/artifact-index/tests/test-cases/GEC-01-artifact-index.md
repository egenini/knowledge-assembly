---
id: GEC-01
title: Cases of artifact-index
covers: [RF-001, RF-002, RF-003, RF-004]
---

# GEC-01 · Cases of artifact-index

## Coverage

| Verifies | Cases |
|---|---|
| RF-001, typed relation from a block | C01 |
| RF-001, loose mention | C02 |
| RF-001, identifier from a contract | C03 |
| RF-001, broken typed reference | C04 |
| RF-001, broken loose mention | C05 |
| RF-001, configuration that extends another | C06 |
| RF-001, artifact only in the catalog | C31 |
| RF-001, target of another type | C32, C33 |
| RF-001, replacement declared by the catalog across types | C39 |
| RF-001, exclusion of the project | C26 |
| RF-001, exclusion of the domain added to the one of the project | C27 |
| RF-001, exclusions in summary | C28 |
| RF-001, without the exclusion | C29 |
| RF-001, bring back an excluded folder | C30 |
| RF-002, one step of outgoing relations | C07 |
| RF-002, constraint that reaches the element | C08 |
| RF-002, obsolete element requested | C09 |
| RF-002, obsolete artifact reached | C10 |
| RF-002, code file | C11 |
| RF-002, two steps | C12 |
| RF-002, element not found | C13 |
| RF-003, transitive by distance | C14 |
| RF-003, relation that does not propagate | C42 |
| RF-003, relation that propagates by the project's configuration | C43 |
| RF-003, mentions apart | C15 |
| RF-003, consumers of an API | C16 |
| RF-003, registry not configured | C17 |
| RF-003, limited depth | C18 |
| RF-003, obsolete element | C36, C38 (--json) |
| RF-003, obsolete element without current replacement | C37 |
| RF-004, broken reference | C19 |
| RF-004, target of another type | C34, C35 (--json) |
| RF-004, missing mandatory block | C20 |
| RF-004, replacement that does not exist | C21 |
| RF-004, reference to an obsolete artifact | C22 |
| RF-004, requirement without case | C23 |
| RF-004, scope of a change | C24 |
| RF-004, only warnings | C25 |
| RF-004, acceptance criterion without case | C44 |
| RF-004, rule without case | C45 |
| RF-004, operation without case | C46 |
| RF-004, element listed as not covered | C47 |
| RF-004, Gherkin scenarios as criteria | C48 |
| RF-004, date of the recipient check (a header date field) | C41 |
| RF-004, Rules table, each severity | Not covered: C19 to C25 sample it |
| RF-002 and RF-003, --content and --json | Not covered, except C35 and C38 (--json) |
| Copy of the domain configuration in sync | C40 |

## Preparation

- Python 3.8 or later.
- The fixture project `fixtures/ai-test` (the example project used to build 0.2). Each case copies it to a temporary folder, so the cases do not change it.
- The configuration of the software domain that the fixture extends: inside the framework, its `domains/software-development.index.json`; outside it, the copy in `fixtures/software-development.index.json`; or the path in `ARTIFACT_INDEX_DOMAIN`. Inside the framework, case C40 checks that the copy equals the framework's.

## Cases

The cases are automated in `run_cases.py`; each one names its requirement and criterion. Each runs a command of `artifact_index.py` on the fixture, or on a variant of it, and checks the exit code and the text of the answer.

## Execution

`python skills/artifact-index/tests/run_cases.py` from the root of the framework, or `python run_cases.py` from this folder. It prints one line per case (PASS or FAIL, with the reason) and exits with 1 when a case fails.

## Evidence

The output of `run_cases.py`, with the version of artifact-index (`metadata.version` of its SKILL.md) and the commit of the framework.
