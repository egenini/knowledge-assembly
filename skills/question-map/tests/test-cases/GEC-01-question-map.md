---
id: GEC-01
title: Cases of question-map
covers: [RF-001, RF-002, RF-003, RF-004, RF-005, RF-006, RF-007]
---

# GEC-01 · Cases of question-map

## Coverage

| Verifies | Cases |
|---|---|
| RF-001, first question | C01 |
| RF-001, next id | C02 |
| RF-001, origin and dependencies | C03 |
| RF-001, unknown reference | C04 |
| RF-001, language | C05 |
| RF-001, language without questions | C06, C07 |
| RF-001, lines of the decision | C81, C82 |
| RF-001, lock between sessions | Not covered |
| RF-002, last worked on | C08 |
| RF-002, ready to resume | C09 |
| RF-002, decisions to accept | C10 |
| RF-002, what it waits for | C11 |
| RF-002, pending items | C12, C13 |
| RF-002, closed questions | C14 |
| RF-002, role | C15 |
| RF-002, nothing active | C16 |
| RF-002, effects to check | C55 |
| RF-002, replaced decision | C67 |
| RF-003, path from the root | C17 |
| RF-003, dependencies | C18 |
| RF-003, around it | C19 |
| RF-003, its warnings | C20, C21 |
| RF-003, unknown id | C22 |
| RF-003, replaced decision | C59 to C63, C73 |
| RF-003, decision under review | C64, C65 |
| RF-003, replacement in turn | C66, C71 |
| RF-003, reason and who can change it | C89, C90 |
| RF-004, graph and table | C23 |
| RF-004, sections | C24 |
| RF-004, output | C25 |
| RF-004, replaced decisions | C68 |
| RF-005, clean project | C26 |
| RF-005, each finding | C27 to C35, C37, C38; dependency outside in C46; project keys in C39, C48 |
| RF-005, external wait | C36 |
| RF-005, cycle | C37 |
| RF-005, file problems | C38 |
| RF-005, errors first, and the labels in context | C50, C51 |
| RF-005, expected effect | C56, C57, C58 |
| RF-005, reason and who can change it | C83 to C88, C100 |
| RF-005, findings of the Replaces block | C69, C70, C72; replacement outside in C79 |
| RF-006, parent and undeclared key | C39 |
| RF-006, declare the key | C40 |
| RF-006, invalid key | C41 |
| RF-006, dependency on a containing project | C42, C43, C49 |
| RF-006, overview at the top | C44 |
| RF-006, select a project | C45 |
| RF-006, dependency outside | C46, C47 |
| RF-006, duplicate key | C48 |
| RF-006, replacement across projects | C74 to C78 |
| RF-006, invalid replacement across projects | C79, C80 |
| RF-007, by words | C91, C92 |
| RF-007, by folder | C93, C94, C95 |
| RF-007, words and folder | C96 |
| RF-007, no results | C97, C98 |
| RF-007, replaced decision | C99 |
| RF-007, nested projects | C101, C102, C103 |
| RF-006, folders skipped by default | C52 |
| RF-006, the skip field | C53, C54 |

## Preparation

- Python 3.8 or later.
- No fixture files: each case writes its questions in a new temporary folder with no questions folder above it, so the cases do not touch any project.

## Cases

The cases are automated in `run_cases.py`; each one names its requirement and criterion. Each runs a command of `question_map.py` from the project folder and checks the exit code, the text of the answer and the files written.

## Execution

`python skills/question-map/tests/run_cases.py` from the root of the framework, or `python run_cases.py` from this folder. It prints one line per case (PASS or FAIL, with the reason) and exits with 1 when a case fails.

## Evidence

The output of `run_cases.py`, kept in the Evidence block of the task that ran it. Each case was also checked to fail on a changed copy of the script (no pending-item wording, ready without dependencies, no decisions of the containing projects).
