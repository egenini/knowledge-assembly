# artifact-index

An [Agent Skill](https://agentskills.io/) that indexes the artifacts of a project (requirements, decisions, rules, contracts, models, test guides, questions) and the relations written in them, and answers two queries for an agent or a person:

- **context**: what an element needs to work on it: the rules it applies, its origin, what it gathers, the replacement chain up to the current artifact and the constraints that reach it.
- **impact**: what must be reviewed if an element changes: what references it, transitively and grouped by distance, the loose mentions apart, and the components of other systems that consume it.

Both show only what is current and report the referenced identifiers that do not exist.

A third command, **check**, validates the artifacts: broken references, currency (obsolete artifacts without replacement, invalid or passed dates), the artifact catalog, the header fields, statuses and mandatory blocks of each type, and the requirements that no test case verifies. It exits with 1 when it finds errors, for continuous integration or a hook.

## What it reads

- **YAML headers**: fields such as `related`, `replaces`, `replaced-by`, `depends-on`, `covers`.
- **Blocks of known meaning**: every identifier in a section such as *Rules* or *Coverage*, with the section title in English and Spanish.
- **Loose identifiers** in the text, as a weaker `mentions` relation with their location.
- **Contracts**: the `x-artifact-id` of OpenAPI, AsyncAPI and Protocol Buffers specifications.
- **Code**: the folder of each component with an implementation specification, so a query with the path of a code file gives the context of its component.
- **The artifact catalog** for artifacts that live outside the repository and for obsolete ones, and **the consumer registry** for the consumers of other systems.

What it reads is set by a JSON configuration (format `artifact-index/1`, described in [`references/configuration.md`](references/configuration.md)): prefixes, paths, status values, relations. Nothing is tied to one domain.

## Install

Clone it into the skills folder of your agent:

```
# Claude Code (personal skills)
git clone <repository URL> ~/.claude/skills/artifact-index
```

It needs Python 3.8 or later, standard library only.

## Use

Write `artifact-index.json` at the project root, usually extending the configuration of your domain:

```json
{
  "format": "artifact-index/1",
  "extends": "../knowledge-assembly/domains/software-development.index.json"
}
```

Then ask the agent ("what do I need to work on RF-112?", "what breaks if API-03 changes?"), or run the script from the project root:

```
python <skill folder>/scripts/artifact_index.py context RF-112
python <skill folder>/scripts/artifact_index.py context services/notes/src/handler.py --depth 2 --content
python <skill folder>/scripts/artifact_index.py --lang es impact API-03
python <skill folder>/scripts/artifact_index.py check
python <skill folder>/scripts/artifact_index.py check RF-112 API-03
python <skill folder>/scripts/artifact_index.py summary
```

## Design

- **Rules apart from storage.** `artifact_index.py` holds the rules and the commands; `file_store.py` reads the files. Another support (a modeling tool, a database) gets its own store with the same methods.
- **No database.** The index is computed on each query from the files.
- **Read only.** The index never changes an artifact.

## License

- Scripts (`scripts/`): [MIT](LICENSE).
- Text (`SKILL.md`, `references/`, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).

artifact-index is part of [Knowledge Assembly](https://github.com/egenini/knowledge-assembly), a framework of artifacts for people and agents, which publishes the configuration of its software development domain; the skill does not depend on it.
