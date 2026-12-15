---
id: RF-003
title: Accept originals of any format
status: proposed
source: C-061
related: [RF-001, RF-002, RF-004, RF-006]
---

# RF-003 · Accept originals of any format

## Need

As a person who brings a request, I want to hand over files of any format, compressed files, and files that must not be copied, so that I do not have to prepare them and the project only keeps what it should.

## Behavior

1. Any file is accepted; its extension only decides whether it needs a transcription (RF-004).
2. **Archive.** A zip original is kept and extracted next to itself, in `originals/FILE.zip.contents/`; each extracted file gets its own row, with origin "extracted from originals/FILE.zip", and follows the rule of its format. A zip inside a zip is extracted the same way. An entry whose path is absolute, has `..` or names a drive is skipped.
3. **By reference.** `--ref LOCATION` registers an original without copying it: its row holds the location, the SHA-256 when this machine can read it as a file (empty otherwise, for example for an address) and the origin `reference`.
4. **Size.** The limit is `max-size-mb` in `requests/request-map.json`, 25 by default; check reports each original bigger than it (RF-006).

## Rules

- A zip is extracted down to three levels of nesting; a file with the zip extension that is not a valid archive is kept without extraction. Taken from the code.

## Acceptance criteria

### Zip

Given the inbox has bundle.zip with docs/spec.pdf, readme.txt and an entry ../evil.txt
When new "Zipped" --from bundle.zip runs and later check runs with the request in analysis
Then originals/bundle.zip is listed, originals/bundle.zip.contents/docs/spec.pdf and readme.txt are listed with origin "extracted from originals/bundle.zip", evil.txt is written nowhere, and check asks for the transcription of the extracted PDF and not of the zip

### Nested zip

Given outer.zip holds inner.zip, which holds data.pdf
When new --from outer.zip runs
Then originals/outer.zip.contents/inner.zip.contents/data.pdf is listed with its hash

### Local reference

Given a file outside-recording.mp4 outside the project
When new "Meeting" --ref outside-recording.mp4 runs
Then its row holds its location, its SHA-256 and origin reference, and no mp4 is copied into the request folder

### Address

Given REQ-001 exists
When add REQ-001 --ref https://wiki.example.org/pages/Billing?version=3 runs
Then its row holds the address, an empty hash and origin reference

### Limit

Given request-map.json sets max-size-mb to 0.001 and a request has plan.txt of 5000 bytes
When check runs
Then it warns that plan.txt has more MB than the limit and suggests --ref or Git LFS

## Scope

- Out of scope: other archive formats (7z, rar, tar); they are kept as originals and transcribed as `unread` or by a person.
