# Question example

A waiting question that arises from another one and has a dependency:

```markdown
---
id: C-012
question: How is the public API versioned?
status: waiting
role: Architecture
arises-from: C-007
depends-on: [C-015]
created: 2026-12-02
---

# C-012 · How is the public API versioned?

## Context

While defining the API resources (C-007) it turned out that two external clients will consume different versions during the migration.

## Current state

The version goes either in the path or in a header. The choice waits for C-015: if authentication uses a gateway, the gateway can route by header.

## Positions

| Position | For | Against |
|---|---|---|
| Version in the path (/v2/...) | Visible, easy to test | Duplicates routes |
| Version in a header | Stable routes | Needs header-based routing |

## Log

- 2026-12-02: Question opened from C-007.
- 2026-12-03: Versioning by query parameter is discarded. Waiting for C-015.
```

The same question, once decided, adds:

```markdown
## Decision

The public API version goes in the Api-Version header, and the gateway routes by that header (ADR-09).

- Reason: the external clients migrate at different times, and the routes stay the same for all of them.
- Can be changed by: Architecture, after telling the two external clients
- Applies to: services/api, docs/api
- Reconsider if: a client cannot send its own headers

## Log

- 2026-12-05: C-015 decided. Resumed; the header version is proposed.
- 2026-12-05: Accepted.
```

A project that works in Spanish uses the Spanish headings: Contexto, Estado actual, Posiciones, Decisión, Registro, Pendientes.