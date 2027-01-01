---
id: RF-003
title: Plan in waves
status: proposed
source: C-048, C-055, C-066, C-073
related: [RF-002]
---

# RF-003 · Plan in waves

## Need

As a person or an agent planning the work, I want the open tasks grouped in waves by their dependencies, so that I see the order and what can be done in parallel, for example one subagent each.

## Behavior

1. `plan` groups the pending and in-progress tasks in waves: a task goes in the wave after the latest wave of its open dependencies and of its open subtasks; a task without them goes in wave 1. A parent comes after its subtasks.
2. The blocked tasks go apart, under "Blocked, outside the waves until they are released". The pending and in-progress tasks that wait for a blocked task, through a dependency, through another task that waits for it, or as the parent of a blocked subtask, go apart too, under "Waiting for blocked tasks, outside the waves", each with the blocked tasks it waits for (C-055).
3. Within a wave the tasks are ordered as in `ready` (RF-002).
4. It adds a Mermaid diagram with every task shown: a solid arrow from each dependency to the task, and a dotted arrow from each subtask to its parent.
5. It prints the plan and writes it to `tasks/PLAN.md`.
6. `--role` and `--person` keep the tasks as in `ready` (RF-002); the waves are computed over every task, a wave with none of the kept tasks is left out, the plan says whom it lists, and it is printed without writing `tasks/PLAN.md` (C-066).

7. A pending task without its Order or its Done when stays in its wave, with a line that says what it lacks (RF-002).

## Rules

- A dependency that is done or cancelled does not delay a task. Taken from the code.

## Acceptance criteria

### Waves

Given T-002 and T-003 depend on T-001, T-004 depends on T-002 and T-003, T-006 is a subtask of T-005, and T-007 is blocked
When plan runs
Then wave 1 has T-001 and T-006, wave 2 has T-002, T-003 and T-005, wave 3 has T-004, T-007 is under Blocked, the diagram has "T001 --> T002", and tasks/PLAN.md exists

### Diagram of a subtask

Given T-002 is a subtask of T-001
When plan runs
Then the diagram has "T002 -.-> T001"

### Waiting for a blocked task

Given T-001 is blocked, T-002 depends on T-001, T-003 depends on T-002, T-005 is a blocked subtask of T-004, and T-006 depends on nothing
When plan runs
Then wave 1 has only T-006, and T-002, T-003 and T-004 are under Waiting for blocked tasks, with "waits for T-001" and "waits for T-005", and the diagram keeps their arrows

### In progress

Given T-001 is in progress and T-002 depends on it
When plan runs
Then T-001 is in wave 1 and T-002 in wave 2

### By role

Given T-002 is for QA and the other tasks for other roles
When plan --role QA runs
Then it lists T-002 with "Only the tasks of QA" and does not write tasks/PLAN.md

### Missing something to start

Given T-002 depends on nothing and T-004 on T-001, both without Done when
When plan runs
Then each one is in its wave with "missing: Done when"

## Scope

- Out of scope: estimates and dates; the plan gives the order, not the time.
