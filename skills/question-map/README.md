# question-map

An [Agent Skill](https://agentskills.io/) that keeps a project's **question map**: each topic of work is a question in a Markdown file, questions form a graph (a question *arises from* another and *waits for the decision* of others), and an agent can switch topics, leave one on hold and pick it up later without the conversation that produced it.

It answers the problem of long work with an AI agent: topics pile up in one conversation, the context fills, and what was decided, left open or pending gets lost. With the question map, "where were we?" in a new session is enough to resume.

## What it does

- **Opens a question** for each topic, with its context and current state.
- **Branches**: when the conversation moves to a different question, opens it as a new one that arises from the current one, and writes down where the current one was left.
- **Resumes**: "where were we?", "shall we continue?" or naming the topic finds the question and assembles its context: the question, its path to the root and the decisions it depends on.
- **Answers what is pending**: active questions, decisions waiting for acceptance and pending tasks.
- **Keeps authority with people**: the agent proposes a decision (`proposed`); only a person accepts it (`decided`).
- **Draws the map**: `questions/MAP.md`, a Mermaid graph with a table of every question.
- **Nests projects**: a product contains its modules, a module its features; each keeps its own questions, and contained projects see the decisions of the ones above.

## Install

The skill is the root of this repository. Clone it into the skills folder of your agent:

```
# Claude Code (personal skills)
git clone https://github.com/egenini/question-map ~/.claude/skills/question-map
```

Other agents that support Agent Skills read the same folder structure; clone it where they load skills from. It needs Python 3.8 or later, standard library only.

## Use

Talk to the agent; it uses the skill when the conversation calls for it:

- *"Let's open a question about how we version the public API."*
- *"This raises another question — open it separately."*
- *"Where were we?"* / *"¿Seguimos?"*
- *"What's left?"*
- *"I accept that decision."*

The script also works by hand, from the project root:

```
python <skill folder>/scripts/question_map.py --lang en new "How do we version the public API?" --role Architecture
python <skill folder>/scripts/question_map.py overview
python <skill folder>/scripts/question_map.py context C-001
python <skill folder>/scripts/question_map.py map
python <skill folder>/scripts/question_map.py check --all
```

## Files

Each question is `questions/C-NNN-title.md`: a YAML header (`id`, `question`, `status`, `role`, `arises-from`, `depends-on`) and the sections Context, Current state, Positions, Decision, Log and Pending. A complete example is in [`references/example.md`](references/example.md). Headings and generated text exist in English and Spanish; the first `new` of a project takes `--lang en` or `--lang es`, and later runs detect it. The content of each question is written in the language of the conversation.

## Design

- **Rules apart from storage.** `question_model.py` holds the rules; `file_store.py` reads and writes the files. Another support (a modeling tool, a database) gets its own store with the same methods.
- **Safe concurrent sessions.** The file store takes a short lock to assign ids, so two sessions never create the same question id.
- **Status flow.** `open` → `waiting` → `proposed` → `decided` or `discarded`. Only a person sets `decided`; the agent's instructions say so, and an agent harness with hooks can enforce it.

The question structure is based on IBIS (Kunz and Rittel, 1970): issues, positions and arguments.

## License

- Scripts (`scripts/`): [MIT](LICENSE).
- Text (`SKILL.md`, `references/`, this README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt).

question-map is also part of [Knowledge Assembly](https://github.com/egenini/knowledge-assembly), a framework of artifacts for people and agents, but it does not depend on it.
