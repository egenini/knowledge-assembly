# artifact-index

Tells you, before you change something in a project, what it depends on and what else will have to change with it — reading the requirements, decisions, contracts and models you already have.

## The problem

A project accumulates communication artifacts: requirements, business rules, architecture decisions, API contracts, test guides, in whatever medium (Markdown files, OpenAPI contracts, models). They refer to each other by identifiers, and nobody keeps those references in their head. When a rule changes, nobody is sure which requirements apply it, which tests verify them or which other systems consume the API. An AI agent is worse off: it starts each session knowing nothing and reads too much, or too little. Meanwhile some references point to artifacts that no longer exist or were replaced long ago.

## What it looks like

> **You:** What has to be reviewed if we change the old visibility rule, LD-03?
>
> **Agent:** LD-03 is obsolete; it was replaced by LD-04, so the change should probably be made there. RF-112, the delivery note lookup, still applies LD-03 and must move to LD-04. Two steps away, the lookup test cases and the delivery notes service depend on RF-112. The response time requirement and the REST decision are only related to RF-112, so they do not appear: a relation that only says two artifacts share a topic counts one step, not more.

The agent gets this from one query, `impact LD-03`, computed from the files of the project; nothing is stored apart.

## What you can do

- **Gather what you need to work on an element**: the rules it applies, where it comes from, what it gathers, its current replacement and the constraints that reach it — also from the path of a code file.
- **Know what a change affects**: what references the element, step by step through the relations that carry a dependency (a relation such as `related` counts only one step), the loose mentions apart, and the components of other systems that consume it.
- **Find who still uses something obsolete**, and what each one must move to.
- **Check the artifacts**: references to things that do not exist or are of the wrong type, obsolete artifacts without a replacement, missing fields and sections, requirements no test verifies, and acceptance criteria, rules and operations without a case.
- **Adapt it to your project**: which folders, identifiers, statuses and relations it reads, which relations carry the impact further and which elements of each artifact must have a case is set in a configuration file.

## What it does not do

- It does not change any artifact: it only reads them.
- It does not understand free text: it reads identifiers, header fields and the sections the configuration names.
- It does not keep a database or run as a service: each query reads the files again.

## Getting started

1. Install the skill in your agent (Claude Code shown; other agents that support [Agent Skills](https://agentskills.io/) load the same folder). It needs Python 3.8 or later.

   ```
   git clone https://github.com/egenini/artifact-index ~/.claude/skills/artifact-index
   ```

2. Write `artifact-index.json` at the root of your project, usually extending the configuration of your domain:

   ```json
   {
     "format": "artifact-index/1",
     "extends": "../knowledge-assembly/domains/software-development.index.json"
   }
   ```

3. Ask the agent: *"What do I need to work on RF-112?"* or *"What breaks if API-03 changes?"*

## Works with

- **[Knowledge Assembly](https://github.com/egenini/knowledge-assembly)**: the framework publishes the configuration of its software development domain, so a project that follows it only names its paths. artifact-index does not depend on it.
- **[question-map](https://github.com/egenini/question-map)**: questions are indexed like any other artifact, so a decision can be traced back to the conversation that produced it.

## Reference

### Commands

```
python <skill folder>/scripts/artifact_index.py context RF-112
python <skill folder>/scripts/artifact_index.py context services/notes/src/handler.py --depth 2 --content
python <skill folder>/scripts/artifact_index.py --lang es impact API-03
python <skill folder>/scripts/artifact_index.py check
python <skill folder>/scripts/artifact_index.py check RF-112 API-03
python <skill folder>/scripts/artifact_index.py summary
```

Every command takes `--json`. `check` exits with 1 only when there are errors, for continuous integration or a hook.

### What it reads

- **YAML headers**: fields such as `related`, `replaces`, `replaced-by`, `depends-on`, `covers`.
- **Sections of known meaning**: every identifier in a section such as *Rules* or *Coverage*, with the title in English and Spanish.
- **Loose identifiers** in the text, as a weaker mention with its location.
- **Contracts**: the `x-artifact-id` of OpenAPI, AsyncAPI, Protocol Buffers and WSDL specifications.
- **Code**: the folder of each component with an implementation specification.
- **The artifact catalog**, for artifacts outside the repository and obsolete ones, and **the consumer registry**, for the consumers of other systems.

The configuration (format `artifact-index/1`) is described in [`references/configuration.md`](references/configuration.md); the instructions for the agent are in [`SKILL.md`](SKILL.md).

### Design

- **Rules apart from storage.** `artifact_index.py` holds the rules and the commands; `file_store.py` reads the files. Another support gets its own store with the same methods.
- **No database.** The index is computed on each query from the files.
- **Read only.** The index never changes an artifact.

### Tests

The requirements are in [`tests/requirements/`](tests/requirements/) and the cases in [`tests/test-cases/GEC-01-artifact-index.md`](tests/test-cases/GEC-01-artifact-index.md); `python tests/run_cases.py` runs them on the example project in `tests/fixtures/`.

### License

- Scripts (`scripts/`, `tests/`): [MIT](LICENSE).
- Text (`SKILL.md`, `references/`, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
