# Adopt Knowledge Assembly in a project

You do not write the artifacts: you say what you need, answer what the agent asks and accept or reject what it proposes. This guide takes you, step by step, from a project that does not use the [framework](../knowledge-assembly.md) to a project where any AI agent finds the knowledge of the system, receives a request with its files and makes a first small change with only the artifacts that change needs. It is written for a person and for an agent: an agent can follow it to prepare the project, and you confirm each step.

## Before you start

It takes about half an hour. You need:

- Python 3.8 or later and Git.
- An AI agent that works on your repository, reads `AGENTS.md` and can run commands.
- A project: a new one, or one that already has documentation.

In this guide, `<clone>` stands for the folder where you clone the framework, and `<project>` for the root of your project. Run the commands from `<project>` unless the step says otherwise.

## 1. Get the framework

```
git clone https://github.com/egenini/knowledge-assembly <clone>
```

The framework is a folder of Markdown files and Python scripts that use only the standard library: nothing else to install. Your project does not copy it; it points to it.

## 2. Connect your agent

The agent needs to know that the framework exists, where its skills are and what to run at the start of a session. That goes in `AGENTS.md` (step 3), which the agents read when they start. Each skill is a folder with a `SKILL.md` that follows the Agent Skills specification: when your agent loads skills, link or copy `<clone>/skills/<name>` into the folder where it reads them, as its documentation says; when it does not, the block of `AGENTS.md` tells it to read the `SKILL.md` of each task before doing it.

Some agents support more: role subagents and a hook that stops an agent from moving an artifact to an accepted state. The framework includes them for the agents it was tried with; see [Integrations](#integrations) at the end.

## 3. Prepare the project

**Tell the agents about the framework.** Add this block to `<project>/AGENTS.md` (create the file when it does not exist), with the path of your clone:

```markdown
## Knowledge Assembly

This project uses Knowledge Assembly, in <clone>. Its skills are in <clone>/skills/: read the SKILL.md of a skill before doing its task, and act in the role that owns the task (<clone>/roles/).

- At the start of a session, run `python <clone>/skills/request-intake/scripts/request_map.py list`; what is in the inbox and every request in status received is taken by Analysis with the request-intake skill.
- To resume work, run `python <clone>/skills/question-map/scripts/question_map.py overview` and `python <clone>/skills/task-map/scripts/task_map.py ready`.
- Before changing something, run `python <clone>/skills/question-map/scripts/question_map.py find WORDS` with the topic, and `find --path FOLDER` with the folder of the change. When the change contradicts a decision, tell the person and propose a question that replaces it; do not overturn it in silence.
- When work in a role starts, run `python <clone>/skills/task-map/scripts/task_map.py ready --role <role>` and `python <clone>/skills/signal-log/scripts/signal_log.py list --role <role>`. A problem found in an artifact that another role provides is recorded as a signal for that role with the signal-log skill.
- Each change lists in its task, in a section Artifacts, the artifacts it creates or updates and the reason of each one (<clone>/domains/software-development.md, section 3, What a change produces).
- When the project has no question about which regulations the system has to consider, open it with the question-map skill and settle it with the person before the first change that depends on the answer: ask for facts of the system, search official sources and propose the list (<clone>/knowledge-assembly.md, section 6, Regulations of the system).
- When a change collects, stores, shows or sends personal or sensitive data, say so before doing it and propose how to treat them; when a regulation may apply, say it in a separate and clear message, with its source and who has to confirm it (<clone>/knowledge-assembly.md, section 6, Personal or sensitive data).
- Agents propose; only a person accepts a decision or moves an artifact to accepted.
```

**Prepare the inbox for requests.** This creates `requests/inbox/`, where people leave the files of a request, and `requests/README.md`, which tells them how. Use `--lang es` for a project in Spanish:

```
python <clone>/skills/request-intake/scripts/request_map.py --lang en init
```

**Declare the roles of the project.** Create `docs/roles.md` with a table of the roles, with the names of the domain, and the people who exercise each one; the tasks and the signals of a role or a person are listed from it ([improvement](../knowledge-assembly.md#improvement)):

```markdown
| Role | People |
|---|---|
| Analysis | Ana |
| Construction | Luis, an agent |
```

Then point the task map and the signal log to it, and let the task map know when a signal is resolved: `tasks/task-map.json` with `{"roles-file": "../docs/roles.md", "references": [{"prefix": "S", "root": "..", "paths": ["signals/S-*.md"], "field": "status", "closed": ["resolved", "discarded"]}]}`, and `signals/signal-log.json` with `{"roles-file": "../docs/roles.md"}`.

**Configure the index of artifacts.** Create `<project>/artifact-index.json`; it takes the configuration of the software development domain from the framework, with a path relative to the project, or an absolute one when the framework is on another drive:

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

**Start the catalog of artifacts.** Ask the agent: *"Create the artifact catalog."* With the artifact-catalog skill it writes `docs/artifact-catalog.md`, the list that tells any agent which artifacts the project has and where; until it exists, the check of the index warns about it.

The other folders appear when their first artifact is written: `requirements/`, `questions/`, `tasks/`, `signals/`, `test-cases/`, `architecture-decisions/`, `models/` and the rest that the domain lists. You do not create them in advance.

**Find out which regulations apply.** Ask the agent: *"Which regulations does this system have to consider?"* It asks you for facts of the system, such as the countries where it is used, its sector, the data of people it handles and whether it charges, searches official sources and proposes a list with what each regulation requires. You decide which ones are considered, and it stays in `questions/` ([regulations of the system](../knowledge-assembly.md#obligation)). It helps not to break a regulation for not knowing it; it does not replace legal advice. A personal or trial project can settle it in one line.

## 4. If the project already has documentation

Do not rewrite it. Ask the agent:

> Incorporate what is in docs/.

The agent, with the artifact-intake skill, classifies each document under the types of the framework ([intake of existing artifacts](../knowledge-assembly.md#intake-of-existing-artifacts)), evaluates each block against the sheet of its type and writes an intake report (`docs/intake/INT-NN-…`) with what is solved, what is solved in another format and what is missing. Each missing piece becomes a task or a question; nothing is moved or rewritten without your acceptance.

## 5. Bring a first request

Copy the files of a request into `requests/inbox/`, in a folder with any name (a mail, a PDF, a spreadsheet, a mockup), or give their paths to the agent. Then start a session and say:

> A request arrived from the sales team: customers need to look up a delivery note by its number.

The agent registers it as `REQ-001` with its originals and their hash, writes next to each file that is not plain text a transcription that any agent can read, and drafts the requirement `RF-001` in status proposed, citing `REQ-001` as its origin ([requests](../knowledge-assembly.md#requests)). It asks you to accept it. When you accept it, the agent of QA writes the test cases that verify it.

## 6. Make a first small change

Ask for something small:

> The search button says "Serch"; fix it.

What each change produces is set in the framework ([what a change produces](../knowledge-assembly.md#obligation)). A small change does not need a new requirement: it fixes a behavior that an existing one, RF-001, already asks for, and the task cites it. The agent opens a task and lists what the change produces in its section Artifacts, for example:

```markdown
## Artifacts

| Artifact | Created or updated | Reason |
|---|---|---|
| GEC-001 | Updated | Floor: a case that checks the label |
| UI-001 | Updated | Impact: the screen shows the label |
| CHANGELOG.md | Updated | Floor: entry of the change |
```

A broader change, such as exposing the search to another system, lists more: the API, its consumers and the review of the threat model, each one because a condition of the domain asks for it. You review the list and object to what is left over or missing.

## 7. Check the project

Before closing a block of work, ask the agent to check, or run:

```
python <clone>/skills/artifact-index/scripts/artifact_index.py check
python <clone>/skills/request-intake/scripts/request_map.py check
python <clone>/skills/question-map/scripts/question_map.py check
python <clone>/skills/task-map/scripts/task_map.py check
```

Each one exits with 1 when it finds an error, so a hook or continuous integration can run them.

## What your project has now

| In the project | What it is |
|---|---|
| `AGENTS.md` | What any agent reads first: the framework, what to run at the start, the authority rule |
| `docs/artifact-catalog.md` | Which artifacts the project has, where each one is and whether it is current |
| `artifact-index.json` | Where the artifacts are and how they relate, extending the domain |
| `requests/` | The inbox and one folder per request, with its originals and transcriptions |
| `requirements/` | The functional and non-functional requirements |
| `test-cases/` | The test execution guides |
| `questions/` | The memory of the conversation: each topic with what was decided and where it was left, so no session depends on a long context |
| `tasks/` | The memory of the work: each task with its progress, what it waits for and its section Artifacts |
| `docs/roles.md` | The roles of the project and who exercises each one |
| `signals/` | What a role found in an artifact of another role, with how it was resolved; kept to see what repeats |
| `docs/intake/` | The intake reports of what already existed |

## Next

- The artifacts a software system needs, and when: [domains/software-development.md](../domains/software-development.md).
- What each role watches and when it steps in: [roles/](../roles/).
- The framework itself: [knowledge-assembly.md](../knowledge-assembly.md).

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
