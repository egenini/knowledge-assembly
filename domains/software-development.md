# Software Development Artifacts

This document applies [Knowledge Assembly](../knowledge-assembly.md) to software development. It defines the roles of the development cycle, the concrete artifacts they provide and require, their attributes and the techniques of the domain. The concepts of recipient, purpose, text type, text function, block, technique, role and attributes are those of the framework.

---

## 1. Roles of the development cycle

The roles and their artifacts are a catalog, and using them is optional: by default a person and an agent work with questions, tasks and executable cases, without assigning roles (section 3). A role is added when a real problem asks for its point of view. What holds with or without roles is that the agent proposes and a person decides.

The set of roles takes as reference the technical processes of ISO/IEC/IEEE 12207 and the disciplines of RUP. A person or an agent can exercise each role; when an agent exercises it, what the framework sets in its section 5 applies: the agent proposes and a person decides. The same roles carry out the modification of an existing system: Analysis defines the change, Design solves it, Construction implements it and QA verifies it.

| Role | Focus |
|---|---|
| **Analysis** | The need: what the system must solve and with which rules. With the support of QA, it validates that the system solves the real need. |
| **Architecture** | The structure of the system, its boundaries and its relation to other systems. |
| **Design** | How each part of the system is solved inside. |
| **Construction** | The implementation. |
| **QA** | Quality assurance: that the system meets what was specified. |
| **Security** | Threat management: the identification of threats, their evaluation and the controls that mitigate them. Data protection. What it contributes reaches the other roles as non-functional requirements and constraints: Analysis derives the security requirements from the ThreatModel. |
| **Configuration and Change Management** | Versions, deliveries and the control of changes. |
| **Deployment** | Putting the system into service. |
| **Operations** | The daily running of the system: observing it, responding to failures and meeting the committed service levels. It takes as reference *Site Reliability Engineering* (Google) and ITIL 4. |

### Artifacts by role

| Role | Requires | Provides |
|---|---|---|
| **Analysis** | UserGuide, DecisionLogic from external sources, ThreatModel, IncidentLog, IncidentAnalysis | FunctionalRequirement, NonFunctionalRequirement, ActivityModel, DomainModel, DecisionLogic, Glossary, Presentation, Request |
| **Architecture** | FunctionalRequirement, NonFunctionalRequirement, DomainModel, ThreatModel, ServiceObjectives, ArchitectureDecision, DeploymentModel, API, SharedResource, ConsumerRegistry, Glossary | ArchitectureDecision, DeploymentModel, GoodPracticesGuide, ConsumerRegistry |
| **Design** | FunctionalRequirement, ActivityModel, DomainModel, DecisionLogic, ArchitectureDecision, ConsumerRegistry, Glossary | DomainModel, StateModel, DataModel, UIModel, API, SharedResource, SequenceModel, UserGuide, ImplementationSpecification |
| **Construction** | StateModel, DataModel, UIModel, API, SharedResource, ConsumerRegistry, SequenceModel, ArchitectureDecision, GoodPracticesGuide, RuntimeEnvironmentGuide, ImplementationSpecification, TestExecutionGuide, DevelopmentEnvironmentGuide, Glossary | ClassModel, DevelopmentEnvironmentGuide, ConfigurationGuide |
| **QA** | FunctionalRequirement, NonFunctionalRequirement, DecisionLogic, UserGuide, API, SharedResource, ConsumerRegistry, ServiceObjectives, ThreatModel, ImplementationSpecification, Glossary | TestExecutionGuide |
| **Security** | NonFunctionalRequirement, DataModel, API, SharedResource, ArchitectureDecision, DeploymentModel, Glossary | ThreatModel |
| **Configuration and Change Management** | ArchitectureDecision, Glossary | Changelog, ArtifactCatalog |
| **Deployment** | DeploymentModel, ConfigurationGuide, Changelog, Glossary | ConfigurationGuide, RuntimeEnvironmentGuide |
| **Operations** | DeploymentModel, ConfigurationGuide, NonFunctionalRequirement, Changelog, OperationsGuide, MonitoringCatalog, Glossary | OperationsGuide, MonitoringCatalog, ServiceObjectives, IncidentLog, IncidentAnalysis |

This table is the source of the sheet of each artifact: the role that provides it, the roles that require it and the sources of its blocks are taken from it. A role can require artifacts that it provides itself, when it uses them for its work.

The Specification is a composite artifact that gathers the requirements and the models that Analysis, Architecture and Design provide. Any role produces the Explanation, the Tutorial and the Example on its own topic, and any role opens the Question on its own topic. The role that incorporates the artifacts it provides provides the IntakeReport (Knowledge Assembly, section 5). The role whose task the Skill solves provides it; when the Skill produces an artifact, the role that provides that artifact provides it. Framework Management provides the Role when it applies the framework to the domain, and the Role describes the conduct of each role: its concerns, when it steps in, what it reviews and its authority. Framework Management is a role of every domain that applies the framework (Knowledge Assembly, section 5).

Any role records a Signal about an artifact that another role provides, and the role that provides the artifact resolves it (Knowledge Assembly, section 5, Improvement). The project declares its roles and who exercises each one in `docs/roles.md`: a table with the role, with the name this section gives it, and the people who exercise it, separated by commas. Tasks and signals name their role with that name and, when the organization assigns one, a person; the tools that list the work of a role or a person read that file.

---

## 2. Artifacts

Each concrete artifact is a type of artifact of the framework by purpose. The requirements and the models of type Reference are part of the Specification. The text type and the text function are the predominant ones among the blocks of the artifact. A text type in *italics* differs from the usual one of its general type.

| Artifact | General type | Predominant text type | Predominant text function | Description |
|---|---|---|---|---|
| **FunctionalRequirement** | Reference | Descriptive | Declarative | Functional requirement. |
| **NonFunctionalRequirement** | Reference | Descriptive | Declarative | Non-functional requirement. |
| **ActivityModel** | Reference | *Narrative* | Informative | Activity model. |
| **DomainModel** | Reference | *Expository* | Informative | Domain class model. It takes part in Analysis and in Design. |
| **DecisionLogic** | Reference | Descriptive | Declarative or appellative | Sets which result corresponds to each combination of conditions; it takes the term *decision logic* from DMN (OMG). Its origin can be the system itself or an external source, such as a regulation, a standard or the agreement with a provider. |
| **ArchitectureDecision** | Explanation | Argumentative | Declarative | Records an architecture decision: the context, the decision taken, its status and its consequences, following the structure of Michael Nygard's Architecture Decision Records (ADR). It changes only through another decision of the role that has authority over it. |
| **StateModel** | Reference | Descriptive | Informative | State model. |
| **DataModel** | Reference | Descriptive | Informative | Data model, which can be expressed as tables or as classes. |
| **UIModel** | Reference | Descriptive | Informative | User interface model. |
| **API** | Reference | Descriptive | Binding | Specification of the API. In Java it can be a Javadoc. Its variants are **RestFul** and **SOAP**. |
| **SharedResource** | Reference | Descriptive | Binding | Describes the resources that the system shares with others without an interface contract (files, tables or elements that another project copies), grouped by purpose. The producer writes it; its consumers appear in the ConsumerRegistry. Reference patterns: *File Transfer* and *Shared Database* (Hohpe and Woolf, 2003). |
| **SequenceModel** | Reference | *Narrative* | Informative | Sequence model. |
| **ClassModel** | Reference | Descriptive | Informative | Construction class model. |
| **UserGuide** | HowToGuide | Instructive | Appellative | The user guide of the system. It is based on the functional requirements and the user interface. |
| **Presentation** | Explanation | Expository | Informative | Tells a person who does not know the system what problem it solves, how it looks in use, what they can do with it, what it does not do and how to start. It is the README of the repository. |
| **DevelopmentEnvironmentGuide** | HowToGuide | Instructive | Appellative | One or more guides to create a development environment, local or remote. Examples: installing the IDE, working with GitLab. |
| **RuntimeEnvironmentGuide** | HowToGuide | Instructive | Appellative | One or more guides to create a runtime environment, local or remote. Examples: installing the database, installing a piece of software. If services or other resources are used, a ConfigurationGuide complements it. |
| **ConfigurationGuide** | HowToGuide | Instructive | Appellative | Sets the steps to carry out the configuration. |
| **TestExecutionGuide** | HowToGuide | Instructive | Appellative | Sets how to run the tests. For an agent, it accompanies each task with the criteria that allow checking its result. |
| **ThreatModel** | Reference | Descriptive | Informative | Describes the assets of the system, the threats that affect them and the controls that protect them. Reference technique: STRIDE (Kohnfelder and Garg, Microsoft, 1999). |
| **Changelog** | Record | Narrative | Informative | Tells in order the changes of each version of the system, following the *Keep a Changelog* convention. |
| **DeploymentModel** | Reference | Descriptive | Informative | Deployment model. |
| **OperationsGuide** | HowToGuide | Instructive | Appellative | Known as a *runbook*. It contains the operations procedures: starting and stopping the system, responding to each alert, recovering from a failure, cleaning logs and temporary files, renewing SSL certificates and making backups. |
| **MonitoringCatalog** | Reference | Descriptive | Informative | Describes what is observed of the system: metrics, logs and alerts, with their meaning and their thresholds. |
| **ServiceObjectives** | Reference | Descriptive | Binding | Sets the committed service levels (SLO and SLA): availability, response time, recovery time. |
| **ConsumerRegistry** | Record | *Descriptive* | Informative | Says which component consumes which interface of another system and which operations or resources it uses. Architecture provides it when an integration between systems comes up. With a modeling tool, it is the model (linked required interfaces); without one, it is text with stable identifiers that a script validates. |
| **IncidentLog** | Record | Narrative | Informative | Tells in order each incident: detection, impact and resolution. |
| **Question** | Record | Narrative | Informative | Records a topic of work as an open question: its context, the state it was left in, the positions considered and the decision. Questions form a graph in which a question arises from another and waits for the decision of others, according to IBIS (Kunz and Rittel, 1970). It allows putting a topic on hold and resuming it without the conversation that produced it. |
| **IncidentAnalysis** | Explanation | Argumentative | Informative | Known as a *postmortem*. Explains why an incident happened and what changes to prevent it, with the blameless approach of *Site Reliability Engineering*. |
| **ImplementationSpecification** | Specification | Descriptive | Declarative | Gathers everything whoever codes a component needs: the contracts it exposes and consumes, the requirements, the domain, the data, the states, the rules, the decisions and the verification. Its Coverage block says what is solved and what is missing, with its sources. It is a composite artifact. |
| **Skill** | HowToGuide | Instructive | Appellative | Tells an agent how to perform a task or produce a type of artifact: what to read, which steps to follow, what to produce and how to check the result. It is a composite artifact, following the Agent Skills specification. |
| **Role** | Reference | Descriptive | Appellative | Describes a role from the point of view of whoever exercises it: its focus, what it watches, the situations in which it steps in, what it reviews of other roles and its authority. It is the source of the role skill, which gives the agent the point of view, while the artifact skills tell it how to produce each artifact. |
| **GoodPracticesGuide** | HowToGuide | Instructive | Appellative | Each technology has a how-to guide, which contains the good practices as a proposed solution. |
| **Glossary** | Reference | Descriptive | Informative | The business terms that the system uses, with their meaning in it: the language that the roles and the agents share. |
| **ArtifactCatalog** | ArtifactCatalog | Descriptive | Informative | Says which artifacts the system has, where each one is, of which type it is, who provides it, whether it is current and, for the incorporated ones, their original source and their IntakeReport. It also records the external sources, with the hash that tells whether they changed. |
| **IntakeReport** | Record | Narrative | Informative | Records an intake of artifacts that were not made according to the framework: what was reviewed, the evaluation of each artifact against its sheet, the decision with its reason and the confirmations of what was approved outside the framework. |
| **Request** | Record | Narrative | Informative | Records what someone asks for, with the files that came with it and their transcriptions, and what came out of it. It is the origin that requirements cite and the trigger of the work: what arrives in the inbox and every request received are pending (Knowledge Assembly, section 5). |
| **Signal** | Record | Narrative | Informative | Records what a role finds in an artifact that another role provides (a gap, a contradiction, an error), addressed to the role that resolves it, with its kind, artifact, block and resolution. It is kept after it is resolved, so the signals that repeat can be counted (Knowledge Assembly, section 5). |

The analysis and design models (activities, classes, states, sequence, deployment) use the [UML](https://www.omg.org/spec/UML/) notation of the OMG.

### Needs and cross-cutting properties of the agent in development

The needs and the cross-cutting properties that the framework adds for the agent are covered in this domain with concrete artifacts:

| Need or property | Artifacts |
|---|---|
| Look up | ArtifactCatalog, in the form of AGENTS.md or llms.txt |
| Know what happened | Changelog, IncidentLog, Question, IntakeReport, Request, Signal |
| Know the limits | ArchitectureDecision, DecisionLogic, NonFunctionalRequirement, ServiceObjectives |
| Verify the result | TestExecutionGuide, which for an agent accompanies each task with the criteria that allow checking its result |

The configuration of the artifact-index skill for this domain is [`software-development.index.json`](software-development.index.json), next to this document: the identifier prefixes, the location of the artifacts of each type, the status values and the relations that the index reads to answer the context of an element and the impact of changing it, and the header fields, statuses and mandatory blocks of each type that its check command validates, taken from the sheets. A project extends it with its own paths and its consumer registry.

### Blocks of each artifact

In software development, many artifacts have media with their own format: OpenAPI, AsyncAPI, Protocol Buffers and WSDL specifications, collections of interface testing tools such as Postman or Bruno, tool descriptions of MCP servers, A2A agent cards and agent skills. Others are generated from a source, such as the component skeletons and the tests generated from an interface specification. For these artifacts, the sheet sets the correspondence between their logical blocks and the elements of each format, as the framework states in its section 6.

Each artifact has its own file, in the `artifacts/` folder, that describes its blocks: what each one contains, its text type, its text function, its technique and its obligation. The structure of those files is in [`artifacts/_template.md`](../artifacts/_template.md).

---

## 3. Attributes by artifact

The obligation puts each artifact in one of the three groups of the framework (section 6, Obligation):

- **By default:** the Question, the TestExecutionGuide as executable cases, and the task, which is the work unit and not an artifact.
- **Conditional:** the StateModel, the DecisionLogic, the contracts with other systems, that is, the API and the SharedResource, and the ThreatModel. The change creates or updates them when it meets their condition.
- **Optional:** the rest. The text after the word says where the problem that asks for the artifact usually appears; meeting it is not enough, the problem has to have happened or be asked for.

| Artifact | Obligation | Scope | Life cycle | Medium |
|---|---|---|---|---|
| **FunctionalRequirement** | Optional: the change adds or modifies a capability | Work unit | Integrated into the Specification when delivered. | Text |
| **NonFunctionalRequirement** | Optional: a quality condition has to be met and measured | System | Accumulative. | Table |
| **ActivityModel** | Optional: processes with several steps or actors | Work unit | Integrated into the Reference when delivered. | Activity diagram or BPMN |
| **DomainModel** | Optional: the business concepts are confused, or the code does not show how they relate | System | Accumulative. | Class diagram |
| **DecisionLogic** | Conditional: the change touches a result that depends on a combination of conditions | System | Accumulative. Each rule keeps its origin. | DMN decision table; text with few conditions |
| **ArchitectureDecision** | Optional: an architecture decision must be read apart from the questions, such as by other teams | Event | By states: proposed, accepted, deprecated, superseded (Nygard). | Markdown with a YAML header and ADR structure, one file per decision in `architecture-decisions/` |
| **StateModel** | Conditional: the change touches an entity whose state limits what can be done with it | System | Accumulative. | State diagram |
| **DataModel** | Optional: the system persists information | System | Accumulative. | Class or entity-relationship diagram; database schema |
| **UIModel** | Optional: the system has a user interface | System | Accumulative. | Prototype or mockup |
| **API** | Conditional: the change exposes or modifies an interface that other systems consume | System | Accumulative. Each version is recorded in the Changelog. | Machine-readable specification: OpenAPI, AsyncAPI, Protocol Buffers, WSDL |
| **SharedResource** | Conditional: the change touches a resource shared with other systems without an interface contract, such as a file, a table or an element that others copy | System | Accumulative. Each change that breaks the consumers is recorded in the Changelog. | Markdown with a YAML header, one file per SharedResource in the `shared-resources/` folder |
| **SequenceModel** | Optional: interactions between several participants | Work unit | Integrated into the Reference when delivered. | Sequence diagram |
| **ClassModel** | Optional: the structure of a component is hard to follow in its code | System | Accumulative. | Class diagram |
| **UserGuide** | Optional: the system has end users | System | Accumulative. | Text with images |
| **Presentation** | Optional: the system is used or adopted by people who did not build it | System | Accumulative. It is reviewed with each version that adds, changes or removes a capability. | `README.md` at the root of the repository |
| **DevelopmentEnvironmentGuide** | Optional: preparing the development environment takes steps that no script or file of the repository carries out | System | Accumulative. | Step-by-step text; executable script when the procedure can be automated |
| **RuntimeEnvironmentGuide** | Optional: creating the runtime environment takes steps that no script or file of the repository carries out | System | Accumulative. | Step-by-step text; executable script when the procedure can be automated |
| **ConfigurationGuide** | Optional: the system requires configuration | System | Accumulative. | Step-by-step text; commented configuration file |
| **TestExecutionGuide** | By default: every change that modifies a behavior has at least one executable case | Work unit | Integrated into the regression cases of the system when delivered. | Executable tests; text for the manual tests |
| **ThreatModel** | Conditional: the change exposes personal or sensitive data through a new entry point or to a new recipient, or a regulation requires a risk analysis | System | Accumulative. It is reviewed with each change that modifies what is exposed. | Data flow diagram with a threat table |
| **Changelog** | Optional: others use the versions of the system and need to know what changed | Event | By states: each version adds its entry. | Text in dated entries |
| **DeploymentModel** | Optional: the system runs on several nodes or environments | System | Accumulative. | Deployment diagram |
| **OperationsGuide** | Optional: the system is in production | System | Accumulative. | Step-by-step text; activity diagram with conditions; executable script |
| **MonitoringCatalog** | Optional: the system is in production | System | Accumulative. | Table |
| **ServiceObjectives** | Optional: there are committed service levels | System | Accumulative. It changes through a new agreement. | Table |
| **ConsumerRegistry** | Optional: there are integrations between systems | System | Accumulative. The history stays in version control. | The model, when the organization models; otherwise, Markdown with a YAML header in a shared Architecture repository, one file per component |
| **IncidentLog** | Optional: the system is in production | Event | By states: open, resolved, analyzed. | Text in dated entries |
| **Question** | By default: a topic needs a decision, or stays open when a work session ends | Work unit | By states: open, waiting, proposed, decided, discarded. Its decision is integrated into the corresponding artifact. | Markdown with a YAML header; derived map in Mermaid |
| **IncidentAnalysis** | Optional: incidents with significant impact | Event | By states: in analysis, closed. Its actions return to Analysis as requirements. | Text with a timeline |
| **Specification** | Optional: the requirements and the models have to be handed over as a whole | System | Accumulative. It receives the requirements of each delivered feature. | Composed of the media of the artifacts it contains |
| **Glossary** | Optional: a term is understood in different ways | System | Accumulative. | Glossary as a table |
| **GoodPracticesGuide** | Optional: the same problem repeats in the code and no automatic check finds it | System | Accumulative. | Text with examples |
| **ArtifactCatalog** | Optional: agents work on the system | System | Accumulative. It is updated with each new, moved, incorporated or retired artifact. | Table; machine-readable file, such as AGENTS.md or llms.txt |
| **IntakeReport** | Optional: artifacts that were not made according to the framework are taken in | Event | By states: in progress, closed. | Markdown with a YAML header, one file per intake in `docs/intake/` |
| **Request** | Optional: work starts from a request with files, or from a request that must be traced | Event | By states: received, in analysis, analyzed, closed, discarded. The originals are not edited. | A folder per request in `requests/`, with the record in Markdown with a YAML header, the originals and their transcriptions |
| **Signal** | Optional: a role finds a problem in an artifact of another role and does not resolve it in the moment | Event | By states: open, resolved, discarded. It is kept after it is resolved. | Markdown with a YAML header, one file per signal in `signals/`, or an issue of the organization's tool with labels |
| **Example** | Optional: agents work on the system | System | Accumulative. | The medium of the artifact it exemplifies |
| **Tutorial** | Optional: people have to learn the system by using it | System | Accumulative. | Text with code |
| **Explanation** | Optional: a topic has to be understood and the decisions do not explain it | System | Accumulative. | Text |
| **ImplementationSpecification** | Optional: whoever codes a component needs to gather what several artifacts say about it | System, by component | Accumulative, with versions. Each work unit updates its coverage. | Text with references by identifier; TODO.md as a view generated from the open work of the component |
| **Skill** | Optional: an agent produces the artifact or performs the task | System | Accumulative, with versions. It is regenerated when the sheet it derives from changes. | Folder with `SKILL.md`, following the Agent Skills specification |
| **Role** | Optional: an agent exercises the role | System | Accumulative, with versions. The role skill and its subagent are regenerated when it changes. | Markdown, one file per role in the `roles/` folder of the framework |

Currency belongs to each concrete artifact and changes over time: it is recorded in each artifact, with the mechanisms of section 5.

### What a change produces

Every change has the floor of the framework (section 6, What a change produces): its task, which cites where the change comes from (a question, a request of a person, an idea under evaluation or a failure); the decisions taken, each in its Question with its reason; and at least one executable case that verifies it, or, when it changes no behavior, as in the correction of a guide, the check that was done, in the evidence of the task. Beyond the floor:

- It creates or updates the StateModel, the DecisionLogic, the API, the SharedResource or the ThreatModel when it meets the condition of the table above.
- When it handles personal or sensitive data, its task has the treatment of those data, and the agent warns about the regulations that may apply (framework, section 6, Personal or sensitive data).
- It updates the artifacts the project already has and the change touches, so that none is left saying something that no longer holds. They are found by searching the project; when it uses the artifact-index skill, its impact query lists them.
- It adds an optional artifact only when a real problem asks for it: someone could not act, or something failed, for lack of it; or a person, a contract or a regulation asks for it. The task records the problem next to the artifact.

When the change creates or updates an artifact other than questions and cases, its task has a section **Artifacts**: a table with each one, whether it is created or updated, and the reason (the condition it meets, the change that touches it or the problem that asked for it). Whoever takes the change writes it, and a person can review it there. The work unit is the task of the task tool (task-map) or the issue of the organization's tool.

### How a component is built

By default a component is built from its task: the order, the decisions it cites and its cases, written before the code when the behavior is already decided. Whoever codes stops the task with its cause (missing, contradiction, ambiguity) when something is not said, instead of assuming it. What follows applies when the project uses the ImplementationSpecification and the roles.

A component is then built from its ImplementationSpecification once its Coverage is complete, or with the gaps a person accepted. Each role creates its own tasks in the work unit of the change:

- **QA** writes the acceptance cases of the TestExecutionGuide from the requirements, the decision logic and the contracts, before the code. What a generator already verifies with its own tests counts as solved; whoever codes writes the internal unit tests.
- **Construction** splits the component into construction tasks, subtasks of the work unit. Each one is a stretch that ends with cases passing: its order references by identifier the acceptance criteria, rules and operations of the specification it covers, and its done criterion names the cases. Every criterion, rule and operation of the specification is assigned to a task. The dependencies give the waves of the plan.
- **Whoever codes** stops the task with its cause (missing, contradiction, ambiguity) when the specification does not say something, instead of assuming it, and records a Signal for the role that provides the artifact; the task waits for it.
- **Others verify.** QA runs the cases. An agent of Construction that did not code the task, with a clean context and only the task, the specification with its references and the change, reviews whether the change meets what was assigned to it, whether it does something not asked for, and whether what it does not meet appears among the gaps. Both results go to the Log of the task, which closes with that evidence; a person with authority over Construction accepts it.

Each gap of the Coverage is resolved by the role that provides the missing artifact, and the construction tasks that need it wait until it is resolved; a gap found while coding reaches that role as a Signal. The TODO.md of the component is optional: a view of its open work generated from the tasks (the `todo` command of task-map), not a list of its own.

---

## 4. Techniques of the domain

Besides the techniques of the framework, software development uses these techniques of its own:

| Technique | Text type | Description |
|---|---|---|
| **ADR structure** | Argumentative | Organizes a decision into context, decision, status and consequences, according to Michael Nygard, *Documenting Architecture Decisions* (2011). |
| **OpenAPI, AsyncAPI, Protocol Buffers or WSDL specification** | Descriptive | Machine-readable specification of an interface between systems: operations, messages and data schemas. |
| **STRIDE** | Descriptive | Classification of threats into spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege (Kohnfelder and Garg, Microsoft, 1999). |
| **Class, state and deployment diagram** | Descriptive | [UML](https://www.omg.org/spec/UML/) (OMG) diagrams for the structure, the states and the physical distribution of the system. |
| **Entries according to *Keep a Changelog*** | Narrative | Convention for the Changelog: one entry per version, with the changes grouped by type. |

---

## 5. Currency

The currency attribute of the framework (section 6) is expressed in this domain with the mechanism that each medium offers:

| Medium | Mechanism |
|---|---|
| OpenAPI | The `deprecated` field in operations, parameters and schemas |
| AsyncAPI and JSON Schema | The JSON Schema `deprecated` annotation in the schemas |
| Protocol Buffers | The `deprecated` option |
| WSDL | Lines in the `documentation` element, as the API sheet states: the format has no mechanism of its own |
| GraphQL | The `@deprecated(reason:)` directive |
| HTTP interfaces at runtime | The `Deprecation` header (RFC 9745), with the date from which it is obsolete, and the `Sunset` header (RFC 8594), with the retirement date |
| A2A and MCP | The ArtifactCatalog |

The ArtifactCatalog or an extension of the medium itself records the obsolescence data that a medium does not support, such as the replacement or the note. The replacement is always referenced by identifier.

Published interfaces, that is, the APIs that other systems consume, are the most frequent case of obsolescence with a transition period: their consumers need time to move to the replacement, and the retirement date tells them until when they can keep using them.

### Branches

When the project works with more than one branch, its branching strategy is a decision, in a Question or, when the project uses them, in an ArchitectureDecision: which branch is the delivery branch, when a work unit opens its own branch and how it is integrated. Configuration and Change Management applies it. The work unit records the branch where it lives: the task in the task tool (the `branch` field of task-map) or the issue of the organization's tool. Including the work unit in a branch created for another one is decided by Configuration and Change Management and recorded in the work unit that joins, with the branch and the reason. What is integrated into the delivery branch is current; what lives only in a work branch is proposed (section 6 of the framework, Currency and branches).

### Recipient check

The recipient check of the framework (section 6) is optional, like the artifacts it checks. When the project uses it, it applies in this domain to the ArchitectureDecision, the FunctionalRequirement, the NonFunctionalRequirement and the DecisionLogic when they move to `accepted`, and to the triggered review of the accumulative artifacts. In the four types by states it is recorded in the header fields `recipient-check`, with the date, and `recipient-roles`, with the requiring roles that found no open lack; in the accumulative artifacts, its result goes with the review. The authority hook (`hooks/authority_guard.py`) warns the person when an artifact moves to `accepted` without `recipient-check`, and does not block the change. The recipient-check skill runs it with one agent of each requiring role.

---

## Background

| Background | Contribution |
|---|---|
| **IETF, RFC 9745 and RFC 8594** | Standard mechanisms to declare the obsolescence and the retirement date of an HTTP resource. |
| **ISO/IEC/IEEE 12207** and **RUP** | Technical processes of the software life cycle and disciplines of the unified process, which serve as reference for the set of roles. |
| **ISO/IEC/IEEE 15289** | Content of the life cycle artifacts by generic types (description, plan, policy, procedure, report, request, specification), linked to the processes of ISO/IEC/IEEE 15288 and 12207. |
| **Architecture Decision Records** (Michael Nygard, 2011) | Structure to record architecture decisions: context, decision, status and consequences. |
| ***Site Reliability Engineering*** (Google, 2016) and **ITIL 4** | Reference for the Operations role and its artifacts. |
| ***The New SDLC With Vibe Coding*** (Google, 2026) | Software development with agents: the context they need and verification as the focus of the work. |

---

## References

- ISO/IEC/IEEE 12207, *Systems and software engineering — Software life cycle processes*.
- Philippe Kruchten, *The Rational Unified Process: An Introduction*.
- ISO/IEC/IEEE 15289, *Systems and software engineering — Content of life-cycle information items (documentation)*.
- Michael Nygard, *Documenting Architecture Decisions*, 2011: <https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions>
- Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (eds.), *Site Reliability Engineering*, Google, 2016: <https://sre.google/books/>
- Axelos, *ITIL 4*.
- Loren Kohnfelder and Praerit Garg, *The Threats to Our Products* (STRIDE), Microsoft, 1999.
- *Keep a Changelog*: <https://keepachangelog.com/>
- IETF, RFC 9745, *The Deprecation HTTP Response Header Field*: <https://www.rfc-editor.org/rfc/rfc9745>
- IETF, RFC 8594, *The Sunset HTTP Header Field*: <https://www.rfc-editor.org/rfc/rfc8594>
- OpenAPI Initiative, *OpenAPI Specification*: <https://spec.openapis.org/oas/latest.html>
- *AsyncAPI Specification*: <https://www.asyncapi.com/docs/reference/specification/latest>
- Google, *Protocol Buffers*: <https://protobuf.dev/>
- W3C, *Web Services Description Language (WSDL) 1.1*: <https://www.w3.org/TR/2001/NOTE-wsdl-20010315>
- *Agent Skills Specification*: <https://agentskills.io/specification>
- OMG, *Decision Model and Notation (DMN)*: <https://www.omg.org/spec/DMN/>
- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
- Addy Osmani, Shubham Saboo and Sokratis Kartakis, *The New SDLC With Vibe Coding*, Google, 2026. Authors' summary: <https://addyosmani.com/blog/new-sdlc-vibe-coding/>
