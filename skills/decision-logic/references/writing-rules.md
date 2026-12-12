# Writing rules

## Common rules (artifacts/_writing-rules.md)

| Rule | Example |
|---|---|
| State things positively: each sentence says what something is or does. | "Billing publishes an event for each invoice", not a definition by what it lacks. |
| Headings state their content unambiguously. | "Consequences" |
| Cite the source of what comes from a standard or a known technique. | "according to ISO 9000:2015" |
| Use descriptive names; expand acronyms on first use unless unambiguous in the domain. | "QA (quality assurance)" |
| Write the result: the artifact holds the design in force; discarded alternatives go in Considered options. | |
| One block, one textual configuration and one function. | A procedure and its justification are two blocks. |
| Reference other artifacts by their stable identifier. | RF-112, OS-03, DA-07 |

## Rules of the DecisionLogic

- One question, one decision. A decision that needs another references it.
- Complete and unambiguous: every combination of inputs has a result, and the DMN hit policy resolves overlaps.
- The external source rules: transcribe it unchanged, cite its version, and replace the decision when the source changes.
- With few conditions, one sentence per rule is enough.
- An agent delivers the decision as proposed; only a person accepts, replaces or discards it.
