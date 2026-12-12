# Example

An UIModel that meets the acceptance criteria. The content is in the language of the project.

~~~markdown
---
id: UI-02
title: Delivery note query
scope: Customer portal
related: [RF-112]
---

```mermaid
flowchart LR
  B[Delivery note search] --> D[Delivery note detail]
```

## Screens

### Delivery note search

| Element | Detail |
|---|---|
| Purpose | Find a delivery note by its number (RF-112) |
| Data | Delivery note number |
| Actions | Search |
| Validations | Format R-NNNNNNNN |

## Messages

| Key | Español | English |
|---|---|---|
| delivery-note.not-found | No existe un remito con ese número. | No delivery note with that number exists. |
~~~
