---
id: RF-007
title: Find the decisions that affect a change
status: proposed
source: C-074
related: [RF-003, RF-006]
---

# RF-007 · Find the decisions that affect a change

## Need

As an agent or a person about to change something, I want to find the decisions that affect it without knowing their ids or reading every question so that the change does not contradict a decision nobody remembered.

## Behavior

1. `find WORDS` lists the questions decided or proposed whose text or Decision block has every word, without regard to case or accents; part of a word counts.
2. `find --path FOLDER` lists the ones whose Applies to line names that folder, a folder that contains it or one inside it, and says how many more decisions have no such line. With words, both conditions hold.
3. It searches the project, the projects that contain it and the ones it contains.
4. Each decision is shown as in `context` (RF-003): its status, its lines, who can change it and the notices of its replacement.
5. Without results it says so and suggests other words, and exits with 0. Without words or folder it stops with an error.

## Rules

- FOLDER is relative to the root of the current project, and the folders of a decision to the root of its own project. Applies to takes several, separated by commas; a pattern (`services/api/**`) counts up to its first `*`.

## Acceptance criteria

### By words

Given C-001 decided in Spanish about "la API pública", C-002 proposed about the API, C-003 open and C-004 discarded, both about the API
When find VERSION publica and find api run
Then the first lists C-001 with its reason, and the second C-001 and C-002 with their status, and not C-003 nor C-004

### By folder

Given C-001 applies to services/api/** and docs/api, C-002 to services, and C-005 has no Applies to
When find --path runs with services/api/v2, docs and services/api-old
Then the first lists C-001 and C-002 and counts one decision without folders, the second only C-001, and the third only C-002

### Words and folder

Given the questions above
When find postgresql --path services/api runs
Then it lists only C-002

### No results

Given no decision has the word kafka
When find kafka runs
Then it says no decision was found and suggests other words; find alone is an error

### Replaced decision

Given C-006 replaces C-005
When find finds C-005
Then it is shown with the notice of its replacement

### Nested projects

Given a decision of product applies to module-a/src and one of module-a to src/core
When find --path src runs in module-a, and find --path module-a/src/core in product
Then both list the two decisions

## Scope

- Out of scope: synonyms and translations; a decision written in other words and without Applies to is not found.
