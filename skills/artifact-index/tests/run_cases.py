"""Runs the cases of GEC-01 against artifact-index on a copy of the fixture project."""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts/artifact_index.py"
FIXTURE = HERE / "fixtures/ai-test"
# The fixture extends the configuration of the software domain, published by the framework.
DOMAIN = Path(os.environ.get("ARTIFACT_INDEX_DOMAIN")
              or HERE.parents[2] / "domains/software-development.index.json").resolve()
if not DOMAIN.is_file():
    sys.exit("The domain configuration %s does not exist; set ARTIFACT_INDEX_DOMAIN to its path." % DOMAIN)
results = []


def project(change=None):
    folder = Path(tempfile.mkdtemp(prefix="gec01-")) / "p"
    shutil.copytree(FIXTURE, folder)
    config = json.loads((folder / "artifact-index.json").read_text(encoding="utf-8"))
    config["extends"] = DOMAIN.as_posix()
    (folder / "artifact-index.json").write_text(json.dumps(config), encoding="utf-8")
    if change:
        change(folder)
    return folder


def run(root, *args):
    done = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), "--lang", "en", *args],
                          capture_output=True, text=True, encoding="utf-8")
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
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + detail))


base = project()

code, out = run(base, "context", "RF-112")
case("C01 RF-001 typed relation from a block", "applies-rule (requirements/RF-112-look-up-delivery-note.md › Rules, line 21): **LD-04**" in out, out)

code, out = run(base, "impact", "LD-03")
case("C02 RF-001 loose mention", "RF-120-export-notes.md › Behavior, line 13" in section(out, "Loose mentions"), out)

code, out = run(base, "context", "API-03")
case("C03 RF-001 identifier from a contract", "**API-03** · API" in out and "api/openapi-delivery-notes.yaml" in out, out)

code, out = run(base, "summary")
case("C04 RF-001 broken typed reference", "LD-77: gathers from services/notes" in out, out)


def loose_broken(folder):
    path = folder / "requirements/RF-120-export-notes.md"
    path.write_text(path.read_text(encoding="utf-8") + "\nSee also RF-998 in the old notes.\n", encoding="utf-8")


code, out = run(project(loose_broken), "summary")
case("C05 RF-001 broken loose mention", "RF-998" not in out, out)

code, out = run(base, "impact", "API-03")
case("C06 RF-001 configuration that extends another",
     "FunctionalRequirement" in run(base, "summary")[1] and "CMP-07" in out, out)

code, out = run(base, "context", "RF-112")
refs = section(out, "What it references")
case("C07 RF-002 one step of outgoing relations", all("**%s**" % i in refs for i in ("RNF-007", "DOM-01", "LD-04")), out)
case("C08 RF-002 constraint that reaches the element", "**DA-12**" in section(out, "Constraints that reach it"), out)
case("C10 RF-002 obsolete artifact reached", re.search(r"\*\*LD-03\*\*.*replaced by LD-04", out) is not None, out)

code, out = run(base, "context", "LD-03")
case("C09 RF-002 obsolete element requested", "## LD-04" in out and "LD-03 is obsolete" in out, out)

code, out = run(base, "context", "services/notes/src/handler.py")
case("C11 RF-002 code file", "## services/notes" in out, out)

code, out = run(base, "context", "services/notes", "--depth", "2")
case("C12 RF-002 two steps", "**LD-04**" in section(out, "Distance 2"), out)

code, out = run(base, "context", "XX-999")
case("C13 RF-002 element not found", code == 1 and "Not found in the index: XX-999" in out, out)

code, out = run(base, "impact", "LD-04")
case("C14 RF-003 transitive by distance",
     "applies-rule to LD-04" in section(out, "Distance 1") and "**RF-112**" in section(out, "Distance 1")
     and "**RNF-007**" in section(out, "Distance 2"), out)

code, out = run(base, "impact", "LD-03")
case("C15 RF-003 mentions apart", "**RF-120**" in section(out, "Loose mentions")
     and "**RF-120**" not in section(out, "Distance 1") + section(out, "Distance 2"), out)

code, out = run(base, "impact", "API-03")
case("C16 RF-003 consumers of an API", re.search(r"CMP-07 .*uses getNote, listNotes of API-03", out) is not None, out)


def no_registry(folder):
    config = json.loads((folder / "artifact-index.json").read_text(encoding="utf-8"))
    config.pop("registry", None)
    (folder / "artifact-index.json").write_text(json.dumps(config), encoding="utf-8")


code, out = run(project(no_registry), "impact", "API-03")
case("C17 RF-003 registry not configured", "consumers of API-03 in other systems are unknown" in out, out)

code, out = run(base, "impact", "RF-112", "--depth", "1")
case("C18 RF-003 limited depth", "Distance 1" in out and "Distance 2" not in out, out)

code, out = run(base, "check")
errors, warnings = section(out, "Errors"), section(out, "Warnings")
case("C19 RF-004 broken reference", code == 1 and "**services/notes**: gathers to LD-77, which does not exist" in errors, out)
case("C20 RF-004 missing mandatory block", "**LD-04**: has no block Inputs / Entradas" in errors, out)
line = next((l for l in errors.splitlines() if l.startswith("- **RF-121**") and "RF-999" in l), "")
case("C21 RF-004 replacement that does not exist", "names RF-999 in replaced-by, and RF-999 does not exist" in line, line or out)
case("C22 RF-004 reference to an obsolete artifact", re.search(r"\*\*RF-112\*\*: .*LD-03.*LD-04", warnings) is not None, out)
case("C23 RF-004 requirement without case", "**RF-120**: no current test case verifies it" in warnings, out)

code, out = run(base, "check", "RF-112")
case("C24 RF-004 scope of a change", "Artifacts checked: 5." in out, out)


def only_warnings(folder):
    """A project with one requirement whose only finding is the missing test case."""
    for child in folder.iterdir():
        if child.name != "artifact-index.json":
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    (folder / "requirements").mkdir()
    (folder / "requirements/RF-200-alone.md").write_text(
        "---\nid: RF-200\ntitle: Alone\nstatus: accepted\nsource: test\n---\n\n## Need\n\nx\n\n"
        "## Behavior\n\nx\n\n## Acceptance criteria\n\nx\n", encoding="utf-8")
    no_registry(folder)


code, out = run(project(only_warnings), "check")
case("C25 RF-004 only warnings", code == 0 and "Warnings" in out and "## Errors" not in out, out)

print("%d of %d cases pass" % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
