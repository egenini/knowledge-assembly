#!/usr/bin/env python3
"""Authority guard: a Claude Code PreToolUse hook for Knowledge Assembly.

An agent proposes and a person decides. The rules of which states only a person
may accept are in authority-rules.json, next to this script.

Edit, Write and NotebookEdit (PreToolUse): when a call moves an artifact into a
state that only a person may accept:

- from a subagent (the hook input carries agent_id), the call is denied: the
  subagent returns its proposal and the person accepts it in the conversation;
- from the main session, the person is asked to confirm the change.

Bash and PowerShell: the effect of a command is unknown before it runs, so the
hook works in two steps. PreToolUse saves the text of every artifact covered by
the rules under the working directory; PostToolUse compares them after the
command, restores every artifact the command moved into a state that only a
person may accept, and tells the agent to make that change through Edit, where
the person confirms it. An artifact the command created already in such a state
cannot be restored; the agent is told to revert it.

It guards against mistakes, not against intent. It does not see what a command
writes outside the working directory, what a command left running in the
background writes after it returns, or programs that run outside Claude Code.

This file is the adapter for Claude Code hooks: it reads the hook input and the
files, and writes the hook output. The rules are in authority_rules.py.

Requires Python 3.8 or later; only the standard library is used.

Usage (in ~/.claude/settings.json, the same command for both events):
    PreToolUse, matcher "Edit|Write|NotebookEdit|Bash|PowerShell"
    PostToolUse, matcher "Bash|PowerShell"
    python <framework>/hooks/authority_guard.py [--lang en|es] [--rules FILE]
"""

import argparse
import json
import os
import sys
import tempfile
import time
from pathlib import Path

from authority_rules import authority_changes, covers, load_rules, normalize_path

SHELL_TOOLS = ("Bash", "PowerShell")
SKIPPED_DIRS = {"node_modules", "__pycache__", "venv", "env", "dist", "build", "target", "bin", "obj"}
SNAPSHOT_DIR = Path(tempfile.gettempdir()) / "authority-guard"
SNAPSHOT_MAX_AGE_SECONDS = 24 * 60 * 60
WALK_BUDGET_SECONDS = 3  # A working directory too large to walk in time is left partly unguarded.

HOOKS_DIR = Path(__file__).resolve().parent
DEFAULT_RULES = HOOKS_DIR / "authority-rules.json"

TEXTS = {
    "en": {
        "change": "{artifact} {path}: from '{previous}' to '{new}'",
        "new_file": "new file",
        "deny": "An agent cannot accept a decision. {changes}. Return it as a proposal; a person accepts it.",
        "ask": "Authority change, only a person accepts it. {changes}. Confirm only if the person accepted it explicitly.",
        "restored": "A shell command cannot accept a decision, so it was undone. {changes}. The file was restored to its previous text; make the change through Edit, where the person confirms it.",
        "created": "A shell command cannot accept a decision. {changes}. The file is new and was left as it is: change it back to a proposal, and make the change through Edit, where the person confirms it.",
        "no_recipient_check": "Without recipient check: {paths}. No requiring role has checked that it can act on it (Knowledge Assembly, section 6); the recipient-check skill runs the check.",
    },
    "es": {
        "change": "{artifact} {path}: de '{previous}' a '{new}'",
        "new_file": "archivo nuevo",
        "deny": "Un agente no puede aceptar una decisión. {changes}. Devolvela como propuesta; la acepta una persona.",
        "ask": "Cambio de autoridad, solo lo acepta una persona. {changes}. Confirmá solo si lo aceptaste explícitamente.",
        "restored": "Un comando de shell no puede aceptar una decisión, así que se deshizo. {changes}. El archivo volvió a su texto anterior; hacé el cambio con Edit, donde la persona lo confirma.",
        "created": "Un comando de shell no puede aceptar una decisión. {changes}. El archivo es nuevo y quedó como está: devolvelo a propuesta y hacé el cambio con Edit, donde la persona lo confirma.",
        "no_recipient_check": "Sin prueba del receptor: {paths}. Ningún rol que lo requiere comprobó que puede actuar con él (Knowledge Assembly, sección 6); la skill recipient-check hace la prueba.",
    },
}


def read_text(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def read_exact(path):
    """Read a file keeping its line endings, so a restore gives back the same bytes."""
    try:
        return Path(path).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def proposed_text(tool_name, tool_input, old_text):
    """Return the text the file would have after the call, or None when it cannot be known."""
    if tool_name == "Write":
        return tool_input.get("content")
    if tool_name == "Edit":
        if old_text is None:
            return None
        old_string, new_string = tool_input.get("old_string", ""), tool_input.get("new_string", "")
        if tool_input.get("replace_all"):
            return old_text.replace(old_string, new_string)
        return old_text.replace(old_string, new_string, 1)
    if tool_name == "NotebookEdit":
        return tool_input.get("new_source")
    return None


def display_path(path, cwd):
    """Show the path relative to the working directory when it is inside it."""
    if cwd:
        base = cwd.replace("\\", "/").rstrip("/") + "/"
        if path.lower().startswith(base.lower()):
            return path[len(base):]
    return path


def describe(changes, texts, cwd=None):
    return "; ".join(
        texts["change"].format(artifact=change.artifact, path=display_path(change.path, cwd),
                               previous=change.previous_state or texts["new_file"], new=change.new_state)
        for change in changes)


def recipient_warning(changes, texts, cwd=None):
    """The warning for the changes into a state that calls for a recipient check the text does not record."""
    missing = [display_path(change.path, cwd) for change in changes if change.missing_recipient_check]
    return " " + texts["no_recipient_check"].format(paths=", ".join(missing)) if missing else ""


def guarded_files(rules, root):
    """Yield every file under root whose path one of the rules covers, within the walk budget."""
    deadline = time.monotonic() + WALK_BUDGET_SECONDS
    for directory, subdirs, files in os.walk(root):
        if time.monotonic() > deadline:
            return
        subdirs[:] = [name for name in subdirs if not name.startswith(".") and name not in SKIPPED_DIRS]
        for name in files:
            path = os.path.join(directory, name)
            normalized = normalize_path(path)
            if any(covers(rule, normalized) for rule in rules):
                yield normalized


def snapshot_path(data):
    key = "{}-{}".format(data.get("session_id", ""), data.get("tool_use_id", ""))
    return SNAPSHOT_DIR / ("".join(char if char.isalnum() or char in "-_" else "_" for char in key) + ".json")


def remove_stale_snapshots():
    now = time.time()
    for old in SNAPSHOT_DIR.glob("*.json"):
        try:
            if now - old.stat().st_mtime > SNAPSHOT_MAX_AGE_SECONDS:
                old.unlink()
        except OSError:
            pass


def save_snapshot(rules, data):
    """Before a shell command: keep the text of every guarded file under the working directory."""
    root = data.get("cwd") or os.getcwd()
    texts = {path: read_exact(path) for path in guarded_files(rules, root)}
    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)
    remove_stale_snapshots()
    snapshot_path(data).write_text(json.dumps({"root": root, "texts": texts}, ensure_ascii=False), encoding="utf-8")


def check_snapshot(rules, data, texts_for_lang):
    """After a shell command: restore the guarded files it moved into an authority state."""
    saved = snapshot_path(data)
    try:
        snapshot = json.loads(saved.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    try:
        saved.unlink()
    except OSError:
        pass
    before = snapshot.get("texts", {})
    restored, created = [], []
    for path in guarded_files(rules, snapshot.get("root") or data.get("cwd") or os.getcwd()):
        current = read_exact(path)
        if current is None:
            continue
        previous = before.get(path)
        changes = authority_changes(rules, path, previous, current)
        if not changes:
            continue
        if previous is None:
            created.extend(changes)
        else:
            Path(path).write_bytes(previous.encode("utf-8"))
            restored.extend(changes)
    cwd = data.get("cwd")
    reasons = []
    if restored:
        reasons.append(texts_for_lang["restored"].format(changes=describe(restored, texts_for_lang, cwd)))
    if created:
        reasons.append(texts_for_lang["created"].format(changes=describe(created, texts_for_lang, cwd)))
    if not reasons:
        return None
    return {"decision": "block", "reason": " ".join(reasons)}


def hook_output(decision, reason):
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                   "permissionDecisionReason": reason}}


def main():
    parser = argparse.ArgumentParser(description="Claude Code PreToolUse hook that guards authority changes.")
    parser.add_argument("--lang", choices=tuple(TEXTS), default="en")
    parser.add_argument("--rules", type=Path, default=DEFAULT_RULES)
    args = parser.parse_args()
    texts = TEXTS[args.lang]
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    tool_name = data.get("tool_name", "")
    tool_input = data.get("tool_input") or {}
    if tool_name in SHELL_TOOLS:
        rules = load_rules(args.rules)
        if data.get("hook_event_name") == "PostToolUse":
            output = check_snapshot(rules, data, texts)
            if output:
                print(json.dumps(output, ensure_ascii=False))
        else:
            save_snapshot(rules, data)
        return 0
    path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not path:
        return 0
    old_text = read_text(path)
    new_text = proposed_text(tool_name, tool_input, old_text)
    if new_text is None:
        return 0
    changes = authority_changes(load_rules(args.rules), path, old_text, new_text)
    if not changes:
        return 0
    cwd = data.get("cwd")
    warning = recipient_warning(changes, texts, cwd)
    if data.get("agent_id"):
        output = hook_output("deny", texts["deny"].format(changes=describe(changes, texts, cwd)) + warning)
    else:
        output = hook_output("ask", texts["ask"].format(changes=describe(changes, texts, cwd)) + warning)
    print(json.dumps(output, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # A failing guard must not block normal work; report and let the call continue.
        print(f"authority_guard: {error}", file=sys.stderr)
        sys.exit(1)
