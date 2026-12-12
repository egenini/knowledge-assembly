# UserGuide

## Sheet

| Attribute | Value |
|---|---|
| **General type** | HowToGuide |
| **Composition** | Simple |
| **Need** | Accomplish a task |
| **Recipients** | Person and agent |
| **Providing role** | Design |
| **Requiring roles** | Analysis, QA |
| **Predominant text type** | Instructive |
| **Predominant text function** | Appellative |
| **Obligation** | Conditional: the system has end users |
| **Scope** | System |
| **Life cycle** | Accumulative. |
| **Medium** | Markdown with images, one file per task in the folder `docs/user-guide/` of the project, or the organization's help system |
| **Structure** | Defined by the sheet |
| **Origin** | Written from the FunctionalRequirement artifacts and the UIModel |

## Description

The UserGuide tells the end user how to use the system: one task per page, with its steps on the interface and its result. It is based on the functional requirements and on the user interface.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Task** | The task the user wants to do, as the title. | Instructive | Appellative | Title in the form of an action | Mandatory |
| **Before you start** | What the user needs: permissions, data or previous tasks. | Descriptive | Informative | List | Conditional: the task has prerequisites |
| **Steps** | The steps on the interface, with the result of each one. | Instructive | Appellative | Step-by-step text with images | Mandatory |
| **Result** | What the user obtains and how they recognize it. | Descriptive | Informative | Text | Mandatory |
| **Frequent problems** | The messages the user can see and what to do in each case. | Descriptive | Appellative | Table of message and action | Optional |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Task** | FunctionalRequirement | Names a task of the user in their words. |
| **Before you start** | FunctionalRequirement; UIModel | The user meets the conditions before the first step. |
| **Steps** | UIModel; ActivityModel | Each step names the interface element as it appears and its result; the user completes the task without help. |
| **Result** | FunctionalRequirement | The user knows they are done. |
| **Frequent problems** | UIModel (messages) | Each message appears with the text the user sees. |

## Own rules

- **One task per page.** Each page solves one task of the user.
- **The words of the interface, as they are.** The names of buttons, fields and messages match the UIModel, in each language.
- **It is updated with the interface.** A change in the UIModel or in a requirement the guide describes updates it in the same delivery.

## Example

```markdown
# Look up a delivery note

## Before you start

- Have the delivery note number, in the format R-NNNNNNNN.

## Steps

1. In the customer portal, open **Delivery notes**.
2. Type the number in **Delivery note number** and choose **Search**.

## Result

The delivery note is shown with its date and its status.

## Frequent problems

| Message | What to do |
|---|---|
| There is no delivery note with that number. | Check the number; if it is correct, contact the sales department. |
```

## References

- Daniele Procida, *Diátaxis*, how-to guides: <https://diataxis.fr/how-to-guides/>
