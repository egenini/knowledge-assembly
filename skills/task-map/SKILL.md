---
name: task-map
description: Keeps a project's tasks - each a piece of work with a verifiable result that lasts across sessions - with their trigger, order, status, dependencies, subtasks and progress, computes what can be started and the plan in waves, and checks that no task is blocked, cancelled or done in silence. Use when work must be recorded to be done later or by someone else, when a pending item of a question becomes work, when the person asks what can be done next or what is blocked (for example "what can I do now?", "¿qué tareas hay?", "¿qué está bloqueado?", "¿qué sigue?"), when a task stops because something is missing, contradictory or ambiguous, when a task is finished or must be split, or when asked for the plan.
license: MIT (scripts) and CC-BY-4.0 (text); see LICENSE and LICENSE-CC-BY-4.0.txt
compatibility: Requires Python 3.8 or later (standard library only).
metadata:
  version: "0.6"
---

# Task map

A task is a piece of work with a verifiable result that lasts across sessions. Work that needs a conversation to be settled is not a task: it is a question (for example, with the question-map skill). The tasks of a session (the to-do list an agent keeps while it works) belong to the session; one that outlives the session becomes a task here.

Each task is a Markdown file in the `tasks/` folder at the project root. A task depends only on other tasks; what it needs is split into other tasks. The order and the parallelism are computed, not stored.

The script `scripts/task_map.py` (in this skill's folder) creates tasks, lists what can be done, writes the plan and checks the tasks. Run it from the project root, or pass `--root`. It holds the rules only: `file_store.py` reads and writes the files, and another support (an issue tracker, a database) gets its own store with the same methods.

```
python <skill folder>/scripts/task_map.py [--lang en|es] new "Title" [--trigger "decision C-041"] [--order TEXT] [--depends-on T-001,T-002] [--part-of T-003] [--role ROLE] [--skills a,b] [--priority high|normal|low] [--due YYYY-MM-DD] [--component PATH] [--assignee NAME]
python <skill folder>/scripts/task_map.py ready [--role ROLE[,ROLE]] [--person NAME]
python <skill folder>/scripts/task_map.py plan [--role ROLE[,ROLE]] [--person NAME]
python <skill folder>/scripts/task_map.py show T-NNN
python <skill folder>/scripts/task_map.py todo PATH
python <skill folder>/scripts/task_map.py check
```

Pass `--lang` with the language of the conversation on the first `new`; later runs detect it from the files.

## Structure of a task

| Field or block | Content |
|---|---|
| `id`, `title` | T-NNN and the order in short, as an action ("Correct the wording of C-037"). |
| `status` | `pending`, `in-progress`, `blocked`, `done`, `cancelled`. |
| `trigger` | What set it in motion: `task T-NNN`, `person NAME`, `decision ID`, `event DESCRIPTION` (an alert, a finding, an incident) or `schedule DESCRIPTION` (a periodic task). |
| `role`, `skills` | The role that does it, with the name the domain gives it, and the skills it needs, when they apply. |
| `assignee` | Optional: the person who does it, when the organization assigns one. |
| `depends-on` | Tasks that must be `done` before it starts. The only kind of dependency. |
| `part-of` | Its parent task, when it is a subtask. |
| `branch` | Optional: the version control branch where the work lives, when the project works with branches. Including the task in a branch created for another task is recorded in its Log, with the branch and the reason. |
| `component` | Optional: the folder of the component the task works on, relative to the project root (`services/invoices`). `todo` gathers the open tasks of a component by this field. |
| `priority`, `due` | Optional: `high`, `normal` or `low` to choose among ready tasks; `due` for an external deadline. |
| `cause`, `unblocked-by` | Only when `blocked`: why it stopped and what releases it. |
| `## Order` / `## Orden` | The instruction in the imperative, with what is needed to do it without asking ("Implement RF-001 according to its specification and run GEC-01"). |
| `## Done when` / `## Terminada cuando` | How to check that it is done. |
| `## Steps` / `## Pasos` | Optional checklist (`- [ ]`, `- [x]`); the progress is steps done over the total. |
| `## Log` / `## Registro` | Dated entries `- YYYY-MM-DD: fact`, one fact each. Accumulated. |
| `## Evidence` / `## Evidencia` | What shows it is done (a commit, the output of the tests). Mandatory for `done`. |

A complete example is in `references/example.md`.

## Operations

### Create a task

1. Write the order before creating it: what to do, on what, and how to tell it is done. A task that needs a decision first is a question, not a task.
2. Run `new "Title" --trigger "<kind> <ref>" --order "..."`, with `--depends-on`, `--part-of`, `--role`, `--skills`, `--component`, `--assignee` when they apply.
3. Fill in Done when, and Steps when the work has several.

`new` rejects a dependency or a parent that does not exist and writes nothing.

### Split a task

Use a subtask (`--part-of`) when the part has another role or other skills, its own dependencies, or can be done in parallel with another part. Use steps for what one person or agent does in the same stretch. A parent task is done when all its subtasks are done and its own criterion is met; its progress is subtasks done over the total.

### What can be done

Run `ready`. It lists the tasks ready to start (pending, with every dependency done, no open subtask, and their order and done criterion written), the ones that would be ready and lack their order or their criterion, with what is missing, the ones in progress, the parents waiting for their subtasks, the tasks waiting for other tasks, and every blocked task with its cause, what releases it and since when. Present each group with its name; pick from the ready ones by priority.

When work in a role starts, run `ready --role ROLE`; `ready --person NAME` lists the tasks of every role that person exercises, read from the roles file of the project (see Roles of the project), plus the ones assigned to them. `plan` takes the same filters; filtered, it prints the plan and does not write `tasks/PLAN.md`.

### Work on a task

1. Before starting, look in the order and in Done when for what you would have to guess: what is left out, which number or condition is missing, and which word admits two readings ("fast", "etc.", "the users"). The script only sees that the blocks have text.
   - What the sources answer (the trigger, the decisions, the code), write it in the order or in Done when, with a Log entry.
   - What they do not answer, ask whoever gave the order, in a single message. When the answer does not come in the conversation, block the task (`ambiguity` or `missing`; see When a task stops).
   - When there is nothing to clarify, start without reporting the review.
2. When the task collects, stores, shows or sends personal or sensitive data, say so before doing it, even if nobody asked:
   - Propose the treatment and write it in the order: which data need not be asked for, who accesses them, how they are protected when stored and when sent, how long they are kept and how they are deleted. Keep real data out of tests, system logs and external services.
   - When a regulation requires something, or may require it, say it in a separate and clear message: which data, which regulation, what it requires, what is missing to comply and who has to confirm it. Look for the official source and cite it; separate what you checked from what you assume. When you do not know in which country or sector the system is used, ask.
   - The person decides. Warn, do not prevent; when they decide not to follow something, record it with its reason.
3. Set `status` to `in-progress` and add a Log entry.
4. Follow the order; tick the steps as they are done.
5. When it is done, write the Evidence, set `status` to `done` and add a Log entry. `check` rejects `done` without evidence.

### When a task stops

Faced with something missing, a contradiction or an ambiguity, stop: do not guess.

1. Set `status` to `blocked` and `cause` to one of:

   | Cause | Example | What releases it |
   |---|---|---|
   | `external` | Waits for a person or a vendor | What the reason names |
   | `missing` | A datum, an access or an artifact is missing | A new task that gets it, if work can get it; otherwise a person |
   | `contradiction` | Two sources say different things | A question that decides it |
   | `ambiguity` | The order or a source admits several readings | A question, or whoever gave the order |
   | `scope` | The task is bigger or different than the order said, or an assumption was false | The person: split, change the order or cancel |
   | `failure` | A tool, a permission or the environment fails | A new task that fixes it, or a person |

2. Write in `unblocked-by` what releases it, by its id when it has one (C-NNN, an artifact id) or by name (a person, a vendor).
3. When a new task releases it, declare that task in `depends-on` and return the stopped task to `pending`: it waits, and that is computed.
4. Add a Log entry with where it was left: the steps done, what it produced so far and what is missing.

### When what stopped it is resolved

- **Another task:** nothing to do; when that task is `done`, `ready` lists this one as ready.
- **A question or an artifact with a status:** when `tasks/task-map.json` says where those files are, `ready` and `check` report that it is closed. Read the decision first (it may change the order), then return the task to `pending` with a Log entry.
- **A person or something external:** `ready` keeps the task visible until someone says it is resolved.
- **Several things:** each one that closes is taken out of `unblocked-by` with a Log entry; the task returns to `pending` when nothing is left.

```json
{
  "references": [
    {"prefix": "C", "root": "..", "paths": ["questions/C-*.md"], "field": "status", "closed": ["decided", "discarded"]}
  ]
}
```

`root` is relative to the `tasks/` folder; `paths` are relative to `root`.

A task stopped by a signal of the signal-log skill names it in `unblocked-by` (`S-004`); the reference `{"prefix": "S", "root": "..", "paths": ["signals/S-*.md"], "field": "status", "closed": ["resolved", "discarded"]}` lets `ready` and `check` report when it is resolved.

### Roles of the project

The project declares its roles and who exercises each one in a file, for example `docs/roles.md`: its first Markdown table has the role in the first column, with the name the domain gives it, and the people, separated by commas, in the second. The key `"roles-file": "../docs/roles.md"` of `tasks/task-map.json`, relative to the `tasks/` folder, names it; `check` warns about a role that is not there, and `--person` reads it.

### Plan

Run `plan`. It groups the tasks that are not blocked in waves: the first wave depends on nothing open, the second only on the first, and so on; a parent comes after its subtasks. A task that waits for a blocked one, directly, through other tasks or through a blocked subtask, stays out of the waves and is listed apart with what it waits for. The tasks of a wave can be done in parallel, for example one subagent each. It writes `tasks/PLAN.md` with a Mermaid diagram.

### Open work of a component

Run `todo PATH` with the folder of the component. It writes `PATH/TODO.md` with the open tasks whose `component` is that folder, grouped as in `ready`, and a line that says it is generated. The TODO.md is a view, not a source: change the tasks and run `todo` again; a project that does not want the file does not run it.

### Check

Run `check`. Errors: a file without id, a task without status, cycles, dependencies or parents that do not exist, a dependency on a cancelled task, a blocked task without cause or without what releases it, a task done without evidence or with open subtasks, unknown status, priority, cause or trigger kind. Warnings: a role that is not in the roles file, no trigger, no order, no done criterion, a task blocked by another task (it should depend on it), a blocked task whose release is already closed, an open subtask of a cancelled task (a person decides whether it is cancelled or moved). It exits with 1 when there are errors.

## Authority

The agent creates, splits and chains tasks, and closes a task with its evidence: the plan is in sight and none of that is a decision. Only a person cancels a task, with the reason in the Log, so that nothing is dropped in silence. When a dependency is cancelled, `check` reports each task that depended on it, and the person decides whether the dependency changes or those tasks are cancelled too.

## Writing rules

- State things positively: each sentence says what something is or does.
- Write the content in the language of the conversation; the headings exist in English and Spanish.
- One task per file.
- In the files, reference by id: T-NNN for tasks, the id of the question or the artifact for everything else. With the person, name a task by its title and say in a sentence what it changes or what it is for; the number goes after, as a reference. Do the same when asking whether to start or continue one: the person does not know the tasks by number.
