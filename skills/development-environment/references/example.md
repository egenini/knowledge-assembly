# Example

A DevelopmentEnvironmentGuide that meets the acceptance criteria. The content is in the language of the project.

```markdown
## Prerequisites

| Tool | Version |
|---|---|
| Node.js | 22 LTS |
| Docker | 27 or later |

## Preparation

1. `git clone git@git.example.com:sales/delivery-notes.git && cd delivery-notes`
2. `npm ci`
3. `docker compose up -d db` starts the local database with test data.

## Usual commands

| Task | Command |
|---|---|
| Test | `npm test` |
| Run | `npm run dev` |

## Verification

`npm test` finishes without errors.
```
