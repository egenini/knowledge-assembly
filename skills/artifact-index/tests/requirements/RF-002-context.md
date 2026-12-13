---
id: RF-002
title: Gather the context an element needs
status: proposed
source: C-032, C-038
related: [RF-001]
---

# RF-002 · Gather the context an element needs

## Need

As an agent about to work on an artifact or a component, I want the artifacts that apply to it gathered in one answer so that I work with the rules, decisions and constraints in force without searching for them.

## Behavior

1. `context` receives one or more identifiers or paths. A path to an artifact file gives that artifact; a path to a code file gives the component whose folder holds the implementation specification.
2. It lists the outgoing relations of the element up to `--depth` steps (one by default), each with its relation and location.
3. It lists the incoming relations from the types the configuration declares as `constraints`.
4. When the element is obsolete, it follows the chain of replacement and gives the context of the current artifact, saying so.
5. An obsolete artifact reached appears with its replacement.
6. It lists the referenced identifiers that do not exist.
7. With `--content` it adds the text of the blocks reached; with `--json` it writes the same result as JSON.
8. When no requested element is found, it says so and exits with 1; when at least one is found, it exits with 0 and lists the ones not found.

## Acceptance criteria

### One step of outgoing relations

Given RF-112 is related to RNF-007 and DOM-01 and applies LD-04
When context RF-112 runs
Then the answer lists RNF-007, DOM-01 and LD-04 with their relation and location

### Constraint that reaches the element

Given DA-12 is related to RF-112 and the configuration declares DA as a constraint
When context RF-112 runs
Then DA-12 appears under the constraints that reach it

### Obsolete element requested

Given LD-03 is superseded by LD-04
When context LD-03 runs
Then the answer says LD-03 is obsolete and gives the context of LD-04

### Obsolete artifact reached

Given RF-112 applies LD-03, which is superseded by LD-04
When context RF-112 runs
Then LD-03 appears with "replaced by LD-04"

### Code file

Given services/notes holds an implementation specification
When context services/notes/src/handler.py runs
Then the answer is the context of services/notes

### Two steps

Given services/notes gathers RF-112, which applies LD-04
When context services/notes --depth 2 runs
Then LD-04 appears at distance 2

### Element not found

Given XX-999 does not exist
When context XX-999 runs
Then the answer says it is not found and the exit code is 1

## Scope

- Out of scope: a role or a free-text task as input (needs similarity search).
