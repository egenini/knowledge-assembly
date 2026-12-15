# Bring a request

## Before you start

- The files that came with the request, in any format: mails, documents, spreadsheets, recordings, mockups, compressed files.
- Who asks for it, to tell the agent.

## Steps

1. Choose how to hand it over:
   - **Through the folder.** Copy the files into `requests/inbox/` of the project. When the request has several files, put them in one folder with the name you like, for example `requests/inbox/billing-change/`. Do not number anything.
   - **Through the conversation.** Tell the agent that a request arrived and give it the paths of the files, or where they are kept when they cannot be copied (a shared folder, a wiki page).
2. Tell the agent who asks for it and, when the files do not say it, what is asked and what for. The next agent that starts a session in the project also finds what you left in the folder, even if you do not tell it.
3. When a file must not be copied into the project (it is very big, it holds personal data, or it lives in another system), say so: the agent registers it by reference, with its location.
4. Read what the agent reports: the identifier of the request (`REQ-001`, `REQ-002`…) and the files it registered.

## Result

The folder `requests/REQ-NNN-title/` holds the record `REQ-NNN.md` with status `received` and your files in `originals/`; `requests/inbox/` is empty again. From here Analysis reads the request, transcribes what is not plain text and derives the requirements; each of them cites the request.

## Frequent problems

| Message | What to do |
|---|---|
| `inbox/NAME: arrived and is not registered; register it with new.` | The files are in the folder and no agent registered them yet. Ask an agent to take the pending requests. |
| `PATH does not exist; no request was created.` | A path you gave is wrong. Check it and give it again. |
| `REQ-NNN: FILE has N MB, more than N MB; register it by reference (--ref) or keep it with Git LFS.` | The file is too big for the project. Ask the agent to register it by reference, or ask whoever keeps the repository to use Git LFS. |
