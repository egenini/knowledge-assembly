---
id: RF-004
title: Transcribe an original
status: proposed
source: C-061
related: [RF-003, RF-006]
---

# RF-004 · Transcribe an original

## Need

As an agent analyzing a request, I want to write next to each original that is not plain text what was read from it, with the hash of the original, the method and the fidelity, so that another agent without the capability to read that format works from the same text and a person knows what was interpreted.

## Behavior

1. `transcription REQ-NNN FILE --method TEXT --fidelity exact|interpreted|unread` writes the transcription with a header (source, source-sha256, method, fidelity, empty reviewed-by and reviewed-on, made-on) and a title "Transcription of NAME"; the agent writes the text below.
2. FILE is the path of the original as listed in Originals (`originals/...`), or the location of a reference.
3. The transcription of a file is `FILE.md` next to it; the one of a reference is `originals/NAME.md`, NAME being the last segment of the location without query nor fragment, with any other character than letters, digits, dot, underscore and hyphen replaced by a hyphen.
4. The hash is the one of the original now; for a reference that cannot be read here, the one of its row.
5. An original that needs no transcription (plain text: md, markdown, txt, csv, tsv, json, yaml, yml, xml, html, htm; or a zip, read through its extracted files) gets none: it says so and exits with 0.
6. A transcription that exists is not overwritten: it says so and exits with 2. With `--refresh` it rewrites the header with the current hash and keeps the text.
7. A request that does not exist or a FILE that is not one of its originals stops it with exit 2.

## Rules

| Fidelity | When |
|---|---|
| exact | Mechanical conversion with a tool |
| interpreted | A model or a person described or summarized it; a person reviews it before a requirement cites it |
| unread | Nobody could read it; the person summarizes or discards it before the request is analyzed |

The method by format is in `references/transcription.md`.

## Acceptance criteria

### Header

Given REQ-001 has originals/billing-change/spec.pdf
When transcription REQ-001 originals/billing-change/spec.pdf --method "pdftotext 4.04" --fidelity exact runs
Then originals/billing-change/spec.pdf.md exists with source-sha256 equal to the hash of the PDF and fidelity exact

### Refresh

Given the transcription of spec.pdf has another hash and a body
When transcription runs again with --refresh
Then its hash is the current one and the body "# Transcription of spec.pdf" is kept

### Reference

Given REQ-001 has the references outside-recording.mp4 and https://wiki.example.org/pages/Billing?version=3
When transcription runs for each
Then it writes originals/outside-recording.mp4.md and originals/Billing.md

### Refused

Given REQ-001 has spec.pdf, already transcribed, and notes.md
When transcription runs for spec.pdf without --refresh, for notes.md, for originals/other.pdf and for REQ-009
Then it exits with 2 saying the transcription exists, with 0 saying notes.md is plain text, and with 2 for the file that is not an original and for the request that does not exist

## Scope

- Out of scope: the transcription itself; the agent or a tool writes it (references/transcription.md).
