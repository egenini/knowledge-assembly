"""Cases of task-map: each builds a small project in a temporary folder and runs the script."""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts/task_map.py"
results = []


def case(name, ok, detail=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + detail))


def project():
    return Path(tempfile.mkdtemp(prefix="taskmap-"))


def run(root, *args):
    done = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout + done.stderr


def task(root, tid, title, status="pending", trigger="person Ana", depends_on=(), part_of="", cause="",
         unblocked_by=(), order="Do it.", done_when="It is done.", steps="", evidence="", log_date="2026-12-13",
         priority="normal", component=""):
    folder = root / "tasks"
    folder.mkdir(parents=True, exist_ok=True)
    body = [f"## Order\n\n{order}\n", f"## Done when\n\n{done_when}\n"]
    if steps:
        body.append(f"## Steps\n\n{steps}\n")
    body.append(f"## Log\n\n- {log_date}: Created.\n")
    if evidence:
        body.append(f"## Evidence\n\n{evidence}\n")
    (folder / f"{tid}-{title.lower().replace(' ', '-')}.md").write_text(
        "---\n" + "\n".join([
            f"id: {tid}", f"title: {title}", f"status: {status}", f"trigger: {trigger}",
            f"depends-on: [{', '.join(depends_on)}]", f"part-of: {part_of}", f"priority: {priority}",
            f"cause: {cause}", f"unblocked-by: [{', '.join(unblocked_by)}]", "created: 2026-12-13"]
            + ([f"component: {component}"] if component else [])) + "\n---\n\n"
        + f"# {tid} · {title}\n\n" + "\n".join(body), encoding="utf-8")


def section(text, title):
    match = re.search(r"^## " + re.escape(title) + r"\s*$", text, re.M)
    if not match:
        return ""
    rest = text[match.end():]
    end = re.search(r"^## ", rest, re.M)
    return rest[:end.start()] if end else rest


# C01 new
root = project()
run(root, "--lang", "en", "new", "Write the guide", "--trigger", "decision C-041", "--order", "Write the guide of X.")
code, out = run(root, "new", "Review the guide", "--depends-on", "T-001", "--priority", "high")
files = sorted(p.name for p in (root / "tasks").glob("T-*.md"))
text = (root / "tasks" / files[0]).read_text(encoding="utf-8") if files else ""
case("C01 new assigns ids and writes the header and sections",
     files[:2] == ["T-001-write-the-guide.md", "T-002-review-the-guide.md"] and "trigger: decision C-041" in text
     and "## Order\n\nWrite the guide of X." in text and "## Done when" in text and "## Log" in text, str(files) + text)

# C02 ready and waiting
root = project()
task(root, "T-001", "First")
task(root, "T-002", "Second", depends_on=["T-001"])
code, out = run(root, "ready")
case("C02 a task whose dependency is open waits", "**T-001**" in section(out, "Ready to start")
     and "**T-002**" in section(out, "Waiting for other tasks") and "waits for T-001" in out, out)
task(root, "T-001", "First", status="done", evidence="Commit abc.")
code, out = run(root, "ready")
case("C03 when the dependency is done the task is ready, with no notice", "**T-002**" in section(out, "Ready to start"), out)

# C04 subtasks and progress
root = project()
task(root, "T-001", "Parent")
task(root, "T-002", "Child one", part_of="T-001", status="done", evidence="ok")
task(root, "T-003", "Child two", part_of="T-001")
code, out = run(root, "ready")
case("C04 a parent waits for its subtasks and shows their progress",
     "**T-001**" in section(out, "Waiting for their subtasks") and "progress 1/2" in out, out)

# C05 steps progress
root = project()
task(root, "T-001", "With steps", steps="- [x] one\n- [X] two\n- [ ] three")
code, out = run(root, "ready")
case("C05 steps give the progress", "progress 2/3" in out, out)

# C06 blocked, unknown release
root = project()
task(root, "T-001", "Stopped", status="blocked", cause="contradiction", unblocked_by=["C-043"], log_date="2026-12-10")
code, out = run(root, "ready")
blocked = section(out, "Blocked")
case("C06 a blocked task stays visible with its cause, what releases it and since when",
     "**T-001**" in blocked and "cause contradiction; released by C-043; since 2026-12-10" in blocked
     and "C-043: no script knows its status" in blocked, out)

# C07 release read from a question
(root / "questions").mkdir()
(root / "questions/C-043-x.md").write_text("---\nid: C-043\nquestion: X?\nstatus: decided\n---\n", encoding="utf-8")
(root / "tasks/task-map.json").write_text(json.dumps({"references": [
    {"prefix": "C", "paths": ["questions/C-*.md"], "field": "status", "closed": ["decided", "discarded"]}]}), encoding="utf-8")
code, out = run(root, "ready")
code2, out2 = run(root, "check")
case("C07 a closed question that releases a task is reported, without changing the task",
     "C-043 is decided: read it and return the task to pending." in out and "status: blocked" in
     (root / "tasks/T-001-stopped.md").read_text(encoding="utf-8") and "C-043 is decided" in out2, out + out2)

# C07b partly released
task(root, "T-002", "Two releases", status="blocked", cause="external", unblocked_by=["C-043", "Ana"])
code, out = run(root, "ready")
case("C13 a task released by part of what blocks it says what still releases it",
     "C-043 is decided: read it and take it out of unblocked-by; Ana still release it." in out, out)

# C08 plan waves
root = project()
task(root, "T-001", "A")
task(root, "T-002", "B", depends_on=["T-001"])
task(root, "T-003", "C", depends_on=["T-001"])
task(root, "T-004", "D", depends_on=["T-002", "T-003"])
task(root, "T-005", "Parent")
task(root, "T-006", "Child", part_of="T-005")
task(root, "T-007", "Stuck", status="blocked", cause="external", unblocked_by=["vendor"])
code, out = run(root, "plan")
w1, w2, w3 = section(out, "Wave 1"), section(out, "Wave 2"), section(out, "Wave 3")
case("C08 plan groups tasks in waves by their dependencies, a parent after its subtasks",
     "**T-001**" in w1 and "**T-006**" in w1 and "**T-002**" in w2 and "**T-003**" in w2 and "**T-005**" in w2
     and "**T-004**" in w3 and "**T-007**" in section(out, "Blocked, outside the waves until they are released")
     and "T001 --> T002" in out and (root / "tasks/PLAN.md").is_file(), out)

# C09 check errors
root = project()
task(root, "T-001", "Loop A", depends_on=["T-002"])
task(root, "T-002", "Loop B", depends_on=["T-001"])
task(root, "T-003", "Missing dep", depends_on=["T-099"])
task(root, "T-004", "Cancelled", status="cancelled")
task(root, "T-005", "On cancelled", depends_on=["T-004"])
task(root, "T-006", "Blocked bare", status="blocked")
task(root, "T-007", "Done bare", status="done")
task(root, "T-008", "Done parent", status="done", evidence="ok")
task(root, "T-009", "Open child", part_of="T-008")
task(root, "T-010", "Bad trigger", trigger="whim")
task(root, "T-011", "Blocked by task", status="blocked", cause="missing", unblocked_by=["T-001"])
code, out = run(root, "check")
expected = ["Circular dependency: T-001 → T-002 → T-001", "T-003: depends on T-099, which does not exist",
            "T-005: depends on T-004, which is cancelled", "T-006: is blocked with no cause",
            "T-006: is blocked and does not name what releases it", "T-007: is done with no Evidence",
            "T-008: is done and its subtask T-009 is still open", "T-010: the trigger 'whim' does not start with one of",
            "WARNING: T-011: is blocked by the task T-001; declare it in depends-on and return to pending"]
missing = [item for item in expected if item not in out]
case("C09 check reports cycles, missing and cancelled dependencies, bare blocks, done without evidence",
     code == 1 and not missing, "missing: %s\n%s" % (missing, out))

# C10 only warnings
root = project()
task(root, "T-001", "No trigger", trigger="", done_when="")
code, out = run(root, "check")
case("C10 check exits with 0 when there are only warnings",
     code == 0 and "has no trigger" in out and "has no Done when criterion" in out, out)

# C11 show
root = project()
task(root, "T-001", "Base")
task(root, "T-002", "Uses base", depends_on=["T-001"])
task(root, "T-003", "Part", part_of="T-001")
code, out = run(root, "show", "T-001")
case("C11 show lists the subtasks and what waits for it", "**T-003**" in section(out, "Subtasks")
     and "**T-002**" in section(out, "Waiting for it"), out)

# C12 language
root = project()
run(root, "--lang", "es", "new", "Escribir la guía")
code, out = run(root, "ready")
text = next((root / "tasks").glob("T-*.md")).read_text(encoding="utf-8")
case("C12 Spanish headings are written and detected", "## Orden" in text and "## Terminada cuando" in text
     and "## Registro" in text and "Listas para empezar" in out, text + out)

# C14 next id
root = project()
task(root, "T-001", "One")
task(root, "T-007", "Seven")
run(root, "new", "Next")
case("C14 RF-001 new takes the id after the highest one", (root / "tasks/T-008-next.md").is_file(),
     str(sorted(p.name for p in (root / "tasks").glob("T-*.md"))))

# C15 fields
root = project()
task(root, "T-003", "Parent")
run(root, "--lang", "en", "new", "Fix it", "--part-of", "T-003", "--role", "QA", "--skills", "a,b", "--priority", "low",
    "--due", "2027-01-31")
text = next((root / "tasks").glob("T-004-*.md")).read_text(encoding="utf-8")
case("C15 RF-001 new writes the fields it is given", all(item in text for item in (
     "part-of: T-003", "role: QA", "skills: [a, b]", "priority: low", "due: 2027-01-31", "Created; trigger: —."))
     and "status: pending" in text, text)

# C16 in progress, order and details
root = project()
task(root, "T-001", "Low one", priority="low")
task(root, "T-002", "High one", priority="high")
p = root / "tasks/T-002-high-one.md"
p.write_text(p.read_text(encoding="utf-8").replace("created: 2026-12-13", "due: 2027-01-31\nrole: QA\ncreated: 2026-12-13"),
             encoding="utf-8")
task(root, "T-003", "Normal one")
task(root, "T-004", "Going", status="in-progress")
task(root, "T-005", "Finished", status="done", evidence="ok")
code, out = run(root, "ready")
ready_part = section(out, "Ready to start")
order = [ready_part.find("**T-002**"), ready_part.find("**T-003**"), ready_part.find("**T-001**")]
case("C16 RF-002 ready orders by priority and due, shows the details and leaves out what is closed",
     -1 not in order and order == sorted(order) and "QA, high, due 2027-01-31" in ready_part
     and "low" in ready_part and "**T-004**" in section(out, "In progress") and "T-005" not in out, out)

# C17 plan: subtask arrow and in progress
root = project()
task(root, "T-001", "Running", status="in-progress")
task(root, "T-002", "After running", depends_on=["T-001"])
task(root, "T-003", "Parent")
task(root, "T-004", "Child", part_of="T-003")
code, out = run(root, "plan")
case("C17 RF-003 plan puts in-progress tasks in the waves and draws a subtask with a dotted arrow",
     "**T-001**" in section(out, "Wave 1") and "**T-002**" in section(out, "Wave 2") and "T004 -.-> T003" in out, out)

# C18 show parent and dependencies
root = project()
task(root, "T-001", "Parent")
task(root, "T-002", "Before")
task(root, "T-003", "Child", part_of="T-001", depends_on=["T-002", "T-099"])
code, out = run(root, "show", "T-003")
deps = section(out, "Depends on")
case("C18 RF-004 show lists the parent and the dependencies, an unknown one by its id",
     "**T-001**" in section(out, "Part of") and "**T-002** · Before" in deps and "- T-099" in deps, out)

# C19 show unknown
code, out = run(root, "show", "T-404")
case("C19 RF-004 show of an unknown id says so and exits with 1", code == 1 and "T-404 does not exist." in out, out)

# C20 clean
root = project()
task(root, "T-001", "Clean")
task(root, "T-002", "Clean too", depends_on=["T-001"])
code, out = run(root, "check")
case("C20 RF-005 a clean project has no findings", code == 0 and "2 tasks, 0 errors, 0 warnings." in out, out)

# C21 format findings
root = project()
(root / "tasks").mkdir()
(root / "tasks/T-000-headless.md").write_text("# No header\n", encoding="utf-8")
task(root, "T-001", "Bad id")
p = root / "tasks/T-001-bad-id.md"
p.write_text(p.read_text(encoding="utf-8").replace("id: T-001", "id: X-1"), encoding="utf-8")
task(root, "T-002", "Twin")
(root / "tasks/T-002-twin-copy.md").write_text((root / "tasks/T-002-twin.md").read_text(encoding="utf-8"), encoding="utf-8")
task(root, "T-003", "Paused", status="paused")
task(root, "T-004", "Urgent", priority="urgent")
task(root, "T-005", "Soon")
p = root / "tasks/T-005-soon.md"
p.write_text(p.read_text(encoding="utf-8").replace("created:", "due: soon\ncreated:"), encoding="utf-8")
task(root, "T-006", "Tired", status="blocked", cause="tired", unblocked_by=["Ana"])
task(root, "T-007", "No order", order="")
code, out = run(root, "check")
expected = ["ERROR: T-000-headless.md: has no header with an id; ignored.", "ERROR: X-1: the id does not follow",
            "ERROR: T-002: duplicate id in", "ERROR: T-003: unknown status 'paused'", "ERROR: T-004: unknown priority 'urgent'",
            "ERROR: T-005: due has 'soon'", "ERROR: T-006: unknown cause 'tired'", "WARNING: T-007: has no Order."]
missing = [item for item in expected if item not in out]
case("C21 RF-005 check reports the format findings with their severity", code == 1 and not missing,
     "missing: %s\n%s" % (missing, out))

# C22 self and parent
root = project()
task(root, "T-001", "Self", depends_on=["T-001"])
task(root, "T-002", "Orphan", part_of="T-099")
code, out = run(root, "check")
case("C22 RF-005 check reports a self dependency and an unknown parent",
     "ERROR: T-001: depends on itself." in out and "ERROR: T-002: is part of T-099, which does not exist." in out, out)

# C23 cycle through a parent
root = project()
task(root, "T-001", "Parent")
task(root, "T-002", "Child", part_of="T-001", depends_on=["T-001"])
code, out = run(root, "check")
case("C23 RF-005 a subtask that depends on its parent is a cycle", "Circular dependency: T-001 → T-002 → T-001" in out, out)

# C24 errors first
root = project()
task(root, "T-001", "Both", trigger="", depends_on=["T-099"])
code, out = run(root, "check")
lines = out.splitlines()
case("C24 RF-005 errors come before warnings and the summary counts both",
     len(lines) == 3 and lines[0].startswith("ERROR:") and lines[1].startswith("WARNING:")
     and "1 tasks, 1 errors, 1 warnings." in lines[2], out)

# C25 plan leaves out what waits for a blocked task (C-055)
root = project()
task(root, "T-001", "Stuck", status="blocked", cause="external", unblocked_by=["vendor"])
task(root, "T-002", "After stuck", depends_on=["T-001"])
task(root, "T-003", "After that", depends_on=["T-002"])
task(root, "T-004", "Parent of stuck")
task(root, "T-005", "Stuck child", part_of="T-004", status="blocked", cause="missing", unblocked_by=["Ana"])
task(root, "T-006", "Free")
code, out = run(root, "plan")
waiting = section(out, "Waiting for blocked tasks, outside the waves")
case("C25 RF-003 a task that waits for a blocked one, directly, through another task or through a subtask, leaves the waves",
     "**T-006**" in section(out, "Wave 1") and all("**%s**" % t not in section(out, "Wave 1") for t in ("T-002", "T-003", "T-004"))
     and "**T-002**" in waiting and "**T-003**" in waiting and "**T-004**" in waiting
     and "waits for T-001" in waiting and "waits for T-005" in waiting and "T002 --> T003" in out, out)

# C26 no status
root = project()
task(root, "T-001", "No status")
p = root / "tasks/T-001-no-status.md"
p.write_text(p.read_text(encoding="utf-8").replace("status: pending\n", ""), encoding="utf-8")
code, out = run(root, "check")
code2, out2 = run(root, "ready")
case("C26 RF-005 a task without status is an error and is not listed as ready",
     code == 1 and "ERROR: T-001: has no status" in out and "T-001" not in out2, out + out2)

# C27 new rejects unknown references
root = project()
task(root, "T-001", "Exists")
code, out = run(root, "new", "Bad refs", "--depends-on", "T-001,T-404")
code2, out2 = run(root, "new", "Bad parent", "--part-of", "T-505")
case("C27 RF-001 new rejects a dependency or a parent that does not exist and writes nothing",
     code == 1 and "T-404 does not exist; no task was written." in out and code2 == 1 and "T-505 does not exist" in out2
     and len(list((root / "tasks").glob("T-*.md"))) == 1, out + out2)

# C28 open subtask of a cancelled parent
root = project()
task(root, "T-001", "Dropped", status="cancelled")
task(root, "T-002", "Left behind", part_of="T-001")
task(root, "T-003", "Closed child", part_of="T-001", status="cancelled")
code, out = run(root, "check")
case("C28 RF-005 an open subtask of a cancelled task is warned, a closed one is not",
     code == 0 and "WARNING: T-002: is part of T-001, which is cancelled" in out and "T-003" not in out, out)

# C29 new records the component
root = project()
run(root, "--lang", "en", "new", "Code the invoice rules", "--component", "services\\invoices\\", "--assignee", "Pia")
text = next((root / "tasks").glob("T-001-*.md")).read_text(encoding="utf-8")
case("C29 RF-001 new records the component as a folder relative to the root, and the assignee",
     "component: services/invoices\n" in text and "assignee: Pia\n" in text, text)

# C30 todo of a component
root = project()
task(root, "T-001", "Rules", component="services/invoices")
task(root, "T-002", "Errors", component="services/invoices", depends_on=["T-001"])
task(root, "T-003", "Missing state", component="services/invoices", status="blocked", cause="missing",
     unblocked_by=["Design"])
task(root, "T-004", "Done part", component="services/invoices", status="done", evidence="ok")
task(root, "T-005", "Other component", component="services/collections")
task(root, "T-006", "No component")
code, out = run(root, "todo", "services/invoices")
todo_path = root / "services" / "invoices" / "TODO.md"
written = todo_path.read_text(encoding="utf-8") if todo_path.is_file() else ""
case("C30 RF-006 todo writes the open tasks of the component in its folder, grouped as in ready",
     code == 0 and written.startswith("# Open work of services/invoices") and "do not edit it" in written
     and "**T-001**" in section(written, "Ready to start") and "**T-002**" in section(written, "Waiting for other tasks")
     and "**T-003**" in section(written, "Blocked") and "cause missing" in written
     and all(ref not in written for ref in ("T-004", "T-005", "T-006")) and "TODO written:" in out, out + written)

# C31 todo of a component with no open tasks
root = project()
task(root, "T-001", "Closed", component="ui", status="done", evidence="ok")
code, out = run(root, "--lang", "es", "todo", "ui/")
written = (root / "ui" / "TODO.md").read_text(encoding="utf-8")
case("C31 RF-006 todo of a component without open tasks writes every group as empty",
     code == 0 and written.startswith("# Trabajo abierto de ui") and written.count("Ninguna.") == 6, written)

# C32 ready and plan by role and by person
root = project()
(root / "docs").mkdir(parents=True, exist_ok=True)
(root / "docs" / "roles.md").write_text("| Role | People |\n|---|---|\n| Design | Ana |\n| QA | Ana, Luis |\n| Construction | Luis |\n",
                                        encoding="utf-8")
(root / "tasks").mkdir(parents=True, exist_ok=True)
(root / "tasks" / "task-map.json").write_text(json.dumps({"roles-file": "../docs/roles.md"}), encoding="utf-8")
for tid, title, role in (("T-001", "Model", "Design"), ("T-002", "Cases", "QA"), ("T-003", "Code", "Construction")):
    task(root, tid, title)
    path = next((root / "tasks").glob(f"{tid}-*.md"))
    path.write_text(path.read_text(encoding="utf-8").replace("priority: normal", f"priority: normal\nrole: {role}"), encoding="utf-8")
path = next((root / "tasks").glob("T-003-*.md"))
path.write_text(path.read_text(encoding="utf-8").replace("role: Construction", "role: Construction\nassignee: Pia"), encoding="utf-8")
_, by_role = run(root, "ready", "--role", "Design")
_, ana = run(root, "ready", "--person", "Ana")
_, pia = run(root, "ready", "--person", "Pia")
code, plan_out = run(root, "plan", "--role", "QA")
case("C32 RF-002 RF-003 ready and plan keep the tasks of some roles, or of a person through the roles file and the assignee",
     by_role.startswith("# What can be done of Design") and "T-001" in by_role and "T-002" not in by_role
     and "T-001" in ana and "T-002" in ana and "T-003" not in ana
     and "T-003" in pia and "(Construction (Pia)" not in pia and "Construction (Pia)" in pia and "Pia does not exercise any role" in pia
     and "T-002" in plan_out and "T-001" not in plan_out.split("```")[0] and "Only the tasks of QA" in plan_out
     and not (root / "tasks" / "PLAN.md").exists(), by_role + ana + pia + plan_out)

# C33 a role outside the roles file is warned
code, out = run(root, "check")
path = next((root / "tasks").glob("T-001-*.md"))
path.write_text(path.read_text(encoding="utf-8").replace("role: Design", "role: Desing"), encoding="utf-8")
code2, out2 = run(root, "check")
case("C33 RF-005 check warns of a role that is not in the roles file",
     "role '" not in out and code2 == 0 and "WARNING: T-001: role 'Desing' is not among the roles of the project (../docs/roles.md)." in out2,
     out + out2)

# C34 a task stopped by a signal is reported as released when the signal is resolved
root = project()
task(root, "T-001", "Code rule 3", status="blocked", cause="missing", unblocked_by=["S-004"])
(root / "tasks" / "task-map.json").write_text(json.dumps({"references": [
    {"prefix": "S", "root": "..", "paths": ["signals/S-*.md"], "field": "status", "closed": ["resolved", "discarded"]}]}),
    encoding="utf-8")
(root / "signals").mkdir(parents=True, exist_ok=True)
signal_path = root / "signals" / "S-004-no-transition.md"
signal_path.write_text("---\nid: S-004\nstatus: open\n---\n", encoding="utf-8")
_, before = run(root, "ready")
signal_path.write_text("---\nid: S-004\nstatus: resolved\n---\n", encoding="utf-8")
_, after = run(root, "ready")
case("C34 RF-002 a task stopped by a signal is reported as released when the signal is resolved",
     "released by S-004" in before and "S-004 is resolved" not in before
     and "S-004 is resolved: read it and return the task to pending." in after, before + after)

# C35 to C38 what a task needs to start (C-073)
root = project()
task(root, "T-001", "Complete")
task(root, "T-002", "No criterion", done_when="", component="ui")
task(root, "T-003", "Nothing said", order="", done_when="")
task(root, "T-004", "Waits", depends_on=["T-001"], done_when="")
task(root, "T-005", "Started", status="in-progress", done_when="")
code, out = run(root, "ready")
incomplete = section(out, "Missing something to start")
case("C35 RF-002 a task without order or done criterion is not ready, and ready says what is missing",
     "**T-001**" in section(out, "Ready to start") and "T-002" not in section(out, "Ready to start")
     and re.search(r"\*\*T-002\*\*.*\n  missing: Done when\n", incomplete)
     and re.search(r"\*\*T-003\*\*.*\n  missing: Order, Done when\n", incomplete), out)
case("C36 RF-002 a task that waits or is in progress stays in its group",
     "**T-004**" in section(out, "Waiting for other tasks") and "**T-005**" in section(out, "In progress")
     and "T-004" not in incomplete and "T-005" not in incomplete, out)
code, out = run(root, "plan")
waves = section(out, "Wave 1")
case("C37 RF-003 plan keeps the incomplete task in its wave and says what is missing",
     re.search(r"\*\*T-002\*\*.*\n  missing: Done when\n", waves) and "**T-001**" in waves
     and re.search(r"\*\*T-004\*\*.*\n  missing: Done when\n", section(out, "Wave 2")), out)
code, out = run(root, "--lang", "es", "todo", "ui")
case("C38 RF-006 todo shows the same group, here in Spanish",
     re.search(r"\*\*T-002\*\*.*\n  falta: Terminada cuando\n", section(out, "Les falta algo para empezar")), out)

print("%d of %d cases pass" % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
