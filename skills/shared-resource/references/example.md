# Example

A SharedResource that meets the acceptance criteria. The content is in the language of the project.

```markdown
---
id: RC-03
title: Daily collection files
producer: Collections
resources:
  - name: payments
    kind: file
    location: sftp://exchange/collections/payments/YYYYMMDD.csv
  - name: rejections
    kind: file
    location: sftp://exchange/collections/rejections/YYYYMMDD.csv
---

## General description

Every day Collections leaves the movements of the previous day so that Accounting records the journal entries: the payments received and the payments rejected by the bank.

## Schema or format

Both files are CSV with a header, separated by semicolons and encoded in UTF-8.

### payments

| Field | Type | Valid values |
|---|---|---|
| payment_date | Date | YYYY-MM-DD |
| invoice_number | Text | Invoice identifier (DataModel, DAT-04) |
| amount | Decimal | Greater than zero, two decimals |
| method | Text | TRANSFER, CARD, CASH |

### rejections

| Field | Type | Valid values |
|---|---|---|
| rejection_date | Date | YYYY-MM-DD |
| invoice_number | Text | Invoice identifier (DataModel, DAT-04) |
| reason | Text | Rejection code of the bank |

## Exchange rules

- Collections publishes the two files before 06:00.
- The consumers read the files and do not modify or delete them.
- Collections keeps each file for 90 days.

## Compatibility

| Change | Resource | Effect |
|---|---|---|
| Add a field at the end | Both | Compatible |
| Change the separator, the order or the name of a field | Both | Breaks |
| Add a value to `method` | payments | Breaks: the consumers validate the list |
```

In the ConsumerRegistry, Accounting (CMP-07) appears as a consumer of the two resources of RC-03.
