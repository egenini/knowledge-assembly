---
id: RF-004
title: Check the artifacts of a project
status: proposed
source: C-032, C-039, C-043, C-040
related: [RF-001, C-040]
---

# RF-004 · Check the artifacts of a project

## Need

As a person or an agent about to deliver a change or adopting the framework in a project, I want the artifacts checked against their rules so that defects in references, currency, catalog, structure and coverage are found before delivery.

## Behavior

1. `check` checks the whole project, or with identifiers or paths, those artifacts and what they reference directly.
2. It reports the findings of six families: graph, currency, catalog, structure (the rules each type declares in the configuration), gross coverage (current requirement that no current test case verifies) and fine coverage (an element of an artifact, as an acceptance criterion, a rule or an operation, that the coverage of the test cases that verify the artifact does not name, configured in `coverage.fine`).
3. Each finding is an error or a warning; the severity of each kind of finding is the one in the table of the Rules block.
4. The structure of an obsolete artifact is not checked.
5. It exits with 1 when there is an error and with 0 otherwise; with `--json` it writes the same result as JSON.

## Rules

| Finding | Severity |
|---|---|
| Typed reference to an identifier that does not exist | Error |
| Same identifier in two types | Error |
| Replacement that does not exist; replacement cycle | Error |
| Obsolete artifact without replacement | Error |
| Retirement date passed in an artifact still referenced | Error |
| Invalid date; invalid status value; missing header field or mandatory block | Error |
| Catalog location that does not exist; obsolete catalog row without replacement or with an invalid date | Error |
| Typed reference or mention of an obsolete artifact from a current one | Warning |
| Identifier of a type the relation does not accept (read as a mention) | Warning |
| Chain of replacement that reaches no current artifact | Warning |
| Artifact not in the catalog; catalog currency that contradicts the header; configured catalog that does not exist | Warning |
| File name that does not start with the identifier; file without identifier; unreadable file | Warning |
| Interface consumed and consumer registry not configured | Warning |
| Current requirement that no current test case verifies | Warning |
| Acceptance criterion, rule or operation not named in the coverage of the test cases that verify its artifact | Warning |

The table is taken from the code: C-039 gave three examples of each severity and the code set the rest.

## Acceptance criteria

### Broken reference

Given services/notes gathers LD-77, which does not exist
When check runs
Then it reports an error on services/notes naming LD-77, and the exit code is 1

### Missing mandatory block

Given LD-04 has no block Inputs
When check runs
Then it reports an error on LD-04 naming the block Inputs / Entradas

### Replacement that does not exist

Given RF-121 declares replaced-by RF-999, which does not exist
When check runs
Then it reports an error on RF-121 that names RF-999 in replaced-by and says RF-999 does not exist

### Reference to an obsolete artifact

Given RF-112 applies LD-03, which is superseded by LD-04
When check runs
Then it reports a warning on RF-112 naming LD-03 and its replacement LD-04

### Target of another type

Given the block Rules of RF-112 names C-002, and RF-140 declares replaced-by LD-04
When check runs
Then it warns on RF-112 that applies-rule names C-002, a Question, where DecisionLogic is expected, and on RF-140 that replaced-by names LD-04, a DecisionLogic, where FunctionalRequirement is expected

### Requirement without case

Given RF-120 is accepted and no test case verifies it
When check runs
Then it reports a warning on RF-120 for coverage

### Acceptance criterion without case

Given RF-112 is accepted, GEC-05 verifies it and names two of its three acceptance criteria
When check runs
Then it warns on RF-112 that the criterion 'Note that does not exist' is not named in the coverage of GEC-05, and not about the other two

### Rule without case

Given LD-04 is accepted with rules 1 and 2, and GEC-05 names only rule 1
When check runs
Then it warns on LD-04 about rule '2' and not about rule '1'

### Operation without case

Given API-03 has the operations getNote and listNotes, and GEC-05 names only getNote
When check runs
Then it warns on API-03 about the operation 'listNotes' and not about getNote

### Element listed as not covered

Given GEC-05 lists the criterion 'note that does not exist' of RF-112 as not covered
When check runs
Then it does not warn about that criterion

### Gherkin scenarios as criteria

Given the acceptance criteria of RF-112 are a Gherkin block with the scenarios 'Delivery note of the customer' and 'Archived note', and GEC-05 names only the first
When check runs
Then it warns about 'Archived note' and not about the first

### Scope of a change

Given RF-112 references RNF-007, DOM-01, LD-04 and LD-03
When check RF-112 runs
Then it checks those five artifacts and no other

### Only warnings

Given a project whose only findings are warnings
When check runs
Then the exit code is 0

## Scope

- Fine coverage counts the elements a case names; whether the case verifies them is reviewed by an agent (C-040).
