---
id: RF-001
title: Create a task
status: proposed
source: C-047, C-048, C-055
related: [RF-005]
---

# RF-001 · Create a task

## Need

As a person or an agent, I want to create a task with one command so that the work gets an id, a file with its header and sections, and a place in the plan without writing them by hand.

## Behavior

1. `new "Title"` assigns the next id after the highest one written in the folder (T-NNN, three digits at least) and writes `tasks/T-NNN-slug.md`, the slug taken from the title.
2. The header has id, title, status `pending`, trigger, role, skills, depends-on, part-of, priority (`normal` by default), due, cause, unblocked-by and created; the body has the sections Order (with the text of `--order`), Done when and Log, with a Log entry that names the trigger.
3. `--depends-on`, `--part-of`, `--role`, `--skills`, `--priority` and `--due` fill their fields; `--priority` accepts only high, normal or low.
4. The language of the headings and of the generated text is the one of `--lang`; without it, the one of the existing tasks (read from the heading of their Log), then English.
5. Two sessions creating at the same time get different ids: creation takes a lock on the folder.
6. A reference of `--depends-on` or `--part-of` that does not exist stops the creation: it names the reference, writes nothing and exits with 1 (C-055).

## Rules

- The lock waits up to 10 seconds for another creation and takes a lock older than 30 seconds as left by a process that died. Taken from the code.
- The slug keeps up to 50 characters of lowercase letters, digits and hyphens, without accents. Taken from the code.

## Acceptance criteria

### Ids and contents

Given an empty project
When new "Write the guide" --trigger "decision C-041" --order "Write the guide of X." runs, and then new "Review the guide" --depends-on T-001 --priority high
Then it writes T-001-write-the-guide.md and T-002-review-the-guide.md, the first with the trigger, the Order text and the sections Done when and Log

### Next id

Given the folder has T-001 and T-007
When new runs
Then the new task is T-008

### Fields

Given T-003 exists
When new "Fix it" --part-of T-003 --role QA --skills a,b --priority low --due 2027-01-31 runs
Then the header records part-of T-003, role QA, skills [a, b], priority low and due 2027-01-31, and the Log entry says the trigger is missing with a dash

### Language

Given an empty project
When new runs with --lang es, and later ready runs without --lang
Then the headings are Orden, Terminada cuando and Registro, and ready answers in Spanish

### Unknown reference

Given T-001 exists and T-404 and T-505 do not
When new --depends-on T-001,T-404 runs, and new --part-of T-505
Then each stops with "<ref> does not exist; no task was written.", exits with 1 and the folder keeps only T-001

## Scope

- Out of scope: editing a task; the person or the agent edits the file.
