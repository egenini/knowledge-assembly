# DecisionLogic

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Reference |
| **Composition** | Simple |
| **Need** | Look up; know the limits |
| **Recipients** | Person and agent |
| **Providing role** | Analysis. The logic of an external source is declared by that source; Analysis transcribes it |
| **Requiring roles** | Analysis (the logic of external sources), Design, QA |
| **Predominant text type** | Descriptive |
| **Predominant text function** | Declarative or appellative |
| **Obligation** | Conditional: the change touches a result that depends on a combination of conditions |
| **Scope** | System |
| **Life cycle** | Accumulative. Each rule keeps its origin. Each decision goes through the states proposed, accepted, superseded and discarded. |
| **Medium** | Markdown with a YAML header, one file per decision in the project folder `decision-logic/`, named `LD-NN-title.md`. When the organization uses a DMN tool, the decision lives in a `.dmn` file with the same identifier |
| **Structure** | Defined by the sheet; in DMN, defined by the format |
| **Origin** | Written, or transcribed from an external source |

## Description

The DecisionLogic sets which result corresponds to each combination of conditions; it takes the term *decision logic* from DMN (OMG). Each file answers one decision question, such as which tax rate applies to a sale or to whom a claim is assigned. Its origin can be the system itself or an external source, such as a regulation, a standard or the agreement with a provider; the logic of an external source is transcribed and changes only when the source changes.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Identification** | Identifier LD-NN and the question the decision answers. | Descriptive | Informative | Statement in question form | Mandatory |
| **Origin** | The system itself or the external source, with its version or its date. | Descriptive | Informative | Text with reference | Mandatory |
| **Inputs** | Each data item the decision evaluates, with its type and its possible values. | Descriptive | Informative | Table | Mandatory |
| **Rules** | The result that corresponds to each combination of conditions and the hit policy. | Descriptive | Declarative or appellative | DMN decision table; text with few conditions | Mandatory |
| **Outputs** | Each possible result, with its type and its values. | Descriptive | Informative | Table | Mandatory |
| **Examples** | Concrete combinations of inputs with their result. | Descriptive | Informative | Table | Conditional: agents work with it |
| **Relations** | The requirements that apply it and the decisions it depends on. | Descriptive | Informative | List of references by identifier | Optional |

## Correspondence with formats

| Block | Markdown with YAML header | DMN |
|---|---|---|
| **Identification** | Fields `id` and `title` (the question) | `decision` with its `id` and `name`; `question` |
| **Status** | Field `status`: `proposed`, `accepted`, `superseded`, `discarded` | Extension with the status |
| **Origin** | Fields `origin` (`system` or `external`) and `source` | `authorityRequirement` and `knowledgeSource` |
| **Inputs** | Section `## Inputs` | `inputData` and `input` columns of the table |
| **Rules** | Section `## Rules`, with the hit policy | `decisionTable` with its `hitPolicy` and its `rule` elements |
| **Outputs** | Section `## Outputs` | `output` columns of the table |
| **Examples** | Section `## Examples` | Test cases of the tool |
| **Relations** | Field `related` | `informationRequirement` |
| **Recipient check** | Fields `recipient-check`, with the date, and `recipient-roles`, with the requiring roles that found no open lack | Extension with the fields |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Identification** | Conversation with whoever has the need; FunctionalRequirement | The question is answered with a result of the Outputs. |
| **Origin** | DecisionLogic of external sources; conversation | It states whether it is the system's own or external; an external one cites the source with its version or its date. |
| **Inputs** | Glossary; DomainModel | Each input uses a term of the Glossary and declares its possible values. |
| **Rules** | DecisionLogic of external sources; conversation with whoever has the need | Each combination of input values has a result, and the hit policy resolves the overlaps. |
| **Outputs** | Rules block | Each output declares its possible values, and each rule produces one of them. |
| **Examples** | Rules block | Each example gives the result the rules give, and the examples cover the edges of each condition. |
| **Relations** | Existing requirements | Each relation uses the identifier of an artifact that exists. |

## Own rules

- **One question, one decision.** A decision that needs the result of another references it in Relations.
- **Complete and unambiguous.** Each combination of inputs has a result. When two rules can apply at once, the DMN hit policy (`U` unique, `F` first, `P` priority, `A` any, `C` collect) says which one holds.
- **The external source rules.** The logic of an external source is transcribed without changes and cites the version of the source; it changes when the source changes.
- **Text with few conditions.** With one or two conditions, one sentence per rule is enough.
- **An agent delivers the decision as proposed.** Only a person with authority over Analysis moves it to accepted, superseded or discarded.
- **Recipient check before acceptance.** Before it moves to `accepted`, one actor of each requiring role, who did not write it, checks that it can act on it (Knowledge Assembly, section 6). The recipient-check skill runs it; the authority hook warns when an artifact moves to `accepted` without `recipient-check`.

## Example

```markdown
---
id: LD-04
title: Which shipping charge applies to a delivery?
status: proposed
origin: system
source: Commercial policy 2026, section 3
related: [RF-112]
---

## Inputs

| Input | Type | Values |
|---|---|---|
| Zone | Text | CABA, GBA, Interior |
| Delivery amount | Decimal | Greater than zero |

## Rules

Hit policy: U (unique).

| # | Zone | Delivery amount | Shipping charge |
|---|---|---|---|
| 1 | CABA, GBA | < 50000 | 3500 |
| 2 | CABA, GBA | >= 50000 | 0 |
| 3 | Interior | < 80000 | 7000 |
| 4 | Interior | >= 80000 | 0 |

## Outputs

| Output | Type | Values |
|---|---|---|
| Shipping charge | Decimal | 0, 3500, 7000 |

## Examples

| Zone | Delivery amount | Shipping charge |
|---|---|---|
| GBA | 49999.99 | 3500 |
| GBA | 50000 | 0 |
| Interior | 80000 | 0 |
```

## References

- OMG, *Decision Model and Notation (DMN)*: <https://www.omg.org/spec/DMN/>
