# Knowledge Assembly

This framework classifies the communication artifacts that carry knowledge about a system. Its goal is to communicate, not to document: it succeeds when whoever receives an artifact, a person or an agent, acts correctly with it (section 1, Success of communication). *System* designates here, in a broad sense, what the artifacts are about: a software system, a process of an organization or a regulation. The application of the framework to software development is in [Software development artifacts](domains/software-development.md).

Artifacts address two kinds of recipient: **people** and **agents**. The framework classifies artifacts along four axes: their **purpose**, their **text type**, their **text function** and the **role** that originates them. Each artifact is made of **blocks**; each text type prescribes one or more **techniques**, and each artifact favors one or more **media**.

```mermaid
flowchart LR
    R[Recipient] --> P[Purpose] --> C[Text type] --> T[Technique] --> S[Medium]
```

The framework is an approximation and is evolving. The composite artifact that gathers all the others is the **knowledge assembly** of a system (section 2). The framework, Knowledge Assembly, describes it: which artifacts carry the knowledge of a system, what each one contains, who provides it and who receives it. It does not prescribe a series of steps.

---

## 1. Communication model

An artifact is an act of communication. The framework rests on Roman Jakobson's model of communication (*Linguistics and Poetics*, 1960), which distinguishes six elements. Each element has its counterpart in the framework:

| Jakobson's element | In the framework |
|---|---|
| **Addresser** | The role that originates the artifact (section 5). |
| **Addressee** | The person or agent that receives it (section 2). |
| **Message** | The content of the artifact, organized in blocks according to a text type (section 3). |
| **Code** | The technique each block is built with (section 3). |
| **Contact (channel)** | The medium of the artifact (section 6). |
| **Context** | The system the artifact is about. |

Jakobson associates a function of language with each element. Three of them correspond to Brinker's text functions that the framework uses (section 4): the referential with the informative, the conative with the appellative and the phatic with the contact function.

### Success of communication

The goal of the framework is to communicate, not to document. Documenting is verified by the existence of the artifacts; communicating, by what the recipient does with them. Communication succeeds when the recipient, a person or an agent, acts correctly with what it receives, without asking for what should have been written and without guessing. An artifact that exists is necessary and not enough, and an artifact that no recipient needs to act is a defect (Sufficiency, section 6).

Success is verified at three moments, each with its mechanism:

| Moment | Question | How it is verified |
|---|---|---|
| **It finds** | Does the recipient reach what it needs, and only that? | The context an element needs, assembled from the references between artifacts (section 7), and the ArtifactCatalog, which says what exists and what is current. |
| **It can act** | With the artifact and its context, can each recipient do its work? | The recipient check, before the artifact is accepted (section 6). |
| **It acted correctly** | In use, did the recipient act without being corrected, without asking and without guessing? | The absence of the improvement signals of communication failure (section 5): the person corrects the agent, the agent asks what should be written, it does not find what it needs. A change made to improve this states its expected effect and is checked later. |

The framework calls what it produces a **communication artifact**, or artifact for short. A document is one of the forms an artifact can take, as are a formal specification, a model, a diagram or a video: the form is its medium (section 6).

---

## 2. Recipient and purpose

The purpose of an artifact arises from the need of whoever receives it. Recipients are of two kinds:

- **Person:** learns over time, goes through the material to find their way and remembers what they read.
- **Agent:** works with a limited context that is loaded according to the task, starts each session from what it reads and takes from each artifact what it needs to act.

The classification by purpose starts from the Divio system ([documentation.divio.com/structure](https://documentation.divio.com/structure/)), which today continues as [Diátaxis](https://diataxis.fr/) (Daniele Procida), and which distinguishes four needs of a person: learn, accomplish a task, look up and understand. Considering the agent as a recipient adds the need to know what happened; in addition, learning includes the Example and looking up includes the ArtifactCatalog. The agent also needs to know the limits and to verify the result, which the framework treats as properties that cut across all artifact types. These additions correspond to kinds of context for agents that Google's paper *The New SDLC With Vibe Coding* (Osmani, Saboo and Kartakis, 2026) identifies: knowledge, examples, memory and guardrails.

The knowledge assembly of a system is the root composite artifact (section 3): it gathers the artifacts about a system, of the types that cover each need. Its purpose is to communicate among the roles, and to each recipient, what that recipient needs to act.

The Specification and the Reference relate in two ways. The Specification gathers the References that set what the system must be and do, such as the requirements and the models. The ArtifactCatalog and the Glossary are lookup References that are part of the knowledge assembly outside the Specification.

```mermaid
classDiagram
    direction TB
    class CompositeArtifact
    class KnowledgeAssembly
    class Recipient
    class Person
    class Agent
    class Tutorial
    class HowToGuide
    class Reference
    class Explanation
    class Specification
    class ArtifactCatalog
    class Glossary
    class Example
    class Record

    Person --|> Recipient
    Agent --|> Recipient
    KnowledgeAssembly --|> CompositeArtifact
    Specification --|> CompositeArtifact
    KnowledgeAssembly --> "1..*" Recipient : addresses
    KnowledgeAssembly o-- Tutorial
    KnowledgeAssembly o-- HowToGuide
    KnowledgeAssembly o-- Reference
    KnowledgeAssembly o-- Explanation
    KnowledgeAssembly o-- Example
    KnowledgeAssembly o-- Record
    KnowledgeAssembly o-- Specification
    Tutorial --|> HowToGuide
    Specification o-- "1..*" Reference
    ArtifactCatalog --|> Reference
    note for Specification "Gathers the References that set what the system must be and do"
    note for Reference "Specification References, inside the Specification; lookup References, such as the ArtifactCatalog and the Glossary"
    Glossary --|> Reference
```

### Needs by recipient

| Need | Artifact | Person | Agent |
|---|---|:---:|:---:|
| Learn | Tutorial | ✓ | ¹ |
| Learn | Example | ✓ | ✓ |
| Accomplish a task | HowToGuide | ✓ | ✓ |
| Look up | Reference, Specification², ArtifactCatalog, Glossary | ✓ | ✓ |
| Understand | Explanation | ✓ | ✓ |
| Know what happened | Record | ✓ | ✓ |

¹ The agent uses the examples of the tutorial; its training progression answers a need of people.

² Looking up the Specification is looking up, as a whole, the References that set what the system must be and do.

To learn, the Tutorial trains a person progressively and the Example teaches with a solved case. An agent learns from the example within its context (*in-context learning*) during the session in which it receives it. The Tutorial answers a need specific to people: to train progressively and to retain what they learned. An agent can read it, and what it uses from it are the solved cases it contains, that is, its examples.

For the agent, the Reference and the Explanation weigh more than for a person: the reference gives it the knowledge of the system that it does not bring with it, and the explanation gives it the why it needs to decide in the face of an ambiguity. The ArtifactCatalog, the Example and the Record are essential to it; for a person they are a support.

### Cross-cutting properties

Two needs of the agent cut across all artifact types and are met with elements of the framework:

- **Know the limits.** The limits arise from the text function of the blocks (section 4) and from the authority of the role that originates them (section 5): an appellative, binding or declarative block sets what the agent respects, and the role indicates who can change it. Blocks with this function appear in artifacts of any type.
- **Verify the result.** Each task comes with criteria that allow checking its result: a verification block in the HowToGuide and, in each domain, the verification artifacts that apply.

### Artifact types by purpose

| Artifact | Need | Description |
|---|---|---|
| **Tutorial** | Learn | It is summed up as "learning by doing". It guides the reader through the first steps so that they have a positive experience and acquire basic knowledge. It is introductory and is oriented to what is defined as what a beginner must know. It is written so that the reader does while learning. Example: create a web project in a given language with a "hello world" and then add what must be known, such as persistence. The concepts (persistence, MVC) are covered in an Explanation. The tutorial is a kind of how-to guide. |
| **HowToGuide** | Accomplish a task | It answers "how can I…?". It is oriented to solving a real problem or question and contains the steps needed to do it. Examples: enable SSL on a system, create an image with Docker. |
| **Reference** | Look up | It describes what "makes" the system: the most relevant parts and, when it applies, the correct use of some element (for example, the commands it provides). It contains what is needed to be able to work on the system. |
| **Specification** | Look up | Composite artifact (section 3) that gathers the References that set what the system must be and do, such as the requirements and the models. It can have its own blocks, such as an introduction and the scope. |
| **Explanation** | Understand | It clarifies and illuminates a topic and broadens its coverage. It analyzes from multiple perspectives: it can explain why we do things today the way we do them or describe bad ways of doing them. It deepens and enriches knowledge. Example: why a RESTful service uses the HTTP methods. |
| **ArtifactCatalog** | Look up | It is a kind of Reference whose topic is the artifacts themselves. It lists the existing artifacts with their content and the task for which it is worth reading each one. It allows loading only what is needed for each task. Antecedents: AGENTS.md ([agents.md](https://agents.md/)), llms.txt ([llmstxt.org](https://llmstxt.org/)) and the progressive loading of agent skills. |
| **Glossary** | Look up | It is a kind of Reference in which the Expository text type predominates. It contains the definitions of words from different contexts (business, technology, etc.). A domain model is also a glossary. It includes the **Practical usage glossary**, which approaches the language from its use, independently of the prescriptive norm (for example, the RAE). |
| **Example** | Learn | Solved case that shows how something is done correctly in the system. It serves as a model to imitate. It is the only type without a usual text type of its own: it takes that of the artifact it exemplifies. |
| **Record** | Know what happened | It tells in order what was done, what was decided and in which state the work was left. It serves to trace when, why and who changed something; to understand how the current state was reached; to learn from what happened; to verify the path of a piece of work in addition to its result, and to resume the work from where it was left. |

---

## 3. Text type, blocks and techniques

The text type is the way of organizing the elements of a text, understood in a broad sense as a set of symbols. The five text types correspond to Egon Werlich's text typology (*Typologie der Texte*, 1975): narration, description, exposition, argumentation and instruction. Each text type prescribes one or more techniques.

### Blocks

An artifact is made of **blocks**. Each block has its own text type, its text function and its technique. An operations guide, for example, combines a procedure (Instructive, in step-by-step text), an escalation process (Narrative, in BPMN), a table to decide whom to escalate to (Descriptive, in DMN) and an example. The notion of block comes from Information Mapping (Horn), where each block has an information type; DITA applies the same idea with its typed topics.

Diátaxis warns against mixing types within the same document, which in the framework is the same artifact. The framework applies that discipline to each block: a block has a single text type and a single function. The artifact combines blocks of different types, and its type by purpose expresses the main need it covers.

The text type and the function of an artifact are the predominant ones among its blocks. Each artifact type by purpose has a usual predominant text type, and a concrete artifact can have another: a sequence model is a kind of Reference, whose usual text type is Descriptive, and the Narrative predominates in it because it tells interactions ordered in time.

By their composition, artifacts are of two kinds:

- **Simple artifact:** it is made of blocks.
- **Composite artifact:** it gathers other artifacts and can have its own blocks. Its attributes (section 6) refer to the whole. The knowledge assembly and the Specification are composite artifacts.

```mermaid
classDiagram
    direction LR
    class Artifact
    class SimpleArtifact
    class CompositeArtifact
    class Block
    class TextType
    class TextFunction
    class Technique
    SimpleArtifact --|> Artifact
    CompositeArtifact --|> Artifact
    SimpleArtifact o-- "1..*" Block
    CompositeArtifact o-- "1..*" Artifact
    CompositeArtifact o-- "0..*" Block
    Block --> TextType : is organized by
    Block --> TextFunction : fulfills
    Block --> Technique : is built with
```

### Text types

```mermaid
classDiagram
    direction TB
    class TextType
    class Narrative
    class Descriptive
    class Expository
    class Argumentative
    class Instructive
    class Technique

    Narrative --|> TextType
    Descriptive --|> TextType
    Expository --|> TextType
    Argumentative --|> TextType
    Instructive --|> TextType
    TextType --> "1..*" Technique : prescribes

    class Reference
    class Explanation
    class HowToGuide
    class Glossary
    class Record
    Reference --|> Descriptive
    Record --|> Narrative
    Explanation --|> Argumentative
    HowToGuide --|> Instructive
    Glossary --|> Expository
```

| Text type | Description | Usual text type of | Techniques |
|---|---|---|---|
| **Narrative** | Ordered events. It includes the description of processes. | Record | BPMN, activity diagram, sequence diagram, dated chronological entries, timeline |
| **Descriptive** | It presents the characteristics of an entity (object, person, animal, etc.) or of a place. Examples: exhibition or auction catalogs, anatomy manual. | Reference, ArtifactCatalog | DMN decision table |
| **Expository** | It informs objectively about a topic, without the writer's point of view prevailing. Examples: popular science articles, school textbooks. | Glossary | Definition by genus and difference, glossary, domain model, concept map |
| **Argumentative** | It sets out a series of reasons to justify an idea and to convince of a point of view. Examples: opinion columns, essays. | Explanation | Context/Explanation |
| **Instructive** | It details in order the steps to carry out an activity. It includes procedures. Example: cooking recipes. | HowToGuide, Tutorial | TitleText, step-by-step text, activity diagram, BPMN |

### Process and procedure

The Narrative and the Instructive differ as process and procedure do. According to ISO 9000:2015, a **process** is a set of interrelated or interacting activities that use inputs to deliver an intended result, and a **procedure** is the specified way to carry out an activity or a process. Horn makes the same distinction from the reader's side: the process answers "how does it work?" and the procedure answers "how do I do it?".

The process tells what happens and is organized as Narrative; the procedure indicates how someone must carry it out and is organized as Instructive. The same process can have several procedures, one per activity or per actor. That is why BPMN and the activity diagram are techniques of both text types.

### Complexity and technique

The complexity of the content decides the technique:

- **Simple instructive** (linear sequence of steps): step-by-step text is suitable.
- **Complex instructive** (conditions, loops, parallel steps or several actors): the technique is an activity diagram or BPMN. Text is discouraged: it is often the first choice for convenience and, with this structure, it is very hard to understand.
- **Decision logic with few conditions:** text is suitable. **With several combined conditions:** the technique is a DMN decision table.

### Techniques

| Technique | Text type | Description |
|---|---|---|
| **TitleText** | Instructive | The title expresses a question or a short description of the action that the content describes. After the content, an example of how to use or implement what the title indicates can be shown: a text, an image with a caption or a video, always without a series of steps. It also applies to BPMN diagrams. |
| **Step-by-step text** | Instructive | Numbered sequence of steps in text. |
| **Activity diagram** | Instructive, Narrative | Activity diagram of [UML](https://www.omg.org/spec/UML/) (OMG). It represents a procedure or a process. |
| **BPMN** | Instructive, Narrative | Process diagram according to [BPMN 2.0](https://www.omg.org/spec/BPMN/) (OMG). It represents a process, with the flow between actors or systems, or a procedure, with what whoever carries it out must do. |
| **Sequence diagram** | Narrative | Sequence diagram of [UML](https://www.omg.org/spec/UML/) (OMG). It represents interactions ordered in time. |
| **Dated chronological entries** | Narrative | Account of what happened in entries ordered by date. It is the technique of the Record. |
| **Timeline** | Narrative | Graphic representation of events on a time axis. |
| **Context/Explanation** | Argumentative | It sets out a context that serves to understand the why of the explanation. |
| **Definition by genus and difference** | Expository | It defines a term by the class it belongs to and the feature that distinguishes it within that class: "X is a Y that is distinguished by Z". It comes from Aristotle (*Topics*). |
| **Glossary** | Expository | List of terms with their definitions. It is the technique of the Glossary. |
| **Domain model** | Expository | Class diagram of [UML](https://www.omg.org/spec/UML/) (OMG) with the concepts of a domain and their relations. It is also a form of glossary. |
| **Concept map** | Expository | Network of concepts joined by labeled relations, according to Joseph D. Novak. |
| **DMN decision table** | Descriptive | Table that assigns a result to each combination of conditions, according to [DMN](https://www.omg.org/spec/DMN/) (OMG). A BPMN process can invoke it from a business rule task. |

---

## 4. Text function

The text function indicates what a block does with whoever receives it. It follows Klaus Brinker's typology of text functions (*Linguistische Textanalyse*, 1985), which distinguishes five functions: informative, appellative, binding, contact and declarative.

The text type and the text function are independent: the text type defines how the block is organized and the function defines what effect it seeks in whoever receives it. The same descriptive statement, such as "the system is stateless", fulfills an appellative function when it expresses a principle that must be respected.

```mermaid
classDiagram
    direction TB
    class Block
    class TextFunction
    class Informative
    class Appellative
    class Binding
    class Contact
    class Declarative

    Block --> TextFunction : fulfills
    Informative --|> TextFunction
    Appellative --|> TextFunction
    Binding --|> TextFunction
    Contact --|> TextFunction
    Declarative --|> TextFunction
```

The function tells whoever receives the artifact, a person or an agent, how to treat its content.

| Function | What the block does | How its content is treated | Examples |
|---|---|---|---|
| **Informative** | It conveys knowledge about something. | As the current state of what it describes. It changes when what it describes changes. | Reference, Glossary, Explanation. |
| **Appellative** | It seeks that whoever receives it acts in a certain way. | As a rule or an instruction to follow. | HowToGuide, Tutorial, principles, good practices. |
| **Binding** | It commits whoever issues it to fulfill something. | As a verifiable commitment of the issuer. | A contract, a service level agreement, a specification. |
| **Contact** | It establishes or maintains the relation between whoever issues and whoever receives. | As context of the relation. | Welcome in an onboarding guide, thanks to those who contributed, invitation to participate. |
| **Declarative** | It creates the reality it states. | As something established, which changes only through another declaration of the role that has authority over it. | A recorded decision, an approved requirement, an approved rule. |

---

## 5. Role

The role is the addresser of an artifact. Each role has its focus, that is, what it attends to, and authority over what it originates. Each role requires some artifacts and provides others. Each domain defines its own set of roles. Using the roles is optional (section 6, Obligation); what the subsection Agents that exercise a role sets, that the agent proposes and a person decides, holds also without them.

### Role and actor

The **actor** is the concrete participant: a person or an agent. The **role** is what the actor exercises. An actor can exercise several roles, and a role can be exercised by several actors. Roles act in the same conversation: each contribution is recognized by the role from which it is made, whatever the actor that makes it.

### Authority

The role gives authority to what it originates. A declarative block changes only through another declaration of the role that has authority over it. Together with the text function, authority tells whoever receives an artifact what it can take as a constraint and who can modify it.

When two roles declare incompatible contents, the role that has authority over both resolves. If neither has it, the question is escalated to whoever has it in the organization. The resolution is recorded as a new declaration.

### Agents that exercise a role

This framework proposes that, when an agent exercises a role, **the agent proposes and a person decides**. The agent contributes blocks of any text type and function from that role; the declarative blocks it proposes acquire authority when a person with authority over that role approves them. That person can explicitly delegate certain kinds of decisions to the agent, and the delegation is itself a declaration. Each organization can define another way of assigning authority to agents; this is the one the framework adopts.

### Improvement

Knowledge about a system is built iteratively and incrementally: work produces knowledge, and artifacts communicate it. That is why the artifacts, the roles and the framework itself evolve with use. What is missing is written now as a first version, and use corrects it.

Improvement happens at two levels:

- **Each role improves what it originates.** It is a process each role exercises, because it has authority over its artifacts.
- **The [Framework Management](roles/framework-management.md) role improves the framework:** its sheets, its roles, its skills and the application of the framework to each domain. It is a role of every domain that applies the framework. It keeps the framework generic: a project where it is applied contributes requirements, and its particularities stay in that project. It takes as reference the *Process Engineer* of RUP's *Environment* discipline, the life cycle model management process of ISO/IEC/IEEE 12207 and the continual improvement practice of ITIL 4.

Each signal reaches the role that resolves it:

| Signal | Reaches |
|---|---|
| The person corrects the agent because an artifact is missing, ambiguous or wrong. | The role that provides the artifact |
| The agent does not find what it needs, or asks the person something that should be written down. | The role that provides the artifact |
| Two artifacts contradict each other, or an artifact contradicts the system. | The roles that provide those artifacts |
| An automatic validation fails. | The role that provides the artifact |
| Another role reviews an artifact and finds a problem. | The role that provides the artifact |
| Something is decided that leaves other artifacts outdated. | The roles that provide those artifacts |
| The system changes and an artifact no longer describes it. | The role that provides the artifact |
| An IncidentAnalysis leaves actions on artifacts. | The roles that provide those artifacts |
| The same signal repeats across several artifacts or projects: the problem is in the sheet, the role or the skill. | Framework Management |
| Something produced fits no sheet: an artifact type is missing. | Framework Management |
| An agent saves in its private memory something that is a principle of the framework. | Framework Management |
| An external reference changes, such as a regulation or a standard. | Framework Management |
| The period of the periodic review elapses, for what no signal triggered. | Each role and Framework Management |

The signal is resolved with a direct fix, recorded in the life cycle of the artifact, when what is missing or wrong is evident and changes nothing that someone else uses. It is resolved with a Question when a choice between alternatives is needed or when the change affects other roles or other systems.

A signal that a role finds in an artifact another role provides, and that is not resolved in the moment, becomes a question or a task; in the projects that use signals, which are optional, it is recorded as a Signal (`signals/S-NNN-title.md`, sheet in `artifacts/Signal.md`), an issue addressed to the role that provides the artifact: its kind from the table above, the artifact and the block, what was observed, who found it and in which task. The role that finds it does not change the artifact of another role, and the task that needs it waits for it. The role that resolves it chooses a direct fix, a task of its own, a Question or a discard with its reason, and the resolution stays in the signal. Signals are kept after they are resolved: Framework Management counts the ones that repeat by kind, artifact type and role, and a repetition is the signal that the problem is in a sheet, a role or a skill. Each role consults its tasks and its signals when its work starts; notifications (a chat, a mail, the issue tool) can be added later as one more reader of the same signals. Tasks and signals are assigned to a role, with the name the domain gives it, and, when the organization assigns one, to a person; the project declares who exercises each role. The signal-log skill records, lists, counts and checks signals.

What is learned in a conversation is written in the corresponding artifact. Only that agent consults an agent's private memory; any actor receives the artifact.

### Intake of existing artifacts

A system usually has artifacts that were not made according to the framework: requirement documents, specifications, wiki pages, diagrams or guides. They are incorporated in four steps, with the same analysis of what exists that the ImplementationSpecification uses:

1. **Classification.** Each artifact is assigned to the framework type that corresponds to it. An artifact that mixes types is split by blocks among several types.
2. **Evaluation against the sheet.** Each block of the sheet ends up solved, solved in another format, missing or not current. Each part of the artifact is also classified: it enters a block of that sheet, it belongs to the sheet of another type, it is data about currency or authorship, or it belongs to the format. A part that someone needs in order to act and that fits none of these is a signal for Framework Management, so that nothing is lost in silence.
3. **Decision.** The artifact that complies is incorporated as is, with its identifier. The one that complies in another format stays where it is, with a correspondence in the ArtifactCatalog that says where each block is, or is migrated to the framework's medium when it is worth it. The one that complies in part is incorporated with its gaps listed. The one that fits no sheet is used as a source to draft the framework's artifacts and is a signal for Framework Management. The one that is not current stays as obsolete.
4. **Authority.** A person with authority over the role confirms the declarative content that was already approved outside the framework, and can do it in bulk.

Each intake is recorded in an IntakeReport (`docs/intake/INT-NN-scope.md`, sheet in `artifacts/IntakeReport.md`), a record with the scope reviewed, the evaluation of each block, the decision on each artifact with its reason and the confirmations, with who confirmed and when. The ArtifactCatalog records each incorporated artifact with its original source, with its version or date, and the report that brought it.

Each role incorporates the artifacts it provides. The artifact-intake skill carries out the process. This subsection comes from questions C-029 (`questions/C-029-como-se-incorporan-los-artefactos-que-existen-y-no.md`) and C-070 (`questions/C-070-que-afirma-el-marco-de-las-partes-de-un-artefacto.md`).

### Requests

Work starts in different ways: someone asks for a capability, a change or a correction, an idea or an article is evaluated, or something fails. By default its origin is written in the question or the task it opens. When requests arrive with files of different formats, such as a mail, a document, a spreadsheet, the recording of a meeting, a mockup or a regulation, and they have to be kept and traced, the project can use an optional artifact, the Request (`requests/REQ-NNN-title/`, sheet in `artifacts/Request.md`), that Analysis provides:

- **Arrival.** The person leaves the files in `requests/inbox/` or gives their paths to an agent. A script assigns the identifier, so nobody numbers by hand, and keeps the originals unedited, with their hash. Any format is accepted: an archive is extracted and each file follows its own format, and an original that should not be copied (too big, with data that must not be copied, or living in another system) is registered by reference, with its location and its hash.
- **Trigger.** What is in the inbox and every request in status received are pending. The trigger is in the files and not in a tool, so it works with any agent: the project's instructions for agents (AGENTS.md or equivalent) say to look at them at the start of a session, and the check of the requests reports them.
- **Transcription.** Each original that is not plain text gets a transcription next to it, with the hash of the original, the method and its fidelity: exact when a tool converted it, interpreted when a model or a person described or summarized it, unread when nobody could read it. What an agent interpreted is written down, so another agent without that capability reads the same text. A person reviews an interpreted transcription before a requirement cites it.
- **Analysis.** Each original is part of the request, an artifact of the system made outside the framework, which goes through the intake of existing artifacts, or an external source. The artifacts derived from the request cite it in their origin, and the request lists them in its outcome.

The request-intake skill carries out the process. This subsection comes from question C-061 (`questions/C-061-como-entra-al-marco-un-pedido-que-llega-con-archiv.md`).

### External sources

An external artifact has another owner: a policy of the organization, a regulation, an artifact of another system. The agent proposes treating it as external when it has another owner, even if it can be modified; the person decides. An external artifact is referenced and not incorporated:

- **Registration.** It appears in the External sources block of the ArtifactCatalog, with its identifier EXT-NN, its owner, its location, the hash of its content, the date it was consulted, its verification and the own artifacts that rely on it. Each own artifact cites by identifier the external sources it uses.
- **Use.** What it imposes is transcribed into own artifacts (a NonFunctionalRequirement, a DecisionLogic, a rule of the GoodPracticesGuide) with their origin, and what is verified is the own artifact; what it explains is cited from the blocks that rely on it. By default it is referenced; a fixed version is copied only if the source can disappear or its access is restricted, as a read-only copy with its origin.
- **Verification.** Before a source is used, the hash of its content is recalculated. A different hash means reviewing, not that the source is invalid: the roles whose artifacts rely on it are notified. If there is no access and it must be verified, the person is notified and provides the access or a copy, whose hash becomes the reference hash. The person can decide that a source does not need to be consulted again and accept it as valid; who decided it and when is recorded, and verification skips it.

The artifact-catalog skill maintains the block and its script calculates and compares the hashes. This subsection comes from question C-030 (`questions/C-030-como-se-tratan-los-artefactos-externos-que-el-sist.md`).

### Artifacts without a single originating role

Some artifact types do not have a single originating role. The Specification gathers what several roles provide. Any role produces the Explanation, the Tutorial and the Example on its own topic.

---

## 6. Attributes of each artifact

Each artifact has five attributes that indicate when it must exist, what it is associated with, how it evolves, whether whoever receives it can act on it and in which medium it is presented.

### Obligation

Each artifact belongs to one of three groups:

- **By default:** every project uses it, from the first change. They are few, because each artifact costs writing, reading and upkeep: the questions, with each decision and its reason; the tasks; and the cases that verify the result.
- **Conditional:** the change creates or updates it when it meets its condition.
- **Optional:** it belongs to a catalog, and a project adds it when a real problem asks for it: someone could not act, or something failed, for lack of it; or a person, a contract or a regulation asks for it. The problem is recorded in the task that adds the artifact.

The roles, the signals, the requests, the intake of existing artifacts (section 5) and the recipient check also belong to the catalog. Being optional does not remove anything: each sheet stays available, and a project that already uses an artifact keeps it up to date.

Inside an artifact, each block is mandatory, conditional or optional, as its sheet says.

**What a change produces.** A change creates or updates only what its scope asks for. Every change has a common floor: where it comes from (a question, a request, an idea under evaluation or a failure), written in its task; the decisions taken, with their reason; and its verification (at least one case, or the check that was done when it changes no behavior). Beyond the floor, the change creates or updates the conditional artifacts whose condition it meets, updates the artifacts the project already has and the change touches ([retrieval-and-composition.md](retrieval-and-composition.md), section 5), and adds an optional one only with the problem that asks for it. Whoever takes the change writes in the work unit each artifact beyond the floor, with whether it is created or updated and the reason, so that a person can review it. The application of the framework to each domain says which artifacts are in each group.

**Personal or sensitive data.** When a change collects, stores, shows or sends personal or sensitive data, the agent says so without being asked and proposes how to treat them, before doing it. A failure with these data cannot be undone, so this does not wait for the problem to appear.

- **Treatment.** The task records which data need not be asked for, who accesses them, how they are protected when stored and when sent, how long they are kept and how they are deleted. Real data do not go into tests, system logs or external services.
- **Regulation.** When a regulation requires something, or may require it, the agent says it in a separate and clear message: which data, which regulation, what it requires, what the change lacks to comply and who has to confirm it. It cites the source it consulted and separates what it checked from what it assumes. When it does not know in which country or sector the system is used, it asks.
- **Decision.** The person decides; the agent warns and does not prevent. When the person decides not to follow something of the warning, it is recorded with its reason.

The warning helps and has a limit: the agent may not recognize a datum or not know a regulation, and it does not replace whoever answers for compliance.

**Regulations of the system.** A regulation can shape the whole system, and not all of them depend on personal data. When a project starts, or when an existing one adopts the framework, the agent opens the question "Which regulations does this system have to consider?" and settles it with the person before the first change that depends on the answer.

- **Questions.** The agent asks for facts, not for regulations, in a single message: in which countries are those who use the system and whoever operates it; which sector it belongs to; which data of people it handles, and whether there are minors, health, payments or biometrics; whether it charges, invoices or keeps receipts; whether it decides something about people automatically; and whether a customer, a contract or a public body sets conditions. "I do not know" is a valid answer and is recorded.
- **Search.** With the answers it searches official sources and presents a short list: each regulation, why it would apply, what it requires of the system, the source with the date it was consulted, and whether it was checked or is an assumption.
- **Confirmation.** The person decides which ones are considered; the question records who has to confirm it when legal knowledge is needed, and the reason of each one left out. When none applies, that is recorded too.
- **Use.** Each accepted requirement becomes a task and, when it can be verified, a case. The warnings about personal or sensitive data start from this list.
- **Review.** When an answer changes, such as a new country, another kind of data or starting to charge, or when a regulation changes, a new question replaces the part that no longer holds. When a change needs the answer and the question does not exist, the agent asks at that moment.

The agent warns and does not prevent: a personal or trial project can settle it in one line. The list helps not to break a regulation for not knowing it; it does not guarantee compliance, because the search may miss a regulation or find an old version.

### Scope

- **Work unit:** the artifact describes a bounded part of the work, such as a feature or a change. It has a beginning and an end.
- **System:** the artifact describes the whole system and grows with each work unit.
- **Event:** the artifact records something that happened. It is added to a collection and keeps its content. It corresponds to what ISO/IEC/IEEE 15289 calls a record, as opposed to the information items that are kept up to date.

### Life cycle

- **Integrated:** the artifact of a work unit, when delivered, becomes part of the corresponding system artifact.
- **Accumulative:** the system artifact is updated with each delivery and always reflects the current state. It can have versions: each new version is prepared separately and ends in one of two ways. It **replaces** the current one: it keeps the identifier and, when delivered, becomes the current version, and the previous version becomes obsolete. Or it **coexists** with the current one: it becomes another artifact, with its own identifier and the relation evolves from toward the original, and both are current, each with its own life cycle. Two current versions never share an identifier, because whoever references the artifact must know which one it means. Cyrille Martraire covers this case in *Living Documentation* (2019).
- **By states:** the artifact of an event goes through states of its own. A change of content is expressed with a new artifact that replaces the previous one.

### Currency

An artifact is **current** when whoever receives it can act on it. Unlike the other attributes, which are defined for each artifact type, currency belongs to each concrete artifact and changes over time.

**States.** An artifact goes through these states:

- **Proposed:** it is being prepared or is awaiting approval.
- **Current:** it is the version in use.
- **Obsolete:** it remains available during a transition period, until its retirement date, and whoever depends on it must move to its replacement.
- **Retired:** its retirement date has passed.

A new version coexists with the current one while it is proposed. Each version indicates the version it comes from. A proposed version declares its state and lives apart from the current one: what is published, generated or given to a recipient to act is assembled only from current versions, and a proposed version is shown only labeled as such, for example to review it.

**Currency and branches.** When the artifacts live in a version control system with branches, current means what is integrated into the delivery branch that the project's branching strategy defines. Each evolution belongs to a work unit, and the work unit, not the artifact, records the branch where it lives: a new one, according to the strategy, when it has none, or the one it already has. Including an evolution in a branch created for another work unit changes what is delivered together: the role with authority over deliveries decides it, and the work unit that joins records the branch and the reason. Inside a work branch the new version stays proposed. A version that replaces becomes current when it is integrated into the delivery branch; one that coexists is another artifact in the same line of versions. The context to act in a work branch includes the proposed version as the target of the work, labeled as proposed, never as current. The maintenance branches of delivered versions of the system are not evolutions of an artifact: each one has its own set of current artifacts.

**Obsolescence data.** An obsolete artifact indicates:

- since when it is obsolete;
- its retirement date, until which it can still be used;
- its replacement, referenced by identifier and never by text, or the explicit statement that it has no replacement;
- a note that indicates what to do in the meantime. It is an appellative block addressed to whoever still depends on the artifact.

**Obsolescence of a part.** In an artifact that other systems consume, such as an API or a SharedResource, an element can become obsolete while the artifact stays current: an operation, a message, a field, a resource. The element carries the same obsolescence data, in the medium when the format allows it, and is removed only when its retirement date passes.

**Causes.** An artifact loses currency through:

| Cause | How it is expressed |
|---|---|
| **Replacement** by a new version or by another artifact | Obsolete, with its replacement |
| **Integration** into another artifact, such as the work unit that is integrated into the system artifact | Obsolete, with the artifact that integrated it as replacement |
| **Retirement** of everything it describes, such as an interface that is withdrawn | Obsolete, with retirement date; retired when it passes |
| **Expiration** of a term, such as an agreement or a temporary exception | Retirement date, known from the start; retired when it passes, without transition period |
| **Lack of recipient**: no recipient needs it to act | Obsolete, without replacement and with a note |

**Origins.** Obsolescence has two origins:

- **Declared:** the role that has authority over the artifact decides it. It is a declaration (section 4).
- **Detected:** it arises when the artifact is verified against its source and what it describes no longer appears in it. The artifact is marked with the detection date, stops being used to produce other artifacts and regains its currency if what it describes appears again.

**Review of what is related.** When an artifact or a part of it becomes obsolete, declared or detected, everything related to it is reviewed: what references it, transitively, and the consumers that use it (impact analysis, [retrieval-and-composition.md](retrieval-and-composition.md), section 5). Each related artifact moves to the replacement, is corrected, or keeps the reference stating that it reads it as history.

**Currency by need.** An obsolete or retired artifact loses currency for accomplishing a task, for looking up and for knowing the limits, and keeps it for understanding and for knowing what happened. A replaced decision still explains how the current situation was reached.

**Where it is expressed.** Currency is expressed in the artifact's own medium, with the mechanism that medium offers. When the medium offers no mechanism, the ArtifactCatalog expresses it. The ArtifactCatalog shows the currency of each artifact, so that an agent tells what it can use to act from what it can read as history.

**Consistency.** Currency information is verified automatically: retirement dates passed in artifacts still in use, obsolete artifacts without retirement date or without a declared replacement, replacements that no longer exist and dates with invalid format.

**Staleness.** An outdated artifact is an artifact whose content no longer matches the system. It is corrected; obsolescence is reserved for the cases in the table of causes. When a part of what an artifact describes is retired, such as a feature within a reference guide, the artifact becomes outdated and is corrected by removing that part; in an artifact that other systems consume, the part first goes through obsolescence. When everything it describes is retired, the artifact becomes obsolete. Staleness is detected with verification, which has three levels:

- **Automatic:** executable tests, contracts validated against the system, scripts.
- **By triggered review:** the artifact is reviewed when a work unit is delivered or upon a given change, among them that an artifact or a part it relates to becomes obsolete.
- **Without defined verification:** the artifact becomes optional, according to the principle of sufficiency.

Artifacts of event scope record something that happened and keep their content; staleness applies to those of work unit and system scope.

### Sufficiency

The framework follows a principle of **minimal sufficient artifacts**: an artifact exists when some recipient needs it to act, and it is maintained while it can be verified that its content matches the system. An artifact without defined verification becomes optional, and ceases to exist when no recipient needs it. An artifact that is not verified loses accuracy over time and misleads whoever reads it, above all an agent. Martraire (*Living Documentation*) sets out this criterion: the knowledge that is maintained is the knowledge that is verified, preferably automatically, against the system.

Obligation applies this principle: a conditional artifact exists when its condition is met, and an optional one when a real problem asked for it.

### Recipient check

The acceptance criteria of a sheet check each block on its own. The **recipient check** checks the whole artifact against the purpose that makes it exist: that each role that requires it can act on it.

- **When.** When an artifact with a life cycle by states moves to the state in which it is accepted, and in the triggered review of an accumulative artifact, in the projects that use the check, which is optional. The application of the framework to each domain says which artifact types take it.
- **Who.** For each requiring role of the sheet, an actor of that role who did not write the artifact. An agent receives only the artifact and the context its references give (section 7), so that it does not fill with the conversation what the artifact leaves unsaid.
- **What it answers.** What it would do with the artifact and what it lacks to do it, each lack with its block. A concrete plan, rather than a yes or a no, shows what the recipient understood.
- **Result.** Each lack is corrected by the providing role or becomes a question. The artifact records the date of the check and the roles that found no open lack. The check informs the acceptance and does not replace it: the person with authority sees the result and decides, and can accept with open lacks.
- **A person as recipient.** An agent approximates a person who reads the artifact for the first time. When the recipients are only people, a person takes the check, or the record says that it was not done.

A change to the artifact after the check leaves the check out of date; it is repeated before the next acceptance.

### Medium

Each artifact favors one or more media, according to its text type, its techniques and its recipients. For an agent, structured and machine-readable media are favored: formal specifications, models in interchange formats and executable scripts.

Each medium offers capabilities: being machine-readable, being validated, being executed, being navigated. A change of medium that keeps the purpose is legitimate when it keeps or extends the capabilities its recipients need, such as a complex instructive that moves from text to BPMN. A change that reduces them degrades the artifact, such as a machine-readable contract copied into a text document, which loses validation and verification against the system.

Each artifact has a **source medium**. The other media are **derived** from it: they are generated from the source, so that they do not become outdated separately. A copy in another medium is a frequent cause of staleness. When the recipient's need is different, another artifact type applies, such as an Explanation of an interface, which is an artifact different from the specification of that interface.

### Structure and format

Many media have a format with its own structure, defined by its author: an interface specification, a test collection of a tool, the description of a tool for agents. The same artifact type can have media with different formats, such as two interface testing tools that cover the same purpose.

The blocks of an artifact type are **logical blocks**: they express what the artifact contains, independently of the format. Each format represents them with its own elements. When the medium has a format with its own structure, the artifact keeps that structure, and the sheet of the artifact type sets the correspondence between its logical blocks and the elements of each format. That correspondence allows classifying, verifying and retrieving the blocks of any format.

### Generated artifacts

An artifact can be **drafted** or **generated** from a source by a tool, such as the skeleton of a component or the tests generated from an interface specification. A generated artifact is a medium derived from its source:

- The tool that generates it defines its structure.
- Its currency is that of its source: it is regenerated when the source changes.
- What is added by hand is kept in units separate from the generated ones, which extend them, so that regeneration preserves it. It is the *Generation Gap* pattern (John Vlissides, 1996).

---

## 7. Retrieval

Artifacts feed a retrieval base, which allows people and agents to obtain the content they need for each task. The framework contributes these principles to retrieval:

- **The block is the unit of retrieval.** Each block has a single text type and a single function, so that each indexed unit represents a single thing.
- **The framework's classifications are metadata.** Artifact type, text type, function, technique, originating role, need and currency allow filtering the search. A query to act retrieves current blocks; a query to understand or to know what happened also includes obsolete ones.
- **Each block carries its context.** The block is indexed with the identification of the artifact and of the system it belongs to.
- **Non-textual media are indexed from a derived medium.** A diagram or a decision table is indexed through a textual description generated from the source, and the result points to the source.
- **The framework's relations form a graph.** Replacement, composition, originating role and what each role requires and provides are traversed as relations, in addition to being searched by similarity.
- **The index inherits currency.** A change of state or a correction of an artifact is reflected in the index.
- **Retrieval composes artifacts.** From the block structure that each artifact type defines, retrieval assembles artifacts on request. An artifact composed this way is a medium derived from the blocks it gathers.

The development of these principles is in [Retrieval and composition of artifacts](retrieval-and-composition.md).

---

## Background

Each axis of the framework has recognized antecedents. The framework integrates them into a single chain, from the recipient to the medium.

| Antecedent | Related axis | Contribution |
|---|---|---|
| **Model of communication** (Roman Jakobson, 1960) | Communication model | Six elements of communication (addresser, addressee, message, code, contact and context), each with its function of language. |
| **Divio / Diátaxis** (Daniele Procida) | Purpose | Four artifact types according to the reader's need: learn, accomplish a task, look up and understand. |
| ***The New SDLC With Vibe Coding*** (Google, 2026) | Recipient and purpose | Six kinds of context for an agent: instructions, knowledge, memory, examples, tools and guardrails. |
| **AGENTS.md** and **llms.txt** | Recipient and purpose | Conventions to orient an agent about the content of a project or a site. |
| **Text typology** (Egon Werlich, 1975) | Text type | Five ways of organizing a text: narration, description, exposition, argumentation and instruction. |
| **Information Mapping** (Robert E. Horn, 1969) | Text type, block and technique | Seven information types (procedure, process, concept, principle, fact, structure and classification), each with its form of presentation, organized in blocks. It establishes that information types are presented separately. |
| **DITA** (OASIS) | Purpose, block, composition and medium | Typed topics (concept, task, reference), maps that gather them and specialization of types, based on Information Mapping, as a standard for technical content. Its topics are written in XML, a machine-readable medium. |
| **Text functions** (Klaus Brinker, 1985) | Text function | Five functions according to the effect of the text on whoever receives it: informative, appellative, binding, contact and declarative. |
| **ISO 9000:2015** | Text type | Definitions of process and procedure. |
| **ISO/IEC/IEEE 42010** | Recipient, artifact, block and technique | Vocabulary of architecture description: stakeholders, concerns, viewpoints, views, models and model kinds. Its structure corresponds to that of the framework. |
| **ISO/IEC/IEEE 15289** | Scope | Distinction between records and information items that are kept up to date. |
| **Retrieval-augmented generation** (Lewis et al., 2020) | Retrieval | A model generates its answer from the content retrieved from a knowledge base. |
| ***Living Documentation*** (Cyrille Martraire, 2019) | Life cycle | Practices to keep current the artifacts that evolve with the system. |

### Correspondence with ISO/IEC/IEEE 42010

| ISO/IEC/IEEE 42010 | In the framework |
|---|---|
| Stakeholder | Recipient |
| Concern | Recipient's need |
| Viewpoint | Artifact type by purpose, which sets the predominant text type and the usual techniques |
| View | Artifact |
| Model | Block |
| Model kind | Technique |

Just as a viewpoint prescribes the model kinds with which a view is built, an artifact type sets the predominant text type and the usual techniques with which its blocks are built. Each block can have another text type and another technique, according to its content. The terminology corresponds to the 2011 edition of the standard.

### Correspondence with DITA

| DITA | In the framework |
|---|---|
| Topic | Simple artifact |
| Topic elements (steps, sections) | Blocks |
| Map | Composite artifact |
| Specialization | Concrete type that specializes a general type, such as DecisionLogic with respect to Reference |
| Task | HowToGuide, with Instructive text type |
| Reference | Reference, with Descriptive text type |
| Concept | Expository blocks, which define and explain what something is; it also covers the Explanation when it argues |

### Correspondence with Information Mapping

| Text type | Horn's information types |
|---|---|
| Narrative | Process: series of events or stages that occurs over time and has a result. |
| Descriptive | Structure (something that has parts or boundaries) and Fact (statement taken as true). |
| Expository | Concept (group of things that share attributes) and Classification. |
| Argumentative | The framework incorporates it from Werlich; Horn's types cover the other four text types. |
| Instructive | Procedure: steps a person performs to complete a task. |

The correspondence is approximate: a Fact, for example, also appears in expository or argumentative blocks. Horn's Principle corresponds to the appellative function (section 4), which combines with any text type.

---

## References

- Roman Jakobson, "Linguistics and Poetics", in Thomas A. Sebeok (ed.), *Style in Language*, MIT Press, 1960.
- Divio, *The documentation system*: <https://documentation.divio.com/structure/>
- Daniele Procida, *Diátaxis*: <https://diataxis.fr/>
- Addy Osmani, Shubham Saboo and Sokratis Kartakis, *The New SDLC With Vibe Coding*, Google, 2026. Authors' summary: <https://addyosmani.com/blog/new-sdlc-vibe-coding/>
- *AGENTS.md*: <https://agents.md/>
- *llms.txt*: <https://llmstxt.org/>
- Egon Werlich, *Typologie der Texte*, 1975.
- Robert E. Horn, Elizabeth H. Nicol, Joel C. Kleinman et al., *Information Mapping for Learning and Reference*, 1969.
- OASIS, *Darwin Information Typing Architecture (DITA)*: <https://docs.oasis-open.org/dita/>
- Klaus Brinker, *Linguistische Textanalyse. Eine Einführung in Grundbegriffe und Methoden*, 1985.
- ISO 9000:2015, *Quality management systems — Fundamentals and vocabulary*.
- ISO/IEC/IEEE 12207:2017, *Systems and software engineering — Software life cycle processes*.
- Philippe Kruchten, *The Rational Unified Process: An Introduction*, 3rd ed., Addison-Wesley, 2003.
- AXELOS, *ITIL 4: Foundation*, 2019.
- ISO/IEC/IEEE 42010, *Software, systems and enterprise — Architecture description*.
- ISO/IEC/IEEE 15289, *Systems and software engineering — Content of life-cycle information items (documentation)*.
- Cyrille Martraire, *Living Documentation: Continuous Knowledge Sharing by Design*, Addison-Wesley, 2019.
- Patrick Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", *NeurIPS*, 2020.
- Aristotle, *Topics*.
- John Vlissides, "Generation Gap", *C++ Report*, 1996.
- Joseph D. Novak and Alberto J. Cañas, *The Theory Underlying Concept Maps and How to Construct and Use Them*, 2008.
- OMG, *Business Process Model and Notation (BPMN) 2.0*: <https://www.omg.org/spec/BPMN/>
- OMG, *Decision Model and Notation (DMN)*: <https://www.omg.org/spec/DMN/>
- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
