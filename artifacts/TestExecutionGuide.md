# TestExecutionGuide

## Sheet

| Attribute | Value |
|---|---|
| **General type** | HowToGuide |
| **Composition** | Simple |
| **Need** | Accomplish a task; verify the result |
| **Recipients** | Person and agent |
| **Providing role** | QA |
| **Requiring roles** | Construction |
| **Predominant text type** | Instructive |
| **Predominant text function** | Appellative |
| **Obligation** | By default: every change that modifies a behavior has at least one executable case |
| **Scope** | Work unit |
| **Life cycle** | Integrated into the system's regression cases when delivered. |
| **Medium** | Executable tests in the system's repository; Markdown with a YAML header for the manual tests, one file per set of cases in the folder `test-cases/`, named `GEC-NN-title.md` |
| **Structure** | Defined by the sheet; in the executable tests, by the format of the tool |
| **Origin** | Written; the executable cases are generated or written in the project's test tool |

## Description

The TestExecutionGuide sets how the system is verified: which cases test each requirement, each rule and each contract, how they are prepared and how they are run. For an agent, it accompanies each task with the criteria that let it check its result. The automatable cases are executable tests; the guide in text covers the manual tests and explains how to run the automatic ones.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier GEC-NN and what the set of cases verifies. | Descriptive | Informative | Statement | Mandatory |
| **Coverage** | The requirements, the rules and the contracts the cases cover, by identifier. | Descriptive | Informative | Traceability table | Mandatory |
| **Preparation** | The environment, the test data and the accesses the execution needs. | Instructive | Appellative | List; executable script | Mandatory |
| **Cases** | Each case with its objective, its steps or its scenario and its expected result. | Instructive | Appellative | Gherkin scenarios; executable tests; step-by-step text for the manual ones | Mandatory |
| **Execution** | How the cases are run and where the result is kept. | Instructive | Appellative | Commands | Mandatory |
| **Evidence** | What is kept from each execution to show the result. | Descriptive | Appellative | List | Conditional: the delivery requires evidence |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | ImplementationSpecification; FunctionalRequirement | States which part of the system it verifies. |
| **Coverage** | FunctionalRequirement; NonFunctionalRequirement; DecisionLogic; API; SharedResource | Each acceptance criterion, each combination of conditions of the DecisionLogic and each operation of the contract has at least one case, or is listed as not covered. |
| **Preparation** | UserGuide; ImplementationSpecification | Whoever runs the cases prepares everything before the first case without asking, and the test data is not real sensitive data. |
| **Cases** | FunctionalRequirement; DecisionLogic; API; ThreatModel; ServiceObjectives | Each case has an observable expected result, and the cases cover the errors and the edges of each condition. |
| **Execution** | ImplementationSpecification | The commands are copied and run as they are. |
| **Evidence** | Conversation with whoever accepts the delivery | The evidence shows which cases passed and which did not, with the version tested. |

## Own rules

- **What can be automated is automated.** A case that can run as an automatic test lives in the project's test tool; the guide references it.
- **Each case traces to what it verifies.** Each case names the requirement, the rule or the operation it verifies, by identifier.
- **Coverage names each element.** Each row of the Coverage block names the identifier and the element it covers: the title of the acceptance criterion, the number of the rule of the decision table ("rule 2") or the operation of the contract by its operationId. A script can then count the elements without a case, as the check command of artifact-index does.
- **An agent reviews what the count does not see.** Whether each case verifies what it names is reviewed by an agent in the QA role, who writes the result as the last line of the Coverage block: `Coverage review: YYYY-MM-DD, role; lacks found, or none`.
- **A defect leaves its case.** Each defect found adds the case that detects it.
- **The execution reports the result.** An agent reports the result of the cases it ran, with their evidence, and states which ones it did not run.
- **The verdict belongs to a person.** A person with authority over QA gives the verdict on a delivery.

## Example

```markdown
---
id: GEC-05
title: Delivery note lookup
covers: [RF-112, LD-04, API-03]
---

## Coverage

| Verifies | Cases |
|---|---|
| RF-112, delivery note of the customer | C1 |
| RF-112, delivery note of another customer | C2 |
| LD-04, rule 1 | C1 |
| LD-04, rule 2 | C2 |
| API-03, getNote | C1, C2 |
| RNF-007 | C3 |

Coverage review: 2026-12-14, QA; none.

## Preparation

- Test database loaded with `scripts/seed-delivery-notes.sql` (customers C-01 and C-02).
- Test token of customer C-01, from the vault of the test environment.

## Cases

- C1 and C2: scenarios of RF-112, automated in `tests/delivery-notes.feature`.
- C3: load test `tests/load/delivery-notes.js`, 50 requests per second for 5 minutes; expected result: 95th percentile below 300 ms.

## Execution

`npm test -- delivery-notes` and `k6 run tests/load/delivery-notes.js`.

## Evidence

The execution report, with the version tested and the result of each case.
```

## References

- ISO/IEC/IEEE 29119-3:2021, *Software and systems engineering — Software testing — Part 3: Test documentation*.
- Cucumber, *Gherkin Reference*: <https://cucumber.io/docs/gherkin/reference/>
