---
name: glossary
description: Keeps the project glossary (Glossary), the business terms the system uses with their meaning in it - the ubiquitous language every role and agent shares - as a table of term, definition by genus and difference, synonyms to avoid, source and related terms. Use when an artifact or a conversation uses an undefined term, a term with two meanings or a synonym of a defined term, when a requirement or domain model introduces a new business concept, or when the glossary must be validated.
metadata:
  version: "1.0"
  derived-from: artifacts/Glossary.md
---

# Glossary

The Glossary defines the business terms the system uses, with the meaning they have in it. It is a single Markdown file, `glossary.md`, at the root of the folder that holds the project's artifacts, with one table row per term in alphabetical order.

## Authority

Whoever drafts acts in the Analysis role; the analysis-role skill says when Analysis steps in and with what authority. You deliver every new term and every change as a proposal; a person with authority over Analysis accepts it.

## Add or change a term

1. Gather the sources: what the person with the need said, the user guide (UserGuide), the decision logic from external sources, and the artifacts where the term appears.
2. Look the term up in `glossary.md`, also among the synonyms to avoid. If it is there, use it; if its meaning in the conversation differs, it is a second term with its own name.
3. Write the definition by genus and difference: what kind of thing it is and what sets it apart from the others of its kind, without using the term itself.
4. Add the synonyms to avoid, the source when the term comes from a norm or agreement, and the related terms.
5. Keep the table in alphabetical order.
6. Point out the artifacts that use the term with another meaning or use an avoided synonym.
7. Apply `references/writing-rules.md` and deliver it as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Terms | Table with the columns Term, Definition, Avoid, Source, Related (in the language of the project) | Each definition names the genus and the difference, is understood without knowing the system and does not use the defined term. Each term has one meaning, and each avoided synonym points to the term in use. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The business uses one word with two meanings | Record two terms with distinct names and point out the artifacts that mix them. |
| A term comes from a norm or an agreement | Copy its definition and cite the source. |
| The project has no `glossary.md` | Create it with the first term. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
