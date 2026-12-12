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

## Causes

1. The disk filled up with logs (timeline, 09:20).
2. Log rotation was not configured on the app node.
3. The RuntimeEnvironmentGuide did not include the rotation.

## Actions

| Action | Changes | Role | Status |
|---|---|---|---|
| Configure log rotation | RuntimeEnvironmentGuide | Deployment | Done |
| Alert at 85 % of the disk | MonitoringCatalog, ALR-12 | Operations | Done |
```
