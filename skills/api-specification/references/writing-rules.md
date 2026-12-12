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

## Rules of the API

- One API per specification, with its stable identifier API-NN, unique in the project.
- What another system consumes without a specified interface goes in a SharedResource.
- The tool of the format validates the contract. A contract that no validator checked is delivered saying so.
- An incompatible change is decided with the consumers in view: list them in the ConsumerRegistry, let Architecture analyze the impact, raise the major version and record it in the Changelog.
- When the specification is generated from the code, the code is the source.
