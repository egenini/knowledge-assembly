# Question

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Record |
| **Composition** | Simple |
| **Need** | Know what happened, to resume the work where it was left |
| **Recipients** | Person and agent |
| **Providing role** | Any role, about its own topic |
| **Requiring roles** | The role that resumes it and the roles whose questions depend on its decision |
| **Predominant text type** | Narrative |
| **Predominant text function** | Informative |
| **Obligation** | Conditional: a topic stays open at the end of a work session, gives rise to another or depends on another |
| **Scope** | Work unit |
| **Life cycle** | By states: open, waiting, proposed, decided, discarded. When it is decided, its decision is integrated into the corresponding artifact, such as an ArchitectureDecision or a requirement, and the question keeps its log |
| **Medium** | Markdown with a YAML header, one file per question in the `questions/` folder of the project. Projects nest: each one has its `questions/` folder and its key. The question map is a derived medium, in Mermaid |
| **Structure** | Defined by the sheet |
| **Origin** | Written. The map is generated from the questions |

## Description

The Question records a topic of work as an open question: why it arose, in which state it was left, which positions were considered and, when it is resolved, what was decided. Questions form a graph: a question arises from another and depends on the decision of others. The graph lets a topic wait without closing it, lets the work move to another topic, and lets the topic be resumed later by loading only its record and the decisions it depends on, without the conversation that produced them.

How to work with questions in a conversation (open, branch, resume, decide and tell pending items apart) is explained in [Question-driven conversations](../question-driven-conversations.md).

The Question corresponds to the *issue* of IBIS (*Issue-Based Information System*, Kunz and Rittel, 1970): its positions and its arguments are recorded in the Positions block, and the chosen position in the Decision block.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | The stable identifier (C-NNN) and the question the topic raises. | Descriptive | Informative | Statement in the form of a question | Mandatory |
| **Status** | Open, waiting, proposed, decided or discarded. | Descriptive | Declarative | Value from a closed list | Mandatory |
| **Role** | The role that owns the topic, whose authority accepts the decision. | Descriptive | Declarative | Statement | Conditional: a single role owns the topic |
| **Relations** | The question it arises from and the questions whose decision it depends on. | Descriptive | Informative | List of identifiers | Conditional: the question arises from another or depends on others |
| **Context** | Why the question arose and what originated it. | Argumentative | Informative | Context/Explanation | Mandatory |
| **Current state** | Where the work was left, what is missing and what it waits for from other questions or, by its id, from a task or an artifact. It is rewritten in each session and when a block of work ends. | Descriptive | Informative | Brief statement | Mandatory while the question is open or waiting |
| **Positions** | The possible answers, with their arguments for and against. | Descriptive | Informative | Comparison table or list of positions with their arguments | Conditional: there is more than one viable answer |
| **Decision** | The chosen answer, its reason, who can change it and, when applicable, the folders it applies to, what would make it be reconsidered and the reference to the artifact into which it is integrated. | Descriptive | Declarative | Statement, and labeled lines: Reason, Can be changed by, Applies to, Reconsider if | Conditional: the question is proposed or decided |
| **Replaces** | The decisions of other questions that this one replaces, in whole or in part, or may replace while it is not decided. | Descriptive | Declarative | List: the identifier of each question and what is replaced of it | Conditional: the answer changes a decision already accepted |
| **Log** | What happened in the question: openings, questions that arise, progress, proposals and acceptances. | Narrative | Informative | Dated chronological entries | Mandatory |
| **Pending** | The tasks that remain to be done within the question, even after it is decided, such as integrating the decision into another artifact. When the project keeps tasks in a task tool, each item is the id of its task, whose trigger is the question. | Instructive | Appellative | List | Optional |
| **Expected effect** | What the decision is expected to improve: the signal that triggered it with its starting point, the change, the expected result as an observable condition, when it is reviewed (a date or an event) and, once reviewed, the result. | Descriptive | Declarative | List of labeled lines: Signal, Change, Expected, Review, Result | Conditional: the decision changes something whose effect must be checked, such as a sheet, a role or a skill of the framework |

## Correspondence with formats

| Block | Markdown with YAML header (section title in English / Spanish) |
|---|---|
| **Identification** | Fields `id` and `question` of the header; title `# C-NNN · question` |
| **Status** | Field `status`: `open`, `waiting`, `proposed`, `decided` or `discarded` |
| **Role** | Field `role` of the header, in free text |
| **Relations** | Fields `arises-from` and `depends-on`: `C-NNN` within the project, `path/C-NNN` for a question of another project (`product/C-003`) |
| **Context** | Section `## Context` / `## Contexto` |
| **Current state** | Section `## Current state` / `## Estado actual` |
| **Positions** | Section `## Positions` / `## Posiciones` |
| **Decision** | Section `## Decision` / `## Decisión`, with the lines `- Reason:` and `- Can be changed by:` and, optional, `- Applies to:` and `- Reconsider if:` (`Motivo`, `La puede cambiar`, `Se aplica a`, `Se reconsidera si`) |
| **Replaces** | Section `## Replaces` / `## Reemplaza`, with one line per question: `- C-NNN · what is replaced` |
| **Log** | Section `## Log` / `## Registro` |
| **Pending** | Section `## Pending` / `## Pendientes` |
| **Expected effect** | Section `## Expected effect` / `## Efecto esperado`, with the lines `- Signal:`, `- Change:`, `- Expected:`, `- Review:` and `- Result:` (`Señal`, `Cambio`, `Se espera`, `Se revisa`, `Resultado`) |

The names of the fields and of the states are in English; the section titles are written in English or in Spanish, according to the language of the project, and the tool reads both. The content of each block is written in the language of whoever works.

The question map (`questions/MAP.md`) is generated from the headers: each question is a node, the "arises from" relation is a solid arrow and the dependency is a dotted arrow.

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | The conversation between the roles | The question is understood on its own and admits a decision as its answer. |
| **Status** | The conversation; the approval of a person with authority over the topic | It takes a value from the list. Only a person moves the question to decided. |
| **Role** | The table of roles of the domain; the conversation | It names a single role from the table of roles of the domain; it stays empty when the topic has no owning role. |
| **Relations** | The other questions of the project and of the projects that contain it or that it contains | Each relation uses the identifier of an existing question, the dependencies form no cycles and each dependency belongs to the project or to one that contains it. |
| **Context** | The conversation; the question it arises from | Someone who did not take part in the conversation understands why the question had to be raised. |
| **Current state** | The conversation of the last session | Whoever resumes knows what to do next without reading the previous conversation. |
| **Positions** | The conversation between the roles | Each position is a viable answer and carries its arguments. |
| **Decision** | Positions block; conversation between the roles | It is an affirmative sentence that answers the question. The reason lets whoever did not take part in the conversation explain the choice. Who can change it is a person or a role; when it is not written, it is the role that owns the topic. |
| **Replaces** | The decisions already accepted; Decision block | Each line names an existing question of the project, of one that contains it or of one it contains, and says what part is replaced, or the whole decision. |
| **Log** | The conversation between the roles | Each entry carries its date and tells a fact. |
| **Pending** | Current state block; Decision block | Each pending item is a verifiable action that needs no conversation to be resolved. |
| **Expected effect** | The signal that triggered the question; Decision block; the observation after the change | The expected result is a condition someone can observe; Review is a date YYYY-MM-DD or a nameable event; Result stays empty until the review and then says whether it was met, with the date and what was observed. |

## Own rules

- One question per Question. A topic that raises a new question is a new Question, which arises from the one that raised it.
- Opening a question that arises from another does not close the originating question. If the originating question needs the decision of the new one, it moves to waiting and declares it in `depends-on`.
- The decision of a decided question is kept. A change of decision is a new question that names the previous one in its Replaces block. The question-map tool shows the notice next to the previous decision: under review, and still in force, while the new question is not decided; replaced, with the new decision, once it is. The previous question is not modified.
- Before changing something, the agent looks for the decisions that affect it, by words or by folder (`find`). When the change contradicts one, it tells the person and proposes a question that replaces it.
- When it asks for acceptance, the agent shows the question and its whole Decision block, with the reason, not only the question and its status.
- An agent leaves the decision in the proposed state; it moves to decided when a person with authority over the topic accepts it (section 5 of the framework).
- The `role` field names the role that owns the topic, taken from the table of roles of the domain. Whoever resumes the question takes the point of view of that role with its skill (`<role>-role`) when it exists, and the contribution of another role is labeled in the Log with the name of that role. The field stays empty when the topic has no owning role, such as the questions about the framework itself.
- The question-map skill works outside the framework: the `role` field is free text and the script does not validate it. What belongs to the framework (the table of roles and the role skills) is in this sheet.
- When a question is resumed, its content, the path to the root, the decisions it depends on and the decisions of the projects that contain its own are loaded, without the conversation that produced them.
- Projects nest: a project is a folder with `questions/`, its parent is the nearest project upward and its identity is the path of keys from the top project (`product/module-x`). The decisions of a project hold for the projects it contains. A question depends only on questions of its project or of the projects that contain it.
- A question that passes to another project is not moved: a new question is opened in the destination, which arises from it, and the original is discarded with the destination in its Log.
- A decision with an Expected effect is checked at its Review: the question-map overview lists the decided questions whose effect has no result, and its check warns when the review date passed. An effect that was not met is a new signal: a new question arises from the decided one, which keeps its decision.
- A pending item that needs conversation to be resolved is a question: it is opened as a question that arises from the one that had it, and it leaves that question's Pending.
- An idea that was evaluated and rejected, and that someone could propose again, is a decided question: its decision says what is not done and why. When the idea comes up again, the agent says directly that it was rejected, when and why; the person may change their mind, and then a new question replaces it.
- Everything left open has exactly one place: a question if it needs a decision, a Pending item if it is work, or discarded with the reason in the Log. A finding or an observation does not stay only in Positions, in the Log or in the conversation.
- The Pending items of a question are conversation pending items and last across sessions; the tasks of a session or of an agent belong to that session. When answering about what is pending, each category is labeled by its origin, each item says whether it is a question (with its status) or a pending item (with its question), and the pending items of active and closed questions are both shown.

## Example

```markdown
---
id: C-012
question: How is the public API versioned?
status: waiting
arises-from: C-007
depends-on: [C-015]
created: 2026-12-02
---

# C-012 · How is the public API versioned?

## Context

When the resources of the API were defined (C-007), it turned out that two external customers will consume different versions during the migration.

## Current state

The version will go in the path or in a header. The choice waits for C-015: if authentication uses a gateway, the gateway can route by header.

## Positions

| Position | For | Against |
|---|---|---|
| Version in the path (/v2/...) | Visible, easy to test | Duplicates paths |
| Version in a header | Stable paths | Requires routing by header |

## Log

- 2026-12-02: The question is opened from C-007.
- 2026-12-03: Versioning by query parameter is discarded. The question waits for C-015.
```

## References

- Werner Kunz and Horst W. J. Rittel, *Issues as Elements of Information Systems*, University of California, Berkeley, 1970.
- Jeff Conklin, *Dialogue Mapping: Building Shared Understanding of Wicked Problems*, Wiley, 2006.
