---
id: GEC-01
title: Cases of request-intake
covers: [RF-001, RF-002, RF-003, RF-004, RF-005, RF-006]
---

# GEC-01 · Cases of request-intake

## Coverage

| Verifies | Cases |
|---|---|
| RF-001, from the inbox | C01 |
| RF-001, next id and copy | C02 |
| RF-001, language | C05, C30 |
| RF-001, missing source | C15 |
| RF-001, at the same time | C16 |
| RF-001, without files | C25 |
| RF-001, same name | C26 |
| RF-001, init and README | C23, C24 |
| RF-001, lock left by a process that died | Not covered |
| RF-002, a late file | C18 |
| RF-002, refused | C27 |
| RF-003, zip | C19 |
| RF-003, nested zip | C28 |
| RF-003, local reference | C20 |
| RF-003, address | C21 |
| RF-003, limit | C22 |
| RF-003, invalid zip and nesting deeper than three levels | Not covered |
| RF-004, header | C07 |
| RF-004, refresh | C09 |
| RF-004, reference | C20, C21 |
| RF-004, refused | C29 |
| RF-005, pending | C04 |
| RF-005, empty | C30 |
| RF-006, the trigger | C03 |
| RF-006, transcriptions needed | C06 |
| RF-006, not before the analysis | C31 |
| RF-006, review | C07, C08 |
| RF-006, stale | C09 |
| RF-006, edited original | C10 |
| RF-006, analyzed | C11, C12 |
| RF-006, unlisted and companions | C13 |
| RF-006, duplicate id | C14 |
| RF-006, status and fidelity | C17 |
| RF-006, record format | C32 |
| RF-006, references | C20, C21 |
| RF-006, errors first | C33 |
| RF-006, clean project | C23, C30 |

## Preparation

- Python 3.8 or later.
- No fixture files: each case builds its project in a new temporary folder, with the files it needs written by the case, so the cases do not touch any project.

## Cases

The cases are automated in `run_cases.py`; each one names what it verifies, and the table maps it to its requirement and criterion (C01 to C24 were written with the skill, before the requirements; C25 to C33 cover the criteria that had no case). Each runs a command of `request_map.py` with `--root` on the temporary folder and checks the exit code, the text of the answer and the files written.

## Execution

`python skills/request-intake/tests/run_cases.py` from the root of the framework, or `python run_cases.py` from this folder. It prints one line per case (PASS or FAIL, with the reason) and exits with 1 when a case fails.

## Evidence

The output of `run_cases.py`, kept with the change that ran it. On 2026-12-15, 33/33 cases passed; C30 failed before the change that reads the language from requests/README.md when there are no requests yet, and C33 before the change that prints the errors first.
