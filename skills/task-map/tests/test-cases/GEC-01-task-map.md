---
id: GEC-01
title: Cases of task-map
covers: [RF-001, RF-002, RF-003, RF-004, RF-005, RF-006]
---

# GEC-01 · Cases of task-map

## Coverage

| Verifies | Cases |
|---|---|
| RF-001, ids and contents | C01 |
| RF-001, next id | C14 |
| RF-001, fields | C15 |
| RF-001, component | C29 |
| RF-001, language | C12 |
| RF-001, unknown reference | C27 |
| RF-001, lock between sessions | Not covered |
| RF-002, waiting for a task | C02, C03 |
| RF-002, subtasks and progress | C04 |
| RF-002, steps | C05 |
| RF-002, blocked | C06 |
| RF-002, released | C07, C13 |
| RF-002, in progress, order and details | C16 |
| RF-002, by role and by person | C32 |
| RF-002, released by a signal | C34 |
| RF-002, missing something to start | C35, C36 |
| RF-003, waves | C08 |
| RF-003, diagram of a subtask | C17 |
| RF-003, in progress | C17 |
| RF-003, waiting for a blocked task | C25 |
| RF-003, by role | C32 |
| RF-003, missing something to start | C37 |
| RF-004, around the task | C11 |
| RF-004, parent and dependencies | C18 |
| RF-004, unknown id | C19 |
| RF-005, clean project | C20 |
| RF-005, graph and states | C09 |
| RF-005, only warnings | C10 |
| RF-005, format | C21 |
| RF-005, no status | C26 |
| RF-005, cancelled parent | C28 |
| RF-005, self and parent | C22 |
| RF-005, cycle through a parent | C23 |
| RF-005, errors first | C24 |
| RF-005, released | C07 |
| RF-005, unknown role | C33 |
| RF-006, open tasks of the component | C30 |
| RF-006, nothing open | C31 |
| RF-006, missing something to start | C38 |

## Preparation

- Python 3.8 or later.
- No fixture files: each case writes its tasks in a new temporary folder, so the cases do not touch any project.

## Cases

The cases are automated in `run_cases.py`; each one names its requirement and criterion (C01 to C13 were written with the skill, before the requirements, and are mapped in the table). Each runs a command of `task_map.py` with `--root` on the temporary folder and checks the exit code, the text of the answer and the files written.

## Execution

`python skills/task-map/tests/run_cases.py` from the root of the framework, or `python run_cases.py` from this folder. It prints one line per case (PASS or FAIL, with the reason) and exits with 1 when a case fails.

## Evidence

The output of `run_cases.py`, kept in the Evidence block of the task that ran it. Each case was also checked to fail on a changed copy of the script (no order by priority, plan without in-progress tasks, cycles without the parent edge, findings unsorted, show of an unknown id exiting with 0, plan without the subtask or the transitive wait for a blocked task).
