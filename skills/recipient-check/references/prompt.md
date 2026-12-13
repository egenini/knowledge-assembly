# Prompt for each requiring role

Fill in the brackets and send it to one agent per role. Send nothing else: the agent must not know the conversation in which the artifact was written.

```text
You act in the {Role} role. You receive an artifact that your role requires, and you must act on it as your role does in its work: {what the role does with this type, from the sheet or the role, for example "design how the system meets it" for Design and a FunctionalRequirement}.

Artifact: {path of the artifact}
Its sheet (what each block must contain): {path of the sheet}
Context, the artifacts it references: {paths, or the output of artifact-index context}

Read only these files and the ones they reference by identifier. Do not ask anyone and do not assume what is not written.

Answer in this format:
1. What you would do with this artifact, as a concrete plan in up to five steps, naming the blocks and the referenced artifacts you would use.
2. What you lack to do it: each lack with the block where it should be and what is missing. Write "none" when nothing is missing.
3. Anything ambiguous: a sentence you could read in two ways, with both readings.

Do not judge the style and do not propose rewrites; report only what stops you from acting or makes you guess.
```
