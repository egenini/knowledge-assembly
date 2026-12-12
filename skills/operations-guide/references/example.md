# Example

An OperationsGuide that meets the acceptance criteria. The content is in the language of the project.

```markdown
---
id: GO-07
title: The data disk of the application server exceeds 85 %
trigger: ALR-12
---

## Trigger

Alert ALR-12 of the MonitoringCatalog: usage of the disk /data above 85 % for 10 minutes.

## Prerequisites

- SSH access to the application server with the operations user.
- Write permission on /data/logs.

## Procedure

1. See the usage per folder: `du -sh /data/* | sort -h`. Expected result: /data/logs is the largest folder.
2. Compress the logs older than 7 days: `find /data/logs -name '*.log' -mtime +7 -exec gzip {} \;`.
3. Delete the compressed logs older than 30 days: `find /data/logs -name '*.gz' -mtime +30 -delete`.

## Escalation decision

| Usage after step 3 | Escalate to |
|---|---|
| Below 85 % | No one |
| 85 % or more | Platform owner |

## Verification

`df -h /data` shows a usage below 85 %, and the alert ALR-12 closes by itself within 10 minutes.

## Example

On 2026-11-03, `du` showed /data/logs with 41 GB; after step 3, `df -h /data` showed a usage of 62 %.

## Related artifacts

- MonitoringCatalog: ALR-12.
- ConfigurationGuide: GC-02, log retention.
```
