# Example

An ImplementationSpecification that meets the acceptance criteria. The content is in the language of the project.

> **Identification**
>
> | Component | System | Type |
> |---|---|---|
> | Invoice service | Billing | Service |
>
> **Purpose:** Issues the invoices of confirmed sales and publishes each issued invoice for Collections.
>
> **Coverage**
>
> | Block or artifact | Status | Origin or sources |
> |---|---|---|
> | API it exposes (API-14) | Solved | Generated: routes, errors, security, persistence and mappings, verified by the generated tests |
> | API it consumes: invoice issued event (API-21) | Solved | Generated |
> | FunctionalRequirement RF-112 | Solved | Existing |
> | DecisionLogic for the tax calculation | Missing | Analysis: current tax regulations |
> | StateModel of the invoice | Missing | Analysis and Design: FunctionalRequirement RF-112, ArchitectureDecision DA-12 |
> | Service logic for issuing | Missing | Space reserved by the generator; specified with DecisionLogic and StateModel |
> | ArchitectureDecision DA-12 | Solved | Existing |
