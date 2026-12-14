# Retrieval and composition of artifacts

This document develops the retrieval principles of [Knowledge Assembly](knowledge-assembly.md) (section 7). It describes how artifacts feed a retrieval base, how that base is queried and how retrieval composes artifacts on demand. The queries are offered to people and agents through an MCP (*Model Context Protocol*) server.

Retrieval follows the retrieval-augmented generation approach (RAG, *retrieval-augmented generation*; Lewis et al., 2020): the content an agent receives comes from the artifacts, not from what the model brings with it.

---

## 1. Retrieval unit

The retrieval unit is the **block**. Each block has a single text type and a single function, so each indexed unit represents a single thing.

The size of blocks varies, and indexing adjusts it with three rules:

- **Brief blocks.** The blocks that identify or qualify the artifact, such as the title or the status, are incorporated as metadata of the other blocks of the artifact.
- **Formats with their own structure.** Each format has an adapter that splits the artifact into blocks according to the correspondence set by the sheet of its type.
- **Long blocks.** A long block is split according to the structure of its own medium: an interface contract by operation, a process by subprocess, a decision table by rule or group of rules. Each part keeps the identification of the block it comes from.

---

## 2. Context of each block

Each block is indexed together with a context line that identifies the system, the artifact and the block. In this way, a block retrieved in isolation keeps the meaning it has inside its artifact. This is the technique Anthropic describes as *Contextual Retrieval* (2024).

---

## 3. Metadata

Each indexed block carries the framework's classifications as metadata:

| Metadata | Origin in the framework |
|---|---|
| Identifier of the block and of the artifact | Stable identification, the same one that replacement references use |
| System | The system the artifact is about |
| Artifact type | Type by purpose and concrete type (section 2 of the framework) |
| Need | The recipient's need the artifact covers (section 2) |
| Text type | That of the block (section 3) |
| Technique | That of the block (section 3) |
| Text function | That of the block (section 4) |
| Originating role | The role that originates the artifact, with its authority (section 5) |
| Scope and life cycle | Those of the artifact (section 6) |
| Currency | Status, since when it is obsolete, retirement date, replacement and note (section 6) |
| Source medium | The medium the block comes from and its location |

Metadata allow filtering before comparing by similarity. The most useful filters answer the framework's needs:

- **To act** (accomplish a task, look up): current blocks.
- **To understand or to know what happened:** current, obsolete and retired blocks, ordered in time.
- **To know the limits:** blocks with an appellative, binding or declarative function, with the role that gives them authority.
- **To verify the result:** verification blocks associated with the task.

---

## 4. Non-textual media

A diagram, a decision table or a schema is indexed from a **textual derived medium**: a description generated from the source, which expresses its content in natural language. The search result points to the source, which is what the person or agent who queries receives. The description is regenerated every time the source changes.

---

## 5. Relation graph

The framework's relations are recorded as a graph, which is traversed in addition to being searched by similarity:

| Relation | Between |
|---|---|
| Composes | A composite artifact and the artifacts it gathers; an artifact and its blocks |
| Replaces | An obsolete artifact and its replacement |
| Evolves from | An artifact that coexists with the original it was prepared from, with its own identifier |
| Originates | A role and the artifacts it provides |
| Requires | A role and the artifacts it requires |
| Specializes | A concrete type and its general type |
| Exemplifies | An Example and the artifact it exemplifies |
| Derives | A derived medium and its source medium |
| Arises from | A Question and the question it arises from |
| Depends on | A Question and the questions whose decision it needs |
| Consumes | A component and each interface it requires from another system (API, SharedResource or package), with the operations or resources it uses; taken from the ConsumerRegistry |

A query such as "what replaces this artifact", "what does this role require" or "who consumes this interface" is resolved by traversing the graph. Impact analysis uses the Consumes relation: similarity gives no exact links, and a missing consumer leaves the analysis incomplete. An open query is resolved by combining similarity search, metadata filters and graph expansion: starting from the most similar blocks, the blocks related to them are added. The approach that combines graph and retrieval has GraphRAG as its precedent (Edge et al., Microsoft, 2024).

---

## 6. Currency of the index

The index is a medium derived from the artifacts and is kept synchronized with them. It is updated on these events:

- **Content change** of an artifact: its blocks are reindexed.
- **Currency status change:** the metadata of its blocks are updated.
- **Integration** of a work unit into a system artifact: the integrated blocks are indexed in the system artifact, and those of the work unit become obsolete, with the system artifact as their replacement.
- **Obsolescence detected:** the blocks are marked with the detection date.
- **Obsolescence of a part** of an artifact that other systems consume: the element is marked with its obsolescence data, and the impact analysis lists what is related to review it.
- **Proposed version:** it is indexed apart from the current one and with its state, so that the context to act never includes it as current. The context to act in the work branch that prepares it includes it labeled as proposed (section 6 of the framework, Currency and branches).

The currency consistency rules (section 6 of the framework) also apply to the index.

---

## 7. Composition of artifacts

Retrieval assembles artifacts on demand. Each artifact type has its block structure defined in its file in the `artifacts/` folder: which blocks it has, with which text type, function and technique, and which ones are mandatory. From that structure, composition retrieves for each block the content that corresponds to it and assembles the artifact.

For example, given an alert, composition assembles an OperationsGuide with the trigger, the procedure, the escalation decision and the verification that correspond to that alert, from the indexed blocks of different artifacts.

An artifact composed on demand follows these rules:

- **It is a derived medium.** Each block points to its source. When it is kept, it is kept as a derived medium and regenerated when its sources change.
- **Its currency is that of its blocks.** The composed artifact is current when all its blocks are. An obsolete block is presented with its note and its replacement.
- **Each block keeps its authority.** A declarative block keeps the role that originated it, and whoever receives the artifact knows which constraint comes from which role.
- **Missing blocks are reported.** When a mandatory block of the structure has no content in the base, the composed artifact marks it as missing. The content an agent generates to complete it is a proposal, which acquires authority when a person with authority over that role approves it (section 5 of the framework).

Composition fulfills, for each task, the function the ArtifactCatalog fulfills for the whole set: it gives whoever queries only what they need.

---

## 8. Queries of the MCP server

The MCP server offers queries expressed in the framework's terms, so that whoever queries asks for what they need and receives blocks with their metadata:

| Query | What it returns |
|---|---|
| Search by need | Blocks that cover a need on a topic, filtered according to that need |
| Get the limits | Current appellative, binding and declarative blocks that affect an element, with their originating role |
| Compose an artifact | An artifact of a given type, assembled from the corresponding blocks, with the missing ones marked |
| Follow the replacement | The current replacement of an obsolete artifact, following the chain of replacements |
| Query the history | The blocks of a topic in time order, including the obsolete and retired ones |
| Traverse relations | The artifacts related to a given one, by relation type |
| Query the catalog | The existing artifacts, with their type, their currency and the task for which each one is worth reading |

Each result includes the currency of each block, so that an agent tells apart what it can use to act from what it can read as history.

---

## References

- Patrick Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", *NeurIPS*, 2020.
- Anthropic, *Introducing Contextual Retrieval*, 2024: <https://www.anthropic.com/news/contextual-retrieval>
- Darren Edge et al., "From Local to Global: A Graph RAG Approach to Query-Focused Summarization", Microsoft Research, 2024.
- *Model Context Protocol*: <https://modelcontextprotocol.io/>
