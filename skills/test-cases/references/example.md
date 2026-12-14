# Example

A TestExecutionGuide that meets the acceptance criteria. The content is in the language of the project.

```markdown
---
id: GEC-05
title: Delivery note lookup
covers: [RF-112, LD-04, API-03]
---

## Coverage

| Verifies | Cases |
|---|---|
| RF-112, delivery note of the customer | C1 |
| RF-112, delivery note of another customer | C2 |
| LD-04, rule 1 | C1 |
| LD-04, rule 2 | C2 |
| API-03, getNote | C1, C2 |
| RNF-007 | C3 |

Coverage review: 2026-12-14, QA; none.

## Preparation

- Test database loaded with `scripts/seed-delivery-notes.sql` (customers C-01 and C-02).
- Test token of customer C-01, from the vault of the test environment.

## Cases

- C1 and C2: scenarios of RF-112, automated in `tests/delivery-notes.feature`.
- C3: load test `tests/load/delivery-notes.js`, 50 requests per second for 5 minutes; expected result: 95th percentile below 300 ms.

## Execution

`npm test -- delivery-notes` and `k6 run tests/load/delivery-notes.js`.

## Evidence

The execution report, with the version tested and the result of each case.
```
