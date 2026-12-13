# Example

An IncidentAnalysis that meets the acceptance criteria. The content is in the language of the project.

```markdown
---
id: AI-012
title: Analysis of INC-031, errors in the delivery note lookup
incident: INC-031
status: closed
---

## Summary

For 38 minutes the delivery notes API responded with errors because the /data disk filled up with unrotated logs.

## Timeline

- 2026-11-03 09:12 ALR-05 fires: error rate of API-03 greater than 5 % (INC-031).
- 09:20 The /data disk is at 100 %; GO-07 is applied.
- 09:50 The error rate returns to 0 %.
- 09:55 ALR-05 is closed.

## Causes

1. The disk filled up with logs (timeline, 09:20).
2. Log rotation was not configured on the app node.
3. The RuntimeEnvironmentGuide did not include the rotation.

## What worked and what did not

- Worked: ALR-05 detected the errors 8 minutes after they started, before any customer reported them.
- Worked: GO-07 had the steps to free space in /data, and applying it took 30 minutes.
- Did not work: no alert warned that the disk was filling up; the problem showed only when the API was already failing.
- Did not work: the RuntimeEnvironmentGuide did not mention log rotation, so the app node was installed without it.

## Actions

| Action | Changes | Role | Status |
|---|---|---|---|
| Configure log rotation | RuntimeEnvironmentGuide | Deployment | Done |
| Alert at 85 % of the disk | MonitoringCatalog, ALR-12 | Operations | Done |
```
