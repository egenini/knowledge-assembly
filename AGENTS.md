# Working on this repository

This repository is the source of Knowledge Assembly: the framework, its application to software development, the artifact sheets, the roles, the skills and their subagents. Any agent that works on it follows these rules; they are written here, not in the private memory of an agent, so that every agent reads the same ones.

## Resume

- The topics of conversation, with what was decided and where each one was left, are in `questions/`: run `python skills/question-map/scripts/question_map.py overview`.
- The work, with what is ready, waiting or blocked, is in `tasks/`: run `python skills/task-map/scripts/task_map.py ready`.
- Before changing something, look for the decisions that affect it: `python skills/question-map/scripts/question_map.py find WORDS`, or `find --path FOLDER`. When the change contradicts one, tell the person and propose a question that replaces it; do not overturn it in silence.
- The state of the repository comes from git (`git status`, `git log`).
- `questions/` and `tasks/` are kept out of this public repository. They are in the private repository `knowledge-assembly-work`, whose git folder is next to this one and whose files are in this working copy. With `W="git --git-dir=../knowledge-assembly-work.git --work-tree=."`, from the root of this repository:
  - To get them in a new clone, without those folders yet: `git clone --bare https://github.com/egenini/knowledge-assembly-work.git ../knowledge-assembly-work.git`, and `$W checkout main -- questions tasks`.
  - To save them, at the end of each block of work: `$W add -f -A questions tasks`, `$W commit` and `$W push origin main`. The `-f` is needed because the `.gitignore` of this repository excludes them.
- Do not copy any of this into a private memory: a copy falls out of date and no other agent reads it.

## Principles that shape every change

- **Generic.** The framework, the skills and their examples hold no particularity of the projects where they are tested. Use neutral examples (`product/module-x/feature-y`); a test project contributes requirements, written in general terms.
- **Any agent.** Every mechanism (a trigger, an entry point, a check) works with any AI agent: files any agent reads, status fields, instructions in AGENTS.md, check scripts with standard tools. What belongs to one tool (slash commands, hooks of one agent) is a convenience, described in the optional integrations of `docs/adopt.md`.
- **Skills that stand alone.** question-map, task-map, signal-log and artifact-index work outside the framework: their scripts hold no framework paths or lists, and the framework layers go into the sheets.
- **Artifact, not document.** The concept is the communication artifact; a document, a formal specification or a model is its medium. The goal is that the recipient can act, not that the artifact exists.
- **Say only what holds.** A text for people who arrive at the framework names no concrete tool and promises nothing that was not tested; what is not tested is said to be so. Every mention of something proposed says that it waits for acceptance.
- **First versions now.** A missing piece is written as a first version and corrected with use; waiting for a validation is not a reason to postpone it.
- **The agent proposes and a person decides.** Only a person accepts a decision or moves an artifact to an authority state; the hook in `hooks/` enforces it where the agent allows hooks.

## Languages

- English is the source. The Spanish translation of each text is at the same path under `es/`, with the hash of its source in its first line: after updating a translation, run `python skills/translation_status.py stamp es/PATH`; `python skills/translation_status.py check` must report every translation as current.
- In Spanish, *by default* is "por omisión"; "defecto" means only a fault.
- Code, identifiers, log and error messages are in English.

## Pending work

When listing what is pending, give each item its kind: a question with its status, or a task with its status.

## Skills

The source of each skill is `skills/<name>/`. `python skills/catalog.py --install` links the core skills (question-map, task-map, test-cases) into the agent's folders, `--install NAME` any other skill or subagent, and `--uninstall NAME` shows the link it would remove, and removes it with `--yes`; each run regenerates `skill-catalog.md` in both languages.

## Before a commit

1. Run the checks: `translation_status.py check`, `question_map.py check`, `task_map.py check`, and `tests/run_cases.py` of each skill that has one, plus `hooks/tests/run_cases.py` and `skills/tests/run_cases.py`.
2. Commit only when the person asks or approves it, and not while questions or pending items of the work in progress remain open: a block of work ends in one commit.
3. Work on a temporary branch, commit there, merge it into `main` with `--ff-only`, push `main` and delete the branch.
