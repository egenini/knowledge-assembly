---
id: RF-004
title: Show a task
status: proposed
source: C-048
related: [RF-002]
---

# RF-004 · Show a task

## Need

As a person or an agent about to work on a task, I want to see it with what it depends on, its parent, its subtasks and what waits for it, so that I know its place before changing it.

## Behavior

1. `show T-NNN` prints the task as it is written, followed by the sections Part of, Depends on, Subtasks and Waiting for it, each only when it has items.
2. Each item is a task line as in `ready` (RF-002); a dependency that does not exist is shown by its id alone.
3. For an id that does not exist it says so and exits with 1.

## Acceptance criteria

### Around the task

Given T-002 depends on T-001 and T-003 is a subtask of T-001
When show T-001 runs
Then Subtasks lists T-003 and Waiting for it lists T-002

### Parent and dependencies

Given T-003 is a subtask of T-001 and depends on T-002 and on T-099, which does not exist
When show T-003 runs
Then Part of lists T-001 and Depends on lists T-002 with its line and T-099 alone

### Unknown id

Given T-404 does not exist
When show T-404 runs
Then it says "T-404 does not exist." and exits with 1
