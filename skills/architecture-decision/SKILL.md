---
name: architecture-decision
description: Drafts, replaces and checks architecture decisions (ArchitectureDecision, architecture decision records or ADR) - one decision per file with its context, considered options, decision, rationale and consequences, according to Nygard's ADR structure. Use when a decision affects the structure of the system, its boundaries or its relation to other systems and must be recorded, proposed or replaced; when asked which architecture decisions are in force; or when validating the decision records of a project.
compatibility: Requires Python 3.8 or later (standard library only).
metadata:
  version: "1.1"
  derived-from: artifacts/ArchitectureDecision.md
---

# Architecture decision

Each decision is a Markdown file with a YAML front matter header in the folder `architecture-decisions/` of the project, named `DA-NN-title.md`. The script `scripts/architecture_decision.py` (in this skill's folder) creates a decision with the next id, lists them and validates them. Run it from the project root. It holds the rules only; `file_store.py` reads and writes the files, and another support (a model, a database) gets its own store with the same methods.

```
python <skill folder>/scripts/architecture_decision.py [--lang en|es] new "Title" [--replaces DA-NN] [--related DA-NN,DA-NN]
python <skill folder>/scripts/architecture_decision.py list [--status accepted]
python <skill folder>/scripts/architecture_decision.py check
```

Write the content in the language of the conversation. On the first `new` of a project pass `--lang` to match it; later runs detect it from the existing files.

## Authority

Whoever drafts acts in the Architecture role; the architecture-role skill says when Architecture steps in and with what authority. An agent delivers every decision with `status: proposed`. Only a person with authority over Architecture moves it to `accepted`, `deprecated` or `superseded`. The framework's authority hook asks the person to confirm those changes in the main session and denies them to subagents.

## Draft a decision

1. Gather the sources: what Architecture requires (FunctionalRequirement, NonFunctionalRequirement, DomainModel, ThreatModel, ServiceObjectives, the decisions in force from `list --status accepted`) and the conversation between the roles.
2. Check that it is a single decision. Two decisions taken together are two files, related to each other.
3. Run `new "Title"`, with the title stating the decision.
4. Fill the sections in order, meeting the acceptance criteria below. Cite each source by its identifier.
5. Apply `references/writing-rules.md`.
6. Run `check` and fix every error; empty required sections show as warnings.
7. Before the person accepts it, run the recipient check with the recipient-check skill (Architecture, Design, Construction, Security, Configuration and Change Management) and give the person its report with the proposal. The check writes `recipient-check` and `recipient-roles` in the header; the authority hook warns when it moves to `accepted` without them.
8. Deliver it as a proposal, with the sources used and the report of the check. When the person accepts it, set `status: accepted`.

## Replace a decision

The content of an accepted decision is kept. A change is a new decision:

1. Run `new "Title" --replaces DA-NN` and draft it as above; its Context says what changed.
2. When the person accepts the new one, set it to `accepted`, and set the replaced one to `superseded` with `replaced-by` pointing to the new one. Change nothing else in the replaced one.
3. Run `check`.

A decision that stops applying without a replacement becomes `deprecated`, with the reason in a new decision or in the conversation that the person accepts.

## Structure

| Block | In the file (English / Spanish heading) | Acceptance criterion |
|---|---|---|
| Title | `title` and the `# DA-NN · title` heading | States the decision taken and is understood on its own. |
| Status | `status`: `proposed`, `accepted`, `deprecated`, `superseded` | Takes a value of the list; `superseded` has `replaced-by`. Only a person sets anything but `proposed`. |
| Context | `## Context` / `## Contexto` | Names each force that conditions the decision and cites the artifact it comes from; someone who missed the conversation understands why a decision was needed. |
| Considered options | `## Considered options` / `## Opciones consideradas` | Each option is viable in the context and evaluated with the same criteria. Conditional: there is more than one viable option. |
| Decision | `## Decision` / `## Decisión` | One affirmative sentence, verifiable in the system. |
| Rationale | `## Rationale` / `## Justificación` | Relates the decision to each force of the context. |
| Consequences | `## Consequences` / `## Consecuencias` | Each consequence names the role it affects (Architecture, Design, Construction, Security, Configuration and Change Management); includes those that restrict, not only those that enable. |
| Relations | `replaces`, `replaced-by`, `related` | Each relation uses the id of an existing decision (`check`). |
| Recipient check | `recipient-check` (date), `recipient-roles` | The date of the last check, and the requiring roles that found no open lack (recipient-check skill). Written before `accepted`. |

A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The project has no `architecture-decisions/` folder | `new` creates it. |
| A source required by the context does not exist (for example, no ServiceObjectives) | Write the context with what exists and report the missing source to the person; do not invent the force. |
| Only one option was viable | Leave Considered options empty; the Rationale says why there was no alternative. |
| The decision was taken before and is only being recorded | Draft it as usual; the Context says when it was taken. The person accepts it. |
| The organization models in Enterprise Architect | The model rules; the text follows its identifiers. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
