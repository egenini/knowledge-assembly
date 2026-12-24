# Request

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Record |
| **Composition** | Simple |
| **Need** | Know what happened |
| **Recipients** | Person and agent |
| **Providing role** | Analysis |
| **Requiring roles** | The roles that derive artifacts from the request: Analysis first, and whoever the request concerns (Architecture, Design, Security, QA) |
| **Predominant text type** | Narrative |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: work starts from a request with files, or from a request that must be traced |
| **Scope** | Event |
| **Life cycle** | By states: received, in-analysis, analyzed, closed, discarded. The originals are not edited; later files are added with their row and a dated entry. |
| **Medium** | A folder per request in the project folder `requests/`, named `REQ-NNN-title/`, with the record `REQ-NNN.md` (Markdown with a YAML header), the originals in `originals/` and, next to each original that is not plain text, its transcription `FILE.md`. What arrives and is not registered waits in `requests/inbox/`. |
| **Structure** | Defined by the sheet |
| **Origin** | Received: the originals come from whoever asks; the record and the transcriptions are written during the intake |

## Description

The Request records what someone asks for, with the files that came with it: a mail, a document, a spreadsheet, a recording, a mockup, a regulation (Knowledge Assembly, section 5, Requests). It is the origin that requirements, decision logic and questions cite, and the trigger of the work: what is in the inbox and every request in status `received` are pending, and any agent learns it from the files, not from a tool.

A script assigns the identifier, so nobody numbers by hand, and keeps the hash of each original. What an agent had to interpret to read an original (a scanned document, an image, a recording) is written down as a transcription with its fidelity, so another agent without that capability works with the same text.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier REQ-NNN, title, status, date received, who asks and role. | Descriptive | Informative | Header | Mandatory |
| **Request** | What is asked, who asks and what for, in the words of whoever asks; the date by which it is needed and its reason, when there is one; when it changes an earlier request, which one. | Descriptive | Informative | Paragraph | Mandatory |
| **Originals** | Each file received with its path, its hash and where it came from; an original registered by reference, with its location and its hash when it can be read; the files extracted from an archive, each with its row. | Descriptive | Informative | Table | Conditional: files came with the request |
| **Transcriptions** | Next to each original that is not plain text, its text with the hash of the original, the method, the fidelity (exact, interpreted or unread) and who reviewed it. | Descriptive | Informative | One file per original | Conditional: an original is not plain text |
| **Outcome** | The requirements, decision logic, questions and tasks that came out of the request, by identifier. | Descriptive | Informative | List | Mandatory from status analyzed |
| **Log** | Dated entries: reception, files added, start and end of the analysis, close or discard with its reason. | Narrative | Informative | Dated entries | Mandatory |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | The script, at registration | The identifier was assigned by the script, and the title names what is asked. |
| **Request** | The originals; conversation with whoever asks | Whoever reads it knows what is asked, by whom, what for and by when, without opening the originals. |
| **Originals** | The files received | Each file has its row, and its hash matches the file. |
| **Transcriptions** | The original; a conversion tool, a model or a person | The hash matches the original; an interpreted transcription has a reviewer before a requirement cites it; an unread one is summarized or discarded by the person before the request is analyzed. |
| **Outcome** | The artifacts derived | Each identifier exists and cites the request in its origin. |
| **Log** | The intake and the analysis | Each entry has its date and a single fact. |

## Own rules

- **The script numbers.** Nobody writes REQ-NNN by hand; the script assigns it with a lock, and its check reports a duplicate identifier from two branches.
- **The trigger is in the files.** What is in `requests/inbox/` and every request in status `received` are pending. The project's instructions for agents (AGENTS.md or equivalent) say to look at them at the start of a session, and the check reports them.
- **The originals are not edited.** A new version of a file is another original, added with its row.
- **Any format is accepted.** The format only decides whether a transcription is needed. An archive is extracted next to itself and each file follows its own format.
- **What should not be copied is referenced.** An original too big for the repository, with data that must not be copied, or living in another system is registered by reference: its location and its hash, which the check compares when it can read it. Its transcription is the copy of what was read. The project sets the size from which an original is referenced.
- **What was interpreted is written down.** An original that is not plain text is read through its transcription, so every agent reads the same thing whatever its capabilities.
- **The requirements cite the request.** Each artifact derived from it names REQ-NNN in its origin, with the place in the original: page, sheet and cell, minute, screen.
- **Other owners keep their documents.** An original that is an artifact of the system made outside the framework goes through the intake of existing artifacts, and one with another owner that the system keeps using is registered as an external source.
- **Sensitive data stays out.** An original with secrets or personal data that are not needed is registered by reference, and its transcription leaves the data out.
- **Statuses and fidelities are written in English.** The `status` field takes `received`, `in-analysis`, `analyzed`, `closed` or `discarded`, and `fidelity` takes `exact`, `interpreted` or `unread`, in every language of the project, so tools read them the same way.

## Example

```markdown
---
id: REQ-004
title: Bill by delivery note
status: analyzed
received: 2026-12-14
requester: Sales, Laura Pérez
role: Analysis
---

# REQ-004 · Bill by delivery note

## Request

Sales asks that an invoice can gather several delivery notes of the same customer, so that customers with many deliveries a month receive one invoice. The attached spreadsheet has the customers and the grouping rule.

## Originals

| File | SHA-256 | Received from |
|---|---|---|
| originals/mail.eml | 3f1c…a9 | requests/inbox/mail.eml |
| originals/customers.xlsx | 77b0…12 | requests/inbox/customers.xlsx |

## Outcome

- RF-121 · Invoice several delivery notes
- LD-09 · Grouping of delivery notes
- C-014 · Do credit notes follow the same grouping?

## Log

- 2026-12-14: Received with 2 files.
- 2026-12-14: Analysis starts; mail.eml transcribed (exact), customers.xlsx transcribed (exact for the data, interpreted for the rule), reviewed by Laura Pérez.
- 2026-12-15: Analyzed; RF-121 and LD-09 proposed, C-014 open.
```

Transcription `originals/customers.xlsx.md`:

```markdown
---
source: customers.xlsx
source-sha256: 77b0…12
method: export of each sheet to CSV; the rule read by an agent
fidelity: interpreted
reviewed-by: Laura Pérez
reviewed-on: 2026-12-14
made-on: 2026-12-14
---

# Transcription of customers.xlsx

Sheet Customers, in customers.xlsx.Customers.csv: one row per customer with its code and whether it is billed monthly.

Sheet Rule (summary): the delivery notes of a monthly customer are grouped by calendar month; a delivery note with a claim is billed apart.
```

## References

- ISO/IEC/IEEE 29148:2018, *Requirements engineering*: stakeholder requirements and their traceability to the source.
- *AGENTS.md*: <https://agents.md/>
