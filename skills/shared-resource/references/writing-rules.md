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

## Rules of the SharedResource

- One purpose, one artifact: a resource is in a single SharedResource, and the artifact has a single producer.
- One file per SharedResource in `shared-resources/`, named `RC-NN-purpose.md`, with an id unique in the project.
- The producer writes it; Architecture registers the consumers in the ConsumerRegistry.
- Reference the schema that already exists, by its id.
- What is exchanged through a specified interface goes in an API.
