# See the pending requests

## Steps

1. Ask the agent which requests are pending, or run from the root of the project:

   ```
   python <skill folder>/scripts/request_map.py list
   ```

2. Read the two parts: what is in the inbox and not registered yet, and each request with its status.

## Result

You know what is waiting. The statuses mean:

| Status | Meaning |
|---|---|
| `received` | Registered; Analysis has not started yet. |
| `in-analysis` | Analysis is reading it, transcribing and drafting. |
| `analyzed` | Its requirements, questions and tasks are written; they are listed in its Outcome. |
| `closed` | Everything that came out of it was delivered or discarded. |
| `discarded` | It is not taken; the reason is in its Log. |

The last line counts what is pending, for example `1 in the inbox, 2 received to analyze.`
