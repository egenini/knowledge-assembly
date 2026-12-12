---
name: development-environment
description: Writes and fixes the development environment guide (DevelopmentEnvironmentGuide) in docs/development-environment.md - the tools with their versions, the steps or the script or dev container that prepare a local or remote environment, the usual commands to build, test and run, a verification and frequent problems. Use when someone or an agent sets up an environment to work on the system, when a setup step is missing or fails, when tools or dependencies change, or when the guide must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/DevelopmentEnvironmentGuide.md
---

# Development environment guide

The DevelopmentEnvironmentGuide states how to prepare an environment to work on the system, from getting the code to building, testing and running it. It is `docs/development-environment.md` in the system's repository, plus a script or a dev container definition when the procedure can be automated.

## Authority

Whoever drafts acts in the Construction role; the construction-role skill says when Construction steps in and with what authority. You deliver the guide and every fix as a proposal; a person with authority over Construction accepts it.

## Write or fix the guide

1. Gather the sources: the good-practice guide (GoodPracticesGuide), the architecture decisions on tools and versions, the runtime environment guide (RuntimeEnvironmentGuide) for local services, and the component specifications.
2. List the tools with their versions and the access needed.
3. Write the preparation steps, each with its command; automate what can be automated (script, dev container) and make the guide invoke it.
4. Write the usual commands (build, test, run, lint) and a verification that the environment compiles and passes the tests.
5. When you can, follow the guide in a clean environment and fix what fails.
6. Apply `references/writing-rules.md` and deliver it as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Prerequisites | `## Requisitos previos` / `## Prerequisites` | Each tool has its version, and whoever starts has every access before the first step. | Yes |
| Preparation | `## Preparación` / `## Preparation` | Someone who does not know the project gets the environment ready by following the steps, without asking. | Yes |
| Usual commands | `## Comandos habituales` / `## Usual commands` | Commands are copied and run as they are. | Yes |
| Verification | `## Verificación` / `## Verification` | A command confirms that the environment builds and passes the tests. | Yes |
| Frequent problems | `## Problemas frecuentes` / `## Frequent problems` | Each symptom has a solution that can be applied. | Optional |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A step fails or is missing while you follow the guide | Fix the guide with the step that worked; that is part of the task. |
| The procedure can be automated | Write or update the script, and make the guide invoke it. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `docs/development-environment.md` | Create it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
