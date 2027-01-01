---
id: RF-004
title: Generate the map
status: proposed
source: C-041, C-072
related: [RF-005]
---

# RF-004 · Generate the map

## Need

As a person, I want a map of the questions that I can read at a glance so that I see what arises from what, what waits for what and what needs my acceptance.

## Behavior

1. `map` writes MAP.md in the questions folder: a Mermaid flowchart with a node per question styled by its status, a solid arrow from each originating question and a dotted arrow to each dependency, with a node for each question of another project it references.
2. Then a table with each question: link to its file, text, status, role, origin and dependencies.
3. Then the questions ready to resume, the decisions to accept, the decisions replaced or under review (RF-003) and the warnings of the check.
4. It prints the number of questions by status, a READY line for each question ready to resume and the warnings.
5. MAP.md is derived: it says so at the top and is regenerated, never edited.

## Rules

- Labels longer than 60 characters are cut with an ellipsis. Taken from the code.

## Acceptance criteria

### Graph and table

Given C-002 arises from C-001 and C-003 waits for C-001
When map runs
Then MAP.md has the arrow from C-001 to C-002, the dotted arrow from C-003 to C-001 and a row for C-002 with its origin

### Sections

Given C-003 waits only for C-001, decided; C-004 is proposed; C-005 arises from C-404, which does not exist
When map runs
Then MAP.md lists C-003 as ready to resume, C-004 to accept and a warning naming C-404

### Replaced decisions

Given C-002, decided, replaces a part of C-001
When map runs
Then MAP.md lists C-001 under Decisions replaced or under review, with C-002

### Output

Given the five questions above
When map runs
Then it prints the counts by status and a READY line for C-003

## Scope

- Out of scope: maps of several projects in one file.
