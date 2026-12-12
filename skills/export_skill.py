#!/usr/bin/env python3
"""Export a framework skill as a standalone, publishable folder.

Usage:
  python skills/export_skill.py NAME DESTINATION

Copies skills/NAME to DESTINATION and removes what only makes sense inside the
framework: the derived-from field of the metadata, which points to an artifact
sheet of the framework. Python caches are skipped. Files in DESTINATION that
are not in the source are removed, except the .git folder, so the export can
be the working copy of the skill's own repository.
"""
import re
import shutil
import sys
from pathlib import Path

SKILLS_DIR = Path(__file__).resolve().parent
SKIPPED = {"__pycache__", ".git"}


def strip_framework_metadata(text: str) -> str:
    return re.sub(r"^  derived-from: .*\n", "", text, flags=re.MULTILINE)


def source_files(source: Path):
    for path in sorted(source.rglob("*")):
        if path.is_file() and not SKIPPED.intersection(path.relative_to(source).parts):
            yield path.relative_to(source)


def export(name: str, destination: Path) -> int:
    source = SKILLS_DIR / name
    if not (source / "SKILL.md").is_file():
        print(f"{source}: not a skill (no SKILL.md)")
        return 2
    if destination.resolve() == source.resolve():
        print("The destination is the source itself.")
        return 2
    destination.mkdir(parents=True, exist_ok=True)
    wanted = set(source_files(source))
    for path in sorted(destination.rglob("*"), reverse=True):
        relative = path.relative_to(destination)
        if SKIPPED.intersection(relative.parts):
            continue
        if path.is_file() and relative not in wanted:
            path.unlink()
            print(f"removed  {relative.as_posix()}")
        elif path.is_dir() and not any(path.iterdir()):
            path.rmdir()
    for relative in sorted(wanted):
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if relative.as_posix() == "SKILL.md":
            text = (source / relative).read_text(encoding="utf-8")
            target.write_text(strip_framework_metadata(text), encoding="utf-8", newline="\n")
        else:
            shutil.copyfile(source / relative, target)
    print(f"Exported {name} to {destination} ({len(wanted)} files).")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(export(sys.argv[1], Path(sys.argv[2])))
