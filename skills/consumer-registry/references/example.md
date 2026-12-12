# Example

A ConsumerRegistry that meets the acceptance criteria. The content is in the language of the project.

`components/CMP-07-accounting.md`:

```markdown
---
id: CMP-07
name: Accounting
system: Finance
repository: https://git.example.com/finance/accounting
requires:
  - producer: CMP-02
    interface: RC-03
    uses: [payments, rejections]
    origin: registered
    date: 2026-12-07
  - producer: CMP-04
    interface: API-14
    uses: [getInvoice, listInvoicesByDate]
    origin: registered
    date: 2026-11-20
  - producer: CMP-09
    interface: com.example:currencies@2.3
    uses: []
    origin: manifest
    date: 2026-12-01
---

Since 2026-12, reading `rejections` (CMP-02, RC-03) replaces the manual query to the bank.
```

`components/CMP-02-collections.md`:

```markdown
---
id: CMP-02
name: Collections
system: Finance
repository: https://git.example.com/finance/collections
requires: []
---
```
