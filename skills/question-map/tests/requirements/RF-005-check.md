---
id: RF-005
title: Check the questions
status: proposed
source: C-041, C-052, C-056, C-071, C-072
related: [RF-004, RF-006]
---

# RF-005 · Check the questions

## Need

As a person or an agent closing a block of work, I want the questions checked so that broken relations, missing blocks and pending items that hide decisions are found.

## Behavior

1. `check` reports each finding of the table in the Rules block, one line each starting with ERROR or WARNING, errors first, and a final line with the number of questions, errors and warnings.
2. It exits with 1 when there is an error and with 0 otherwise, also when there are warnings.
3. The map and `context` list the same findings, each labelled Error or Warning.
4. `check --all` checks every project from the top project down and starts each warning with the path of its project.

## Rules

| Finding | When | Severity |
|---|---|---|
| No header | A file of the folder has no header with an id; it is ignored | Error |
| Duplicate id | Two files have the same id | Error |
| Bad id | The id does not follow C-NNN | Error |
| Unknown status | The status is not open, waiting, proposed, decided or discarded | Error |
| Unknown origin | arises-from names a question that does not exist | Error |
| Self dependency | depends-on names the question itself | Error |
| Unknown dependency | depends-on names a question that does not exist | Error |
| Dependency outside | depends-on names a question of a project that does not contain this one | Error |
| Waiting without dependencies | waiting, with no depends-on and a Current state that names no id other than a question id (a task, an artifact) | Warning |
| Pending item that asks for a decision | an item of Pending starts with decide, choose, define whether, evaluate whether, determine whether, or their Spanish forms decidir, elegir, definir si, evaluar si, determinar si, resolver si | Warning |
| Missing decision | proposed or decided without an answer in the Decision block | Warning |
| Incomplete decision | proposed, and its Decision does not say its reason, or who can change it when the question has no role; Applies to and Reconsider if are optional, and a question already decided is not checked | Warning |
| Incomplete expected effect | an Expected effect block without the Expected or the Review line | Warning |
| Overdue expected effect | a decided question whose Review is a date already passed and whose Result is empty | Warning |
| Empty current state | open or waiting with an empty Current state | Warning |
| Cycle | the dependencies form a cycle | Error |
| Unknown replacement | Replaces names a question that does not exist | Error |
| Self replacement | Replaces names the question itself | Error |
| Replacement outside | Replaces names a question that is neither of this project, nor of one that contains it, nor of one it contains | Error |
| Circular replacement | the replacements form a cycle | Error |
| Replacement without its part | a line of Replaces does not say what is replaced | Warning |
| Unreadable replacement | a line of Replaces does not start with the id of a question | Warning |
| Project keys | see RF-006 | Error for an invalid or repeated key; Warning for an undeclared key |

What breaks the graph or the format is an error; what asks for a review is a warning, as in artifact-index and task-map (C-052).

## Acceptance criteria

### Clean project

Given a project without warnings
When check runs
Then it says 0 errors and 0 warnings and exits with 0

### Each finding

Given a question with each condition of the table
When check runs
Then it reports that finding with its severity, naming the question, and exits with 1 for an error and 0 for a warning

### Errors first

Given C-002 depends on C-404 and has an empty current state
When check runs
Then the error comes before the warning, the summary counts 1 error and 1 warning, the exit code is 1, and context C-002 labels them Error and Warning

### Expected effect

Given C-005 decided with Review 2020-01-01 and no Result, C-006 with an Expected effect without Expected and Review, and other effects reviewed in the future, by an event or with a Result
When check runs
Then it warns about C-005 and C-006 only, in English or in Spanish, and exits with 0

### Reason and who can change it

Given proposed questions without a reason, with a reason and a role, and with both lines, and a decided question without them
When check runs
Then it warns only about the first one, naming what is missing

### External wait

Given C-001 waits and its Current state names T-004; C-002 waits and names only C-001
When check runs
Then it warns about C-002 and not about C-001

### Cycle

Given C-001 depends on C-002 and C-002 on C-001
When check runs
Then it reports the cycle C-001 → C-002 → C-001

### File problems

Given a file without header, an id X-1 and two files with C-001
When check runs
Then it reports the three

## Scope

- Out of scope: the content of the blocks beyond being empty or not.
