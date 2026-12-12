---
name: user-guide
description: Writes and updates the user guide (UserGuide) for end users - one task per page in docs/user-guide/ or the organization's help system, with prerequisites, steps on the interface with the exact names of buttons, fields and messages in each language, the result and frequent problems. Use when a requirement or screen that users see is added or changes, when users need to know how to do a task, or when the user guide must be checked against the interface.
metadata:
  version: "1.0"
  derived-from: artifacts/UserGuide.md
---

# User guide

The UserGuide tells end users how to use the system, one task per page. Each page is a Markdown file with images in `docs/user-guide/`, or lives in the organization's help system.

## Authority

Whoever drafts acts in the Design role; the design-role skill says when Design steps in and with what authority. You deliver every page and every update as a proposal; a person with authority over Design accepts it.

## Write or update a page

1. Gather the sources: the functional requirements, the UIModel with its messages, and the activity models.
2. Name the task in the user's words, as an action.
3. Write the prerequisites, the steps (each with the interface element exactly as it appears and its result) and the result the user recognizes.
4. Add the messages the user may see and what to do with each, in the words of the UIModel.
5. Write the page in each language of the interface.
6. Apply `references/writing-rules.md` and deliver it as a proposal, in the same delivery as the interface change.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Task | Page title | Names a task of the user in their words. | Yes |
| Before you start | `## Antes de empezar` / `## Before you start` | The user meets the conditions before the first step. | When the task has prerequisites |
| Steps | `## Pasos` / `## Steps` | Each step names the interface element as it appears and its result; the user completes the task without help. | Yes |
| Result | `## Resultado` / `## Result` | The user knows they are done. | Yes |
| Frequent problems | `## Problemas frecuentes` / `## Frequent problems` | Each message appears with the text the user sees. | Optional |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The interface is not built yet | Write from the UIModel and mark the page to check against the built interface. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
