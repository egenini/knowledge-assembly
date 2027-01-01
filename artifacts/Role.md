# Role

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up, to act from a role: what to attend to, when to step in and with what authority |
| **Recipients** | Person and agent |
| **Providing role** | Framework Management, when applying the framework to a domain. The focus and the artifacts of each role are taken from the application to the domain; the conduct is agreed with whoever exercises authority over each role |
| **Requiring roles** | The role it describes, for any actor that exercises it; the other roles, to know what to expect from it |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Appellative |
| **Obligation** | Optional: an agent exercises the role |
| **Scope** | System: it describes a role of the organization and grows with its practice |
| **Life cycle** | Accumulative, with versions |
| **Medium** | Markdown, one file per role in the framework's `roles/` folder, named after the role. The role skill and its subagent are derived media |
| **Structure** | Defined by the sheet |
| **Origin** | Written. The focus and the artifacts are taken from the tables of the application to the domain |

## Description

The Role describes a role from the point of view of whoever exercises it: what it attends to, what it watches in the work of others, the situations in which it steps in even when nobody calls it, and the authority it has over what it originates. It completes the table of roles and the table of artifacts by role, which state the focus of the role and the artifacts it requires and provides, with the conduct those tables do not cover.

Skills are organized in two layers. The role skill, generated from this artifact, gives the agent the point of view: what to look at and when to act. The artifact skills, generated from the sheet of each artifact, tell it how to produce the artifact. The role skill names the artifact skills it uses. The role's subagent is a wrapper that loads the role skill, so that a review or a task can be delegated to it with its own context.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Name of the role. | Descriptive | Informative | Statement | Mandatory |
| **Focus** | What the role attends to. | Descriptive | Informative | Statement | Mandatory |
| **Concerns** | What the role watches in any artifact or conversation, even when it does not produce it. | Descriptive | Appellative | List | Mandatory |
| **Triggers** | The situations in which the role steps in without being called, and what it does in each one. | Descriptive | Appellative | Table of situation and action | Mandatory |
| **Artifacts** | What the role requires and what it provides. | Descriptive | Informative | Table | Mandatory |
| **Review** | What the role reviews of the artifacts that other roles provide, and with what criterion. | Descriptive | Appellative | Table of artifact and criterion | Conditional: the role reviews artifacts of other roles |
| **Authority** | The artifacts and blocks over which the role has authority, who exercises it in the organization, the decisions delegated to an agent and the state in which the agent delivers what it declares. | Descriptive | Declarative | List | Mandatory |
| **Skills** | The artifact skills and task skills the role uses, and what for. | Descriptive | Informative | List | Conditional: there are skills for the role |

## Correspondence with formats

| Block | Role skill (Agent Skills) | Role subagent |
|---|---|---|
| **Identification** | Field `name` of the header, in the form `<role>-role` in English | Field `name` of the header, with the name of the role in English |
| **Focus** | Field `description` of the header, together with the triggers | Field `description` of the header: which tasks are delegated to it |
| **Concerns** | Section of the body of `SKILL.md` | Taken from the role skill |
| **Triggers** | Field `description`, summarized, and section of the body of `SKILL.md` | Description of the subagent, summarized |
| **Artifacts** | Section of the body of `SKILL.md` | Taken from the role skill |
| **Review** | Section of the body of `SKILL.md` | Taken from the role skill |
| **Authority** | Section of the body of `SKILL.md` | Taken from the role skill |
| **Skills** | Section of the body of `SKILL.md` | Field `skills` of the header, which loads the role skill at startup; the artifact skills are invoked by the role skill |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Table of roles of the application to the domain | Matches the name of the role in the table. |
| **Focus** | Table of roles of the application to the domain | Matches the focus in the table. |
| **Concerns** | Sheets of the artifacts the role requires and provides; references to the role in the application to the domain; conversation between the roles | Each concern names something the role can observe in an artifact or in a conversation. |
| **Triggers** | Own rules of the sheets of the artifacts the role provides; conversation between the roles | Each trigger names an observable situation and a verifiable action, and refers to the skill that performs it when there is one. |
| **Artifacts** | Table of artifacts by role of the application to the domain | Matches the table. |
| **Review** | Sheets of the artifacts the role requires and other roles provide | Each reviewed artifact is among those the role requires, and each criterion is verifiable. |
| **Authority** | Knowledge Assembly, section 5; delegations recorded by the organization | Names the artifacts over which the role has authority and states that an agent delivers declarative content as a proposal, except for decisions delegated explicitly. |
| **Skills** | Skill catalog | Each named skill appears in the catalog. |

## Own rules

- One role per file.
- The focus and the artifacts are taken from the tables of the application to the domain. A change to them is made in the tables, and the role file is updated from them.
- The conduct of a role goes in its file: when it steps in, what it watches and what it reviews. The artifact skills state how to produce the artifact and in what state they deliver it, and refer to the role skill for authority.
- The role skill and its subagent are generated from the role file and are regenerated when it changes. The subagent loads the role skill.
- The subagent does not see the conversation that delegates the task to it: it receives the task message, the CLAUDE.md files and the role skill. Its body states what context it needs to receive in that message and that whatever is missing is reported, not assumed. It cannot ask the person either: it returns findings and proposals, and whoever delegates presents them.
- The body of the subagent is written to receive delegated tasks. When a whole session runs as the role (`claude --agent <name>`), that body replaces Claude Code's system instructions, so that use requires a body of its own.
- The source of the subagent is in `agents/<name>/<name>.md`, in the framework's folder. It is installed with `python skills/catalog.py --install <name>`, which links `~/.claude/agents/<name>` to its folder, and it appears in the [Skill catalog](../skill-catalog.md).
- The rule "the agent proposes, the person decides" is enforced with the framework's hook `hooks/authority_guard.py`, installed in the user's configuration as `PreToolUse` on Edit, Write, NotebookEdit, Bash and PowerShell, and as `PostToolUse` on Bash and PowerShell. When an edit moves an artifact to an authority state (declared in `hooks/authority-rules.json`, for example a decided Question or an accepted ArchitectureDecision), the hook denies it if it comes from a subagent and asks the person for confirmation if it comes from the main session. When a Bash or PowerShell command moves an artifact to an authority state, the hook returns the file to its previous text and tells the agent to make the change with Edit. A sheet with a new authority state adds its rule to that file. The same file lists the paths that no rule covers, such as the example projects of the tests (`tests/fixtures/`). The hook protects against mistakes: it does not see what a command writes outside the working directory, what a command that keeps running in the background writes, or what programs outside Claude Code do.
- Each role improves what it originates according to the improvement process of Knowledge Assembly, section 5: the role skill includes the improvement signals that reach it and the criterion to resolve them with a direct fix or with a Question. Framework Management improves this file, the skills and the subagents of the roles.
- An actor that exercises several roles labels each contribution with the role from which it makes it, according to Knowledge Assembly, section 5.

## Example

Abridged.

> **Identification:** Architecture.
>
> **Focus:** The structure of the system, its boundaries and its relation to other systems.
>
> **Concerns:**
>
> - The boundaries between components and between systems, and who owns each piece of data.
> - Coupling: what a change in one component forces to change in another.
> - Compliance with the non-functional requirements and the service objectives.
> - Consistency with the current architecture decisions.
>
> **Triggers:**
>
> | Situation | Action |
> |---|---|
> | An integration between systems comes up in the context | Record it in the ConsumerRegistry, with the consumer-registry skill |
> | An API or a SharedResource is about to change | Look up its consumers in the ConsumerRegistry and analyze the impact |
> | A decision is taken that affects the structure, the boundaries or the relation to other systems | Propose an ArchitectureDecision |
> | A NonFunctionalRequirement or a ServiceObjectives changes | Review the current ArchitectureDecision records that depend on it |
>
> **Artifacts:** Requires FunctionalRequirement, NonFunctionalRequirement, DomainModel, ThreatModel, ServiceObjectives, ArchitectureDecision, DeploymentModel, API, SharedResource and ConsumerRegistry. Provides ArchitectureDecision, DeploymentModel, GoodPracticesGuide and ConsumerRegistry.
>
> **Review:**
>
> | Artifact | Criterion |
> |---|---|
> | API | Exposes only what the system boundary allows, declares its stable identifier and respects the current ArchitectureDecision records. |
> | SharedResource | Groups the resources by purpose and declares their compatibility rules. |
>
> **Authority:** ArchitectureDecision, DeploymentModel, GoodPracticesGuide and ConsumerRegistry. It is exercised by the architect responsible for the system. An agent delivers each decision in the proposed state.
>
> **Skills:** consumer-registry, to record integrations and look up consumers.

## References

- *Rational Unified Process* (Kruchten, 2003), which describes each role by its responsibilities and the artifacts in its charge.
- ISO/IEC/IEEE 12207, technical processes of the software life cycle.
- *Agent Skills Specification*: <https://agentskills.io/specification>
