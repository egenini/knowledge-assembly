# Example

A SequenceModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: SEC-05
title: Query of a delivery note
scope: Customer system, delivery note API and delivery note database
related: [RF-112, API-03]
---

```mermaid
sequenceDiagram
  participant C as Customer system
  participant A as Delivery note API
  participant B as Delivery note database
  C->>A: GET /delivery-notes/{number}
  A->>B: find the customer's delivery note
  alt exists
    B-->>A: delivery note
    A-->>C: 200 delivery note
  else does not exist
    A-->>C: 404
  end
```
~~~
