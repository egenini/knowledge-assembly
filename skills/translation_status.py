#!/usr/bin/env python3
"""Keep the Spanish translation of the framework in step with its English source.

Usage:
  python skills/translation_status.py check
  python skills/translation_status.py stamp es/PATH [es/PATH ...]

The English files are the source; each one has its Spanish translation at the
same path under es/. The first line of every translation records its source
and the hash of the source it was translated from:

  <!-- source: knowledge-assembly.md | source-hash: sha256:... -->

CHECK lists, for every source, whether its translation is current, outdated
(the source changed after the translation), missing, or orphaned (a
translation whose source no longer exists). An outdated translation is
updated from the changes of its source and then stamped.

STAMP writes or refreshes that first line with the current hash of the
source, after a translation has been updated.

Exit code: 0 when every translation is current, 1 otherwise, 2 on usage errors.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRANSLATION_DIR = ROOT / "es"
SOURCES = ["README.md", "knowledge-assembly.md", "glossary.md", "question-driven-conversations.md",
           "retrieval-and-composition.md", "docs/*.md", "domains/*.md", "artifacts/*.md", "roles/*.md"]
GENERATED = {"skill-catalog.md"}  # written in both languages by skills/catalog.py
HEADER = re.compile(r"^<!-- source: (?P<source>\S+) \| source-hash: (?P<hash>sha256:[0-9a-f]+) -->\n?")


def source_files():
    found = set()
    for pattern in SOURCES:
        for path in ROOT.glob(pattern):
            if path.is_file():
                found.add(path.relative_to(ROOT).as_posix())
    return sorted(found)


def content_hash(path: Path) -> str:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_header(path: Path):
    match = HEADER.match(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
    return (match.group("source"), match.group("hash")) if match else (None, None)


def check() -> int:
    sources = source_files()
    problems = 0
    for source in sources:
        translation = TRANSLATION_DIR / source
        if not translation.is_file():
            print(f"MISSING   es/{source}")
            problems += 1
            continue
        _, recorded = read_header(translation)
        if recorded is None:
            print(f"NO HEADER es/{source}: stamp it after checking it matches its source")
            problems += 1
        elif recorded != content_hash(ROOT / source):
            print(f"OUTDATED  es/{source}: {source} changed after the translation")
            problems += 1
        else:
            print(f"OK        es/{source}")
    if TRANSLATION_DIR.is_dir():
        for path in sorted(TRANSLATION_DIR.rglob("*.md")):
            relative = path.relative_to(TRANSLATION_DIR).as_posix()
            if relative not in sources and relative not in GENERATED:
                print(f"ORPHAN    es/{relative}: its source does not exist")
                problems += 1
    return 1 if problems else 0


def stamp(paths) -> int:
    status = 0
    for name in paths:
        translation = (ROOT / name).resolve()
        try:
            source = translation.relative_to(TRANSLATION_DIR.resolve()).as_posix()
        except ValueError:
            print(f"{name}: not inside es/")
            status = 2
            continue
        if not (ROOT / source).is_file():
            print(f"{name}: its source {source} does not exist")
            status = 2
            continue
        text = translation.read_text(encoding="utf-8").replace("\r\n", "\n")
        text = HEADER.sub("", text, count=1)
        header = f"<!-- source: {source} | source-hash: {content_hash(ROOT / source)} -->\n"
        translation.write_text(header + text, encoding="utf-8", newline="\n")
        print(f"stamped   {name}")
    return status


def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if argv[:1] == ["check"]:
        return check()
    if argv[:1] == ["stamp"] and len(argv) > 1:
        return stamp(argv[1:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
