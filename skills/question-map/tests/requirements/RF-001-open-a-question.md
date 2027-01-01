---
id: RF-001
title: Open a question
status: proposed
source: C-041, C-071
related: [RF-004, RF-006]
---

# RF-001 · Open a question

## Need

As a person or an agent in a conversation, I want to open a question with one command so that the topic gets an id, a file with its blocks and a place in the map without writing them by hand.

## Behavior

1. `new "Question?"` assigns the next id after the highest one written in the folder (C-NNN, three digits at least) and writes `C-NNN-slug.md`, the slug taken from the question text.
2. The file has the header (id, question, status `open`, role, arises-from, depends-on, created) and the blocks Context, Current state, Decision, with its lines for the reason and for who can change it, still empty, and Log, with a Log entry for the opening that names the originating question when there is one.
3. `--arises-from` and `--depends-on` take ids of the project or `path/C-NNN` of another project; a reference that does not exist, or a dependency on a project that does not contain this one, stops the creation and writes nothing.
4. After creating, it regenerates the map and prints its warnings.
5. The language of the headings and of the generated text is the one of `--lang`; without it, the one of the existing questions (read from the heading of their Log), then `QUESTION_MAP_LANG`, then English.
6. Two sessions creating at the same time get different ids: creation takes a lock on the folder.

## Rules

- The lock waits up to 10 seconds for another creation and takes a lock older than 30 seconds as left by a process that died. Taken from the code.
- The slug keeps up to 50 characters of lowercase letters, digits and hyphens. Taken from the code.

## Acceptance criteria

### First question

Given an empty project
When new "Which database do we use?" --role Architecture runs
Then it writes C-001-which-database-do-we-use.md with status open, the role, the four blocks, the empty lines Reason and Can be changed by, and the opening entry, and writes MAP.md

### Next id

Given the folder has C-001 and C-005
When new runs
Then the new question is C-006

### Origin and dependencies

Given C-001 and C-005 exist
When new "Arising?" --arises-from C-001 --depends-on C-005 runs
Then the header records both and the Log says it was opened from C-001

### Unknown reference

Given C-099 does not exist
When new --arises-from C-099 runs
Then it stops with an error naming C-099 and writes no file

### Language

Given an empty project
When new runs with --lang es, and later overview runs without --lang
Then the headings are Contexto, Estado actual and Registro, and overview answers in Spanish

### Language without questions

Given an empty project and QUESTION_MAP_LANG=es
When overview runs without --lang
Then it answers in Spanish; without the variable, in English

## Scope

- Out of scope: editing a question; the person or the agent edits the file.
