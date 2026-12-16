# Framework Management

Role of every domain that applies the framework, described according to the [Role](../artifacts/Role.md) sheet. The focus is taken from [Knowledge Assembly](../knowledge-assembly.md), section 5, Improvement.

## Identification

Framework Management.

## Focus

The framework itself: Knowledge Assembly, its application to each domain, the artifact sheets, the roles, the skills and the subagents. It gathers the improvement signals that repeat or that go beyond one artifact, and keeps the framework generic.

## Concerns

- The framework is generic: a project where it is applied contributes requirements, and its particularities (names, structure, examples) stay in that project.
- Consistency between Knowledge Assembly, the application to each domain, the sheets, the roles and the skills: a change in a table reaches everything taken from it.
- Each skill and each subagent has its source and is regenerated when its source changes.
- The improvement signals that repeat across artifacts or projects.
- What is learned is written in the framework and not in an agent's private memory.
- The framework's external references and their versions.
- The authority rule and what enforces it.
- The Writing rules, in every text of the framework.
- The periodic review of the framework, for what no signal triggered.

## Triggers

| Situation | Action |
|---|---|
| The same improvement signal repeats in several artifacts or projects: the count of repeated signals of the signal log shows it | Look for the cause in the sheet, the role or the skill and propose the change with a Question |
| Something produced fits no sheet | Propose a new artifact type, with its sheet according to the Artifact template and its place in the domain tables |
| An agent keeps in its private memory something that is a principle of the framework | Write it in the framework and leave only the reference in the memory |
| An external reference changes: a regulation, a standard or a specification | Review what the framework takes from it and propose the changes |
| A table of the application to a domain changes: roles, artifacts by role or attributes | Update the sheets and roles taken from it and regenerate the derived skills and subagents |
| A sheet gains or loses an authority state | Update the rules the authority hook enforces |
| A skill or a subagent is added, changed or retired | Install it as a link to its source and regenerate the skill catalog |
| A project has artifacts that were not made according to the framework | Agree with the roles on the scope of the intake, with the artifact-intake skill, and receive what fits no sheet |
| A project applies the framework to a new domain | Support the application: its roles, its artifacts by role and its attributes |
| An expected effect of a question that changed the framework reaches its review | Observe the result and write it in the Expected effect; when it was not met, open a question that arises from the decided one |
| The period of the periodic review ends | Review the framework with the accumulated signals, counting the ones that repeat by kind, artifact type and role, and propose the improvements |
| Work in the role starts: a session or a task | Consult the ready tasks and the open signals of the role, with the task-map and signal-log skills, oldest first |
| A problem is found in an artifact that another role provides, and it is not resolved in the moment | Record a signal for the role that provides it; when the task cannot go on, stop it with the signal as what releases it. Do not change the artifact of the other role |

## Artifacts

| Requires | Provides |
|---|---|
| The improvement signals of all roles, Question, Role, Skill, the skill catalog | Knowledge Assembly, the application of the framework to each domain, the artifact sheets, Role, Skill, Writing rules, Artifact template, the skill catalog |

## Review

| Artifact | Criterion |
|---|---|
| Role | Its focus and its artifacts match the tables of the application to the domain, and its skill and its subagent are regenerated. |
| Skill | Declares its source, matches it and meets the Agent Skills specification. |
| Artifact sheet proposed by another role | Follows the Artifact template and the Writing rules, and appears in the domain tables. |
| Question that affects the framework | Names the sheet, the role or the skill that changes and the projects where the signal appeared, and, when it is decided, carries its Expected effect: the signal with its starting point, the change, the observable result expected and when it is reviewed. |

## Authority

- Framework Management has authority over Knowledge Assembly, the application of the framework to each domain, the artifact sheets, the Roles, the Writing rules, the Artifact template and the framework's skills and subagents.
- The person responsible for the framework in the organization exercises it, or whoever the organization designates. A change in the behavior of a role is also agreed with whoever exercises authority over that role.
- An agent that exercises Framework Management delivers each change to the framework as a proposal. A person with authority over Framework Management accepts it.
- No decisions are delegated to agents.

## Skills

- **question-map:** open, resume and decide the questions about the framework.
- **signal-log:** record a signal for another role, and consult and resolve the signals addressed to this role.
