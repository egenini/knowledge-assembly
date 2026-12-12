# Example

A RuntimeEnvironmentGuide that meets the acceptance criteria. The content is in the language of the project.

```markdown
## Environment

Test environment: the nodes `app` and `db` of the DeploymentModel DM-01.

## Prerequisites

- Docker 27 or later on the test server.
- Access to the organization's image registry.

## Creation

1. `docker compose -f deploy/test.yml up -d`
2. `docker compose -f deploy/test.yml exec db psql -f /init/schema.sql`

## Verification

`curl -f http://localhost:8080/health` responds `ok`.
```
