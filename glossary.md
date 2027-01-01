# Glossary

The terms of Knowledge Assembly, with their Spanish name in the working version of the framework. It is the framework's own Diccionario (Glossary): every translation, sheet, role and skill uses these terms. Spanish names come from the translation decision recorded in the framework's question C-009.

| Term | Spanish | Definition | Avoid | Source | Related |
|---|---|---|---|---|---|
| Activity model | Actividades | Model of a business process or use case: its steps, the actor of each one, the decisions that change the path and their results, as a UML activity diagram or BPMN. | Flow diagram | Domain table | Decision logic |
| Analysis | Análisis | Role that owns the need the system must meet and its rules. |  | Domain table, section 1 |  |
| API | API | Specification of an interface the system exposes to other systems, as OpenAPI, AsyncAPI, Protocol Buffers or WSDL. | Contract (alone) | Domain table | Shared resource, Consumer registry |
| Architecture | Arquitectura | Role that owns the structure of the system, its boundaries and its relation to other systems. |  | Domain table, section 1 |  |
| Architecture decision | DecisiónArquitectura | Record of a decision that affects the structure of the system, its boundaries or its relation to other systems, with context, options, decision and consequences (ADR, Nygard). | ADR (as the artifact name) | Domain table | Role, Authority |
| Artifact | Artefacto | Communication artifact: unit that carries knowledge from whoever produces it to a recipient, a person or an agent, for a need, in whatever medium. |  | Framework, section 1 | Sheet, Recipient, Need, Medium |
| Artifact catalog | CatálogoArtefactos | General type and concrete artifact that says which artifacts a system has, where each one is, who provides it and whether it is current; also lists incorporated artifacts and external sources. | Index | Framework, section 2 | External source, Intake report |
| Authority | Autoridad | Power of a person in a role to accept, replace or discard an artifact's declarative content; an agent proposes and never accepts. | Approval (alone) | Framework, section 5 | Role, Question |
| Block | Bloque | Part of an artifact with its own content, text type, text function and technique. | Section (as a synonym) | Framework, section 3 | Sheet, Technique |
| Changelog | RegistroCambios | Record of the changes of each version of the system, following Keep a Changelog. | Release notes | Domain table | Configuration and Change Management |
| Class model | Clase | Model of the structure of a component's code: classes or modules, responsibilities and dependencies. |  | Domain table | Implementation specification |
| Configuration and Change Management | Gestión de configuración y cambios | Role that owns versions, deliveries and the control of changes. |  | Domain table, section 1 |  |
| Configuration guide | GuíaConfiguración | How-to guide with every parameter the system reads, its value or source in each environment and how to apply it. |  | Domain table | Runtime environment guide |
| Construction | Construcción | Role that owns the implementation. |  | Domain table, section 1 |  |
| Consumer registry | RegistroConsumidores | Record of which component consumes which interface of another system and which operations or resources it uses. |  | Domain table | API, Shared resource |
| Currency | Vigencia | Whether an artifact still describes the system; an artifact that no longer does is obsolete. | Validity | Framework, section 6 | Life cycle |
| Data model | Datos | Model of what the system persists: tables or collections, fields, keys, relations, sensitivity and retention. | Database schema (as a synonym) | Domain table | Domain model |
| Decision logic | LógicaDecisión | Artifact that sets which result corresponds to each combination of conditions, as a DMN decision table; its origin is the system or an external source. | Business rules (alone) | Domain table | External source |
| Deployment | Despliegue | Role that owns putting the system into service. |  | Domain table, section 1 |  |
| Deployment model | Despliegue (modelo) | Model of the physical distribution of the system: nodes, environments, components and connections. |  | Domain table | Runtime environment guide |
| Design | Diseño | Role that owns how each part of the system is solved inside. |  | Domain table, section 1 |  |
| Development environment guide | GuíaEntornoDesarrollo | How-to guide that prepares an environment to work on the system. |  | Domain table | Runtime environment guide |
| Domain model | Dominio | Model of the business concepts the system handles, their attributes and relations, using the terms of the glossary. |  | Domain table | Glossary |
| Example | Ejemplo | General type: a complete, real instance of an artifact that shows how it is written. | Sample | Framework, section 2 | Sheet |
| Explanation | Explicación | General type that helps to understand why something is as it is (Diátaxis). |  | Framework, section 2 | Architecture decision, Incident analysis |
| External source | Fuente externa | Artifact with another owner that the system uses but does not incorporate; it is referenced, hashed and verified before use. |  | Framework, section 5 | Artifact catalog |
| Framework Management | Gestión del marco | Role that owns the framework itself: its application to each domain, sheets, roles, skills and subagents, and their improvement. |  | Framework, section 5 | Improvement |
| Functional requirement | RequisitoFuncional | One capability the system offers, with its need, behavior and acceptance criteria. | User story (as a synonym) | Domain table | Decision logic, Test execution guide |
| General type | Tipo general | Type of artifact by purpose (tutorial, how-to guide, reference, specification, explanation, artifact catalog, glossary, example, record) from which concrete artifacts derive. |  | Framework, section 2 | Need |
| Glossary | Diccionario | General type and concrete artifact with the terms a system uses and their meaning in it: the language every role and agent shares. | Dictionary | Framework, section 2 | Domain model |
| Good-practices guide | GuíaBuenasPrácticas | How-to guide with the practices the team adopts for a technology, each with its reason and an example. | Coding standard (alone) | Domain table | Class model |
| How-to guide | GuíaPráctica | General type that tells how to accomplish a task (Diátaxis). | Manual | Framework, section 2 | Tutorial |
| Implementation specification | EspecificaciónImplementación | Composite artifact with everything whoever codes a component needs, and a coverage block with what is solved and what is missing. |  | Domain table | Skill |
| Incident analysis | AnálisisIncidente | Blameless explanation of why an incident happened and what changes to prevent it. | Postmortem (as the artifact name) | Domain table | Incident log |
| Incident log | RegistroIncidentes | Record of each incident in order: detection, impact, actions and resolution. |  | Domain table | Incident analysis |
| Intake report | InformeIncorporación | Record of an incorporation of existing artifacts not made according to the framework: what was reviewed, the evaluation against each sheet, the decisions and the confirmations. |  | Domain table | Artifact catalog, External source |
| Knowledge assembly | Ensamble de conocimiento | Root composite artifact that gathers the communication artifacts about a system, of the types that cover each need, to communicate to each recipient what it needs to act. The framework, Knowledge Assembly, describes it and gives the sheets to build it. | Documentation (as its name) | Framework, section 2 | Artifact, Specification |
| Life cycle | Ciclo de vida | How an artifact evolves: accumulative, by states, or integrated into another artifact when delivered. |  | Framework, section 6 | Currency |
| Medium | Soporte | The form an artifact takes and where it lives: a document, a formal specification such as an OpenAPI contract, a model in a modeling tool, a diagram, a video. | Format (alone) | Framework, section 6 | Structure, Artifact |
| Monitoring catalog | CatálogoMonitoreo | Reference of what is observed of the system: metrics, logs and alerts with their thresholds and procedures. |  | Domain table | Service objectives, Operations guide |
| Need | Necesidad | What a recipient needs from an artifact: learn, accomplish a task, look up, understand, know what happened, know the limits, verify the result. | Purpose (alone) | Framework, section 2 | General type |
| Non-functional requirement | RequisitoNoFuncional | One measurable quality condition, written as a quality attribute scenario. |  | Domain table | Service objectives |
| Obligation | Obligatoriedad | Whether a project uses an artifact by default, on a condition or optionally; inside an artifact, whether a block is mandatory, conditional or optional. |  | Framework, section 6 |  |
| Operations | Operación | Role that owns the daily running of the system, its observation and its service levels. |  | Domain table, section 1 |  |
| Operations guide | GuíaOperación | How-to guide with the operations procedures, one per situation (runbook). | Runbook (as the artifact name) | Domain table | Monitoring catalog |
| Presentation | Presentación | Explanation that tells a person who does not know a system what problem it solves, how it looks in use, what they can do with it, what it does not do and how to start; it is the README of the repository. | README (as the artifact name) | Domain table | User guide, Skill |
| QA | QA | Role that owns quality assurance: that the system meets what was specified. |  | Domain table, section 1 |  |
| Question | Cuestión | Record of a topic of work as an open question, with context, current state, positions and decision; questions form a graph (IBIS). | Issue, Topic | Domain table | Authority |
| Recipient | Receptor | Who receives an artifact: a person or an agent. | Audience | Framework, section 2 | Need |
| Recipient check | Prueba del receptor | Check that each role that requires an artifact can act on it, done by an actor of that role who did not write it, before the artifact is accepted. | Review (alone) | Framework, section 6 | Recipient, Authority, Sufficiency |
| Record | Registro | General type that tells what happened, in order. | Log (alone) | Framework, section 2 | Changelog, Incident log |
| Reference | GuíaReferencia | General type that describes something to look it up (Diátaxis). |  | Framework, section 2 | Specification |
| Role | Rol | Set of concerns, situations and authority that a person or an agent exercises; also the artifact that describes it and is the source of its role skill. | Actor (as a synonym) | Framework, section 5 | Authority, Skill |
| Runtime environment guide | GuíaEntornoEjecución | How-to guide that creates an environment where the system runs. |  | Domain table | Deployment model |
| Scope | Alcance | What an artifact covers: a work unit, the system or an event. |  | Framework, section 6 |  |
| Security | Seguridad | Role that owns threat management and data protection. |  | Domain table, section 1 |  |
| Sequence model | Secuencia | Model of an interaction between components or systems in the order of its messages. |  | Domain table | API |
| Service objectives | ObjetivosServicio | Committed service levels (SLI, SLO, SLA) with their targets and error budgets. |  | Domain table | Monitoring catalog |
| Shared resource | RecursoCompartido | Description of what a system shares with others without an interface contract: files, tables or copied elements. |  | Domain table | Consumer registry |
| Sheet | Ficha | Description of a concrete artifact type: its attributes, blocks, sources and acceptance criteria, own rules and an example. | Template (as a synonym) | Framework, section 3 | Block, Skill |
| Signal | Señal | Record of a problem that a role finds in an artifact another role provides, addressed to the role that resolves it, with its kind, artifact, block and resolution; kept to count the ones that repeat. | Ticket, bug (as synonyms) | Framework, section 5 | Role, Question |
| Skill | Skill | Composite artifact that tells an agent how to perform a task or produce an artifact, following the Agent Skills specification. |  | Domain table | Sheet, Role |
| Specification | Especificación | General type and composite artifact that gathers what must be met. |  | Framework, section 2 | Reference |
| State model | Estado | Model of the life cycle of an entity: states, events and transitions. |  | Domain table | Domain model |
| Sufficiency | Suficiencia | Whether an artifact contains everything its recipient needs for the need it serves. | Completeness | Framework, section 6 |  |
| Technique | Técnica | Concrete form of expressing a block: a table, a diagram, step-by-step text. |  | Framework, section 3 | Block |
| Test execution guide | GuíaEjecuciónCasos | How-to guide with the cases that verify each requirement, rule and contract, how to run them and their evidence. | Test plan | Domain table | Functional requirement |
| Text function | Función textual | What a text does to its recipient: informative, appellative, binding, contact, declarative. |  | Framework, section 4 | Text type |
| Text type | Configuración textual | How a text is organized: narrative, descriptive, expository, argumentative, instructive. |  | Framework, section 3 | Text function |
| Threat model | ModeloAmenazas | Reference of the assets, the threats to them (STRIDE) and the controls that protect them. |  | Domain table | Non-functional requirement |
| Tutorial | Tutorial | General type that teaches by doing (Diátaxis). |  | Framework, section 2 | How-to guide |
| UI model | UI | Model of the user interface: navigation, screens and messages. |  | Domain table | User guide |
| User guide | GuíaDeUso | How-to guide that tells end users how to use the system, one task per page. | Manual | Domain table | UI model |
