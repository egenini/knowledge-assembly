---
name: presentation
description: Writes and reviews the presentation of a system (Presentation), its README.md - for a person who knows nothing about it - with the problem it solves told as a situation, a short example of use, the capabilities in the reader's terms, its limits, how to start, what it works with, and the reference at the end. Use when a repository, a skill or a tool is about to be published or adopted by people who did not build it, when a capability is added, changed or removed, when someone asks what a system is for or what it can do, or when a README must be checked.
metadata:
  version: "0.1"
  derived-from: artifacts/Presentation.md
---

# Presentation

The Presentation tells a person who knows nothing about the system what problem it solves, how it looks in use, what they can do with it, what it does not do and how to start. It is the `README.md` at the root of the repository: whoever arrives reads it to decide whether the system serves them.

## Authority

Whoever writes acts in the Analysis role; the analysis-role skill says when Analysis steps in and with what authority. You deliver the Presentation as a proposal; a person with authority over Analysis accepts it.

## Write or review the Presentation

1. Gather the sources: the functional requirements (FunctionalRequirement), the user guide (UserGuide) or the instructions of use (for a skill, its SKILL.md), the Glossary, and an actual use of the system to take the example from.
2. Write the blocks in the order of Structure. Start from the situation of the reader; leave the mechanism (files, formats, internal design) for Reference.
3. Take the example from a real use, abridged to less than a screen, with what the person says or does and what they get.
4. Write each capability as an action of the person, with the terms of the Glossary, and check that a requirement or an instruction of use stands behind it.
5. Write the limits: what the system leaves out and, when something else covers it, what.
6. Follow Getting started yourself, or check that each step exists: whoever follows it reaches the result of the example.
7. Check that the description of the Skill (or the AGENTS.md) and the UserGuide name the same capabilities; point out the differences.
8. Apply `references/writing-rules.md` and deliver it as a proposal.

When reviewing an existing README, check each block against its acceptance criterion and report what is missing or out of order, with a proposed text.

## Structure

| Block | In the README | Acceptance criterion | Required |
|---|---|---|---|
| Name and summary | Title and one sentence | A person who reads only this sentence knows whether to keep reading. | Yes |
| Problem | Section with a short scenario | It describes a situation the reader recognizes, without terms of the system. | Yes |
| Example | Section with a dialogue or steps and their result | It shows the use and its result in less than a screen. | Yes |
| Capabilities | Section with a list of actions | Each one is an action of the person, in the terms of the Glossary, with a requirement behind it. | Yes |
| Limits | Section with a list | Each limit states what the system leaves out. | Yes |
| Getting started | Section with numbered steps and commands | Whoever follows it reaches the result of the example. | Yes |
| Combinations | Section with a list | Each one names the other system and what the reader gains. | When the system is designed to work with others |
| Reference | Final sections or links: commands, files, design, version, license | Each link leads to an existing artifact. | Yes |

Write the headings in the language of the repository. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The README already exists and mixes the blocks | Keep what meets a criterion, reorder it into the blocks and move the mechanism to Reference. |
| There are no requirements | Take the capabilities from the instructions of use and point out that they have no requirement. |
| The repository holds several products | Each product has its own Presentation; the README of the repository presents the whole and links to each one. |
| The project has the README in two languages | The source language holds the Presentation; the other one is its translation and is updated with it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
