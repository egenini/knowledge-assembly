---
name: question-map
description: Keeps a project's question map, a graph in which each question (topic) arises from another and may wait for the decision of others, so the conversation can switch topics without losing what was decided or polluting the context; a large project splits into contained projects (modules, features) with their own questions, and a check finds broken relations and items left without their place. Use when the conversation changes topic or raises a different question, when the person wants to pick up where they left off (for example "where were we?", "shall we continue?", "¿seguimos?", "¿dónde nos quedamos?", "volvamos a lo de…"), when resuming a topic that was left on hold or waiting, when the person asks what is pending (for example "what's left?", "¿qué falta?", "¿qué quedó pendiente?"), when about to change something an earlier decision may affect, when evaluating an idea, a tool or an article, when proposing or accepting a decision other topics wait for, or when asked to show the map of topics or questions.
license: MIT (scripts) and CC-BY-4.0 (text); see LICENSE and LICENSE-CC-BY-4.0.txt
compatibility: Requires Python 3.8 or later (standard library only).
metadata:
  version: "1.13"
  derived-from: artifacts/Question.md
---

# Question map

Each question is a Markdown file in the `questions/` folder at the project root. Questions form a graph: a question **arises from** another (`arises-from`) and **waits for the decision** of others (`depends-on`). Branching does not close the originating question: it stays open or waiting, with the point where it was left written down.

The script `scripts/question_map.py` (in this skill's folder) creates questions, validates the graph, generates `questions/MAP.md` and assembles the context to resume a question. Run it from the project root. It needs Python 3.8 or later and uses only the standard library. It holds the rules only: `file_store.py` reads and writes the question files, and another support (a model, a database) gets its own store with the same methods. The store assigns the id of each new question: the file store takes a short creation lock, so sessions creating questions at the same time never get the same id. Projects nest, and each project keeps its own questions (see Nested projects).

```
python <skill folder>/scripts/question_map.py new "Question?" [--arises-from C-001] [--depends-on C-002,product/C-003] [--role ROLE]
python <skill folder>/scripts/question_map.py overview [--role ROLE]
python <skill folder>/scripts/question_map.py find WORDS [--path FOLDER]
python <skill folder>/scripts/question_map.py context C-001
python <skill folder>/scripts/question_map.py map
python <skill folder>/scripts/question_map.py check [--all]
python <skill folder>/scripts/question_map.py project [--key KEY]
```

`check` reports errors, which break the graph or the format (a missing or duplicate id, an unknown status, a reference that does not exist, a cycle, an invalid replacement, an invalid or repeated project key), and warnings, which ask for a review (a waiting question without dependencies, a pending item worded as a decision, a missing Decision, a proposed one without its reason or who can change it, an empty Current state, an undeclared project key). It exits with 1 only when there are errors, so a hook or continuous integration can run it.

Every command takes `--project PROJECT` (before the command) to work on a project other than the one of the current folder: its path (`product/module-x`), its path from the current project (`module-x`) or its key when only one project has it.

## Language

Write the content of each question in the language of the conversation. The section headings and the generated text exist in English and Spanish: on the first `new` of a project, pass `--lang en` or `--lang es`, before the command (`question_map.py --lang en new "Question?"`), to match the conversation. Later runs detect the language from the existing files.

## Talking about questions

Ids (C-NNN) are for the files and the script. With the person, name each question by its text or a short paraphrase of it ("the API versioning question"), and add the id only in parentheses when it helps. Never ask the person to remember an id.

## Authority

Whoever uses the skill acts in the role that owns the current topic. The optional `role` field records that role, in free text (for example "Architecture" or "Product"); it stays empty when no single role owns the topic. A person with authority over that role accepts the decision. An agent leaves every decision in status `proposed`. Only the person moves it to `decided`, by accepting it explicitly.

## Nested projects

A project is a folder with a `questions/` folder. Its parent is the nearest folder above it whose `questions/` folder already has a `MAP.md` or a `PROJECT.md`. What each level is depends on the project: for example, a product contains its modules and a module its features, or a suite contains its add-ins. The keys and paths below (`product/module-x`) are examples only.

- The search for contained projects skips the folders that start with a dot and, by default, `node_modules`, `__pycache__`, `venv`, `env`, `bin`, `obj`, `target`, `dist`, `build` and `out`. When a project lives in another folder that must be skipped, or in one of those that must be searched, write in the header of `questions/PROJECT.md` an inline list `skip: [generated, '!build', '!.docs']`: a name adds a folder, `!name` searches it anyway. Each project rules its own search.
- Each project has a short key of lowercase letters, digits and hyphens, unique among the projects with the same parent. `project --key KEY` declares it in `questions/PROJECT.md`; `project` alone shows the key, the parent, the contained projects and the folders not searched. Declare the key when a project is created inside another one or gets one inside it; `check` warns about a nested project without a declared key.
- The path of a project is its keys from the top project: `product/module-x/feature-y`. Inside a project, a question is referenced by its id (`C-003`); a question of another project, by the path and the id (`product/C-003`), in `arises-from` and `depends-on` alike.
- A question depends only on questions of its project or of the projects that contain it. A question that a containing project needs belongs to that containing project: move it there (see Move a question to another project).
- `context` and `overview` include the decisions of the projects that contain the current one, because they hold for it. `overview` also lists the projects it contains, one line each, with their active questions.
- A question replaces decisions of its project, of the projects that contain it or of the ones it contains: working on the detail of a module can show that a decision of the product must change. Between projects where none contains the other, the replacement belongs to a project that contains both.
- The project in focus comes from the conversation, not from the folder: a session often starts at the top project and moves to a contained one (a module, an add-in, a feature) by talking about it. When the conversation is about a contained project, pass `--project` with it to every command. When a new topic could belong to more than one project, ask the person, naming the projects. The focus is never stored: two sessions working on different projects at the same time do not interfere.
- Moving or renaming a project changes its path and breaks the references written with it; `check` reports them, and `check --all` validates every project from the top project down.

## Operations

### Open a question

1. Phrase the topic as a question that a decision can answer.
2. Run `new "Question?"`, with `--role ROLE` when one role owns the topic.
3. Fill in Context and Current state in the created file.
4. When its answer may change decisions already accepted, add the Replaces block, one line per question: its id and what may be replaced (`- C-004 · the format of the ids`, or `the whole decision`). Write it as soon as it is known, also later: until this question is decided, whoever reads the earlier decision is told that it is under review and still in force.

### Branch

Branch when the conversation moves to a question different from the current one and it will take more than a couple of exchanges. If the person did not ask for it, propose it in one line ("This raises another question: …? Shall I open it separately?") and branch when they accept.

1. Run `new "New question?" --arises-from C-current`, with `--role ROLE` when one role owns the new topic; it may differ from the role of the originating question.
2. Fill in the Context of the new question: why it arose from the originating one.
3. In the originating question:
   - rewrite Current state: where it was left, what is missing and what it waits for from the new one;
   - add a dated Log entry saying that C-new arose from it;
   - if it needs the decision of the new one, set `status` to `waiting` and add the new id to `depends-on`; otherwise leave it `open`.
4. Run `map`.
5. Report in one line what was put on hold and what was opened. If the conversation is already long, suggest continuing in a clean session: there, "where were we?" or naming the topic is enough to resume it.

### Resume

The person resumes in their own words: "where were we?", "shall we continue?", "let's get back to the versioning", or by starting to talk about the topic again.

1. Run `overview`, or `overview --role ROLE` when the person asks about one role ("what is pending for Architecture?"); add `--project` when the person names a contained project. It lists the active questions, most recent first: the last one worked on, the ones ready to resume because their dependencies are closed, the decisions waiting for acceptance and the rest, and then the decided questions whose expected effect has no result yet (Effects to check). The last one worked on may belong to a contained project, shown with its path: resume it there with `--project`. Another session may be working on that project; when the person meant another one, the line of each contained project gives its last activity.
2. Pick the question:
   - a generic request ("where were we?") points to the last one worked on; if it is waiting for a question that is still open, propose continuing with that one. Name it, and mention in the same message any question that became ready to resume or any decision waiting for acceptance;
   - a request that names a topic points to the active question whose text matches it best. When two match, ask with their texts, not their ids;
   - when nothing is active, say so and offer to open a question.
3. Run `context C-id` for the chosen question and work from its output: the question, the path to the root and the decisions it depends on. Open other files in `questions/` only when a detail is missing from the context.
4. If the question has a `role` and a skill for that role is available (for example a `<role>-role` skill), take that role's point of view with it.
5. Summarize in two or three lines where it was left and what comes next, from Current state.
6. If it was waiting and its dependencies are now closed, say so and set it to `open`.

### Answer what is pending

Pending items have two origins, and each answer names the origin of what it lists: the pending items of conversations (the active questions, with their Pending tasks) and everything else (the tasks of the session, development or other work).

1. Run `overview`. It lists the Pending tasks of every question, active or closed.
2. When the person asks about what is pending in general ("what's left?"), answer in two labeled parts: pending conversations and other pending work.
   - Give each item its kind: a question with its status (open, waiting, proposed), or a pending task with the question it belongs to. A list without kinds does not tell the person how each item is closed.
   - When the project keeps its tasks in a task tool, the other pending work comes from it (for task-map, `ready`): give each task with its status.
3. When the person asks about one category ("what is left to develop?"), answer that category directly. Then list the active questions in one line each, and point out the ones that work may depend on: a task can wait for a decision that a conversation has not reached yet.
4. When there are no active questions, say so in one line.

A Pending task that needs a conversation to be settled is a question, not a task: open it with `new --arises-from` the question that held it, and remove it from Pending.

### Before changing something

Before changing code, an artifact or a configuration, look for the decisions that affect it:

1. Run `find` with one or two words of the topic, and `find --path FOLDER` with the folder of the change. A decision may use other words: when nothing comes up, try a synonym.
2. Follow the decisions found, with their notices: what was replaced no longer holds, what is under review still does.
3. When the change contradicts a decision, or what its Reconsider if line says has happened, stop and tell the person: the decision, its reason and what conflicts. Propose a question that replaces it. Do not overturn it in silence.
4. When reporting the work, name the decisions that shaped it. Do not report the searches that found nothing.

### Propose a decision

1. Record the answers considered under Positions, with their arguments, when there was more than one.
2. Write the Decision: one affirmative sentence that answers the question, and below it two lines:
   - `- Reason:` why this answer was chosen, so that whoever resumes can explain it without asking;
   - `- Can be changed by:` the person or role that can change it, in free text. Write it when it is not the role of the question, or when the question has no role; otherwise remove the line and the role holds.

   Two more lines are optional: `- Applies to:`, the folders of the project it affects, separated by commas, so that `find --path` finds it; and `- Reconsider if:`, what would have to change to discuss it again.
3. Set `status` to `proposed` and add a Log entry.
4. When the decision changes something whose effect must be checked (a process, a rule, a template), add the Expected effect block: the signal with its starting point, the change, the expected result as an observable condition, and when it is reviewed (a date YYYY-MM-DD or an event). Leave Result empty.
5. When the decision belongs in another project artifact, such as an architecture decision record or a requirement, propose that artifact and reference it by id in the Decision.
6. Review which accepted decisions this one replaces, in whole or in part, and complete the Replaces block. The script cannot detect a missing line. When it replaces a decision of a containing project, tell the person before they accept: it changes what holds for every project inside it, unless the line limits it (`- product/C-004 · the format of the ids, only in module-x`).
7. Run `map` and report which questions wait for this decision.
8. Show the person what they are asked to accept: for each question, its text, the whole Decision as it is written, with its reason and its other lines, and what changes if they accept. The question and its status, or a title in a table, are not enough. Do the same when several are presented together and when asking again later.
9. When the discussion turned up findings or open points outside the question, give each one its place before moving on (see Writing rules).

### Accept or discard

Only when the person explicitly accepts:

1. Set `status` to `decided` (or `discarded`, with the reason in the Log) and add an "Accepted" Log entry. When the person accepts with a change, write it in the Decision first, and show the final text when reporting.
2. When it has a Replaces block, check that each line says what was replaced in the end. The replaced questions stay as they are: the script shows the notice next to their decision.
3. Run `map`; the `READY` lines list the waiting questions that can now be resumed. Report them.

### Evaluate an idea

When an idea comes up to be evaluated (an article, a tool, a proposal of the person or your own):

1. First run `find` with its topic. If it was already rejected, say so directly, before evaluating it: that it was rejected, when, why and in which question. A rejection is a notice, not a prohibition: when the person has changed their mind, open a question that replaces it, without asking them to justify it.
2. What is adopted follows its usual way: a question, and a task when it is work.
3. What is rejected, and someone could propose again without knowing it, becomes a short question of its own: the decision says what is not done, with its reason and, when it is known, the `Reconsider if` line. Its status is `decided`, because it was decided not to do it; `discarded` is for a question that is abandoned without an answer. When the rejection is your recommendation and not the person's words, leave it `proposed`.
4. What another decision already covers is not repeated, and a minor finding is discarded with its reason in the Log.

### Move a question to another project

A question moves when its topic turns out to belong to another project, for example a topic of a contained project that concerns the whole project that contains it. The question keeps its id and its Log where it is; the destination gets a new question.

1. From the root of the destination project, run `new "Question?" --arises-from <path>/C-NNN` with the path and id of the original question.
2. Bring over the Context, Current state and Positions that still apply.
3. In the original question, set `status` to `discarded` and add a Log entry naming the new question with its path ("Moves to product/C-007").
4. In the questions that depended on the original one, replace it in `depends-on` with the new one.
5. Run `map` in both projects.

### Show the map

Run `map` and give the path of `questions/MAP.md`, with a summary: open, waiting, ready to resume and decisions to accept.

### Before ending a block of work or a session

Do this when a block of work ends, before proposing a commit and before ending a session:

1. Run `overview` and `check`, and fix every error and warning, or leave each warning that stays with its reason in the Current state of its question.
2. Rewrite the Current state of every question touched, so that whoever resumes knows what to do without reading the conversation.
3. Make sure everything left open has its place (see Writing rules): a finding, an observation or something "to see" that only appears in Positions, in the Log or in the conversation becomes a question or a Pending task, or is discarded with the reason in the Log.
4. Run `map` and report what remains, each item with its kind (see Answer what is pending).

Say that nothing remains only after this review.

## Structure of each question

| Block | In the file (English / Spanish heading) | Content | Acceptance criterion |
|---|---|---|---|
| Identification | `id`, `question`, title | C-NNN and the question | The question stands on its own and a decision can answer it. |
| Status | `status` | `open`, `waiting`, `proposed`, `decided`, `discarded` | Only the person sets `decided`. |
| Role | `role` | The role that owns the topic, in free text | Names a single role; empty when no single role owns the topic. Optional. |
| Relations | `arises-from`, `depends-on` | Ids of other questions; `path/C-NNN` for a question of another project | They exist, form no cycles, and each dependency belongs to this project or to one that contains it (`check`). |
| Context | `## Context` / `## Contexto` | Why it arose | Someone who missed the conversation understands why it was raised. |
| Current state | `## Current state` / `## Estado actual` | Where it was left, what is missing, what it waits for | It can be resumed without reading the previous conversation. Rewritten, not accumulated. |
| Positions | `## Positions` / `## Posiciones` | Possible answers with arguments | Each position is viable and carries its arguments. Conditional. |
| Decision | `## Decision` / `## Decisión`, lines `- Reason:`, `- Can be changed by:` and, optional, `- Applies to:`, `- Reconsider if:` (Spanish: `Motivo`, `La puede cambiar`, `Se aplica a`, `Se reconsidera si`) | The chosen answer, its reason and who can change it | One affirmative sentence; the reason explains the choice without the conversation; who can change it is the `role` when the line is missing. `new` leaves the lines empty. `check` warns when a `proposed` question lacks one. Conditional: `proposed` or `decided`. |
| Replaces | `## Replaces` / `## Reemplaza`, lines `- C-NNN · what is replaced` | The decisions of other questions that this one replaces, or may replace while it is not decided | Each line starts with the id of an existing question of this project, of one that contains it or of one it contains, and says what part, or the whole decision. Conditional: the answer changes an accepted decision. |
| Log | `## Log` / `## Registro` | Dated entries `- YYYY-MM-DD: fact` | Each entry reports one fact. Accumulated. |
| Pending | `## Pending` / `## Pendientes` | Tasks | Each task is a verifiable action. When the project keeps its tasks in a task tool (such as the task-map skill), each item is the id of its task with its title (`- T-004 · Add the exclusion cases`), and the status lives in the task. Optional. |
| Expected effect | `## Expected effect` / `## Efecto esperado`, lines `- Signal:`, `- Change:`, `- Expected:`, `- Review:`, `- Result:` (Spanish: `Señal`, `Cambio`, `Se espera`, `Se revisa`, `Resultado`) | What the decision should improve and when it is checked | Expected is observable; Review is a date or an event; Result stays empty until the review, then says whether it was met, with the date and what was observed. `overview` lists the pending ones and `check` warns when the review date passed. When it was not met, open a question that arises from the decided one. Optional. |

A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The project has no `questions/` folder | `new` creates it. When the project is inside another project, declare its key with `project --key KEY`. |
| The topic belongs to another project | Move it (see Move a question to another project). |
| The question waits for something external (a person, a vendor, a task) | Leave it `waiting` without `depends-on` and say in Current state what it waits for. When it has an id (a task T-NNN, an artifact), name it: `check` stops warning. Without an id, `check` warns; that is expected. |
| An accepted decision needs to change | Open a new question with the decided one in its Replaces block; it arises from the question that raised the change, which may be the decided one or another. The decided one keeps its decision and its Log. |
| A decision shown says "Replaced by" | Follow the new decision in what it replaces; the rest stays in force. |
| A decision shown says "Under review in" | It stays in force. Tell the person when the work depends on it. |
| A topic touches several questions | Make it arise from the one that raised it and declare the others in `depends-on` as needed. |
| A short clarification that raises no new question | Do not branch. |

## Writing rules

- State things positively: each sentence says what something is or does.
- In the files, reference by id: C-NNN for questions (`path/C-NNN` for another project), the artifact id for everything else. With the person, use the question text.
- One question per file.
- When a role other than the owner contributes, start its Log entry with the role ("- 2026-12-07: Security: …").
- Put the result in Decision; discarded alternatives go in Positions.
- Everything left open has exactly one place: a question if it needs a decision, a Pending task if it is work, or discarded with the reason in the Log. A finding, an observation or something "to see" never stays only in Positions, in the Log or in the conversation. `check` warns about a Pending task worded as a decision ("Decide…", "Choose…", "Evaluate whether…").
