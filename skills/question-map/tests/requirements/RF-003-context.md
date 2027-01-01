---
id: RF-003
title: Assemble the context to resume a question
status: proposed
source: C-041, C-071, C-072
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

7. Next to every decision it shows, it gives the notices of its replacement, read from the Replaces block of the other questions: "Replaced by", with what is replaced and the new decision, when the other question is decided; "Under review in", with what may be replaced, while it is open, waiting or proposed; nothing when it is discarded. The notices of the question itself come before it, under Changes to its decision.
8. A decision replaced in parts by several questions shows every notice; when a new decision was replaced in turn, its notice follows.
9. The replaced question is never modified.
10. A decision is shown with its reason and with who can change it; without that line, the role of the question is shown. The lines still empty are left out, and a block with nothing else is not a decision yet.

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

### Replaced decision

Given C-004, decided, whose Replaces block names a part of C-001 and the whole of C-002, and C-005, decided, which replaces another part of C-001
When context C-001, context C-002 or the context of a question that arises from C-001 runs
Then each decision shown says what replaced it, in what, and the new decision, and the file of C-001 is unchanged

### Decision under review

Given C-002 open, waiting or proposed, which names a part of C-001
When context C-001 runs
Then it says that C-001 is under review in C-002 and stays in force; with C-002 discarded it says nothing

### Replacement in turn

Given C-003 replaces C-002, which replaced C-001
When context C-001 runs
Then it shows both replacements; with a circular replacement it ends without an error

### Reason and who can change it

Given C-002 with the role Architecture and a decision with its reason, and C-009 open with the empty lines that new leaves
When the context of a question that arises from each one runs
Then C-002 is shown with its reason and Architecture as who can change it, and C-009 with its Current state

## Scope

- Out of scope: the content of artifacts other than questions.
