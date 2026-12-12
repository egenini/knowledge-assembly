---
name: configuration-guide
description: Writes and checks the configuration guide (ConfigurationGuide) in docs/configuration.md - every parameter the system reads with its meaning, type, valid values, default, component and whether it can change in operation, its value or source in each environment (secrets only by where they are obtained), the steps to apply or change a value and a verification. Use when a component adds or changes a configuration parameter, when a new environment needs its values, when a deployment changes configuration, or when the guide must be checked against the code.
metadata:
  version: "1.0"
  derived-from: artifacts/ConfigurationGuide.md
---

# Configuration guide

The ConfigurationGuide states the parameters that configure the system and how to configure it. It is `docs/configuration.md` in the system's repository, with a table of parameters and a table of values per environment, plus a commented configuration file when the project has one. It has two owners: Construction keeps the parameters each component defines, and Deployment keeps the values of each environment.

## Authority

Construction keeps the parameters each component defines (construction-role skill) and Deployment keeps the values of each environment (deployment-role skill); act in the role that owns the part you change. You deliver every parameter and every value as a proposal; a person with authority over that role accepts it.

## Add or change a parameter (Construction)

1. Find in the code every parameter the component reads.
2. For each one, write its meaning, type, valid values, default, component and whether it can change in operation, with its effect.
3. Mark secrets as such; they never get a value in the guide.
4. Tell Deployment which values each environment needs, and make sure the change log of the version announces the new parameter.

## Set the values of an environment (Deployment)

1. For each parameter, write its value in the environment or where it is obtained (for example, a secret in the vault).
2. Write how the configuration is applied and how a value is changed, and a verification of the value the system took.

In both cases, apply `references/writing-rules.md` and deliver it as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Parameters | `## Parámetros` / `## Parameters` | Each parameter the code reads is there, with its meaning, type and valid values. | Yes |
| Values per environment | `## Valores por entorno` / `## Values per environment` | Each parameter has its value or source in each environment, and no secret appears. | Yes |
| Configuration steps | `## Pasos de configuración` / `## Configuration steps` | Whoever deploys applies or changes a value by following the steps. | Yes |
| Verification | `## Verificación` / `## Verification` | A command confirms the value the system took. | Yes |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| The code reads a parameter the guide does not list | Add it; report it as a gap if its meaning is unclear. |
| A value in the guide looks like a secret | Remove it, replace it with its source, and tell Security so it is rotated. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `docs/configuration.md` | Create it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
