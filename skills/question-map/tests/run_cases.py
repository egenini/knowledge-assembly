"""Runs the cases of GEC-01 against question-map on temporary projects built by each case."""
import os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts/question_map.py"
results = []
HEADINGS = {"context": "Context", "current_state": "Current state", "positions": "Positions",
            "decision": "Decision", "log": "Log", "pending": "Pending"}


def folder(name="p"):
    """An empty project folder in a temporary place with no question folder above it."""
    path = Path(tempfile.mkdtemp(prefix="qm-gec01-")) / name
    path.mkdir()
    return path


def question(root, qid, text, status="open", arises="", depends=(), role="", created="2026-01-01",
             log=None, **sections):
    """Write a question file in root/questions with the given header and sections (English headings)."""
    target = Path(root) / "questions"
    target.mkdir(parents=True, exist_ok=True)
    sections.setdefault("current_state", "Where it was left." if status in ("open", "waiting") else "")
    if status in ("proposed", "decided"):
        sections.setdefault("decision", "The answer to " + qid + ".")
    lines = ["---", "id: " + qid, "question: " + text, "status: " + status, "role: " + role,
             "arises-from: " + arises, "depends-on: [" + ", ".join(depends) + "]", "created: " + created, "---", "",
             "# " + qid + " · " + text, ""]
    for key in ("context", "current_state", "positions", "decision"):
        if sections.get(key):
            lines += ["## " + HEADINGS[key], "", sections[key], ""]
    lines += ["## Log", ""] + ["- " + entry for entry in (log or [created + ": Opened."])] + [""]
    if sections.get("pending"):
        lines += ["## Pending", "", sections["pending"], ""]
    (target / (qid + "-q.md")).write_text("\n".join(lines), encoding="utf-8")


def run(root, *args, lang="en", env=None):
    """Run question_map.py from the project folder; lang None leaves the language to detection."""
    extra = ["--lang", lang] if lang else []
    environment = dict(os.environ)
    environment.pop("QUESTION_MAP_LANG", None)
    environment.update(env or {})
    done = subprocess.run([sys.executable, str(SCRIPT), *extra, *args], cwd=str(root), capture_output=True,
                          text=True, encoding="utf-8", env=environment)
    return done.returncode, done.stdout + done.stderr


def section(text, title):
    """Text of a Markdown section from its heading to the next heading of the same or higher level."""
    match = re.search(r"^(#+) " + re.escape(title) + r".*?$", text, re.M)
    if not match:
        return ""
    level = len(match.group(1))
    rest = text[match.end():]
    end = re.search(r"^#{1,%d} " % level, rest, re.M)
    return rest[:end.start()] if end else rest


def case(name, ok, detail=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + detail))


def files(root):
    return sorted(p.name for p in (Path(root) / "questions").glob("C-*.md"))


# RF-001 Open a question

p = folder()
code, out = run(p, "new", "Which database do we use?", "--role", "Architecture")
created = (p / "questions/C-001-which-database-do-we-use.md")
text = created.read_text(encoding="utf-8") if created.is_file() else ""
case("C01 RF-001 new creates C-001 with its header, its empty sections and the map",
     code == 0 and "status: open" in text and "role: Architecture" in text and "## Context" in text
     and "## Current state" in text and re.search(r"^- \d{4}-\d{2}-\d{2}: Question opened\.$", text, re.M)
     and (p / "questions/MAP.md").is_file(), out + text)

question(p, "C-005", "A later one?")
code, out = run(p, "new", "Next one?")
case("C02 RF-001 the new id follows the highest one written", "C-006-next-one.md" in files(p), out)

code, out = run(p, "new", "Arising?", "--arises-from", "C-001", "--depends-on", "C-005")
text = (p / "questions/C-007-arising.md").read_text(encoding="utf-8")
case("C03 RF-001 new records where it arises from and what it depends on",
     "arises-from: C-001" in text and "depends-on: [C-005]" in text and "Question opened from C-001." in text, text)

before = files(p)
code, out = run(p, "new", "Orphan?", "--arises-from", "C-099")
case("C04 RF-001 an unknown reference stops the creation",
     code != 0 and "Unknown question id(s): C-099" in out and files(p) == before, out)

es = folder()
run(es, "new", "¿Qué base usamos?", lang="es")
text = next((es / "questions").glob("C-001-*.md")).read_text(encoding="utf-8")
code, out = run(es, "overview", lang=None)
case("C05 RF-001 --lang sets the headings and later runs detect the language",
     "## Contexto" in text and "## Estado actual" in text and "## Registro" in text
     and "Se abre la cuestión." in text and "# Dónde nos quedamos" in out, text + out)

env_project = folder()
code, out = run(env_project, "overview", lang=None, env={"QUESTION_MAP_LANG": "es"})
case("C06 RF-001 without questions the language comes from QUESTION_MAP_LANG", "No hay cuestiones activas." in out, out)
code, out = run(env_project, "overview", lang=None)
case("C07 RF-001 without questions or variable the language is English", "There are no active questions." in out, out)

# RF-002 Resume: overview

o = folder()
question(o, "C-001", "Old open?", log=["2026-01-01: Opened."])
question(o, "C-002", "Recent open?", log=["2026-01-01: Opened.", "2026-03-01: Worked."],
         pending="- Write the summary")
question(o, "C-003", "Closed dependency?", status="decided")
question(o, "C-004", "Waiting for a closed one?", status="waiting", depends=["C-003"])
question(o, "C-005", "Proposed one?", status="proposed")
question(o, "C-006", "Waiting for an open one?", status="waiting", depends=["C-001"], role="Product")
question(o, "C-007", "Decided with pending?", status="decided", pending="- Update the guide")
question(o, "C-008", "Discarded one?", status="discarded")
question(o, "C-009", "Waiting for a person?", status="waiting", current_state="Waits for T-002, the vendor answer.")
code, out = run(o, "overview")
case("C08 RF-002 the last question worked on comes first", "Recent open? (C-002)" in section(out, "Last worked on"), out)
case("C09 RF-002 a waiting question whose dependencies are closed is ready to resume",
     "(C-004)" in section(out, "Ready to resume") and "(C-009)" not in section(out, "Ready to resume"), out)
case("C10 RF-002 proposed decisions are listed apart", "(C-005)" in section(out, "Decisions waiting for acceptance"), out)
case("C11 RF-002 a waiting question names the open questions it waits for",
     "Waits for: Old open? (C-001)" in out, out)
case("C12 RF-002 each active question shows its Pending block",
     "Pending:" in section(out, "Last worked on") and "Write the summary" in section(out, "Last worked on"), out)
case("C13 RF-002 closed questions with pending items are listed apart",
     "Update the guide" in section(out, "Pending tasks of closed questions"), out)
active = out.split("## Pending tasks of closed questions")[0]
case("C14 RF-002 decided and discarded questions are not listed as active",
     "(C-003)" not in active and "(C-008)" not in active and "(C-007)" not in active, out)
code, out = run(o, "overview", "--role", "product")
case("C15 RF-002 --role keeps the questions of that role, in any case",
     "Only questions of the role product." in out and "(C-006)" in out and "(C-002)" not in out, out)
code, out = run(folder(), "overview")
case("C16 RF-002 without active questions it says so", "There are no active questions." in out, out)

# RF-003 Context

c = folder()
question(c, "C-001", "Root?", status="decided")
question(c, "C-002", "Middle?", arises="C-001")
question(c, "C-003", "Target?", arises="C-002", depends=["C-001", "C-009"])
question(c, "C-004", "Child of target?", arises="C-003")
question(c, "C-005", "Waits for target?", status="waiting", depends=["C-003"])
code, out = run(c, "context", "C-003")
path_part = section(out, "Path from the root")
case("C17 RF-003 the path from the root lists the origins from the root down",
     path_part.find("**C-001**") != -1 and path_part.find("**C-001**") < path_part.find("**C-002**"), out)
deps = section(out, "Questions it depends on")
case("C18 RF-003 each dependency shows its decision, and a missing one says so",
     "Decision: The answer to C-001." in deps and "**C-009**: does not exist." in deps, out)
case("C19 RF-003 the questions that arise from it and the ones waiting for it are listed",
     "**C-004**" in section(out, "Questions that arise from this one")
     and "**C-005**" in section(out, "Questions waiting for its decision"), out)
case("C20 RF-003 the warnings shown are the ones of the question",
     "C-009, which does not exist" in section(out, "Errors and warnings"), out)
code, out = run(c, "context", "C-002")
case("C21 RF-003 a question without warnings shows no Warnings section", "## Errors and warnings" not in out, out)
code, out = run(c, "context", "C-077")
case("C22 RF-003 an unknown id stops with an error", code != 0 and "Question not found: C-077" in out, out)

# RF-004 Map

m = folder()
question(m, "C-001", "First?", status="decided")
question(m, "C-002", "Second?", arises="C-001")
question(m, "C-003", "Third?", status="waiting", depends=["C-001"])
question(m, "C-004", "Fourth?", status="proposed")
question(m, "C-005", "Fifth?", arises="C-404")
code, out = run(m, "map")
text = (m / "questions/MAP.md").read_text(encoding="utf-8")
case("C23 RF-004 MAP.md draws each question, where it arises from and what it waits for",
     "flowchart LR" in text and "C001 --> C002" in text and "C003 -. waits .-> C001" in text
     and "| [C-002](C-002-q.md) | Second? | open | — | C-001 | — |" in text, text)
case("C24 RF-004 MAP.md lists what is ready, what is to accept and the warnings",
     "C-003" in section(text, "Ready to resume") and "C-004: Fourth?" in section(text, "Decisions to accept")
     and "C-404" in section(text, "Errors and warnings"), text)
case("C25 RF-004 map prints the counts by status and the questions ready to resume",
     "(5 questions: 1 decided, 2 open, 1 proposed, 1 waiting)" in out
     and "READY: C-003 can be resumed" in out, out)

# RF-005 Check

k = folder()
question(k, "C-001", "Clean?")
code, out = run(k, "check")
case("C26 RF-005 a project without warnings exits with 0", code == 0 and "1 questions, 0 errors, 0 warnings." in out, out)

FINDINGS = [
    ("C27 RF-005 unknown status is an error", dict(status="paused"), "ERROR", "unknown status 'paused'"),
    ("C28 RF-005 origin that does not exist is an error", dict(arises="C-404"), "ERROR",
     "arises from C-404, which does not exist"),
    ("C29 RF-005 dependency on itself is an error", dict(depends=["C-002"]), "ERROR", "depends on itself"),
    ("C30 RF-005 dependency that does not exist is an error", dict(depends=["C-404"]), "ERROR",
     "depends on C-404, which does not exist"),
    ("C31 RF-005 proposed without Decision is a warning", dict(status="proposed", decision=" "), "WARNING",
     "is proposed and has no Decision block"),
    ("C32 RF-005 open with an empty current state is a warning", dict(current_state=" "), "WARNING",
     "is open and its current state is empty"),
    ("C33 RF-005 waiting without dependencies is a warning", dict(status="waiting"), "WARNING",
     "is waiting with no declared dependencies"),
    ("C34 RF-005 pending item worded as a decision is a warning", dict(pending="- Decide the format"), "WARNING",
     "asks for a decision"),
    ("C35 RF-005 pending item worded as a decision in Spanish is a warning", dict(pending="- Definir si se publica"),
     "WARNING", "asks for a decision"),
]
for name, values, severity, expected in FINDINGS:
    k = folder()
    question(k, "C-001", "Clean?")
    question(k, "C-002", "Under check?", **values)
    code, out = run(k, "check")
    exit_ok = code == (1 if severity == "ERROR" else 0)
    case(name, exit_ok and re.search(r"^" + severity + r": C-002: .*" + re.escape(expected), out, re.M), out)

k = folder()
question(k, "C-001", "Waits for a task?", status="waiting", current_state="Waits for T-004, the real test.")
question(k, "C-002", "Waits for a question by id?", status="waiting", current_state="Waits for C-001.")
code, out = run(k, "check")
case("C36 RF-005 a waiting question that names a task or artifact by its id is not warned; naming a question is",
     "C-001: is waiting" not in out and "C-002: is waiting" in out, out)

k = folder()
question(k, "C-001", "One?", depends=["C-002"])
question(k, "C-002", "Two?", depends=["C-001"])
code, out = run(k, "check")
case("C37 RF-005 circular dependency is an error",
     code == 1 and "ERROR: Circular dependency: C-001 → C-002 → C-001." in out, out)

k = folder()
question(k, "C-001", "One?")
question(k, "X-1", "Bad id?")
(k / "questions/no-header.md").write_text("Just text.\n", encoding="utf-8")
shutil.copy(k / "questions/C-001-q.md", k / "questions/C-001-copy.md")
code, out = run(k, "check")
case("C38 RF-005 bad id, file without header and duplicate id are errors",
     code == 1 and "3 errors, 0 warnings." in out and "ERROR: X-1: the id does not follow the C-NNN format." in out and "no-header.md: has no header with an id; ignored." in out
     and "ERROR: C-001: duplicate id in" in out, out)

k = folder()
question(k, "C-001", "Clean?")
question(k, "C-002", "Errors first?", depends=["C-404"], current_state=" ")
code, out = run(k, "check")
lines_out = [line for line in out.splitlines() if line.startswith(("ERROR", "WARNING"))]
case("C50 RF-005 errors come before warnings and the summary counts both",
     [line.split(":")[0] for line in lines_out] == ["ERROR", "WARNING"]
     and "2 questions, 1 errors, 1 warnings." in out and code == 1, out)
code, out = run(k, "context", "C-002")
case("C51 RF-005 context and the map label each finding with its severity",
     "- Error: C-002: depends on C-404" in section(out, "Errors and warnings")
     and "- Warning: C-002: is open" in section(out, "Errors and warnings"), out)

# RF-006 Nested projects

top = folder("product")
question(top, "C-001", "Product decision?", status="decided")
question(top, "C-002", "Other product decision?", status="decided")
run(top, "map")
run(top, "project", "--key", "product")
child = top / "module-a"
child.mkdir()
question(child, "C-001", "Module question?", depends=["product/C-001"], log=["2026-05-01: Worked."])
run(child, "map")
code, out = run(child, "project")
case("C39 RF-006 a project inside another has it as its parent and is warned while its key is undeclared",
     "Contained in: product" in out and "module-a (not declared" in out and "WARNING: The project product/module-a has no declared key" in out, out)
code, out = run(child, "project", "--key", "mod-a")
case("C40 RF-006 project --key declares the key", "Key: mod-a" in out and "product/mod-a" in out
     and (child / "questions/PROJECT.md").is_file(), out)
code, out = run(child, "project", "--key", "Mod A")
case("C41 RF-006 a key outside lowercase letters, digits and hyphens is rejected", code != 0 and "must use lowercase" in out, out)
code, out = run(child, "check")
case("C42 RF-006 a dependency on a question of a containing project, written with its path, is valid",
     code == 0, out)
code, out = run(child, "context", "C-001")
case("C43 RF-006 context of a contained project includes what it depends on in the containing project",
     "**product/C-001**" in section(out, "Questions it depends on") and "Project: product/mod-a." in out, out)
ancestors = section(out, "Decisions of the projects that contain this one")
case("C49 RF-006 context of a contained project includes the other decisions of the containing projects",
     "**product/C-002**" in ancestors and "product/C-001" not in ancestors, out)
code, out = run(top, "overview")
case("C44 RF-006 overview at the top shows the last question worked on in a contained project and the contained projects",
     "(product/mod-a/C-001)" in section(out, "Last worked on")
     and "product/mod-a: 1 active, 0 to accept, last activity 2026-05-01." in section(out, "Contained projects"), out)
code, out = run(top, "--project", "mod-a", "context", "C-001")
case("C45 RF-006 --project selects a contained project by its key", code == 0 and "Module question?" in out, out)
sibling = top / "module-b"
sibling.mkdir()
question(sibling, "C-001", "Sibling question?", depends=["product/mod-a/C-001"])
run(sibling, "project", "--key", "mod-b")
code, out = run(sibling, "check")
case("C46 RF-006 a dependency on a question of a project that does not contain it is warned",
     code == 1 and "ERROR: C-001: depends on product/mod-a/C-001" in out and "neither in this project nor in a project that contains it" in out, out)
code, out = run(top, "check", "--all")
case("C47 RF-006 check --all validates every project and names the project of each warning",
     "3 projects," in out and "product/mod-b: C-001: depends on product/mod-a/C-001" in out, out)
(top / "module-c").mkdir()
question(top / "module-c", "C-001", "Duplicate key?")
run(top / "module-c", "project", "--key", "mod-a")
code, out = run(top, "project")
case("C48 RF-006 two contained projects with the same key are warned",
     "ERROR: Two projects contained in product use the key 'mod-a'." in out, out)


# RF-006 Folders the search skips (C-051)
top = folder("suite")
question(top, "C-001", "Suite decision?")
run(top, "project", "--key", "suite")
for sub in ("build/addin-b", ".docs/addin-c", "tools/addin-d", "addin-a"):
    project = top / sub
    project.mkdir(parents=True)
    question(project, "C-001", "Add-in question?")
    run(project, "project", "--key", sub.split("/")[-1])
code, out = run(top, "project")
case("C52 RF-006 by default the search skips folders that start with a dot and the default list",
     "suite/addin-a" in out and "suite/addin-d" in out and "addin-b" not in out and "addin-c" not in out
     and "Not searched for contained projects: folders that start with a dot, __pycache__, bin, build," in out, out)
project_file = top / "questions/PROJECT.md"
project_file.write_text(project_file.read_text(encoding="utf-8").replace("key: suite", "key: suite\nskip: [tools, '!build', '!.docs']"),
                        encoding="utf-8")
code, out = run(top, "project")
case("C53 RF-006 the skip field adds folders and !name searches a skipped folder anyway",
     "suite/addin-a" in out and "suite/addin-b" in out and "suite/addin-c" in out and "addin-d" not in out
     and "folders that start with a dot (except .docs)" in out and ", tools" in out and "build" not in out.split("Not searched")[1].split("\n")[0], out)
code, out = run(top, "project", "--key", "suite-x")
case("C54 RF-006 declaring the key again keeps the skip field", "skip: [tools" in project_file.read_text(encoding="utf-8")
     and "suite-x/addin-b" in out, out)


# Expected effect (C-056)


def with_effect(root, qid, lines, heading="Expected effect"):
    path = Path(root) / "questions" / (qid + "-q.md")
    path.write_text(path.read_text(encoding="utf-8") + "\n## " + heading + "\n\n" + "\n".join(lines) + "\n", encoding="utf-8")


e = folder()
question(e, "C-001", "Simplify the sheet?", status="decided")
with_effect(e, "C-001", ["- Signal: three artifacts per feature", "- Change: one block less", "- Expected: one artifact per feature",
                         "- Review: 2999-01-01", "- Result:"])
question(e, "C-002", "Checked one?", status="decided")
with_effect(e, "C-002", ["- Expected: fewer questions", "- Review: 2020-01-01", "- Result: met on 2020-02-01, two instead of five"])
question(e, "C-003", "Open one?")
with_effect(e, "C-003", ["- Expected: something", "- Review: 2020-01-01"])
question(e, "C-004", "Event review?", status="decided")
with_effect(e, "C-004", ["- **Se espera**: ningún agente pregunta X", "- **Se revisa**: al terminar T-001"], heading="Efecto esperado")
code, out = run(e, "overview")
effects = section(out, "Effects to check")
case("C55 RF-002 overview lists the decided questions whose expected effect has no result, in either language",
     "Simplify the sheet? (C-001)" in effects and "review: 2999-01-01; expected: one artifact per feature" in effects
     and "Event review? (C-004)" in effects and "review: al terminar T-001" in effects
     and "C-002" not in effects and "C-003" not in effects, out)
code, out = run(e, "check")
case("C56 RF-005 check warns when the review date passed without result, and not for a future date, an event or a result",
     code == 0 and "4 questions, 0 errors, 0 warnings." in out, out)
question(e, "C-005", "Overdue?", status="decided")
with_effect(e, "C-005", ["- Expected: one artifact", "- Review: 2020-01-01"])
question(e, "C-006", "Incomplete?", status="decided")
with_effect(e, "C-006", ["- Signal: too many artifacts", "- Change: removed a block"])
code, out = run(e, "check")
case("C57 RF-005 check warns about an overdue review and about an expected effect without Expected or Review",
     code == 0 and "WARNING: C-005: the review of its expected effect was due on 2020-01-01 and it has no result." in out
     and "WARNING: C-006: its expected effect does not say Expected, Review." in out, out)
code, out = run(e, "check", lang="es")
case("C58 RF-005 the warnings of the expected effect in Spanish",
     "C-005: la revisión de su efecto esperado vencía el 2020-01-01 y no tiene resultado." in out
     and "C-006: su efecto esperado no dice Se espera, Se revisa." in out, out)

# Reason of the decision and who can change it (C-071)

d = folder()
run(d, "new", "New one?")
text = (d / "questions/C-001-new-one.md").read_text(encoding="utf-8")
case("C81 RF-001 new leaves the place for the reason and for who can change the decision",
     re.search(r"^## Decision\n\n- Reason:\n- Can be changed by:\n", text, re.M), text)
run(d, "new", "¿Otra?", lang="es")
text = (d / "questions/C-002-otra.md").read_text(encoding="utf-8")
case("C82 RF-001 the same in Spanish", "- Motivo:\n- La puede cambiar:\n" in text, text)
code, out = run(d, "check")
case("C83 RF-005 the empty lines of a new question give no finding about its decision",
     "decision" not in out.lower() and "0 errors" in out, out)

d = folder()
EMPTY_LINES = "- Reason:\n- Can be changed by:"
question(d, "C-001", "No reason?", status="proposed", decision="Use A.\n\n" + EMPTY_LINES)
question(d, "C-002", "With a role?", status="proposed", role="Architecture", decision="Use B.\n\n- Reason: it is simpler.")
question(d, "C-003", "Complete?", status="proposed", decision="Use C.\n\n- **Motivo**: es simple.\n- **La puede cambiar:** Ana")
question(d, "C-004", "Only the lines?", status="proposed", decision=EMPTY_LINES)
question(d, "C-005", "Decided before?", status="decided", decision="Use E.")
question(d, "C-006", "Reason in a list?", status="proposed", role="QA", decision="Use F.\n\n- Reason:\n  - it is faster\n  - it is cheaper")
code, out = run(d, "check")
case("C84 RF-005 a proposed decision without its reason or who can change it is warned",
     code == 0 and "WARNING: C-001: its decision does not say Reason, Can be changed by." in out, out)
case("C85 RF-005 the role of the question stands for who can change the decision", "C-002" not in out, out)
case("C86 RF-005 the lines are read in either language, in bold, and with their value in a list below",
     "C-003" not in out and "C-006" not in out, out)
case("C87 RF-005 a block with only the empty lines is a missing decision",
     "WARNING: C-004: is proposed and has no Decision block." in out and "C-004: its decision" not in out, out)
case("C88 RF-005 a question already decided gives no warning", "C-005" not in out and "0 errors, 2 warnings." in out, out)
question(d, "C-007", "Child?", arises="C-002")
question(d, "C-008", "Child of an open one?", arises="C-009")
question(d, "C-009", "Open one?", decision=EMPTY_LINES)
parent = section(run(d, "context", "C-007")[1], "Path from the root")
case("C89 RF-003 a decision shown carries its reason and, without its own line, the role that can change it",
     "- Reason: it is simpler." in parent and "- Can be changed by: Architecture" in parent, parent)
parent = section(run(d, "context", "C-008")[1], "Path from the root")
case("C90 RF-003 the empty lines are not shown as a decision",
     "Decision:" not in parent and "Current state: Where it was left." in parent, parent)

# Find the decisions that affect a change (C-074)

w = folder()
question(w, "C-001", "¿Cómo se versiona la API pública?", status="decided",
         decision="La versión va en el encabezado.\n\n- Motivo: migran en momentos distintos.\n- Se aplica a: `services/api/**`, docs/api")
question(w, "C-002", "Which database?", status="proposed", decision="Use PostgreSQL for the API.\n\n- Applies to: services")
question(w, "C-003", "Which API gateway?", decision=EMPTY_LINES)
question(w, "C-004", "Discarded API one?", status="discarded", decision="Use SOAP.")
question(w, "C-005", "Which queue?", status="decided", decision="Use a table.")
code, out = run(w, "find", "VERSION", "publica")
case("C91 RF-007 find by words ignores case and accents and shows the decision with its lines",
     code == 0 and "**C-001**" in out and "La versión va en el encabezado." in out and "- Motivo: migran" in out and "C-002" not in out, out)
code, out = run(w, "find", "api")
case("C92 RF-007 find covers the accepted and the proposed decisions, with their status, and no others",
     "**C-001**" in out and re.search(r"\*\*C-002\*\*.*proposed", out) and "C-003" not in out and "C-004" not in out, out)
code, out = run(w, "find", "--path", "services/api/v2")
case("C93 RF-007 find by folder takes the decisions of a folder that contains it",
     "**C-001**" in out and "**C-002**" in out and "1 more decisions do not say which folders" in out and "C-005" not in out, out)
code, out = run(w, "find", "--path", "docs")
case("C94 RF-007 find by folder takes the decisions of a folder inside it, and not the ones of another",
     "**C-001**" in out and "C-002" not in out, out)
code, out = run(w, "find", "--path", "services/api-old")
case("C95 RF-007 a folder whose name only starts the same is another folder", "C-001" not in out and "**C-002**" in out, out)
code, out = run(w, "find", "postgresql", "--path", "services\\api")
case("C96 RF-007 words and folder are used together", "**C-002**" in out and "C-001" not in out, out)
code, out = run(w, "find", "kafka")
case("C97 RF-007 without results it says so and suggests other words", code == 0 and "No decision found." in out and "synonym" in out, out)
code, out = run(w, "find")
case("C98 RF-007 find without words or folder is an error", code != 0 and "find needs words" in out, out)
question(w, "C-006", "New queue?", status="decided", decision="Use a broker.")
with_effect(w, "C-006", ["- C-005 · the whole decision"], heading="Replaces")
code, out = run(w, "find", "table")
case("C99 RF-007 a decision found carries the notice of its replacement", "Replaced by: New queue? (C-006)" in out, out)
code, out = run(w, "check")
case("C100 RF-005 Applies to and Reconsider if are optional", "Applies" not in out and "Reconsider" not in out, out)

top = folder("product")
question(top, "C-001", "Product log format?", status="decided", decision="Use JSON logs.\n\n- Applies to: module-a/src")
run(top, "project", "--key", "product")
run(top, "map")
child = top / "module-a"
child.mkdir()
question(child, "C-001", "Module log level?", status="decided", decision="Use info logs.\n\n- Applies to: src/core")
run(child, "project", "--key", "mod-a")
code, out = run(child, "find", "logs")
case("C101 RF-007 find covers the projects that contain the current one", "**product/C-001**" in out and "**C-001**" in out, out)
code, out = run(child, "find", "--path", "src")
case("C102 RF-007 the folders of each decision are relative to its own project", "**product/C-001**" in out and "**C-001**" in out, out)
code, out = run(top, "find", "--path", "module-a/src/core")
case("C103 RF-007 the same from the containing project", "**C-001**" in out and "**product/mod-a/C-001**" in out, out)

# Replacements (C-072)


def replaces(root, qid, *lines, heading="Replaces"):
    with_effect(root, qid, ["- " + line for line in lines], heading=heading)


r = folder()
question(r, "C-001", "Old one?", status="decided", decision="Use A and B.")
question(r, "C-002", "Other old one?", status="decided", decision="Use C.")
question(r, "C-003", "Child of the old one?", arises="C-001")
question(r, "C-004", "New one?", status="decided", decision="Use D.")
replaces(r, "C-004", "C-001 · the use of B", "C-002 · the whole decision")
before_text = (r / "questions/C-001-q.md").read_text(encoding="utf-8")
code, out = run(r, "context", "C-001")
case("C59 RF-003 context of a replaced decision says which question replaced it, in what, and the new decision",
     "Replaced by: New one? (C-004). What it replaces: the use of B." in section(out, "Changes to its decision")
     and "New decision: Use D." in section(out, "Changes to its decision"), out)
code, out = run(r, "context", "C-003")
path_text = section(out, "Path from the root")
case("C60 RF-003 a replaced decision shown in the path from the root carries its notice",
     "Decision: Use A and B." in path_text and "Replaced by: New one? (C-004)." in path_text, out)
code, out = run(r, "context", "C-002")
case("C61 RF-003 one question replaces parts of several decisions",
     "What it replaces: the whole decision." in section(out, "Changes to its decision"), out)
question(r, "C-005", "Another new one?", status="decided", decision="Use E.")
replaces(r, "C-005", "C-001: the use of A")
code, out = run(r, "context", "C-001")
case("C62 RF-003 a decision replaced in parts by several questions shows every notice",
     "(C-004). What it replaces: the use of B." in out and "(C-005). What it replaces: the use of A." in out, out)
run(r, "map")
case("C63 RF-003 the replaced question is not modified",
     (r / "questions/C-001-q.md").read_text(encoding="utf-8") == before_text)

seen = {}
for status in ("open", "waiting", "proposed", "discarded"):
    r = folder()
    question(r, "C-001", "Old one?", status="decided")
    question(r, "C-002", "New one?", status=status, current_state="Waits for T-001.")
    replaces(r, "C-002", "C-001 · one part")
    seen[status] = section(run(r, "context", "C-001")[1], "Changes to its decision")
case("C64 RF-003 while the new question is active the old decision is under review and in force",
     all("Under review in: New one? (C-002, %s). What it may replace: one part. It stays in force meanwhile." % status in seen[status]
         and "Replaced by" not in seen[status] for status in ("open", "waiting", "proposed")), str(seen))
case("C65 RF-003 a discarded question gives no notice", seen["discarded"] == "", str(seen))

r = folder()
question(r, "C-001", "First?", status="decided")
question(r, "C-002", "Second?", status="decided")
question(r, "C-003", "Third?", status="decided", decision="The last answer.")
replaces(r, "C-002", "C-001 · all")
replaces(r, "C-003", "C-002 · all")
code, out = run(r, "context", "C-001")
case("C66 RF-003 when the new decision was replaced in turn, its notice follows",
     "(C-002)" in section(out, "Changes to its decision") and "New decision: The last answer." in section(out, "Changes to its decision"), out)

r = folder()
question(r, "C-001", "Old one?", status="decided", pending="- Do something")
with_effect(r, "C-001", ["- Expected: something", "- Review: 2999-01-01"])
question(r, "C-002", "New one?", status="decided")
replaces(r, "C-002", "C-001 · one part")
code, out = run(r, "overview")
case("C67 RF-002 overview gives the notice next to the pending tasks and the effects of a replaced decision",
     "Replaced by: New one? (C-002)" in section(out, "Pending tasks of closed questions")
     and "Replaced by: New one? (C-002)" in section(out, "Effects to check"), out)
run(r, "map")
text = (r / "questions/MAP.md").read_text(encoding="utf-8")
case("C68 RF-004 the map lists the decisions replaced or under review",
     "C-001: Old one?" in section(text, "Decisions replaced or under review") and "(C-002)" in section(text, "Decisions replaced or under review"), text)
code, out = run(r, "check")
case("C69 RF-005 a complete Replaces block has no findings", code == 0 and "0 errors, 0 warnings." in out, out)

r = folder()
for number in range(1, 6):
    question(r, "C-00%d" % number, "Number %d?" % number, status="decided")
replaces(r, "C-001", "C-404 · a part")
replaces(r, "C-002", "C-002 · a part")
replaces(r, "C-003", "C-004 · a part")
replaces(r, "C-004", "C-003 · a part")
code, out = run(r, "check")
case("C70 RF-005 a replacement of an unknown question, of itself or in a cycle is an error",
     code == 1 and "ERROR: C-001: replaces C-404, which does not exist." in out and "ERROR: C-002: replaces itself." in out
     and "ERROR: Circular replacement: C-003 → C-004 → C-003." in out and "3 errors, 0 warnings." in out, out)
code, out = run(r, "context", "C-003")
case("C71 RF-003 a circular replacement does not stop context", code == 0 and "Replaced by: Number 4? (C-004)" in out, out)

r = folder()
question(r, "C-001", "Old one?", status="decided")
question(r, "C-002", "New one?", status="decided")
replaces(r, "C-002", "C-001", "the rule of the names")
code, out = run(r, "check")
case("C72 RF-005 a line that does not say what it replaces, or names no question, is warned",
     code == 0 and "WARNING: C-002: does not say what it replaces of C-001." in out
     and 'WARNING: C-002: the line "the rule of the names" of Replaces does not start with the id of a question.' in out, out)

r = folder()
question(r, "C-001", "¿La anterior?", status="decided")
question(r, "C-002", "¿La nueva?", status="decided")
replaces(r, "C-002", "C-001 · una parte", heading="Reemplaza")
code, out = run(r, "context", "C-001", lang="es")
case("C73 RF-003 the Spanish heading is read and the notice is in Spanish",
     "Reemplazada por: ¿La nueva? (C-002). Qué reemplaza: una parte." in section(out, "Cambios a su decisión"), out)

top = folder("product")
question(top, "C-001", "Product decision?", status="decided")
question(top, "C-002", "New product decision?", status="decided")
replaces(top, "C-002", "product/mod-a/C-001 · the module rule")
run(top, "project", "--key", "product")
run(top, "map")
child = top / "module-a"
child.mkdir()
question(child, "C-001", "Module decision?", status="decided")
question(child, "C-002", "Module change?", status="decided")
replaces(child, "C-002", "product/C-001 · a product rule")
run(child, "project", "--key", "mod-a")
code, out = run(child, "context", "C-001")
case("C74 RF-006 a containing project replaces a decision of a contained one",
     "(product/C-002). What it replaces: the module rule." in section(out, "Changes to its decision"), out)
code, out = run(top, "check")
case("C75 RF-006 that replacement is valid", code == 0, out)
code, out = run(child, "check")
case("C76 RF-006 a contained project replaces a decision of the project that contains it", code == 0, out)
code, out = run(top, "context", "C-001")
case("C77 RF-006 the containing project sees the notice, with the path of the question that replaced its decision",
     "Replaced by: Module change? (product/mod-a/C-002). What it replaces: a product rule." in section(out, "Changes to its decision"), out)
sibling = top / "module-b"
sibling.mkdir()
question(sibling, "C-001", "Sibling question?")
run(sibling, "project", "--key", "mod-b")
code, out = run(sibling, "context", "C-001")
case("C78 RF-006 another contained project sees the notice next to the decision of the product",
     "(product/mod-a/C-002). What it replaces: a product rule." in section(out, "Decisions of the projects that contain this one"), out)
question(sibling, "C-002", "Sibling change?", status="decided")
replaces(sibling, "C-002", "product/mod-a/C-001 · the module rule")
code, out = run(sibling, "check")
case("C79 RF-006 a replacement between projects where none contains the other is an error",
     code == 1 and "ERROR: C-002: replaces product/mod-a/C-001, which is neither in this project, nor in one that contains it" in out, out)
question(child, "C-003", "Module third?", status="decided")
replaces(child, "C-003", "product/C-003 · a part")
question(top, "C-003", "Product third?", status="decided")
replaces(top, "C-003", "product/mod-a/C-003 · a part")
code, out = run(top, "check")
case("C80 RF-006 a circular replacement between a project and one it contains is an error",
     code == 1 and "ERROR: Circular replacement: C-003 → product/mod-a/C-003 → C-003." in out, out)

print("%d of %d cases pass" % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
