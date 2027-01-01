# GoodPracticesGuide

## Sheet

| Attribute | Value |
|---|---|
| **General type** | HowToGuide |
| **Composition** | Simple |
| **Need** | Accomplish a task; know the limits |
| **Recipients** | Person and agent |
| **Providing role** | Architecture |
| **Requiring roles** | Construction |
| **Predominant text type** | Instructive |
| **Predominant text function** | Appellative |
| **Obligation** | Optional: the same problem repeats in the code and no automatic check finds it |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | Markdown, one file per technology in the folder `docs/practices/` of the project or the organization, named after the technology; the rules a linter verifies, in its configuration |
| **Structure** | Defined by the sheet |
| **Origin** | Written; the automatic rules are taken from the configuration of the linters |

## Description

The GoodPracticesGuide gathers, for each technology, the good practices the team adopts as its proposed solution: how the code is structured, how it is named, how errors are handled and what is avoided. Construction follows it when coding and checks against it when reviewing code.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Scope** | The technology and the version it applies to. | Descriptive | Informative | Statement | Mandatory |
| **Practices** | Each practice with its rule, its reason and a code example that meets it. | Instructive | Appellative | Text with examples | Mandatory |
| **Automatic verification** | The practices a linter or a formatter verifies, with their configuration. | Descriptive | Informative | Reference to the configuration | Conditional: there are tools that verify practices |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Scope** | ArchitectureDecision | Names the technology and its version. |
| **Practices** | ArchitectureDecision; NonFunctionalRequirement | Each practice can be checked in the code, states its reason and has an example. |
| **Automatic verification** | Configuration of the linters | Each practice a linter verifies refers to its rule in the configuration. |

## Own rules

- **What can be verified is automated.** A practice a linter can verify goes in its configuration, and the guide references it.
- **Each practice with its reason.** A practice without a reason is discussed before it is adopted.
- **One technology, one guide.**

## Example

```markdown
# TypeScript

## Scope

TypeScript 5, backend services.

## Practices

### Typed errors at the API boundary

Each operation translates its errors into those of its contract (API-03); no internal error reaches the consumer. Reason: the contract declares the errors the consumer handles.

## Automatic verification

`eslint.config.js`: rules `@typescript-eslint/no-floating-promises` and `no-console`.
```

## References

- Martin Fowler, *Refactoring*, 2nd ed., Addison-Wesley, 2018.
