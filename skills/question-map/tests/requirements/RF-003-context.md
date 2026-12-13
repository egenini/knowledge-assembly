---
id: RF-003
title: Assemble the context to resume a question
status: proposed
source: C-041
related: [RF-002, RF-006]
---

# RF-003 · Assemble the context to resume a question

## Need

As an agent resuming a question, I want the question and only what it needs from the rest of the map so that I work from a small context instead of reading every question.

## Behavior

1. `context C-NNN` prints the whole question.
2. Then the path from the root: each originating question, from the root down, with its decision, or its Current state while it is active.
3. Then the questions it depends on, each with its decision or Current state; a dependency that does not exist says so.
4. Then the decisions of the projects that contain this one that are not already among its dependencies, the questions that arise from it and the questions waiting for its decision, from this project, the ones that contain it and the ones it contains.
5. Then the warnings that name the question, and no Warnings section when there are none.
6. An id that is not in the project stops with an error.

## Acceptance criteria

### Path from the root

Given C-003 arises from C-002, which arises from C-001
When context C-003 runs
Then the path lists C-001 and then C-002

### Dependencies

Given C-003 depends on C-001, decided, and on C-009, which does not exist
When context C-003 runs
Then C-001 appears with its decision and C-009 is said not to exist

### Around it

Given C-004 arises from C-003 and C-005 waits for it
When context C-003 runs
Then C-004 is among the questions that arise from it and C-005 among the ones waiting for its decision

### Its warnings

Given C-003 depends on C-009, which does not exist
When context C-003 runs
Then the warning about C-009 is shown; context C-002 shows no Warnings section

### Unknown id

Given C-077 does not exist
When context C-077 runs
Then it stops with an error naming C-077

## Scope

- Out of scope: the content of artifacts other than questions.
