# Example

A NonFunctionalRequirement that meets the acceptance criteria. The content is in the language of the project.

```markdown
---
id: RNF-007
title: Response time of the delivery note query
status: proposed
characteristic: Performance efficiency
source: Service agreement with customer logistics
related: [RF-112, OS-03]
---

## Scenario

| Element | Value |
|---|---|
| Source | A customer's logistics system |
| Stimulus | Query of a delivery note by its number |
| Environment | Normal operation, up to 50 queries per second |
| Affected part | Delivery note API (API-03) |
| Response | The system returns the delivery note |

## Measure

| Measure | Threshold | Where it is observed |
|---|---|---|
| 95th percentile of the response time | Less than 300 ms | Latency metric of API-03 in the MonitoringCatalog |
```
