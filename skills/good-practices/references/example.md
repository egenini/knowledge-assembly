# Example

A GoodPracticesGuide that meets the acceptance criteria. The content is in the language of the project.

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
