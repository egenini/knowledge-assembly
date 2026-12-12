# Example

A DeploymentModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: DM-01
title: Delivery notes deployment
scope: Test and production environments
related: [DA-12]
---

```mermaid
flowchart LR
  subgraph app[App node]
    api[delivery-notes-api]
  end
  subgraph db[DB node]
    pg[(PostgreSQL 16)]
  end
  api -- TCP 5432 --> pg
```

## Nodes

| Node | Type | Runs | Observed through | Recovered by |
|---|---|---|---|---|
| app | Container | delivery-notes-api | /health and metrics | GO-03 |
| db | Virtual machine | PostgreSQL 16 | Database metrics | GO-04 |
~~~
