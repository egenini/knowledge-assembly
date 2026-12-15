# Add a file to a request

## Before you start

- The identifier of the request (`REQ-NNN`), or its title; the agent finds it.
- The new file, or where it is kept.

## Steps

1. Tell the agent which request the file belongs to and give it the path, or the location when the file must not be copied.
2. When the file is a new version of one already sent, say so: the original stays as it was and the new version is added as another file.
3. Read what the agent reports: the file added and the entry in the Log of the request.

## Result

The file is in `originals/` with its row in Originals, and the Log of the request has the date and the file added.

## Frequent problems

| Message | What to do |
|---|---|
| `REQ-NNN does not exist.` | The identifier is wrong. Ask the agent for the list of requests. |
| `REQ-NNN: FILE changed since it was received; originals are not edited.` | Someone edited a file that was received. Put the received version back and add the new one as another file. |
