---
id: RF-002
title: List what can be done
status: proposed
source: C-047, C-048, C-066, C-073
related: [RF-003, RF-005]
---

# RF-002 · List what can be done

## Need

As a person or an agent choosing the next work, I want to see what can be started, what is in progress, what waits and what is blocked, so that I pick from the ready tasks and nothing blocked is forgotten.

## Behavior

1. `ready` lists the open tasks in six groups, each with its heading, or "None." when it is empty:
   - **Ready to start:** pending, every dependency done, no open subtask, and with its Order and its Done when written.
   - **Missing something to start:** the same, with the Order or the Done when empty, and a line "missing" with the blocks it lacks. Whether the text is clear is for whoever reads it: the script only sees that it is there.
   - **In progress:** status in-progress.
   - **Waiting for their subtasks:** pending, every dependency done and some subtask open.
   - **Waiting for other tasks:** pending with some dependency not done, with a line "waits for" and those dependencies.
   - **Blocked:** status blocked, with a line with its cause, what releases it and since when.
2. Done and cancelled tasks are not listed.
3. Each task line shows its id, title and status, and its role, priority (when not normal), due date and progress when it has them. The progress is subtasks done over subtasks, or, without subtasks, steps ticked over steps.
4. Within each group the tasks are ordered by priority (high, normal, low), then by due date (the ones without date last), then by id.
5. For each thing that releases a blocked task:
   - a question or an artifact that `tasks/task-map.json` locates and that is closed gives "is <status>: read it and return the task to pending", or, when other things still release the task, "read it and take it out of unblocked-by" with what still releases it;
   - a name that no configured prefix covers gives "no script knows its status; ask whether it is resolved".
6. `--role A,B` keeps the tasks of those roles; `--person NAME` keeps the tasks of the roles NAME exercises, read from the roles file that `tasks/task-map.json` names (`roles-file`, relative to `tasks/`), plus the tasks assigned to NAME. The title says whom it lists; a person who exercises no role in that file gets a note and only the tasks assigned to them (C-066).
7. A task line shows its assignee next to its role.
8. `ready` changes no file.

## Rules

- "Since when" is the latest date of the Log, or the creation date when the Log has none. Taken from the code.
- A configured reference is looked up under `root` (relative to `tasks/`, default `..`) with `paths`; it is closed when its `field` (default `status`) is one of `closed`, without regard to case.

## Acceptance criteria

### Waiting for a task

Given T-002 depends on T-001, which is pending
When ready runs
Then T-001 is under Ready to start and T-002 under Waiting for other tasks with "waits for T-001"; when T-001 is done, T-002 is under Ready to start

### Subtasks and progress

Given T-001 has two subtasks, one done and one pending
When ready runs
Then T-001 is under Waiting for their subtasks with progress 1/2

### Steps

Given a task with steps "- [x] one", "- [X] two" and "- [ ] three"
When ready runs
Then its line shows progress 2/3

### Blocked

Given T-001 is blocked with cause contradiction, released by C-043, with its last Log entry on 2026-12-10, and no configuration
When ready runs
Then T-001 is under Blocked with "cause contradiction; released by C-043; since 2026-12-10" and "C-043: no script knows its status"

### Released

Given the configuration locates C-043 and C-043 is decided
When ready runs
Then it says "C-043 is decided: read it and return the task to pending" and the task file keeps status blocked; when the task is also released by Ana, it says that Ana still releases it

### In progress, order and details

Given T-001 pending low, T-002 pending high with due 2027-01-31, T-003 pending normal with role QA, T-004 in-progress and T-005 done
When ready runs
Then Ready to start lists T-002, T-003, T-001 in that order, with "high, due 2027-01-31" and "QA" in their lines, In progress lists T-004 and T-005 is not listed

### By role and by person

Given the roles file says Design: Ana; QA: Ana, Luis; Construction: Luis; T-001 is for Design, T-002 for QA and T-003 for Construction assigned to Pia
When ready --role Design runs, ready --person Ana and ready --person Pia
Then the first lists T-001 under the title "What can be done of Design"; Ana sees T-001 and T-002; Pia sees T-003 with "Construction (Pia)" and a note that she exercises no role

### Released by a signal

Given T-001 is blocked by S-004 and the configuration locates the signals of signal-log
When S-004 is resolved and ready runs
Then it says "S-004 is resolved: read it and return the task to pending"

### Missing something to start

Given T-001 complete, T-002 without Done when, T-003 without Order and Done when, T-004 without Done when that waits for T-001, and T-005 in progress without Done when
When ready runs
Then T-001 is ready, T-002 and T-003 are under Missing something to start with what each lacks, and T-004 and T-005 stay in their groups

## Scope

- Out of scope: choosing the task; the person or the agent chooses among the ready ones.
