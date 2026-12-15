---
id: RF-006
title: Check the requests
status: proposed
source: C-061
related: [RF-001, RF-003, RF-004, RF-005]
---

# RF-006 · Check the requests

## Need

As a person or an agent, at the start of a session or before closing a block of work, I want the requests checked, so that nothing arrived without being taken, no original was edited and nothing interpreted reaches a requirement without a review.

## Behavior

1. `check` reports each finding of the table in the Rules block, one line each starting with ERROR or WARNING (AVISO in Spanish), errors first, and a final line with the number of requests, errors and warnings.
2. It exits with 1 when there is an error and with 0 otherwise, also when there are warnings.
3. It changes no file.

## Rules

Analysis started means a status other than received and discarded.

| Finding | When | Severity |
|---|---|---|
| In the inbox | An entry of requests/inbox/ | Warning |
| No record | A folder REQ-NNN-* without REQ-*.md | Error |
| No id | The record has no header with an id | Error |
| Bad id | The id does not follow REQ-NNN | Error |
| Folder and id | The folder does not start with the id | Error |
| Duplicate id | Two folders have the same id | Error |
| Unknown status | The status is not received, in-analysis, analyzed, closed or discarded | Error |
| Received | The status is received | Warning |
| No Originals | The record has no Originals section | Error |
| Missing original | A listed file does not exist | Error |
| Changed original | The hash of a file differs from its row | Error |
| Big original | A file is bigger than max-size-mb (RF-003) | Warning |
| Unlisted file | A file in originals/ is not listed, is not the transcription of an original and is not named after an original that needs a transcription (a companion such as plan.xlsx.Sheet1.csv) | Warning |
| No transcription | Analysis started and a file that is not plain text has no transcription | Warning |
| Reference changed | A reference readable here has another hash than its row | Warning |
| Reference without transcription | Analysis started and a reference has no transcription | Warning |
| Unknown fidelity | A transcription has a fidelity other than exact, interpreted or unread | Error |
| Stale transcription | Its source-sha256 differs from the hash of the original | Warning |
| Not reviewed | Analysis started and an interpreted transcription has no reviewed-by | Warning |
| Unread | The request is analyzed or closed and a transcription is unread | Warning |
| No outcome | The request is analyzed or closed and its Outcome is empty or keeps the placeholder | Warning |

What breaks the record or the originals is an error; what asks for work or a review is a warning.

## Acceptance criteria

### The trigger

Given the inbox has new-one and REQ-001 and REQ-002 are received
When check runs
Then it warns about inbox/new-one and about each received request, and exits with 0

### Transcriptions needed

Given REQ-001 is in analysis with spec.pdf, mail.eml and notes.md, none transcribed
When check runs
Then it warns that spec.pdf and mail.eml are not plain text and have no transcription, and says nothing of notes.md

### Not before the analysis

Given REQ-001 is received with spec.pdf without transcription
When check runs
Then it does not ask for its transcription

### Review

Given the transcription of mail.eml is interpreted without reviewed-by
When check runs, and again after reviewed-by is filled
Then the first run warns that it is interpreted and nobody reviewed it, and the second does not

### Stale

Given the transcription of spec.pdf has another source-sha256
When check runs
Then it warns that it was made from another version

### Edited original

Given notes.md was edited after it was received
When check runs
Then it reports that notes.md changed since it was received as an error and exits with 1

### Analyzed

Given REQ-002 is analyzed with the placeholder in Outcome and an unread transcription of elsewhere.xlsx
When check runs, and again after Outcome names RF-014
Then the first run warns that the Outcome names nothing and that elsewhere.xlsx was not read, and the second does not warn about the Outcome

### Unlisted and companions

Given originals/ has extra.txt, not listed, and elsewhere.xlsx.Sheet1.csv next to the listed elsewhere.xlsx
When check runs
Then it warns about extra.txt and not about the CSV

### Duplicate id

Given two folders REQ-001-billing-change and REQ-001-other-branch, each with REQ-001.md
When check runs
Then it reports the duplicate id as an error and exits with 1

### Status and fidelity

Given REQ-001 has status pending and a transcription with fidelity approximate
When check runs
Then it reports both as errors and exits with 1

### Record format

Given a folder REQ-005-empty without record, a folder REQ-006-no-header whose record has no header, a record with id REQ-7 in REQ-007-bad, a record with id REQ-009 in REQ-008-moved, a record without Originals section, and a listed original that does not exist
When check runs
Then it reports each of them as an error and exits with 1

### References

Given REQ-001 is in analysis with a local reference without transcription
When check runs, transcription runs for it, check runs, the referenced file changes and check runs
Then the first check asks for originals/outside-recording.mp4.md, the second reports nothing about the reference, and the third warns that the reference changed; an address reference is never reported as changed

### Errors first

Given the inbox has an entry and REQ-001 is received with an original edited after it was received
When check runs
Then the line of the error comes before the warnings and the summary counts 1 error and 2 warnings

### Clean project

Given a project after init
When check runs
Then it says 0 requests, 0 errors, 0 warnings and exits with 0

## Scope

- Out of scope: the content of the transcriptions and of the Request block; a person reviews them.
