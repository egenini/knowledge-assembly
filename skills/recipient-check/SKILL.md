---
name: recipient-check
description: Runs the recipient check of an artifact (Knowledge Assembly, section 6) - one agent of each role that requires it, with a clean context and only the artifact and its references, says what it would do with the artifact and what it lacks, block by block - and records the result in the artifact. Use before a requirement, a decision logic or an architecture decision moves to accepted, in the triggered review of an accumulative artifact, when the authority hook warns that an artifact has no recipient check, or when someone asks whether the roles that receive an artifact can act on it.
metadata:
  version: "0.1"
  derived-from: knowledge-assembly.md
---

# Recipient check

The acceptance criteria of a sheet check each block on its own. The recipient check checks the whole artifact against the purpose that makes it exist: that each role that requires it can act on it. It informs the acceptance and does not replace it.

## Authority

Whoever runs the check acts in the role that provides the artifact. The agents of the requiring roles return findings; the providing role corrects the artifact or opens questions; a person with authority over the providing role sees the result and decides on the acceptance, also with open lacks. The check never changes the status of the artifact.

## Steps

1. Identify the artifact and its type, and read the sheet of the type (`artifacts/<Type>.md` in the framework, or the sheet the project uses). Take the recipients from the **Requiring roles** row; they are the roles that take the check. Leave out the providing role unless the sheet names it as requiring.
2. Gather the context: run `artifact-index context <ID>` when the project has the artifact-index skill; otherwise list the artifacts the artifact references by identifier. The context goes to the agents as paths, not as a summary of yours.
3. Launch one agent per requiring role, in parallel, each with the prompt of `references/prompt.md`. Use the subagent of the role when it exists (`analysis`, `architecture`, `design`, `construction`, `qa`, `security`, `operations`, `deployment`, `configuration-management`); otherwise a general agent that loads the skill of the role (`<role>-role`). An agent that wrote or edited the artifact in this session does not take the check.
4. Read each answer. A role passes when its plan is concrete and it reports no lack, or only lacks that the artifact does not have to cover according to its sheet (say why). Check each reported lack against the artifact: a lack that the artifact does cover is a misreading, and the role is asked again with the block named.
5. Report to the person with the table of Result structure.
6. For each open lack: the providing role corrects the artifact, or opens a question with the question-map skill when the lack needs a decision. After a correction, run the check again for the roles whose lacks were corrected.
7. Record the result in the header of the artifact (Output format). When the person accepts with open lacks, the roles with lacks stay out of `recipient-roles` and the open questions are named in the report.

## Result structure

| Block | Content | Acceptance criterion |
|---|---|---|
| Report | One row per requiring role: what it would do (in one or two lines), its lacks with their block, and passes or not | Each lack names a block and says what is missing; each plan is concrete enough to show what the role understood. |
| Record | Header fields `recipient-check` and `recipient-roles` | `recipient-check` is the date of the last check, in YYYY-MM-DD format; `recipient-roles` lists the requiring roles that found no open lack. |

## Output format

Report to the person:

```markdown
Recipient check of RF-112 (Architecture, Design, QA):

| Role | What it would do | Lacks | Passes |
|---|---|---|---|
| Design | Add the lookup to the DeliveryNote screen and the query to API-03 | — | Yes |
| QA | Write cases for the three scenarios and the error case | Behavior: what happens with a cancelled note | No |
| Architecture | No structural impact; the lookup uses API-03 | — | Yes |
```

Record in the header of the artifact:

```yaml
recipient-check: 2026-12-13
recipient-roles: [Architecture, Design]
```

In an accumulative artifact without a header, the report goes with the review that triggered the check (the delivery, the change) and nothing is written in the artifact.

## Special cases

| Situation | What to do |
|---|---|
| The sheet has no Requiring roles row | Take the roles from the table of artifacts by role of the domain; if none requires it, the artifact has no recipient and may not need to exist (sufficiency, section 6). Tell the person. |
| The recipients are only people (Presentation, UserGuide) | Run the check with an agent as an approximation and say so in the report; propose that a person who does not know the system reads it. |
| A requiring role has no agent and no role skill | Use a general agent with the role's description from the domain, and say so in the report. |
| A referenced artifact is missing or obsolete | Report it as a lack of the block that references it; artifact-index check finds these too. |
| The artifact changed after the last check | The check is out of date: run it again before the next acceptance. |
| The person asks to accept without the check | It is their decision: the authority hook warns and does not block. Leave `recipient-check` absent. |
