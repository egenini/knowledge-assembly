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

## Rules of the OperationsGuide

- One procedure per situation, in its own file `runbooks/GO-NN-action.md`, with an id unique in the project.
- Each alert of the MonitoringCatalog names its procedure, and each procedure that answers an alert names the alert.
- Secrets stay out: a step that needs a credential says where to get it.
- Commands are copied and run as they are; values that change on each run are marked as parameters.
- A procedure is corrected each time a use falls short; what repeats becomes a script.
- An agent follows a procedure on production only with the explicit authorization of a person with authority over Operations.
