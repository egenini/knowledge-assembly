# Example

A FunctionalRequirement that meets the acceptance criteria. The content is in the language of the project.

```markdown
---
id: RF-112
title: Query a delivery note by its number
status: proposed
source: Customer logistics, meeting of 2026-11-20
related: [RF-110, LD-04, RNF-007]
---

## Need

As a customer's logistics system, I want to query a delivery note by its number so that I can reconcile the deliveries received.

## Behavior

The system returns the delivery note with its number, its date and its status, only if the delivery note belongs to the customer making the query.

## Acceptance criteria

### Delivery note of the customer

Given a delivery note R-00012345 issued for customer C-01
When C-01 queries delivery note R-00012345
Then it receives the number, the date and the status of the delivery note

### Delivery note of another customer

Given a delivery note R-00012345 issued for customer C-01
When C-02 queries delivery note R-00012345
Then the system responds that the delivery note does not exist

## Scope

- Out of scope: the query by date range (RF-110).
```
