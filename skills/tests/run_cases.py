"""Cases of catalog.py: each runs a copy of the script on a small framework and a home in a temporary folder."""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "catalog.py"
CORE = ["question-map", "task-map", "test-cases"]
results = []


def case(name, ok, detail=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + str(detail)))


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def framework():
    """A framework with the core, a conditional skill, two optional ones and a subagent."""
    base = Path(tempfile.mkdtemp(prefix="catalog-"))
    root = base / "framework"
    (base / "home").mkdir()
    put(root / "skills/catalog.py", SCRIPT.read_text(encoding="utf-8"))
    put(root / "artifacts/StateModel.md", "| **Obligation** | Conditional: the change touches a state |\n")
    put(root / "artifacts/Glossary.md", "| **Obligation** | Optional: a term is undefined |\n")
    for name, sheet in [(name, "") for name in CORE] + [
            ("state-model", "artifacts/StateModel.md"), ("glossary", "artifacts/Glossary.md"), ("qa-role", "")]:
        derived = f"  derived-from: {sheet}\n" if sheet else ""
        put(root / f"skills/{name}/SKILL.md",
            f'---\nname: {name}\ndescription: About {name}.\nmetadata:\n  version: "1.0"\n{derived}---\n\n# {name}\n')
    put(root / "agents/qa/qa.md", "---\nname: qa\ndescription: Acts as QA.\nskills:\n  - qa-role\n---\n")
    return base


def run(base, *args):
    env = {**os.environ, "HOME": str(base / "home"), "USERPROFILE": str(base / "home")}
    done = subprocess.run([sys.executable, str(base / "framework/skills/catalog.py"), *args],
                          capture_output=True, text=True, encoding="utf-8", env=env)
    return done.returncode, done.stdout + done.stderr


def installed(base, kind="skills"):
    folder = base / "home/.claude" / kind
    return sorted(path.name for path in folder.iterdir()) if folder.is_dir() else []


def sources(base):
    return sorted(str(path.relative_to(base)) for path in (base / "framework").rglob("*.md") if "catalog" not in path.name)


bases = []


def new():
    bases.append(framework())
    return bases[-1]


base = new()
before = sources(base)
code, out = run(base, "--install")
case("C01 --install links only the core", code == 0 and installed(base) == CORE and not installed(base, "agents"), out)
case("C02 a missing optional skill is not a warning", "WARNING" not in out, out)
text = (base / "framework/skill-catalog.md").read_text(encoding="utf-8")
positions = [text.find(part) for part in ("## Core skills", "[task-map]", "## Conditional skills", "[state-model]", "## Optional skills", "[glossary]")]
case("C03 the catalog shows each skill in its group", -1 not in positions and positions == sorted(positions), positions)
spanish = (base / "framework/es/skill-catalog.md").read_text(encoding="utf-8")
case("C04 the Spanish catalog shows the groups", all(part in spanish for part in ("del núcleo", "condicionales", "opcionales")))

code, out = run(base, "--install", "state-model")
case("C05 --install NAME links that skill", code == 0 and "state-model" in installed(base) and "glossary" not in installed(base), out)
code, out = run(base, "--install", "qa")
case("C06 a subagent brings the skills it loads", installed(base, "agents") == ["qa"] and "qa-role" in installed(base), out)

held = installed(base)
code, out = run(base, "--uninstall", "state-model")
case("C07 --uninstall without --yes only shows", installed(base) == held and "Would remove" in out and "Nothing was removed" in out, out)
code, out = run(base, "--uninstall", "state-model", "--yes")
case("C08 --uninstall --yes removes the link", code == 0 and "state-model" not in installed(base), out)
case("C09 the sources stay", sources(base) == before, sources(base))

run(base, "--install", "all")
case("C10 --install all links everything", len(installed(base)) == 6 and installed(base, "agents") == ["qa"], installed(base))
run(base, "--uninstall", "optional", "--yes")
case("C11 --uninstall optional keeps the core and the conditional ones",
     installed(base) == sorted(CORE + ["state-model"]) and not installed(base, "agents") and sources(base) == before, installed(base))

held = installed(base)
code, out = run(base, "--install", "glossary", "no-such-skill")
case("C12 an unknown name is an error and changes nothing", code == 2 and "no-such-skill" in out and installed(base) == held, out)

base = new()
put(base / "home/.claude/skills/glossary/SKILL.md", "---\nname: glossary\n---\nmine")
code, out = run(base, "--uninstall", "glossary", "--yes")
case("C13 a copy of the person is not removed, and is warned about",
     (base / "home/.claude/skills/glossary/SKILL.md").is_file() and "glossary is other" in out, out)
code, out = run(base)
case("C14 a missing core skill is a warning", "task-map is missing" in out and "state-model is missing" not in out, out)

# The whole folder of skills of the person is a link to the source: removing one would delete the source.
base = new()
before = sources(base)
target = base / "home/.claude/skills"
target.parent.mkdir(parents=True)
if os.name == "nt":
    subprocess.run(["cmd", "/c", "mklink", "/J", str(target), str(base / "framework/skills")], check=True, capture_output=True)
else:
    target.symlink_to(base / "framework/skills", target_is_directory=True)
code, out = run(base, "--uninstall", "glossary", "--yes")
case("C15 the source is not removed when the folder above is the link", sources(base) == before and "not a link of its own" in out, out)
os.rmdir(target) if os.name == "nt" else os.unlink(target)

for base in bases:
    run(base, "--uninstall", "all", "--yes")
    shutil.rmtree(base, ignore_errors=True)
print(f"{sum(results)} of {len(results)} cases pass")
sys.exit(0 if all(results) else 1)
