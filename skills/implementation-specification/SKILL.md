---
name: implementation-specification
description: Builds and updates the implementation specification of a component (ImplementationSpecification) - everything whoever codes the component needs, person or agent - by defining the target, analyzing what already exists (generated code, contracts, artifacts) and listing each gap with its sources in the Coverage block, each resolved by the role that provides the missing artifact. Use before coding a component or a change to it, when a component is coded without a specification or with unreported gaps, when generated code leaves spaces to complete, or when the specification or its coverage must be checked.
metadata:
  version: "1.1"
  derived-from: artifacts/ImplementationSpecification.md
---

# Implementation specification

The ImplementationSpecification gathers everything needed to code one component: a service, an internal component, a user interface or an agent. It holds three blocks of its own (Identification, Purpose, Coverage) and references by id the artifacts it gathers; their content lives in their own artifacts. One file per component, in the component's folder, named `implementation-spec.md` unless the project sets another name. Each gap of Coverage is resolved by the role that provides the missing artifact. The component's `TODO.md`, when the project uses it, is a view of the open work of the component generated from its tasks (`todo` of the task-map skill), not a list of its own.

## Authority

Whoever drafts acts in the Design role; the design-role skill says when Design steps in and with what authority. You deliver the specification and every update as a proposal; a person with authority over Design accepts it.

## Build or update a specification

1. **Define the target.** List the blocks and the gathered artifacts that apply to the component (table below), with their conditions.
2. **Analyze what exists.** For each block and each gathered artifact, decide whether it is solved or missing, according to the starting point:

   | Starting point | Solved | Missing |
   |---|---|---|
   | There is generated code | What the generator covers and its generated tests verify | The spaces the generator leaves to complete |
   | There is a contract | The contracts the component exposes | Everything the contract leaves open: what the component does inside |
   | There is nothing | No block | Every required block and artifact |

   A generated part counts as solved when its generated tests verify it. A gathered artifact counts as solved when it meets the acceptance criteria of its own sheet and is in force.
3. **Identify the sources.** For each gap, name where it comes from: the sheet of the missing artifact says its sources and the role that provides it.
4. Write Identification, Purpose and Coverage, and reference each gathered artifact by its id and version.
5. Hand each gap to the role that provides the missing artifact, and regenerate the `TODO.md` when the project uses it.
6. Deliver it as a proposal. Construction plans its tasks from it; whoever codes may start with the gaps a person accepted, as long as they are reported.

## Structure

| Block | Acceptance criterion |
|---|---|
| Identification | Names the component as the architecture does, its system and its kind. |
| Purpose | One paragraph that states what the component does and sets it apart from the other components of the system. |
| Coverage | Every required block and artifact has a status: solved, with its origin (generated, existing), or missing, with its sources. |

| Gathered artifact | Required |
|---|---|
| API it exposes | When the component exposes an interface |
| API it consumes | When the component consumes other interfaces |
| FunctionalRequirement | Yes |
| NonFunctionalRequirement | Yes |
| DomainModel | Yes |
| DataModel | When the component persists information |
| StateModel | When entities have relevant states |
| DecisionLogic | When decisions depend on conditions |
| ActivityModel and SequenceModel | When use cases have several steps or participants |
| UIModel | When the component has a user interface |
| ArchitectureDecision | Yes |
| ThreatModel | When the component handles sensitive data or is exposed |
| GoodPracticesGuide | Yes |
| TestExecutionGuide | Yes |
| Example of a similar component | When agents work with it |

A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A gathered artifact exists but does not meet its sheet's criteria | Mark it missing, with what fails, and report it to the role that provides it. |
| A gap's source does not exist either | Name the role that provides it; do not invent the content. |
| The component is coded before the specification is complete | Allowed: the delivery lists the gaps from Coverage. |
| The generator changes what it covers | Redo the analysis, hand the new gaps to their roles and regenerate the `TODO.md` when the project uses it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
