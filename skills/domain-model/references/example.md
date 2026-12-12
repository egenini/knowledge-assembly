# Example

A DomainModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: DOM-01
title: Deliveries domain
scope: Delivery notes, deliveries and customers
related: [RF-112]
---

```mermaid
classDiagram
  Customer "1" -- "*" Delivery
  Delivery "1" -- "1..*" DeliveryNote
  class DeliveryNote {
    number
    date
    status
  }
```

## Entities

| Entity | Definition | Owner |
|---|---|---|
| Delivery note | Document that accompanies a delivery | Sales |
~~~
