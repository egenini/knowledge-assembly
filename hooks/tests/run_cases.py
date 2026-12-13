"""Runs the cases of the authority guard: the hook is fed hook inputs and its output is checked."""
import json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
GUARD = HERE.parent / "authority_guard.py"
results = []

PROPOSED_RF = """---
id: RF-001
title: Look up a delivery note
status: proposed
{extra}---

# RF-001 · Look up a delivery note
"""
PROPOSED_C = """---
id: C-001
question: Which format?
status: proposed
---

# C-001 · Which format?
"""


def case(name, ok, detail=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + detail))


def project():
    root = Path(tempfile.mkdtemp(prefix="guard-"))
    (root / "requirements").mkdir()
    (root / "questions").mkdir()
    (root / "requirements/RF-001-look-up.md").write_text(PROPOSED_RF.format(extra=""), encoding="utf-8")
    (root / "questions/C-001-format.md").write_text(PROPOSED_C, encoding="utf-8")
    return root


def guard(root, path, old, new, lang="en", agent=False):
    data = {"tool_name": "Edit", "cwd": str(root), "hook_event_name": "PreToolUse",
            "tool_input": {"file_path": str(root / path), "old_string": old, "new_string": new}}
    if agent:
        data["agent_id"] = "a1"
    done = subprocess.run([sys.executable, str(GUARD), "--lang", lang], input=json.dumps(data),
                          capture_output=True, text=True, encoding="utf-8")
    if not done.stdout.strip():
        return None, "", done.stderr
    output = json.loads(done.stdout)["hookSpecificOutput"]
    return output["permissionDecision"], output["permissionDecisionReason"], done.stderr


root = project()
decision, reason, err = guard(root, "requirements/RF-001-look-up.md", "status: proposed", "status: accepted")
case("H01 accepting a requirement asks the person", decision == "ask", reason + err)
case("H02 accepting it without recipient-check warns, naming the file",
     "Without recipient check: requirements/RF-001-look-up.md." in reason, reason)

decision, reason, err = guard(root, "requirements/RF-001-look-up.md", "status: proposed\n",
                              "status: accepted\nrecipient-check: 2026-12-13\nrecipient-roles: [Design, QA]\n")
case("H03 accepting it with recipient-check asks without the warning",
     decision == "ask" and "recipient check" not in reason, reason + err)

decision, reason, err = guard(root, "requirements/RF-001-look-up.md", "status: proposed", "status: accepted", agent=True)
case("H04 a subagent is denied, and the warning goes with the denial",
     decision == "deny" and "Without recipient check" in reason, reason + err)

decision, reason, err = guard(root, "requirements/RF-001-look-up.md", "status: proposed", "status: discarded")
case("H05 discarding it does not call for the recipient check",
     decision == "ask" and "recipient check" not in reason, reason + err)

decision, reason, err = guard(root, "questions/C-001-format.md", "status: proposed", "status: decided")
case("H06 a rule without recipient_check gives no warning",
     decision == "ask" and "recipient check" not in reason, reason + err)

decision, reason, err = guard(root, "requirements/RF-001-look-up.md", "title: Look up a delivery note",
                              "title: Look up a delivery note by number")
case("H07 an edit that does not change the state passes in silence", decision is None, reason + err)

decision, reason, err = guard(root, "requirements/RF-001-look-up.md", "status: proposed", "status: accepted", lang="es")
case("H08 the warning in Spanish", "Sin prueba del receptor: requirements/RF-001-look-up.md." in reason, reason)

(root / "requirements/RF-001-look-up.md").write_text(
    PROPOSED_RF.format(extra="") + "\nrecipient-check: 2026-12-13 written in the body\n", encoding="utf-8")
decision, reason, err = guard(root, "requirements/RF-001-look-up.md", "status: proposed", "status: accepted")
case("H09 only the header records the recipient check", "Without recipient check" in reason, reason)

print("%d of %d cases pass" % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
