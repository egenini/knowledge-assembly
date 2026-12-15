# Review a transcription

A transcription is the text an agent or a person wrote from a file that is not plain text: a scanned document, an image, a recording, the rule of a spreadsheet. When it is *interpreted*, a person reviews it before a requirement cites it.

## Before you start

- The identifier of the request, and the file the agent asks you to review.
- Knowing what the file says: you are whoever asked, or someone who knows the topic.

## Steps

1. Open the original and its transcription, `FILE.md` next to it in `originals/`.
2. Check that the transcription says what the original says: no rule, figure, screen or request is missing, and nothing was added.
3. Tell the agent what to correct, or correct the text yourself.
4. When it is right, write your name in `reviewed-by` and the date in `reviewed-on`, in the header of the transcription, or ask the agent to do it.
5. When a file cannot be read by anyone (its fidelity is `unread`), write a summary of what it says in the transcription, or tell the agent that it is not needed.

## Result

`check` no longer reports the transcription, and the requirements can cite it.

## Frequent problems

| Message | What to do |
|---|---|
| `REQ-NNN: FILE.md is interpreted and nobody reviewed it (reviewed-by); requirements cite it only after a review.` | Review it with these steps. |
| `REQ-NNN: FILE was not read; the person summarizes it or discards it before the request is analyzed.` | Write its summary or say that it is not needed (step 5). |
| `REQ-NNN: FILE.md was made from another version of FILE; redo it and run transcription --refresh.` | The original changed after the transcription. Ask the agent to redo it, and review it again. |
| `REQ-NNN: the reference LOCATION changed since it was received; review its transcription.` | The file kept elsewhere changed. Decide with the agent whether the request changes; review the transcription. |
