# Example of a Presentation

The README of the question-map skill, abridged.

```markdown
# question-map

Keeps track of the topics of a long conversation with an AI agent, so you can switch topics and come back without losing what was decided.

## The problem

You are working with an agent on a project. Halfway through a topic, another one comes up, and then another. Two days later you no longer know what was decided, what was left half done or what was waiting for what, and the agent does not know either: each session starts from scratch.

## What it looks like

> **You:** Where were we?
> **Agent:** We left the API versioning question waiting for the decision on the authentication method, which is now decided. Shall we resume versioning?

Each topic is a file in `questions/` with what was decided and where it was left; a map shows how the topics relate.

## What you can do

- Open a topic and branch off another without losing the first one.
- Resume where you left off, without remembering names or numbers.
- Ask what is pending.
- Accept or discard the decisions the agent proposes; only you decide.

## What it does not do

- It does not keep tasks or progress: task-map does.
- It does not decide: the agent proposes and you accept.

## Getting started

1. Copy the folder of the skill into `~/.claude/skills/question-map`.
2. In a project, tell the agent: "Let's open a question about how we version the API."

## Works with

- **task-map**: the work that comes out of a decision becomes a task with its progress.

## Reference

Commands, file format and design: [SKILL.md](SKILL.md). License: MIT for the scripts, CC BY 4.0 for the text.
```
