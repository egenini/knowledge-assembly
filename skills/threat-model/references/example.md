# Example

A ThreatModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: MA-01
title: Threat model of the delivery note query
system-version: 1.2
---

## Assets

| Asset | Sensitivity |
|---|---|
| Delivery notes of each customer | Confidential |

## Data flow

```mermaid
flowchart LR
  C[Customer system] -- query --> A[API-03]
  A --> DB[(Delivery note database)]
  subgraph Trust boundary
    A
    DB
  end
```

## Threats

| # | Element | STRIDE | Threat | Likelihood | Impact |
|---|---|---|---|---|---|
| T1 | API-03 | Information disclosure | A customer queries the delivery notes of another customer | Medium | High |

## Controls

| Control | Mitigates | Status | Expressed in |
|---|---|---|---|
| Filter by the customer of the token | T1 | Implemented | RF-112, RNF-009 |
~~~
