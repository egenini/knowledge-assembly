# question-map

Keeps track of the topics of a long conversation with an AI agent, so you can switch topics and come back without losing what was decided.

## The problem

You are working with an agent on a project. Halfway through a topic, another one comes up, and then another. The conversation grows, and two days later neither you nor the agent knows what was decided, what was left half done or what was waiting for what. Each new session starts from scratch, and you end up explaining everything again.

## What it looks like

> **You:** Where were we?
>
> **Agent:** We left the API versioning question waiting for the decision on authentication, which is now decided. There is also a decision on error codes waiting for your acceptance. Shall we resume versioning?

Each topic is a short file in `questions/` with its context, where it was left and what was decided; a map shows which topic came from which and what waits for what. A new session reads only what the topic at hand needs.

## What you can do

- **Open a topic** and, when another one comes up, open it apart without losing where the first was left.
- **Resume** with "where were we?" or by naming the topic, without remembering names or numbers.
- **Ask what is pending**: open topics, decisions waiting for you, and the work each decision left.
- **Accept or discard decisions**: the agent proposes; only you decide.
- **Say what a decision should improve** and when to check it; the decisions whose effect is still unchecked come back when you ask where you left off.
- **See the map** of all the topics and how they relate.
- **Split a large project** into modules or features, each with its own topics, seeing the decisions of the levels above.
- **Check** that nothing is broken or left without its place.

## What it does not do

- It does not keep tasks, their progress or their plan: [task-map](https://github.com/egenini/task-map) does.
- It does not decide or accept anything on its own: decisions are yours.
- It is not a ticket system or a wiki: it keeps the topics of the conversation, in plain files inside your project.

## Getting started

1. Install the skill in your agent (Claude Code shown; other agents that support [Agent Skills](https://agentskills.io/) load the same folder). It needs Python 3.8 or later.

   ```
   git clone https://github.com/egenini/question-map ~/.claude/skills/question-map
   ```

2. In your project, tell the agent: *"Let's open a question about how we version the public API."*
3. In another session, ask: *"Where were we?"*

## Works with

- **[task-map](https://github.com/egenini/task-map)**: the work that comes out of a decision becomes a task with its trigger, progress and evidence; a blocked task can wait for a question.
- **[artifact-index](https://github.com/egenini/artifact-index)**: questions are artifacts it indexes, so a requirement or a decision can point to the question that produced it.
- **[Knowledge Assembly](https://github.com/egenini/knowledge-assembly)**: a framework of artifacts for people and agents that uses question-map for its conversations. question-map does not depend on it.

## Reference

### Commands

The agent runs them; they also work by hand from the project root:

```
python <skill folder>/scripts/question_map.py --lang en new "How do we version the public API?" --role Architecture
python <skill folder>/scripts/question_map.py overview
python <skill folder>/scripts/question_map.py context C-001
python <skill folder>/scripts/question_map.py map
python <skill folder>/scripts/question_map.py check --all
```

`check` separates errors (a broken graph or format) from warnings (something to review) and exits with 1 only when there are errors.

### Files

Each question is `questions/C-NNN-title.md`: a YAML header (`id`, `question`, `status`, `role`, `arises-from`, `depends-on`) and the sections Context, Current state, Positions, Decision, Log, Pending and Expected effect (what the decision should improve, when it is reviewed and the result); the map is `questions/MAP.md`. A contained project is a folder below with its own `questions/`; the search skips folders that start with a dot and common build and dependency folders, and the `skip` field of `questions/PROJECT.md` changes that list. A complete example is in [`references/example.md`](references/example.md); the instructions for the agent are in [`SKILL.md`](SKILL.md). Headings and generated text exist in English and Spanish.

### Design

- **Rules apart from storage.** `question_map.py` and `question_model.py` hold the rules; `file_store.py` reads and writes the files. Another support gets its own store with the same methods.
- **Safe concurrent sessions.** Creating a question takes a short lock, so two sessions never get the same id.
- **Status flow.** `open` → `waiting` → `proposed` → `decided` or `discarded`. Only a person sets `decided`.
- The structure of a question is based on IBIS (Kunz and Rittel, 1970): issues, positions and arguments.

### Tests

The requirements of the scripts are in [`tests/requirements/`](tests/requirements/) and their cases in [`tests/test-cases/GEC-01-question-map.md`](tests/test-cases/GEC-01-question-map.md); `python tests/run_cases.py` runs them.

### License

- Scripts (`scripts/`, `tests/`): [MIT](LICENSE).
- Text (`SKILL.md`, `references/`, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
