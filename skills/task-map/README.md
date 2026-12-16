# task-map

Keeps the work of a project with an AI agent as tasks that last across sessions, so nothing is left half done, blocked or forgotten in silence.

## The problem

In a long project with an agent, work comes up all the time: "we should also update the guide", "this has to wait for the vendor", "after this, publish it". Some of it gets done, some is left half done when the session ends, and some stops because something was missing, without anyone saying so. A week later nobody knows what is finished, what is waiting and for what, or what can be done next.

## What it looks like

> **You:** What can I do now?
>
> **Agent:** Two tasks are ready: writing the requirements of task-map, and the test cases of question-map. Publishing the skills is blocked: it waits for the real test and for your confirmation. The real test waits only for you to say when.

Each task is a short file in `tasks/` with what set it in motion, what to do, when it is done, its progress and the evidence that it was done.

## What you can do

- **Record work** with what triggered it (a decision, a person, another task, an event, a date) and what exactly has to be done.
- **Ask what can be done now**, what is in progress and what is blocked, with the cause, what releases it and since when; for everyone, for a role or for a person.
- **Get a plan**: the tasks grouped in waves, where the tasks of a wave can be done in parallel, with a diagram; the tasks that wait for a blocked one are kept apart, with what they wait for.
- **Split a task** into subtasks and see its progress.
- **See the open work of a component** in a `TODO.md` generated in its folder from its tasks.
- **Let the agent stop instead of guessing**: when something is missing, contradictory or ambiguous, the task is blocked with its cause, and you are told when what blocked it is resolved.
- **Close with evidence**: the agent closes a task with the proof that it is done; only you cancel one.
- **Check** that no task is blocked without cause, depends on a cancelled task or is closed without evidence.

## What it does not do

- It does not keep the conversations or the decisions: [question-map](https://github.com/egenini/question-map) does; a task can wait for one of its questions.
- It does not estimate effort or track time: it is not a project management tool. A task names its role and, optionally, the person who does it.
- It does not do the work: the agent or a person does it, and task-map keeps the record.

## Getting started

1. Install the skill in your agent (Claude Code shown; other agents that support [Agent Skills](https://agentskills.io/) load the same folder). It needs Python 3.8 or later.

   ```
   git clone https://github.com/egenini/task-map ~/.claude/skills/task-map
   ```

2. In your project, tell the agent: *"Record a task to write the user guide once the requirements are accepted."*
3. Later, ask: *"What can I do now?"*

## Works with

- **[question-map](https://github.com/egenini/question-map)**: a decision leaves tasks, and a blocked task can wait for a question; with `tasks/task-map.json`, task-map reads the status of the questions and tells you when one releases a task.
- **[artifact-index](https://github.com/egenini/artifact-index)** and any other source of statuses: the same configuration can point to other artifacts that release tasks.

## Reference

### Commands

```
python <skill folder>/scripts/task_map.py --lang en new "Write the user guide" --trigger "decision C-012" --order "Write ..."
python <skill folder>/scripts/task_map.py ready --role QA
python <skill folder>/scripts/task_map.py plan
python <skill folder>/scripts/task_map.py show T-001
python <skill folder>/scripts/task_map.py todo services/invoices
python <skill folder>/scripts/task_map.py check
```

`plan` also writes `tasks/PLAN.md`; `todo` writes the `TODO.md` of a component with its open tasks. `check` exits with 1 only when there are errors.

### Files

Each task is `tasks/T-NNN-title.md`: a YAML header (status `pending`, `in-progress`, `blocked`, `done` or `cancelled`; trigger; `depends-on`; `part-of`; role; skills; the branch where the work lives, when the project works with branches; priority; due date; the component folder it works on; the person assigned, optionally; and, when blocked, cause and `unblocked-by`) and the sections Order, Done when, Steps, Log and Evidence. A complete example is in [`references/example.md`](references/example.md); the instructions for the agent are in [`SKILL.md`](SKILL.md). Headings and generated text exist in English and Spanish.

### Tests

The requirements of the scripts are in [`tests/requirements/`](tests/requirements/) and their cases in [`tests/test-cases/GEC-01-task-map.md`](tests/test-cases/GEC-01-task-map.md); `python tests/run_cases.py` runs them.

### License

- Scripts (`scripts/`, `tests/`): [MIT](LICENSE).
- Text (`SKILL.md`, `references/`, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
