# Example

A DataModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: DAT-04
title: Billing data
scope: Billing database
related: [DOM-01]
---

```mermaid
erDiagram
  CUSTOMER ||--o{ INVOICE : receives
  INVOICE {
    string number PK
    date date
    decimal amount
    string customer_id FK
  }
```

## Fields

### INVOICE

| Field | Type | Constraints | Meaning | Sensitivity |
|---|---|---|---|---|
| number | Text | Unique, format F-NNNNNNNN | Invoice identifier | Public |
| amount | Decimal | Greater than zero | Total invoiced | Confidential |
~~~
