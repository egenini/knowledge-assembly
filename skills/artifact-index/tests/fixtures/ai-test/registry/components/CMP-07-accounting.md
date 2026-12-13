---
id: CMP-07
name: Accounting
system: Finance
repository: https://git.example.com/finance/accounting
requires:
  - producer: CMP-04
    interface: API-03
    uses: [getNote, listNotes]
    origin: registered
    date: 2026-11-20
---
