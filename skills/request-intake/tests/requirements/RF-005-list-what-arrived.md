---
id: RF-005
title: List what arrived
status: proposed
source: C-061
related: [RF-006]
---

# RF-005 · List what arrived

## Need

As any agent starting a session, I want to see what is in the inbox and the status of each request, so that I know whether there is a request to register or to analyze without anybody telling me.

## Behavior

1. `list` prints the section Inbox with one line per entry of `requests/inbox/` (a file or a folder, without the ones starting with a dot), and the section Requests with one line per request: id, title and status, ordered by status (received, in-analysis, analyzed, closed, discarded). An empty section says "None.".
2. It ends with the line "N in the inbox, M received to analyze.".
3. It changes no file and exits with 0.

## Acceptance criteria

### Pending

Given the inbox has new-one and REQ-001 and REQ-002 are received
When list runs
Then it shows "- new-one", "REQ-001 · Billing change (received)" and "1 in the inbox, 2 received to analyze."

### Empty

Given a project after init --lang es, without requests
When list runs without --lang
Then it answers in Spanish, both sections say "Ninguno.", the .gitkeep is not listed, and it ends with "0 en la bandeja, 0 recibidos para analizar."
