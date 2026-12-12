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

## Rules of the ArtifactCatalog

- One artifact, one entry, with the same id the artifact uses.
- Updated in the same delivery as the change.
- External artifacts are referenced: never corrected or completed; registered, verified by their hash, transcribed or cited.
- Accepting a source as is is a person's decision; record who and when.
- Incorporated artifacts keep their provenance: each names its original source and the intake report that brought it in.
- The agent support (AGENTS.md, llms.txt) is derived and regenerated.
