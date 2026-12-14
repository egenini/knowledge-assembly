---
id: RF-003
title: Show the impact of changing an element
status: proposed
source: C-032, C-038, C-044, C-045
related: [RF-001]
---

# RF-003 · Show the impact of changing an element

## Need

As a person or an agent about to change an artifact, an API or a shared resource, I want to know what references it so that I review what the change reaches before delivering it.

## Behavior

1. `impact` receives identifiers or paths and walks the incoming relations transitively, without limit or up to `--depth`, grouped by distance, each artifact with the relation through which it was reached.
2. Loose mentions appear apart, as a weaker signal.
3. An obsolete artifact that references the element is left out.
4. When the element is an API or a shared resource and the consumer registry is configured, it lists the components of other systems that consume it, with the operations or resources they use; when the registry is not configured, it says the consumers of other systems are unknown.
5. A cycle of relations ends the walk at the artifacts already visited.
6. A relation that the configuration marks with `"propagates": false` is followed only from the element: what it reaches appears at distance 1 and the walk does not go on from it.
7. When the element is obsolete, the answer starts by saying so, with its chain of replacements up to the current one (or that it has none) and the suggestion to ask for the impact of the current one to change it; the walk is the same, and each artifact at distance 1 is marked with the replacement it must move to.

## Acceptance criteria

### Transitive by distance

Given RF-112 applies LD-04, RNF-007 is related to RF-112 and related does not propagate
When impact LD-04 runs
Then RF-112 appears at distance 1 through applies-rule and RNF-007 does not appear

### Relation that does not propagate

Given RNF-007 is related to RF-112 and related does not propagate
When impact RF-112 runs
Then RNF-007 appears at distance 1 through related

### Relation that propagates by the project's configuration

Given the project's configuration overrides related with "propagates": true
When impact LD-04 runs
Then RNF-007 appears at distance 2 through related

### Mentions apart

Given RF-120 names LD-03 in its text
When impact LD-03 runs
Then RF-120 appears under loose mentions and not in a distance

### Consumers of an API

Given the registry says CMP-07 uses getNote and listNotes of API-03
When impact API-03 runs
Then CMP-07 appears among the consumers in other systems with getNote and listNotes

### Registry not configured

Given a project without registry in its configuration
When impact API-03 runs
Then the answer says the consumers of API-03 in other systems are unknown

### Limited depth

Given RF-112 is referenced at distance 1 by RNF-007, DA-12, GEC-05, C-001 and services/notes
When impact RF-112 --depth 1 runs
Then no distance 2 appears

### Obsolete element

Given LD-03 is superseded by LD-04 and RF-112 applies LD-03
When impact LD-03 runs
Then the answer says LD-03 is obsolete with the chain LD-03 → LD-04, and RF-112 is marked "still references LD-03; move to LD-04"

### Obsolete element without current replacement

Given RF-140 is superseded and names no replacement
When impact RF-140 runs
Then the answer says RF-140 is obsolete and has no current replacement

## Scope

- Decided in C-045: `related`, `arises-from` and `recorded-in` do not propagate in the configuration of the software domain. The real test (T-001) checks whether what appears at distance 2 or more is signal.
