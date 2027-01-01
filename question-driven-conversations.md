# Question-driven conversations

This document explains how people and agents work with questions in their conversations: how a topic is opened, how it is put on hold to attend to another, how it is resumed in another session and how the pending items of a conversation are told apart from the tasks of a session. The artifact that supports it is the [Question](artifacts/Question.md); the skill that applies it is question-map, whose source is in [`skills/question-map/`](skills/question-map/SKILL.md).

---

## 1. What it is for

A working conversation changes topic: one question leads to another, and the second to a third. Without a record, each change of topic leaves the previous question half resolved and fills the conversation with context that is no longer useful. Returning to a topic requires rereading the whole conversation or remembering where it was left.

Questions solve both problems. Each topic is recorded as a question, with the exact point where it was left. The conversation can move to another topic without losing what was decided, and a new session resumes any topic by loading only its record and the decisions it depends on, without the conversation that produced them.

## 2. The question, unit of work

A question is a topic phrased as a question that a decision can answer. It has a context (why it arose), a current state (where it was left and what is missing), the positions considered with their arguments, the decision when there is one and a dated log of what happened. Its full structure is in the sheet of the [Question](artifacts/Question.md).

Questions form a graph with two relations:

- **Arises from:** the question was born while another one was being worked on.
- **Depends on:** the question needs the decision of another one to move forward.

Each question goes through these states:

| State | Meaning |
|---|---|
| Open | It is being worked on or can be worked on. |
| Waiting | It needs the decision of another question, or something external, before it moves forward. |
| Proposed | It has a written decision that waits for a person's acceptance. |
| Decided | A person accepted the decision. |
| Discarded | It was set aside, with the reason in the log. |

The graph is based on IBIS (*Issue-Based Information System*, Kunz and Rittel, 1970): the question is the *issue*, the positions are the possible answers and the decision is the chosen position.

## 3. A conversation with questions

### Opening a topic

A topic is recorded as a question when it will take more than a couple of exchanges or when it can stay open at the end of the session. A brief clarification that raises no new question is not recorded.

### Branching

When the conversation moves to a question different from the current one, the agent points it out in one line ("This raises another question: …? Shall I open it separately?") and opens the new question when the person accepts. The person can also ask for it directly.

Branching does not close the originating question. Before moving to the new topic, the agent rewrites the current state of the originating question with the point where it was left and what it still needs. If the originating question needs the decision of the new one, it moves to waiting and declares the dependency; otherwise it stays open.

### Resuming

To resume, it is enough to say so in one's own words: "¿dónde nos quedamos?", "¿seguimos?" or "volvamos a lo de…". Nobody has to remember identifiers: the agent names each question by its question text.

- Faced with a general question, the agent proposes the last question worked on. In the same message it mentions the questions that became ready to resume, because their dependencies were closed, and the decisions waiting for acceptance.
- Faced with a named topic, the agent looks for the active question that best matches it. If two match, it asks which one, quoting their texts.

When resuming, the agent loads the question, the path up to the root question and the decisions it depends on, and summarizes in two or three lines where it was left and what comes next.

### Proposing and accepting

When the topic reaches an answer, the agent records the positions considered, writes the decision as one affirmative sentence, with its reason and who can change it, and leaves the question in the proposed state. The person accepts it, adjusts it or discards it. Once it is accepted, the questions that were waiting for that decision become ready to resume.

When the decision belongs to another artifact, such as a requirement, an ArchitectureDecision or the sheet of an artifact, it is integrated there and the question references it. An accepted decision is kept: changing it is a new question that names the previous one among the decisions it replaces, and whoever reads the previous decision is told so.

### Closing a session

Before finishing, the agent rewrites the current state of each question it touched, so that whoever resumes knows what to do without reading the conversation, and regenerates the map.

### Starting clean

A long conversation accumulates context that is no longer needed. When a question is well recorded, it is better to continue in a new session: "¿dónde nos quedamos?" or naming the topic is enough to resume it.

## 4. Who decides

The agent exercises the role that corresponds to the topic and leaves each decision in the proposed state. Only a person moves it to decided, by accepting it explicitly. This is the framework's authority rule (section 5 of [Knowledge Assembly](knowledge-assembly.md)): the agent proposes and a person decides.

When a single role owns the topic, the question records it in its `role` field. Whoever resumes it takes the point of view of that role, with the role's skill if it exists, and a person with authority over that role accepts the decision. `overview --role` shows what is pending for a role.

A Claude Code hook (`hooks/authority_guard.py`) enforces the rule. When the session's agent moves a question to decided after the person accepted it, Claude Code asks the person to confirm that change. When a subagent attempts it, the change is denied: the subagent returns its proposal, and the person accepts it in the conversation.

## 5. Conversation pending items and session tasks

What is pending has two origins, and each answer says which one the items it lists come from:

| Category | What it is | Where it lives | How long it lasts |
|---|---|---|---|
| Conversation pending items | The active questions and the tasks each question needs to be closed | In the questions | Across sessions |
| Session tasks | The ongoing work of an agent or a session: editing a file, running a test, developing a feature | In the session | As long as the session |

- Faced with a general question about what is pending ("¿qué falta?"), the answer has two labeled parts: the conversation pending items and the rest of the work.
- Faced with a question about one category ("¿qué falta desarrollar?"), the answer goes straight to that category and also lists the active questions, pointing out the ones that can affect that work: a development can depend on a decision that a conversation has not made yet.
- A decided question can keep pending tasks, such as integrating its decision into an artifact. The "¿dónde nos quedamos?" summary shows the pending tasks of every question, active or closed, so that they stay visible.
- Each item of the answer says what it is: a question with its status, or a pending task with the question it belongs to.
- When the project keeps its tasks in a task tool (such as the task-map skill), each pending item of a question is the id of its task, whose trigger is the question; the status of the task lives in the task tool, which also gives the rest of the pending work.
- Everything left open has exactly one place: a question, a pending task, or discarded with its reason. A finding or an observation does not stay only in the discussion of a question, in its log or in the conversation.
- When a block of work ends, before a commit or the end of a session, the agent reviews what is pending, rewrites the current state of the questions it touched and checks that everything open has its place; only then does it say that nothing remains.
- A pending item that needs a conversation to be resolved is a question, not a task: it is opened as a question that arises from the one that had it, and it leaves that question's pending items.

## 6. Several projects

Each project has its own `questions/` folder, and each session opens in the directory of the project being worked on. The questions of one project do not depend on those of another.

Relations between projects exist, but they are between concrete elements, not between projects or between questions, and each one is recorded in the project where the element is:

- An element that one project copies from another, such as an error catalog, is declared as a [SharedResource](artifacts/SharedResource.md) of the producer, and Architecture records the consumer in the [ConsumerRegistry](artifacts/ConsumerRegistry.md). When the original changes, the impact analysis finds the copy.
- A question that takes a decision of another project as a precedent cites it in its context.

## 7. The tool

The question-map skill applies this mechanism. The agent uses it when the conversation changes topic, when the person wants to resume, when they ask what is pending and when a decision is proposed or accepted. Its operations are open, branch, resume, answer what is pending, propose, accept or discard, and show the map.

The skill relies on a script, `question_map.py`, which the agent runs from the project root:

| Command | What it does |
|---|---|
| `new` | Creates a question, with its origin relation and its dependencies, and updates the map. |
| `overview` | Lists the active questions from the most recent to the oldest, the ones ready to resume, the decisions waiting for acceptance and the pending items of the closed questions. |
| `find` | Finds the decisions, accepted or proposed, that affect a change, by words or by folder, before making it. |
| `context` | Gathers what is needed to resume a question: the question, the path up to the root and the decisions it depends on. |
| `map` | Regenerates the question map. |
| `check` | Validates the graph: identifiers, relations, cycles and the blocks each state requires. |

Each question is a Markdown file with a YAML header in `questions/`. The map, `questions/MAP.md`, is a derived medium: a Mermaid diagram of the graph and a table with all the questions. The script keeps its rules separate from the reading of the files, so the questions can move to another medium (a model, a database) by adding an adapter.

## 8. A sample walkthrough

A working session on the framework itself shows the complete mechanism:

1. **Resume.** The person asks "¿dónde nos quedamos?". The agent proposes the last question worked on: how questions of different projects relate. The question was open, waiting for real cases.
2. **Branch.** The person raises traceability between systems. The agent opens a new question on how impact is analyzed across projects, and the question on different projects moves to waiting for that decision.
3. **Propose and accept.** The conversation reaches a decision on impact analysis: follow the code up to the interface and query a central registry of consumers. The person accepts it with an adjustment, and the question on different projects becomes ready to resume.
4. **Turn a pending item into a question.** The decision leaves as a pending item defining how an integration without a contract is declared. Since it needs a conversation, it is opened as a question of its own, which ends in the SharedResource artifact.
5. **Separate pending items from tasks.** In the middle of the work, the person notes that the pending items of a conversation and the tasks of a session are asked about in the same way but are different. A question is opened, how to answer for each one is decided and the skill incorporates the rule.
6. **Keep branching.** From the SharedResource arises the question of the consumer registry, and from that one, the question of making the skills independent of the medium of the artifacts. Each one is decided, integrated into its artifact or into the skill, and stays recorded.

At the end of the session, each question says where it was left, and the ones still open wait for the mechanism to be tested in other projects.

## References

- Werner Kunz and Horst W. J. Rittel, *Issues as Elements of Information Systems*, University of California, Berkeley, 1970.
- Jeff Conklin, *Dialogue Mapping: Building Shared Understanding of Wicked Problems*, Wiley, 2006.
