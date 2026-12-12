# Example

An IncidentLog that meets the acceptance criteria. The content is in the language of the project.

```markdown
---
id: INC-031
title: The delivery note query responds with errors
severity: High
status: resolved
---

## Detection

2026-11-03 09:12, alert ALR-05 (error rate of API-03 greater than 5 %).

## Impact

The customers' logistics systems could not query delivery notes for 38 minutes; it consumed 95 % of the error budget of OS-04.

## Timeline

- 09:12 ALR-05 fires.
- 09:20 The /data disk is at 100 %; GO-07 is applied.
- 09:50 The error rate returns to 0 %.

## Resolution

Freeing space in /data with GO-07; ALR-05 was closed at 09:55.
```
