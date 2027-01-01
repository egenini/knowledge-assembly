# Adopt Knowledge Assembly in a project

At the end, any AI agent that works on your project will find what was decided and why, what is left to do and how each change is verified, and you will have made a first change that way. This guide is for whoever starts using the [framework](../knowledge-assembly.md) in a project, new or already running. You do not write the files: you say what you need, answer what the agent asks and accept or reject what it proposes. An agent can also follow the guide to prepare the project, and you confirm each step.

It installs only the core: questions, tasks and executable cases. The rest of the framework is [added when a real problem asks for it](add-parts.md).

## Before you start

You need:

- Python 3.8 or later and Git.
- An AI agent that works on your repository, reads `AGENTS.md` and can run commands.
- A project: a new one, or one that already has code and documentation.

In this guide, `<clone>` stands for the folder where you clone the framework, and `<project>` for the root of your project. Run the commands from `<project>`.

## 1. Get the framework

```
git clone https://github.com/egenini/knowledge-assembly <clone>
python <clone>/skills/question-map/scripts/question_map.py overview
```

The second command answers `There are no active questions.`: it works. The framework is a folder of Markdown files and Python scripts that use only the standard library, so there is nothing else to install. Your project does not copy it; it points to it.

## 2. Tell your agents

Add this block to `<project>/AGENTS.md`, the file the agents read when they start (create it when it does not exist), with the path of your clone. Step 3 completes the line that says where to save:

```markdown
## Knowledge Assembly

This project uses Knowledge Assembly, in <clone>. Its core is the questions, the tasks and the executable cases: read <clone>/skills/question-map/SKILL.md, <clone>/skills/task-map/SKILL.md and <clone>/skills/test-cases/SKILL.md before doing their work.

- To resume work, run `python <clone>/skills/question-map/scripts/question_map.py overview` and `python <clone>/skills/task-map/scripts/task_map.py ready`.
- Before changing something, run `python <clone>/skills/question-map/scripts/question_map.py find WORDS` with the topic, and `find --path FOLDER` with the folder of the change. When the change contradicts a decision, tell the person and propose a question that replaces it; do not overturn it in silence.
- A topic that needs a decision goes into a question, with the decision, its reason and who can change it. Work that outlasts the session goes into a task, which says where the change comes from. A change of behavior has at least one executable case, in the test tool of the project (the guide in text of test-cases is written only when someone asks for it); any other change, the check that was done, in the evidence of its task.
- When the change meets one of these conditions, read the SKILL.md of its skill, in <clone>/skills/: an entity whose state limits what can be done with it (state-model); a result that depends on a combination of conditions (decision-logic); an interface consumed by other systems or by another team (api-specification); a resource shared with other systems without a contract (shared-resource); personal or sensitive data exposed through a new entry point or to a new recipient, or a regulation that requires a risk analysis (threat-model: after the decisions it depends on and before the code).
- When the project has no question about which regulations the system has to consider, open it with the question-map skill and settle it with the person before the first change that depends on the answer: ask for facts of the system, search official sources and propose the list (<clone>/knowledge-assembly.md, section 6, Regulations of the system).
- When a change collects, stores, shows or sends personal or sensitive data, say so before doing it and propose how to treat them; when a regulation may apply, say it clearly and set apart from the rest, with its source and who has to confirm it, also while the facts that settle it are missing, saying what you assume (<clone>/knowledge-assembly.md, section 6, Personal or sensitive data).
- When someone could not act, or something failed, because a piece of knowledge was missing, look in <clone>/skill-catalog.md for the artifact that holds it and propose it to the person, with the problem it solves. If they accept, record the problem in the task. Do not add an artifact because it could be useful.
- At the end of each block of work, save `questions/` and `tasks/` in the place the person chose: <where and how>.
- Agents propose; only a person accepts a decision or moves an artifact to accepted. Whoever asks for the work has the authority of every role, unless the project declares its roles.
- When you need several things from the person, send one short message: first the decision that holds the rest, then the facts you need, and last the warnings.
```

When your agent loads skills, you can also link or copy the three core ones, `question-map`, `task-map` and `test-cases`, into the folder where it reads them; for Claude Code there is a [command](#integrations). When it does not, the block is enough: it says which file to read.

Start a new session and ask *"Where were we?"*. The agent runs the first commands of the block and answers that there is nothing open yet.

## 3. Choose where the memory is kept

The agent will create two folders in your project: `questions/`, with each topic and what was decided, and `tasks/`, with the work and its progress. They are the memory of the project: whoever continues the work, another person or another agent, needs to reach them, and losing them loses the reasons of the decisions.

Choose how to keep a copy, and write it in the block instead of `<where and how>`. For example:

- in the Git repository of the project, with the code;
- in a separate repository, when the project is public and its decisions are not;
- in a shared or synchronized folder.

The block now says where to save them, and every agent does it in the same way.

Then create `tasks/task-map.json`, so that a task waiting for a decision is reported when the decision is made:

```json
{"references": [{"prefix": "C", "root": "..", "paths": ["questions/C-*.md"], "field": "status", "closed": ["decided", "discarded"]}]}
```

`python <clone>/skills/task-map/scripts/task_map.py check` answers `0 tasks, 0 errors, 0 warnings.`

## 4. Find out which regulations apply

Ask the agent: *"Which regulations does this system have to consider?"*

It asks you for facts of the system, such as the countries where it is used, its sector, the data of people it handles and whether it charges; it searches official sources and proposes a list with what each regulation requires. You decide which ones are considered, and it stays as the first question of the project, `questions/C-001-…` ([regulations of the system](../knowledge-assembly.md#obligation)).

It helps not to break a regulation for not knowing it; it does not replace legal advice. A personal or trial project can settle it in one line.

## 5. Make a first change

Ask for something small that you need, for example:

> Customers need to look up a delivery note by its number.

The agent:

1. looks for earlier decisions that affect the change, and finds none in a new project;
2. opens a question when something has to be decided, such as what to show when the number belongs to another customer, and proposes an answer with its reason. You accept it, reject it or change it;
3. writes a task with what has to be done and how to tell it is done, citing your request and the decision;
4. warns you when the change handles personal or sensitive data, and proposes how to treat them;
5. writes the cases that verify the behavior, makes the change, runs the cases and closes the task with their result.

When it ends, `tasks/` holds the task, done and with its evidence; `questions/`, the decision; and the tests of your project, the new cases.

## 6. Check it

```
python <clone>/skills/question-map/scripts/question_map.py check
python <clone>/skills/task-map/scripts/task_map.py check
```

Each one ends with a line such as `2 questions, 0 errors, 0 warnings.` and exits with 1 when it finds an error, so a hook or continuous integration can run them.

To see that the memory works, close the session, start a clean one and ask *"Where were we?"* and *"Why does the search answer that?"*. The agent answers from the files, without the previous conversation.

## What your project has now

| In the project | What it is |
|---|---|
| `AGENTS.md` | What any agent reads first: the framework, what to run, when to add something and who decides |
| `questions/` | The memory of the conversation: each topic with what was decided, why, and where it was left |
| `tasks/` | The memory of the work: each task with its progress, what it waits for and its evidence |
| The tests of the project | The cases that verify each change of behavior |

## What was tested

The commands of this guide were run as written in an empty project. The questions and the tasks are used to develop the framework itself. An agent with a clean context was given the block of step 2 in a small trial project and asked for the change of step 5: before writing code it opened the questions, proposed a decision with its reason, asked for the facts about regulations and warned about the personal data; the block was then corrected with what it found unclear. Following the whole guide in a real project, up to a finished change, is not tested yet.

## Next

- Something was missing and caused a problem: [add a part of the framework](add-parts.md).
- How a conversation is led with questions: [question-driven-conversations.md](../question-driven-conversations.md).
- What each change produces, and the rest of the framework: [knowledge-assembly.md](../knowledge-assembly.md#obligation).

## Integrations

Optional extras for agents that support them. The steps above work without them.

**Claude Code.** In the clone, `python skills/catalog.py --install` links the core skills (questions, tasks and cases) into `~/.claude/skills` (a directory junction on Windows, a symbolic link elsewhere). `--install NAME` adds any other skill, or a role subagent, which goes into `~/.claude/agents` with the skills it loads; `--install all` links everything. The [catalog](../skill-catalog.md) lists them in three groups. Install only what the project uses: the agent loads the description of every installed skill in each session. `--uninstall NAME` shows which link it would remove, and removes it with `--yes`; the source stays. Claude Code reads `AGENTS.md` when `CLAUDE.md` imports it with a line `@AGENTS.md`. The authority hook stops an agent from moving an artifact to an accepted state, and warns when one is accepted without its recipient check; register it in `~/.claude/settings.json`, with the path of your clone:

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Edit|Write|NotebookEdit|Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "python \"<clone>/hooks/authority_guard.py\" --lang en", "timeout": 30 }] }
    ],
    "PostToolUse": [
      { "matcher": "Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "python \"<clone>/hooks/authority_guard.py\" --lang en", "timeout": 30 }] }
    ]
  }
}
```

**Other agents.** Not tried yet. When you adopt the framework with another agent, report what worked and what it needed.
