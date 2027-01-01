---
id: RF-006
title: Open work of a component
status: proposed
source: C-065, C-073
related: [RF-001, RF-002]
---

# RF-006 · Open work of a component

## Need

As a person or an agent who opens the folder of a component, I want its open work in a TODO.md generated from the tasks, so that the folder shows what is left without a second list that falls out of date.

## Behavior

1. `todo PATH` takes the open tasks (pending, in progress, blocked) whose `component` is PATH, a folder relative to the project root; a trailing slash or backslashes in PATH are normalized.
2. It groups them as `ready` does (RF-002), with the same lines, under the title "Open work of PATH" and a line that says the file is generated and is changed through the tasks.
3. It writes `PATH/TODO.md`, creating the folder when it does not exist, prints the content and the path, and exits with 0.
4. A component without open tasks gets the file with every group empty.

## Acceptance criteria

### Open tasks of the component

Given T-001 is ready, T-002 waits for T-001, T-003 is blocked and T-004 is done, all with component services/invoices, T-005 has component services/collections and T-006 has none
When todo services/invoices runs
Then services/invoices/TODO.md lists T-001 as ready, T-002 as waiting and T-003 as blocked with its cause, and does not list T-004, T-005 or T-006

### Missing something to start

Given T-002, of component ui, has no Done when
When todo ui runs
Then it lists T-002 under Missing something to start with what it lacks

### Nothing open

Given the only task of component ui is done, and the tasks are in Spanish
When todo ui/ runs
Then ui/TODO.md has the title "Trabajo abierto de ui" and every group says "Ninguna."

## Scope

- Out of scope: the gaps of a specification that are not tasks; C-066 decides how they reach their role.
