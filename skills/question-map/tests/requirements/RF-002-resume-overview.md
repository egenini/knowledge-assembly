---
id: RF-002
title: Show where the conversation was left
status: proposed
source: C-041, C-056, C-072
related: [RF-003, RF-006]
---

# RF-002 · Show where the conversation was left

## Need

As a person or an agent starting a session, I want the active questions grouped and ordered so that I can resume the right one without remembering any id.

## Behavior

1. `overview` lists the active questions (open, waiting, proposed), each with its text, its id in parentheses, its status, its role and its last activity.
2. The groups, in order: the last question worked on; the waiting ones whose dependencies are all closed (ready to resume); the proposed ones (decisions waiting for acceptance); the rest, most recent first. A question appears once, in the first group it belongs to.
3. Each entry shows the open questions it waits for, its Current state and its Pending block.
4. The decided or discarded questions with a Pending block are listed apart, with their pending items.
5. The decided questions with an Expected effect whose Result is empty are listed under Effects to check, ordered by their Review, each with its Review and its Expected line. The labels of the lines are read in English or Spanish (C-056).
6. `--role ROLE` keeps the questions of that role, comparing without case.
7. Without active questions it says so.
8. In a project inside others, it adds the decisions of the containing projects; in a project that contains others, the last question worked on may be one of a contained project, and each contained project gets a line with its active questions, its decisions to accept and its last activity.

9. A decided question listed with its pending items, an effect to check or a decision of a containing project carries the notices of its replacement (RF-003), without the text of the new decision.

## Rules

- The last activity is the latest date of the Log, or the creation date; the modification time of the file breaks ties. Taken from the code.
- A waiting question without dependencies is never ready to resume: what it waits for is external.

## Acceptance criteria

### Last worked on

Given C-002 has the latest Log date
When overview runs
Then C-002 is under Last worked on

### Ready to resume

Given C-004 waits only for C-003, which is decided, and C-009 waits for T-002 without dependencies
When overview runs
Then C-004 is under Ready to resume and C-009 is not

### Decisions to accept

Given C-005 is proposed
When overview runs
Then C-005 is under Decisions waiting for acceptance

### What it waits for

Given C-006 waits for C-001, which is open
When overview runs
Then the entry of C-006 says it waits for the text of C-001

### Pending items

Given C-002 has a Pending block and C-007 is decided with a Pending block
When overview runs
Then the entry of C-002 shows its pending items, and C-007 is under Pending tasks of closed questions

### Closed questions

Given C-003 is decided and C-008 discarded
When overview runs
Then neither is listed as active

### Role

Given C-006 has the role Product
When overview --role product runs
Then it lists C-006 and none without that role

### Nothing active

Given a project without active questions
When overview runs
Then it says there are no active questions

### Effects to check

Given C-001 decided with an Expected effect reviewed on 2999-01-01 and an empty Result, C-002 decided with a Result, C-003 open with an Expected effect, and C-004 decided with the Spanish lines Se espera and Se revisa "al terminar T-001"
When overview runs
Then Effects to check lists C-001 with "review: 2999-01-01; expected: …" and C-004 with its event, and not C-002 nor C-003

### Replaced decision

Given C-001 decided with a Pending block and an Expected effect, and C-002 decided, which replaces a part of it
When overview runs
Then both entries of C-001 say that C-002 replaced it and in what

## Scope

- Out of scope: choosing the question to resume; the skill tells the agent how to choose.
