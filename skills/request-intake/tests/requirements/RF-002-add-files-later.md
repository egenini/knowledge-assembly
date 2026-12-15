---
id: RF-002
title: Add files that arrive later
status: proposed
source: C-061
related: [RF-001, RF-003]
---

# RF-002 · Add files that arrive later

## Need

As the agent who keeps a request, I want to add a file that arrives after the request was registered, so that it joins the same request with its hash and the Log says when it arrived.

## Behavior

1. `add REQ-NNN --from PATH ...` places each path as `new` does (RF-001: moved from the inbox, copied from elsewhere) and `--ref LOCATION ...` registers each location by reference (RF-003).
2. It appends one row per file at the end of the Originals table and a Log entry with today's date, the number of files and their paths.
3. A request that does not exist, a call without `--from` nor `--ref`, or a path of `--from` that does not exist stops it: it says why, changes nothing and exits with 2.

## Acceptance criteria

### A late file

Given REQ-001 exists with a.pdf and a file late.pdf outside the inbox
When add REQ-001 --from late.pdf runs
Then the Originals table has a row "originals/late.pdf" with its hash and origin late.pdf, the Log has "1 files added: originals/late.pdf.", and check reports no unlisted file

### Refused

Given REQ-001 exists and REQ-009 does not
When add REQ-009 --from late.pdf runs, add REQ-001 alone runs, and add REQ-001 --from nope.pdf runs
Then each exits with 2 with "REQ-009 does not exist.", "Give --from or --ref." and "nope.pdf does not exist", and the record of REQ-001 is unchanged
