# Example

A ConfigurationGuide that meets the acceptance criteria. The content is in the language of the project.

```markdown
## Parameters

| Parameter | Meaning | Type | Values | Default | Component | Changes in operation |
|---|---|---|---|---|---|---|
| `DELIVERY_NOTES_MAX_RPS` | Requests per second the delivery note API accepts | Integer | 1 to 500 | 50 | Delivery note service | Yes: when it is lowered, the excess receives 429 |
| `DB_PASSWORD` | Password of the delivery note database | Secret | — | — | Delivery note service | No |

## Values per environment

| Parameter | Test | Production |
|---|---|---|
| `DELIVERY_NOTES_MAX_RPS` | 20 | 50 |
| `DB_PASSWORD` | Vault, `test/delivery-notes/db` | Vault, `prod/delivery-notes/db` |
```
