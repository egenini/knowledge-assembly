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

## Rules of the NonFunctionalRequirement

- One requirement, one measurable condition.
- The condition, not the solution: how it is achieved belongs to Architecture and Design.
- Security requirements are derived from the ThreatModel and cite the threat or control they come from.
- Changes do not rewrite an accepted requirement: a new one replaces it, and the replaced one becomes `superseded` with `replaced-by`.
- An agent delivers the requirement as proposed; only a person accepts, replaces or discards it.
