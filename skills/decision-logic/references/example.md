# Example

A DecisionLogic that meets the acceptance criteria. The content is in the language of the project.

```markdown
---
id: LD-04
title: Which shipping charge applies to a delivery?
status: proposed
origin: system
source: Commercial policy 2026, section 3
related: [RF-112]
---

## Inputs

| Input | Type | Values |
|---|---|---|
| Zone | Text | CABA, GBA, Interior |
| Delivery amount | Decimal | Greater than zero |

## Rules

Hit policy: U (unique).

| # | Zone | Delivery amount | Shipping charge |
|---|---|---|---|
| 1 | CABA, GBA | < 50000 | 3500 |
| 2 | CABA, GBA | >= 50000 | 0 |
| 3 | Interior | < 80000 | 7000 |
| 4 | Interior | >= 80000 | 0 |

## Outputs

| Output | Type | Values |
|---|---|---|
| Shipping charge | Decimal | 0, 3500, 7000 |

## Examples

| Zone | Delivery amount | Shipping charge |
|---|---|---|
| GBA | 49999.99 | 3500 |
| GBA | 50000 | 0 |
| Interior | 80000 | 0 |
```
