---
id: RF-001
title: Register a request
status: proposed
source: C-061
related: [RF-002, RF-003, RF-006]
---

# RF-001 · Register a request

## Need

As a person who brings a request, or the agent who receives it, I want one command to register it with its files, so that it gets an id nobody writes by hand, its originals are kept unedited with their hash, and any agent finds it afterwards.

## Behavior

1. `new "Title"` assigns the next id after the highest number among the folders `requests/REQ-NNN-*` (REQ-NNN, three digits at least) and creates `requests/REQ-NNN-slug/`, the slug taken from the title.
2. Each path of `--from` is placed in `originals/`: a file keeps its name and a folder keeps its name with its files inside. What comes from `requests/inbox/` is moved, and an emptied inbox folder is removed; what comes from elsewhere is copied.
3. It writes the record `REQ-NNN.md`: a header with id, title, status `received`, received (the date of `--received`, or today), requester (the text of `--requester`) and role Analysis; and the sections Request, Originals, Outcome and Log. Originals has one row per file with its path from the request folder, its SHA-256 and where it was received from (the path from the project root, or the path as given when it is outside the project). The Log has an entry with the number of files.
4. A request without `--from` nor `--ref` is registered with an empty Originals table: a request made in a conversation or a call.
5. A path of `--from` that does not exist stops the creation: it names the path, creates nothing and exits with 2.
6. Two sessions creating at the same time get different ids: the creation takes a lock on `requests/`.
7. The first `new` creates `requests/inbox/` and `requests/README.md` when they do not exist, as `init` does.
8. `init` creates `requests/inbox/` (with a `.gitkeep`) and `requests/README.md`, the short guide for the person who brings requests, in the language of the project. It does not overwrite an existing README.
9. The language of the headings, of the README and of the messages is the one of `--lang`; without it, the one of the existing requests (read from the heading of their Log), then the one of `requests/README.md` (read from its title), then English.

## Rules

- The lock waits up to 10 seconds for another creation and takes a lock older than 30 seconds as left by a process that died. Taken from the code.
- The slug keeps up to 50 characters of lowercase letters, digits and hyphens, without accents; an empty slug is `request`. Taken from the code.
- A file whose name is already taken in `originals/` gets a suffix `-2`, `-3`… before its extension. Taken from the code.

## Acceptance criteria

### From the inbox

Given the inbox has a folder billing-change with mail.eml, spec.pdf and notes.md
When new "Billing change" --from that folder --requester "Client X" --received 2026-12-14 runs
Then it creates REQ-001-billing-change/REQ-001.md in status received with requester Client X, moves the three files to originals/billing-change/, lists each with its SHA-256 and its origin under requests/inbox/, and the inbox folder no longer exists

### Next id and copy

Given REQ-001 exists and a file elsewhere.xlsx outside the inbox
When new "Second" --from elsewhere.xlsx runs
Then it creates REQ-002, places originals/elsewhere.xlsx, and elsewhere.xlsx is still where it was

### Language

Given an empty project
When new runs with --lang es, and later check runs without --lang
Then the record has the headings Pedido, Originales and Registro and the table header "| Archivo | SHA-256 | Recibido de |", and check answers in Spanish

### Missing source

Given nope.pdf does not exist
When new "Ghost" --from nope.pdf runs
Then it says that nope.pdf does not exist, exits with 2 and no request folder is created

### At the same time

Given an empty project
When four new run at the same time
Then they create REQ-001, REQ-002, REQ-003 and REQ-004

### Without files

Given an empty project
When new "Phone call" runs
Then it creates REQ-001 with an empty Originals table and a Log entry "Received with 0 files."

### Same name

Given the inbox has a file a.pdf and the project has another file sub/a.pdf
When new runs with both in --from
Then originals/ holds a.pdf and a-2.pdf, each in its own row with its own hash

### Init and README

Given an empty project
When init runs with --lang es
Then it creates requests/inbox/ and requests/README.md starting with "# Pedidos", with the section "Entregar un pedido", and check reports neither the README nor the .gitkeep; and the first new of a project without requests/ leaves the README in English

## Scope

- Out of scope: filling the Request block; Analysis writes what is asked in the words of whoever asks.
- Out of scope: deciding whether a file is part of the request, an artifact of the system or an external source; Analysis classifies it (SKILL.md, step 4).
