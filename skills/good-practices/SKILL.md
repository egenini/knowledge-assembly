---
name: good-practices
description: Writes and updates the good-practice guide of a technology (GoodPracticesGuide) in docs/practices/ - its scope and version, each practice with its rule, reason and a code example, and the practices a linter or formatter verifies with their configuration. Use when a technology is adopted or upgraded, when a review finds a recurring problem that a practice would prevent, when a practice is discussed, or when the guide must be checked against the linter configuration.
metadata:
  version: "1.0"
  derived-from: artifacts/GoodPracticesGuide.md
---

# Good-practice guide

The GoodPracticesGuide gathers, for each technology, the practices the team adopts. Each technology has its own Markdown file in `docs/practices/` of the project or the organization; the rules a linter verifies live in its configuration, which the guide references.

## Authority

Whoever drafts acts in the Architecture role; the architecture-role skill says when Architecture steps in and with what authority. You deliver every practice and every change as a proposal; a person with authority over Architecture accepts it.

## Add or change a practice

1. Gather the sources: the architecture decisions, the non-functional requirements, the linter configuration and the problems found in reviews or incidents.
2. Write the practice as a rule that can be checked in the code, with its reason and an example that meets it.
3. If a linter or formatter can verify it, put it in the configuration and reference the rule from the guide.
4. Apply `references/writing-rules.md` and deliver it as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Scope | `## Alcance` / `## Scope` | Names the technology and its version. | Yes |
| Practices | `## Prácticas` / `## Practices` | Each practice can be checked in the code, states its reason and has an example. | Yes |
| Automatic verification | `## Verificación automática` / `## Automatic verification` | Each practice a linter verifies refers to its rule in the configuration. | When tools verify practices |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A practice has no reason anyone can state | Propose discussing it before adopting it. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
