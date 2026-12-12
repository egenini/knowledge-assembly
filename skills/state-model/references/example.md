# Example

A StateModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: EST-03
title: Delivery note states
scope: Delivery note entity (DOM-01)
related: [RF-112, DOM-01]
---

```mermaid
stateDiagram-v2
  [*] --> issued
  issued --> delivered: delivery confirmation
  issued --> cancelled: cancellation
  delivered --> [*]
  cancelled --> [*]
```

## Transitions

| Source | Event | Condition | Action | Target |
|---|---|---|---|---|
| issued | cancellation | The delivery has not left the warehouse | Releases the stock | cancelled |
~~~
