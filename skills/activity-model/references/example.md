# Example

An ActivityModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: ACT-02
title: Reconciliation of customer deliveries
scope: From the receipt of the goods to the claim
related: [RF-112, LD-04]
---

```mermaid
flowchart TD
  A([Receives goods]) --> B[Looks up the delivery note]
  B --> C{Does it match?}
  C -- Yes --> D([Reconciled])
  C -- No --> E[Records claim] --> F([Claim open])
```

## Steps

| Step | Actor | Result | Requirement |
|---|---|---|---|
| Looks up the delivery note | Customer logistics | Delivery note with its status | RF-112 |
~~~
