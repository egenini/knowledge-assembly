# Tutorial

## Sheet

| Attribute | Value |
|---|---|
| **General type** | Tutorial |
| **Composition** | Simple |
| **Need** | Learn: take the first steps with the system or with a topic of it, by doing them |
| **Recipients** | Person who starts with the system or the topic; an agent uses its steps and its examples |
| **Providing role** | Any role, on its own topic (section 1 of the application to software development) |
| **Requiring roles** | No fixed role: whoever starts with the topic, for example a new member of the team or whoever adopts the system |
| **Predominant text type** | Instructive |
| **Predominant text function** | Appellative |
| **Obligation** | Optional: people have to learn the system by using it |
| **Scope** | System |
| **Life cycle** | Accumulative. It is reviewed when a command, a screen or a result of one of its steps changes. |
| **Medium** | Markdown text with commands and code, in the repository of the system (for example `docs/`) or in the help system of the organization |
| **Structure** | Defined by the sheet |
| **Origin** | Written from the guides and the artifacts of its topic, and tested by following it |

## Description

The Tutorial teaches by doing: it takes the reader along one path, step by step, from where they are to a first result that works, so that they gain confidence and the basic knowledge of the topic. It does not cover every case nor explain every concept: it chooses one path, shows the result of each step and links to the Explanation for the concepts and to the guides and the reference for the rest.

It differs from the other artifacts that give steps. A guide of the domain (the UserGuide, the DevelopmentEnvironmentGuide, the OperationsGuide) answers a task the reader already knows they must do; the Tutorial leads someone who is starting. The Presentation says what the system is and whether it serves; the Tutorial comes after, for whoever decided to use it.

## Blocks

| Block | Content | Text type | Text function | Technique | Obligation |
|---|---|---|---|---|---|
| **Title and goal** | What the reader will have done and will have working at the end, and for whom the tutorial is. | Descriptive | Informative | Title and statement | Mandatory |
| **Before you start** | What the reader needs: knowledge, tools with their versions, access, and how long it takes; the conventions of the text, such as the placeholders of the commands. | Descriptive | Informative | List | Mandatory |
| **Steps** | The path in order, each step with what to do, the command or the action, and the result the reader sees. | Instructive | Appellative | Numbered sections with commands and their expected output | Mandatory |
| **Result** | What the reader has now, and how to check it. | Descriptive | Informative | List or table | Mandatory |
| **Next** | Where to go from here: the guides for other tasks, the Explanation of the concepts and the reference. | Descriptive | Informative | List of links | Mandatory |

## Sources and acceptance criteria

| Block | Sources | Acceptance criterion |
|---|---|---|
| **Title and goal** | The topic; the Presentation | Whoever reads only the title and the goal knows what they will achieve and whether the tutorial is for them. |
| **Before you start** | DevelopmentEnvironmentGuide; RuntimeEnvironmentGuide; ConfigurationGuide | Whoever meets what it lists can follow every step; nothing a step needs is missing from it. |
| **Steps** | UserGuide; DevelopmentEnvironmentGuide; the artifacts of the topic | Whoever follows them in a clean environment reaches the result of each step without help; each command runs as written. |
| **Result** | The steps | It names something the reader can see or run. |
| **Next** | The knowledge assembly | Each link leads to an existing artifact. |

## Own rules

- **One path.** The tutorial chooses one way and follows it; the alternatives go to the guides. When the start depends on the reader's environment (an operating system, a tool), the fork goes before the steps or in a short section, and the steps join again.
- **A visible result in every step.** The reader knows after each step that it worked: an output, a file, a screen.
- **Tested before it is published.** Each command is run as written in a clean environment; what could not be tested is marked as not tested.
- **Concepts by link.** The tutorial explains only what the step needs, in one sentence, and links to the Explanation for the rest.
- **Examples real and small.** The example the reader builds is small and resembles a real use; an agent learns from it as from an Example.
- **It changes with the system.** A change to a command, a screen or a result of one of its steps reviews the tutorial.

## Example

```markdown
# Register your first request

At the end you will have a request with its files registered as REQ-001, ready for Analysis. For whoever brings requests to a project that uses Knowledge Assembly.

## Before you start

- Python 3.8 or later, and the framework cloned in <clone>.
- A project where `request_map.py init` was run. About five minutes.

## 1. Leave the files

Copy the files into `requests/inbox/sales/`. Then run `python <clone>/skills/request-intake/scripts/request_map.py list`: it shows `- sales` under the inbox.

## 2. Register it

Run `python <clone>/skills/request-intake/scripts/request_map.py new "Look up delivery notes" --from requests/inbox/sales`. It answers `Created REQ-001`, and the inbox is empty.

## Result

The folder `requests/REQ-001-look-up-delivery-notes/` holds the record and the originals with their hash.

## Next

- Review a transcription: the user guide of request-intake.
- Why requests are artifacts: Knowledge Assembly, section 5, Requests.
```

## References

- Daniele Procida, *Diátaxis*, Tutorials: <https://diataxis.fr/tutorials/>
- Google, *Developer documentation style guide*, Procedures: <https://developers.google.com/style/procedures>
