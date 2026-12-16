---
name: test-cases
description: Writes and runs the test execution guide (TestExecutionGuide) - the cases that verify each requirement, decision rule and contract, their preparation, how to run them and the evidence of each run - and the criteria that let an agent check the result of a task. Use when a requirement is accepted or changes, when a change is about to be delivered and must be verified, when an API, shared resource or decision logic changes, when a defect is found, when coverage must be reviewed, or when a coding task needs criteria to check its result.
metadata:
  version: "1.2"
  derived-from: artifacts/TestExecutionGuide.md
---

# Test cases

The TestExecutionGuide states how the system is verified. Automatable cases are executable tests in the project's test tool; the guide in text traces them to what they verify, explains how to run them and covers the manual tests. Each set of cases is a Markdown file with a YAML header in the folder `test-cases/` of the project, named `GEC-NN-title.md`.

## Authority

Whoever drafts acts in the QA role; the qa-role skill says when QA steps in and with what authority. You deliver the cases as a proposal; a person with authority over QA accepts it.
You report the results of the cases you ran, with their evidence, and which ones you did not run. The verdict on a delivery is given by a person with authority over QA.

## Write the cases

1. Gather the sources: the requirements (FunctionalRequirement, NonFunctionalRequirement) with their acceptance criteria, the decision logic (DecisionLogic), the contracts (API, SharedResource) and their consumers in the ConsumerRegistry, the service objectives, the controls of the threat model and the component's implementation specification.
2. Build the coverage table: each acceptance criterion, each combination of conditions and each contract operation gets at least one case, or is marked as not covered. Each row names the identifier and the element: the title of the criterion, the rule number ("rule 2") or the operationId, so that the check command of artifact-index can count what has no case.
3. Write each case with its goal, its steps or scenario and an observable expected result. Cover errors and the edges of each condition.
4. Automate what can be automated in the project's test tool; Gherkin scenarios from the requirements become `.feature` files without changes. Write the manual ones step by step.
5. Write the preparation (environment, test data that is not real sensitive data, access) and the commands to run them.
6. Apply `references/writing-rules.md` and deliver the cases as a proposal.

## Criteria for a construction task

When a component is about to be built, write its acceptance cases before the code, from the requirements, the decision logic and the contracts, not from the code. Construction plans its tasks with them: the done criterion of each construction task names its cases by identifier. Whoever codes does not change those cases; a case that turns out to be wrong is corrected by QA, with a Log entry in the task. What a generator verifies with its own tests counts as solved; the internal unit tests are written by whoever codes. When the task is finished, run the cases it names and record the result with its evidence in the Log of the task.

## Verify a change

1. Pick the cases that cover the change, plus the regression cases of what it touches.
2. Run them and keep the evidence: version tested, result of each case.
3. Report what passed, what failed and what was not run. A defect gets a new case that detects it.

## Review the coverage

1. Run the check command of artifact-index, when the project uses it, and list the criteria, rules and operations it reports without a case.
2. Read each case against what it names, and judge whether it verifies it: the expected result observes what the criterion, rule or operation asks for.
3. Write the result as the last line of the Coverage block, `Coverage review: YYYY-MM-DD, QA; lacks found, or none` (in Spanish, `Revisión de la cobertura: AAAA-MM-DD, QA; faltas encontradas, o ninguna`), and deliver each lack as a proposal of a new or corrected case.

## Structure

| Block | In the file | Acceptance criterion | Required |
|---|---|---|---|
| Identification | `id`, `title` | States which part of the system it verifies. | Yes |
| Coverage | `covers` and `## Cobertura` / `## Coverage` | Each acceptance criterion, each combination of conditions and each contract operation has at least one case, or is marked as not covered. | Yes |
| Preparation | `## Preparación` / `## Preparation` | Whoever runs prepares everything before the first case without asking, and test data is not real sensitive data. | Yes |
| Cases | `## Casos` / `## Cases`, or the test files they reference | Each case has an observable expected result, and the cases cover errors and the edges of each condition. | Yes |
| Execution | `## Ejecución` / `## Execution` | Commands are copied and run as they are. | Yes |
| Evidence | `## Evidencia` / `## Evidence` | Shows which cases passed and which did not, with the version tested. | When the delivery requires evidence |

Write the headings in the language of the project. A complete example is in `references/example.md`.

## Tools

Use the test tool the project already has (unit, integration, Gherkin runners, load tools). Installing a tool is the person's decision.

## Special cases

| Situation | What to do |
|---|---|
| A requirement has no verifiable acceptance criterion | Return it to Analysis with the missing criterion; do not write a case on a guess. |
| A case cannot run in the available environment | Deliver it as written and not run, saying what it needs. |
| A required source does not exist | Write the block with what exists and report the missing source; do not invent it. |
| The project has no `test-cases/` folder | Create it with the first set of cases. |

## Writing rules

The common rules of the framework plus the ones of this artifact are in `references/writing-rules.md`.
