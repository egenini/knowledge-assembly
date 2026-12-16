---
id: RF-005
title: Check the tasks
status: proposed
source: C-048, C-052, C-055, C-066
related: [RF-001, RF-002]
---

# RF-005 · Check the tasks

## Need

As a person or an agent closing a block of work, I want the tasks checked so that no task is blocked, cancelled or done in silence and the graph has no broken relations.

## Behavior

1. `check` reports each finding of the table in the Rules block, one line each starting with ERROR or WARNING, errors first, and a final line with the number of tasks, errors and warnings.
2. It exits with 1 when there is an error and with 0 otherwise, also when there are warnings.
3. It changes no file.

## Rules

| Finding | When | Severity |
|---|---|---|
| No header | A file T-*.md has no header with an id; it is ignored | Error |
| Duplicate id | Two files have the same id | Error |
| Bad id | The id does not follow T-NNN | Error |
| No status | The status field is missing or empty; the task is not listed by ready nor planned | Error |
| Unknown status | The status is not pending, in-progress, blocked, done or cancelled | Error |
| Unknown priority | The priority is not high, normal or low | Error |
| Bad due date | due is not a date YYYY-MM-DD | Error |
| Unknown role | The role is not in the roles file that `tasks/task-map.json` names; only when it names one | Warning |
| No trigger | The trigger is empty | Warning |
| Unknown trigger kind | The trigger does not start with task, person, decision, event or schedule | Error |
| No order | An open task with an empty Order | Warning |
| No done criterion | An open task with an empty Done when | Warning |
| Self dependency | depends-on names the task itself | Error |
| Unknown dependency | depends-on names a task that does not exist | Error |
| Cancelled dependency | An open task depends on a cancelled task | Error |
| Unknown parent | part-of names a task that does not exist | Error |
| Cancelled parent | An open task is part of a cancelled task; a person decides whether it is cancelled or moved | Warning |
| Blocked without cause | A blocked task with no cause | Error |
| Unknown cause | The cause is not external, missing, contradiction, ambiguity, scope or failure | Error |
| Blocked without release | A blocked task with an empty unblocked-by | Error |
| Blocked by a task | unblocked-by names a task; it should be in depends-on and the task pending | Warning |
| Released | Something in unblocked-by is closed (RF-002), alone or with others that still release it | Warning |
| Done without evidence | A done task with an empty Evidence | Error |
| Done with open subtasks | A done task with a subtask pending, in progress or blocked | Error |
| Cycle | depends-on and part-of form a cycle (a parent waits for its subtasks) | Error |

An open task is pending, in progress or blocked. What breaks the graph or the format is an error; what asks for a review is a warning (C-052).
## Acceptance criteria

### Unknown role

Given the roles file has Design, QA and Construction and T-001 has role Desing
When check runs
Then it warns "T-001: role 'Desing' is not among the roles of the project (../docs/roles.md)." and exits with 0

### Clean project

Given tasks without findings
When check runs
Then it says 0 errors and 0 warnings and exits with 0

### Graph and states

Given a cycle T-001 → T-002 → T-001, T-003 depending on T-099, T-005 depending on the cancelled T-004, T-006 blocked with nothing else, T-007 done without evidence, T-008 done with the open subtask T-009, T-010 with trigger "whim" and T-011 blocked by the task T-001
When check runs
Then it reports each of them with its severity and exits with 1

### Only warnings

Given a task with no trigger and no done criterion
When check runs
Then it warns about both and exits with 0

### Format

Given a file without header, a task with id X-1, two files with T-002, and tasks with status "paused", priority "urgent", due "soon", cause "tired" and no order
When check runs
Then it reports each of them with its severity

### No status

Given a task without the status field
When check runs
Then it reports "has no status" as an error, and ready does not list the task

### Cancelled parent

Given T-001 is cancelled, T-002 is a pending subtask of it and T-003 a cancelled one
When check runs
Then it warns about T-002 and not about T-003, and exits with 0

### Self and parent

Given T-001 depends on itself and T-002 is part of T-099, which does not exist
When check runs
Then it reports the self dependency and the unknown parent

### Cycle through a parent

Given T-002 is a subtask of T-001 and depends on T-001
When check runs
Then it reports the cycle

### Errors first

Given T-001 has no trigger and depends on T-099
When check runs
Then the line of the error comes before the line of the warning and the summary counts 1 error and 1 warning

### Released

Given the configuration locates C-043, which is decided, and T-001 is blocked and released by C-043
When check runs
Then it warns that C-043 is decided and the task can return to pending

## Scope

- Out of scope: the content of the sections beyond being empty or not.
