---
name: request-intake
description: Registers the requests that start work on a system - what someone asks for, with the files that came with it (mails, documents, spreadsheets, recordings, mockups, regulations) - as a Request REQ-NNN whose id a script assigns, keeps the originals unedited with their hash, writes next to each original that is not plain text a transcription with its fidelity (exact, interpreted or unread) so any agent can read it, and reports what arrived and was not processed yet. Use when someone brings a request or a new need with files or paths, when files appear in requests/inbox/, when a session starts and there may be pending requests, when an original must be transcribed, or when requirements must cite where a need came from.
metadata:
  version: "0.3"
  derived-from: artifacts/Request.md
---

# Request intake

A request is what someone asks for, with the files that came with it. It is a Request (`requests/REQ-NNN-title/REQ-NNN.md`, sheet in `artifacts/Request.md` of Knowledge Assembly), and Analysis provides it. The decision that set this process is the question C-061 of the framework.

The script `scripts/request_map.py` (in this skill's folder) assigns the ids, places the originals with their hash, writes the transcription headers and checks the requests. Run it from the project root. It needs Python 3.8 or later and uses only the standard library, so any agent that can run Python uses it the same way.

```
python <skill folder>/scripts/request_map.py [--lang en|es] new "Title" [--from PATH ...] [--ref LOCATION ...] [--requester TEXT] [--received YYYY-MM-DD]
python <skill folder>/scripts/request_map.py add REQ-NNN [--from PATH ...] [--ref LOCATION ...]
python <skill folder>/scripts/request_map.py init
python <skill folder>/scripts/request_map.py list
python <skill folder>/scripts/request_map.py transcription REQ-NNN originals/FILE|LOCATION --method TEXT --fidelity exact|interpreted|unread [--refresh]
python <skill folder>/scripts/request_map.py check
```

`check` reports errors (a record without id, a duplicate id, an unknown status or fidelity, an original that is missing or was edited) and warnings (what is in the inbox, a request received and not analyzed, an original bigger than the limit, a reference that changed, an original without transcription, a stale or unreviewed transcription, an unread original in an analyzed request, an analyzed request whose Outcome names nothing). It exits with 1 only when there are errors.

## Authority

You act in the Analysis role. Nobody numbers by hand: the script assigns the id. Interpreting an original is a proposal: a person reviews each interpreted transcription before a requirement cites it, and the requirements that come out of a request are proposed until a person accepts them.

## How a request arrives

When the project adopts the framework, run `init`: it creates `requests/inbox/` and `requests/README.md`, a short guide in the language of the project that tells the person how to bring a request, what the statuses mean and how to review a transcription. The person finds it where they leave the files. `new` creates them too when they do not exist.

The person does one of two things, with any agent:

- leaves the files in `requests/inbox/`: one file, or one folder per request with the name they like;
- or says that a request arrived and gives the paths.

Either way, run `new "Title" --from PATH ...`. What comes from the inbox is moved; what comes from elsewhere is copied. A request without files (a conversation, a call) is registered with `new` alone, and its Request block holds what was asked.

Files of any format are accepted; the format only decides whether a transcription is needed. Three kinds of original are treated apart:

- **Archive (zip).** It is kept and extracted next to itself, in `originals/FILE.zip.contents/`; each extracted file gets its own row and follows the rule of its format. Paths that would leave that folder are skipped.
- **By reference (`--ref LOCATION`).** The original is not copied: its row keeps the location (a path, a shared folder, an address) and its hash when this machine can read it, and `check` reports when it changes. Use it for originals that are too big for the repository, that hold data that must not be copied, or that live in another system (a wiki page, a ticket, a drive). Its transcription, the copy of what was read, goes in `originals/NAME.md`, named after the last segment of the location.
- **Big file.** `check` reports an original bigger than `max-size-mb` (25 by default, in `requests/request-map.json`); register it by reference or keep it with Git LFS.

## How an agent learns that there is a request

The trigger is in the files, not in a tool: what is in `requests/inbox/` and every request in status `received`. Two things make any agent see it:

1. The project's instructions for agents (AGENTS.md, or the file the tool reads) say it. Add this line when the project adopts the framework:

   ```
   At the start of a session, run request_map.py list; what is in the inbox and every request in status received is taken by Analysis with the request-intake skill.
   ```

2. `check` reports them, so a hook or continuous integration that runs it shows them too.

## Steps

1. **Register.** Run `new`. Fill `requester` and, in the Request block, what is asked, who asks and what for, in the words of whoever asks, and the date by which it is needed with its reason, when there is one.
2. **Start the analysis.** Set `status` to `in-analysis` and add a Log entry.
3. **Transcribe.** For each original that is not plain text, write its transcription (see Transcriptions). Plain text (Markdown, text, CSV, JSON, YAML, XML, HTML) is read as it is.
4. **Classify.** For each original, decide what it is:
   - part of the request (what the requester wrote): it stays as the source of the requirements;
   - an artifact of the system made outside the framework: incorporate it with the artifact-intake skill;
   - a document with another owner that the system will keep using (a regulation, a policy): register it as an external source with the artifact-catalog skill.
5. **Derive.** Draft the requirements, decision logic and models with their skills; each one cites the request in its origin (`source: REQ-NNN`, and the place: page, sheet and cell, minute, screen). Open a question with the question-map skill for each ambiguity, and a task for each piece of work.
6. **Close the analysis.** List in Outcome the ids of what came out, set `status` to `analyzed` and add a Log entry. Set `closed` when everything that came out is delivered or discarded, and `discarded` when the request is not taken, with the reason in the Log.
7. Run `check` and fix what it reports.

## User guide

The tasks of the person who brings requests (bring a request, add a file, review a transcription, see what is pending) are in `docs/user-guide/`, in English and Spanish, with the messages of the check and what to do with each. The short version lives in the project, in `requests/README.md`. Point the person to them when they ask how to hand over a request.

## Transcriptions

What an agent had to interpret is written down, so another agent without that capability works the same way. Run `transcription REQ-NNN originals/FILE --method TEXT --fidelity LEVEL`: it writes `originals/FILE.md` with the hash of the original, the method and the fidelity; write the transcription below the header. Companion files of a transcription are named after the original (`plan.xlsx.Sheet1.csv`).

| Fidelity | When | What follows |
|---|---|---|
| `exact` | Mechanical conversion with a tool | It is cited as it is. |
| `interpreted` | A model or a person described or summarized it | A person reviews it and fills `reviewed-by` and `reviewed-on` before a requirement cites it. |
| `unread` | Nobody could read it | The person summarizes it or discards it before the request is analyzed. |

The method by format is in `references/transcription.md`. When the original changes, the hash no longer matches and `check` says so: redo the transcription and run `transcription --refresh`.

## Special cases

| Situation | What to do |
|---|---|
| A new file of the same request arrives later | Run `add REQ-NNN --from PATH` (or `--ref LOCATION`): it places the file, adds its row to Originals and a Log entry. |
| The request changes what an earlier request asked | Register it as a new request and say in its Request block which one it changes. |
| An original holds secrets or personal data that is not needed | Register it with `--ref` where it is kept, and leave the data out of the transcription. |
| Two branches assigned the same id | `check` reports it after the integration; register the newest again with `new` and remove the duplicate folder. |
