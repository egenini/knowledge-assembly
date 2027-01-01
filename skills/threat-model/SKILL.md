---
name: threat-model
description: Drafts and reviews the threat model (ThreatModel) - the assets of the system, a data flow diagram with its trust boundaries, the threats to each element by STRIDE with likelihood and impact, the controls that mitigate them and the accepted risks. Use when a new asset, sensitive data or entry point appears, when an API, shared resource, external actor or deployment model changes, when an architecture decision affects exposure or data, when an incident compromises security, or when the threat model must be reviewed.
metadata:
  version: "1.1"
  derived-from: artifacts/ThreatModel.md
---

# Threat model

The ThreatModel describes the assets of the system, the threats that affect them and the controls that protect them. It is a Markdown file with a YAML header, `security/threat-model.md`, or lives in the organization's threat modeling tool. It is sensitive: keep it and share it only where the organization says; never copy it to external services.

## Authority

Whoever drafts acts in the Security role; the security-role skill says when Security steps in and with what authority. You deliver the model and every revision as a proposal; a person with authority over Security accepts it.
Accepting a risk is a person's decision: you propose it, and a person with authority over Security records it.

## When it is needed

The change exposes personal or sensitive data through a new entry point or to a new recipient, or a regulation requires a risk analysis. In other cases it is made when a person asks for it. A project that already has the model keeps it up to date with each change of what is exposed.

## Draft or revise the model

1. Gather the sources: the data model (DataModel) and its sensitive data, the API and SharedResource the system exposes, the deployment model (Despliegue), the architecture decisions and the non-functional requirements.
2. Set the scope: the part of the system and the version the model covers.
3. List the assets with their sensitivity.
4. Draw the data flow diagram: processes, stores, external actors, flows and trust boundaries. Mark every flow that crosses a boundary.
5. Walk each element with the six STRIDE categories (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege) and record each threat with its likelihood and impact.
6. Give each threat a control or propose it as an accepted risk. A control that requires a behavior of the system goes to Analysis as a NonFunctionalRequirement; a structural one goes to Architecture.
7. Apply `references/writing-rules.md` and deliver it as a proposal, with what you could not check.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Scope | `system-version` and `## Alcance` / `## Scope` | The reader knows which part of the system and which version it covers. | Yes |
| Assets | `## Activos` / `## Assets` | Each sensitive datum of the data model is an asset, with its sensitivity. | Yes |
| Data flow | `## Flujo de datos` / `## Data flow`, Mermaid diagram or the tool | Each API, SharedResource and external actor is in the diagram, and each flow that crosses a trust boundary is marked. | Yes |
| Threats | `## Amenazas` / `## Threats` | Each element was walked with the six STRIDE categories, and each threat has likelihood and impact. | Yes |
| Controls | `## Controles` / `## Controls` | Each threat has a control or is an accepted risk, and each control with system behavior has its NonFunctionalRequirement. | Yes |
| Accepted risks | `## Riesgos aceptados` / `## Accepted risks` | Each accepted risk names the person who accepted it and its review date. | When there are accepted risks |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

When the organization uses a threat modeling tool (for example OWASP Threat Dragon or Microsoft Threat Modeling Tool), the model lives there and this skill follows its elements. Installing a tool is the person's decision.

## Special cases

| Situation | What to do |
|---|---|
| The data model does not mark sensitive data | Mark what you can infer as unconfirmed and ask Design and Security. |
| A threat has no feasible control | Propose it as an accepted risk, with its likelihood and impact, for a person to decide. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
