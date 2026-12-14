"""Runs the cases of GEC-01 against artifact-index on a copy of the fixture project."""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts/artifact_index.py"
FIXTURE = HERE / "fixtures/ai-test"
# The fixture extends the configuration of the software domain. Inside the framework it is the framework's own;
# outside it (the skill's own repository) it is the copy in fixtures/, which a case keeps equal to the framework's.
FRAMEWORK_DOMAIN = HERE.parents[2] / "domains/software-development.index.json"
BUNDLED_DOMAIN = HERE / "fixtures/software-development.index.json"
DOMAIN = Path(os.environ.get("ARTIFACT_INDEX_DOMAIN")
              or (FRAMEWORK_DOMAIN if FRAMEWORK_DOMAIN.is_file() else BUNDLED_DOMAIN)).resolve()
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
     and "**RNF-007**" not in out, out)

code, out = run(base, "impact", "RF-112")
case("C42 RF-003 relation that does not propagate",
     re.search(r"related to RF-112 .*\*\*RNF-007\*\*", section(out, "Distance 1")) is not None, out)


def related_propagates(folder):
    config = json.loads((folder / "artifact-index.json").read_text(encoding="utf-8"))
    config.setdefault("relations", []).append({"name": "related", "field": "related", "propagates": True})
    (folder / "artifact-index.json").write_text(json.dumps(config), encoding="utf-8")


code, out = run(project(related_propagates), "impact", "LD-04")
case("C43 RF-003 relation that propagates by the project's configuration", "**RNF-007**" in section(out, "Distance 2"), out)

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

def contracts_in_excluded_folders(folder, project_exclude=True):
    """Two more contracts: one in a test fixture folder, one in a folder that starts with a dot."""
    contract = "openapi: 3.1.0\ninfo:\n  title: {title}\n  version: 1.0.0\n  x-artifact-id: {id}\npaths: {{}}\n"
    for relative, artifact_id in (("tests/fixtures/sample/openapi-sample.yaml", "API-09"),
                                  (".github/openapi-workflow.yaml", "API-08")):
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contract.format(title=artifact_id, id=artifact_id), encoding="utf-8")
    if project_exclude:
        config = json.loads((folder / "artifact-index.json").read_text(encoding="utf-8"))
        config["exclude"] = ["**/tests/fixtures/**"]
        (folder / "artifact-index.json").write_text(json.dumps(config), encoding="utf-8")


excluded = project(contracts_in_excluded_folders)
code, out = run(excluded, "summary", "--json")
data = json.loads(out)
case("C26 RF-001 exclusion of the project", "API-09" not in data["artifacts"] and "API-03" in data["artifacts"], out)
case("C27 RF-001 exclusion of the domain, added to the one of the project",
     "API-08" not in data["artifacts"] and "**/.*/**" in data["exclusions"]["patterns"]
     and "**/tests/fixtures/**" in data["exclusions"]["patterns"], out)
code, out = run(excluded, "summary")
case("C28 RF-001 summary shows the exclusions",
     "Files a path pattern matched and an exclusion left out: 2." in out
     and "- tests/fixtures/sample/openapi-sample.yaml" in out and "- .github/openapi-workflow.yaml" in out, out)
code, out = run(project(lambda folder: contracts_in_excluded_folders(folder, project_exclude=False)), "summary", "--json")
case("C29 RF-001 without the exclusion the file is read", "API-09" in json.loads(out)["artifacts"], out)

def bring_back_dot_folder(folder):
    contracts_in_excluded_folders(folder)
    config = json.loads((folder / "artifact-index.json").read_text(encoding="utf-8"))
    config["exclude"].append("!.github/**")
    (folder / "artifact-index.json").write_text(json.dumps(config), encoding="utf-8")


code, out = run(project(bring_back_dot_folder), "summary", "--json")
data = json.loads(out)
case("C30 RF-001 a pattern with ! brings back an excluded folder",
     "API-08" in data["artifacts"] and "API-09" not in data["artifacts"], out)

code, out = run(base, "summary")
case("C31 RF-001 summary names what is only in the catalog", "- (only in the catalog, without type): 1" in out and "- ?:" not in out, out)

def wrong_targets(folder):
    path = folder / "requirements/RF-112-look-up-delivery-note.md"
    path.write_text(path.read_text(encoding="utf-8").replace("## Rules", "## Rules\n\n- As discussed in C-002."), encoding="utf-8")
    other = folder / "requirements/RF-140-old.md"
    other.write_text(other.read_text(encoding="utf-8").replace("status: superseded", "status: superseded\nreplaced-by: LD-04"),
                     encoding="utf-8")


wrong = project(wrong_targets)
code, out = run(wrong, "context", "RF-112")
case("C32 RF-001 a target of another type is not the typed relation",
     "applies-rule" not in "".join(l for l in out.splitlines() if "**C-002**" in l), out)
code, out = run(wrong, "impact", "C-002")
case("C33 RF-001 a target of another type stays as a mention", "**RF-112**" in section(out, "Loose mentions"), out)
code, out = run(wrong, "check")
warnings = section(out, "Warnings")
case("C34 RF-004 check warns about a target of another type, with the type expected",
     "**RF-112**: applies-rule names C-002, which is Question; expected DecisionLogic (read as a mention)" in warnings
     and "**RF-140**: replaced-by names LD-04, which is DecisionLogic; expected FunctionalRequirement" in warnings, out)
code, out = run(wrong, "check", "--json")
try:
    json.loads(out)
    parsed = True
except ValueError:
    parsed = False
case("C35 RF-004 check --json works with these findings", parsed, out[:500])

code, out = run(base, "impact", "LD-03")
case("C36 RF-003 impact of an obsolete element warns and marks who must move",
     "LD-03 is obsolete; chain of replacements up to the current one: LD-03 → LD-04. To change the replacement, ask for the impact of LD-04." in out
     and "still references LD-03; move to LD-04" in section(out, "Distance 1")
     and "move to" not in section(out, "Distance 2"), out)
code, out = run(base, "impact", "RF-140")
case("C37 RF-003 impact of an obsolete element without current replacement says so",
     "RF-140 is obsolete and has no current replacement." in out, out)
code, out = run(base, "impact", "LD-03", "--json")
subject = json.loads(out)["subjects"][0]
case("C38 RF-003 impact --json carries the obsolete state and where to move",
     subject.get("obsolete") is True and subject.get("replacement-chain") == ["LD-04"]
     and all(level.get("move-to") == "LD-04" for level in subject["levels"] if level["distance"] == 1), out[:800])

code, out = run(base, "summary")
case("C39 RF-001 a replacement the catalog declares may change type", "replaces names DOC-07" not in out, out)

def recipient_check(folder):
    path = folder / "requirements/RF-112-look-up-delivery-note.md"
    path.write_text(path.read_text(encoding="utf-8").replace(
        "status: accepted\n", "status: accepted\nrecipient-check: last week\nrecipient-roles: [Design, QA]\n", 1), encoding="utf-8")
    path = folder / "requirements/RF-120-export-notes.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("\n---\n", "\nrecipient-check: 2026-12-13\n---\n", 1), encoding="utf-8")


code, out = run(project(recipient_check), "check")
errors = section(out, "Errors")
case("C41 RF-004 check validates the date of the recipient check (C-054)",
     "**RF-112**: field recipient-check has 'last week'; expected YYYY-MM-DD" in errors
     and "RF-120" not in "".join(l for l in errors.splitlines() if "recipient-check" in l), out)

if FRAMEWORK_DOMAIN.is_file():
    same = json.loads(FRAMEWORK_DOMAIN.read_text(encoding="utf-8")) == json.loads(BUNDLED_DOMAIN.read_text(encoding="utf-8"))
    case("C40 the copy of the domain configuration in fixtures/ equals the framework's", same,
         "copy %s over %s" % (FRAMEWORK_DOMAIN, BUNDLED_DOMAIN))

code, out = run(base, "check")
warnings = section(out, "Warnings")
case("C44 RF-004 acceptance criterion without case",
     "**RF-112**: acceptance criterion 'Note that does not exist' is not named in the coverage of GEC-05" in warnings
     and "'Delivery note of the customer'" not in warnings, out)
case("C45 RF-004 rule without case",
     "**LD-04**: rule '2' is not named in the coverage of GEC-05" in warnings and "rule '1'" not in warnings, out)
case("C46 RF-004 operation without case",
     "**API-03**: operation 'listNotes' is not named in the coverage of GEC-05" in warnings and "'getNote'" not in warnings, out)


def listed_not_covered(folder):
    path = folder / "test-cases/GEC-05-lookup.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("| RNF-007 | C3 |", "| RNF-007 | C3 |\n| RF-112, note that does not exist | Not covered |"),
                    encoding="utf-8")


code, out = run(project(listed_not_covered), "check")
case("C47 RF-004 element listed as not covered", "'Note that does not exist'" not in out, out)


def gherkin_criteria(folder):
    path = folder / "requirements/RF-112-look-up-delivery-note.md"
    text = path.read_text(encoding="utf-8")
    start = text.index("## Acceptance criteria")
    path.write_text(text[:start] + "## Acceptance criteria\n\n```gherkin\nScenario: Delivery note of the customer\n"
                    "  Given customer C-01\nScenario: Archived note\n  Given an archived note\n```\n", encoding="utf-8")


code, out = run(project(gherkin_criteria), "check")
case("C48 RF-004 Gherkin scenarios as criteria",
     "acceptance criterion 'Archived note' is not named" in out and "'Delivery note of the customer'" not in out, out)

print("%d of %d cases pass" % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
