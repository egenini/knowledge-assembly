# Example

A task that meets the structure, in the language of the project.

```markdown
---
id: T-004
title: Add the exclusion cases to GEC-01
status: done
trigger: decision C-042
role: QA
skills: [test-cases]
depends-on: [T-003]
part-of: T-001
priority: normal
due:
cause:
unblocked-by: []
created: 2026-12-13
---

# T-004 · Add the exclusion cases to GEC-01

## Order

Add to GEC-01 and run_cases.py the cases that verify the exclusions decided in C-042: a project exclusion, a domain exclusion added to the project one, the list in summary, a file read when nothing excludes it, and a pattern with ! that brings a folder back.

## Done when

GEC-01 lists the five cases in its Coverage and run_cases.py passes them.

## Steps

- [x] Write the cases in run_cases.py
- [x] Add them to the Coverage of GEC-01
- [x] Run the whole suite

## Log

- 2026-12-13: Created; trigger: decision C-042.
- 2026-12-13: In progress.
- 2026-12-13: Done.

## Evidence

`python skills/artifact-index/tests/run_cases.py`: 30 of 30 cases pass, artifact-index 0.3.
```

A blocked task names its cause and what releases it, and the Log says where it was left:

```markdown
status: blocked
cause: contradiction
unblocked-by: [C-043]
...
## Log

- 2026-12-13: Blocked: RF-004 says applies-rule targets DecisionLogic and the code accepts any type; C-043 decides it. Done: steps 1 and 2. Missing: step 3.
```
