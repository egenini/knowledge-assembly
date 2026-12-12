# Example

A ClassModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: CLA-07
title: Delivery notes service
scope: Component delivery-notes-api
related: [EST-03, SEC-05]
---

```mermaid
classDiagram
  DeliveryNoteController --> DeliveryNoteService
  DeliveryNoteService --> DeliveryNoteRepository
```

## Responsibilities

| Class | Responsibility |
|---|---|
| DeliveryNoteService | Applies the lookup rules for the delivery notes of the authenticated customer |
~~~
