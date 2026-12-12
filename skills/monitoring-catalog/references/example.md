# Example

A MonitoringCatalog that meets the acceptance criteria. The content is in the language of the project.

```markdown
## Metrics

| Metric | Meaning | Unit | Origin | Measures |
|---|---|---|---|---|
| delivery_notes_latency_p95 | 95th percentile of the response time of API-03 | ms | delivery-notes-api | RNF-007, OS-03 |

## Alerts

| Id | Condition | Threshold | Severity | Notifies | Procedure |
|---|---|---|---|---|---|
| ALR-12 | Use of the /data disk | > 85 % for 10 min | Warning | Operations on-call | GO-07 |
```
