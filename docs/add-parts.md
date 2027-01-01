# Add a part of the framework

For a project that already works with the core ([adoption guide](adopt.md)) and met a problem the core does not solve. Everything here is optional.

Add a part when someone could not act, or something failed, for lack of it; or when a person, a contract or a regulation asks for it. That it could be useful is not enough: each part costs writing, reading and upkeep. The agent proposes it with the problem it solves, you decide, and the problem is recorded in the task that adds it.

`<clone>` is the folder of the framework and `<project>` the root of your project. Run the commands from `<project>`.

## Which part solves the problem

| The problem | What to add |
|---|---|
| The same word means different things to different people | The glossary (skill `glossary`) |
| Nobody knows what the system promises about a capability, or two people expect different things | Requirements (skills `functional-requirement` and `non-functional-requirement`) |
| A change broke another system, and nobody knew it consumed the interface | The registry of consumers (skill `consumer-registry`) |
| Something failed in production and nobody knew what to do | The operations guide and the analysis of the incident (skills `operations-guide` and `incident-analysis`) |
| Whoever uses or receives a version does not know what changed | The change log (skill `changelog`) |
| Requests arrive with files in different formats and the origin gets lost | [The inbox for requests](#the-inbox-for-requests) |
| Several people have authority over different matters, and it is not known who decides or reviews what | [The roles of the project](#the-roles-of-the-project) |
| There are many artifacts, and it is not known what a change affects or what is current | [The index and the catalog of artifacts](#the-index-and-the-catalog-of-artifacts) |
| The project has documents that contradict each other or that nobody knows are current | [The intake of existing documentation](#the-intake-of-existing-documentation) |
| An artifact was accepted and whoever received it could not act on it | The [recipient check](../knowledge-assembly.md#recipient-check) (skill `recipient-check`) |

The [skill catalog](../skill-catalog.md) has the full list, and the [software development domain](../domains/software-development.md) says where the problem that asks for each artifact usually appears.

To add one, tell the agent the problem, or name the part: *"We understand different things by 'delivery note': start the glossary."* The agent reads `<clone>/skills/<name>/SKILL.md`; when your agent loads skills, [install it](adopt.md#integrations) by its name.

## The inbox for requests

This creates `requests/inbox/`, where people leave the files of a request, and `requests/README.md`, which tells them how. Use `--lang es` for a project in Spanish:

```
python <clone>/skills/request-intake/scripts/request_map.py --lang en init
```

Add to the block of `AGENTS.md`: `- At the start of a session, run python <clone>/skills/request-intake/scripts/request_map.py list, and register what is in the inbox with the request-intake skill.`

To bring a request, copy its files into `requests/inbox/`, in a folder with any name, or give their paths to the agent. It registers it as `REQ-001`, keeps the originals with their hash and writes next to each file that is not plain text a transcription ([requests](../knowledge-assembly.md#requests)).

## The roles of the project

Create `docs/roles.md` with a table of the roles, with the names of the domain, and the people who exercise each one; the tasks and the signals of a role or a person are listed from it ([improvement](../knowledge-assembly.md#improvement)):

```markdown
| Role | People |
|---|---|
| Analysis | Ana |
| Construction | Luis, an agent |
```

Then point the task map and the signal log to it, and let the task map know when a signal is resolved: `tasks/task-map.json` with `{"roles-file": "../docs/roles.md", "references": [{"prefix": "C", "root": "..", "paths": ["questions/C-*.md"], "field": "status", "closed": ["decided", "discarded"]}, {"prefix": "S", "root": "..", "paths": ["signals/S-*.md"], "field": "status", "closed": ["resolved", "discarded"]}]}`, and `signals/signal-log.json` with `{"roles-file": "../docs/roles.md"}`.

Add to the block of `AGENTS.md`: `- When work in a role starts, read its skill in <clone>/skills/<role>-role, run the ready command of task-map with --role, and list its signals with the signal-log skill.`

## The index and the catalog of artifacts

The index answers what an artifact needs to be understood and what a change affects.

Create `<project>/artifact-index.json`; it takes the configuration of the software development domain from the framework, with a path relative to the project, or an absolute one when the framework is on another drive:

```json
{
  "format": "artifact-index/1",
  "extends": "<clone, relative to the project>/domains/software-development.index.json"
}
```

Check it:

```
python <clone>/skills/artifact-index/scripts/artifact_index.py summary
```

It answers with the artifacts of each type and their relations: none in a new project.

Ask the agent: *"Create the artifact catalog."* With the artifact-catalog skill it writes `docs/artifact-catalog.md`, the list that tells any agent which artifacts the project has and where; until it exists, the check of the index warns about it.

## The intake of existing documentation

The documents of the project can stay as they are, and the questions and the tasks cite them by their path. When it has to be known what they solve and what is current, ask the agent:

> Incorporate what is in docs/.

The agent, with the artifact-intake skill, classifies each document under the types of the framework ([intake of existing artifacts](../knowledge-assembly.md#intake-of-existing-artifacts)), evaluates each block against the sheet of its type and writes an intake report (`docs/intake/INT-NN-…`) with what is solved, what is solved in another format and what is missing. Each missing piece becomes a task or a question; nothing is moved or rewritten without your acceptance.
