---
name: runtime-environment
description: Writes and fixes the runtime environment guide (RuntimeEnvironmentGuide) in docs/runtime-environment.md - which environment it creates and how it matches the deployment model, prerequisites, the creation steps or the infrastructure as code (Docker Compose, Terraform, Helm), a verification and the removal of temporary environments. Use when an environment where the system runs must be created or recreated, when a deployment needs a step that is not written down, when the deployment model changes, or when the guide must be checked.
metadata:
  version: "1.0"
  derived-from: artifacts/RuntimeEnvironmentGuide.md
---

# Runtime environment guide

The RuntimeEnvironmentGuide states how to create an environment where the system runs: the infrastructure, the base software and the services it depends on. It is `docs/runtime-environment.md` in the system's repository; when infrastructure as code exists, that code is the source and the guide invokes it. The configuration of the system goes in the ConfigurationGuide.

## Authority

Whoever drafts acts in the Deployment role; the deployment-role skill says when Deployment steps in and with what authority. You deliver the guide and every fix as a proposal; a person with authority over Deployment accepts it.
Creating or changing a production environment needs the explicit authorization of that person.

## Write or fix the guide

1. Gather the sources: the deployment model (Despliegue) with its nodes and environments, the configuration guide (ConfigurationGuide) and the change log of the version to deploy.
2. Name the environment and the nodes of the model it creates.
3. Write the prerequisites and the creation steps; when infrastructure as code exists or can be written, the guide invokes it and explains what the code does not say.
4. Write a verification that each node and dependency responds, and the removal steps for a temporary environment.
5. Check that what the guide creates matches the deployment model; report differences to Architecture.
6. Apply `references/writing-rules.md` and deliver it as a proposal.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Environment | `## Entorno` / `## Environment` | Names the environment and the nodes of the deployment model it creates. | Yes |
| Prerequisites | `## Requisitos previos` / `## Prerequisites` | Whoever creates the environment has every access before the first step. | Yes |
| Creation | `## Creación` / `## Creation` | Someone who does not know the system creates the environment by following the steps, and the result matches the model. | Yes |
| Verification | `## Verificación` / `## Verification` | A command confirms that each node and dependency responds. | Yes |
| Removal | `## Eliminación` / `## Removal` | Leaves no orphan resources. | When the environment is temporary |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Special cases

| Situation | What to do |
|---|---|
| A step fails or is missing while you follow the guide | Fix the guide with the step that worked; that is part of the task. |
| The procedure can be automated | Write or update the script, and make the guide invoke it. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `docs/runtime-environment.md` | Create it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
