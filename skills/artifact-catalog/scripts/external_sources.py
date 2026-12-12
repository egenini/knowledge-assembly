#!/usr/bin/env python3
"""Hash and check the external sources listed in an artifact catalog.

Usage:
  python external_sources.py hash LOCATION
  python external_sources.py check CATALOG [--update]

LOCATION is a local path (relative to the project root, where the script is run) or an http(s) URL. HTML is hashed on its extracted
text, so markup or whitespace changes do not count as a change; any other
content is hashed on its bytes. A different hash means "review", not "invalid".

CHECK reads the table under "## Fuentes externas" or "## External sources" of
CATALOG and recomputes the hash of every source whose verification is
"before use" ("Antes de usar"). Sources accepted as is ("Dada por buena",
"Accepted as is") are skipped: a person decided they need no new query.
With --update, only the query date of unchanged sources is refreshed.
Changed hashes are never overwritten: a person reviews them first.

Exit code: 0 when every checked source is unchanged, 1 when some source
changed or could not be read, 2 on usage errors.
"""
import datetime
import hashlib
import html.parser
import re
import sys
import urllib.request
from pathlib import Path

HEADINGS = ("## fuentes externas", "## external sources")
COLUMNS = {
    "id": ("id",),
    "location": ("ubicación", "ubicacion", "location"),
    "hash": ("hash",),
    "date": ("consultada", "queried"),
    "verification": ("verificación", "verificacion", "verification"),
    "used_by": ("usada por", "used by"),
}
ACCEPTED = ("dada por buena", "accepted as is")
BACKTICK = chr(96)
TIMEOUT_SECONDS = 20


class _TextExtractor(html.parser.HTMLParser):
    SKIPPED = {"script", "style", "noscript"}

    def __init__(self):
        super().__init__()
        self.parts = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIPPED:
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in self.SKIPPED and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def html_text(raw: bytes) -> bytes:
    parser = _TextExtractor()
    parser.feed(raw.decode("utf-8", errors="replace"))
    text = " ".join(" ".join(parser.parts).split())
    return text.encode("utf-8")


def read_source(location: str) -> bytes:
    if re.match(r"^https?://", location):
        request = urllib.request.Request(location, headers={"User-Agent": "external-sources-check"})
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            raw = response.read()
            is_html = "html" in (response.headers.get("Content-Type") or "")
    else:
        path = Path(location)
        raw = path.read_bytes()
        is_html = path.suffix.lower() in (".html", ".htm")
    return html_text(raw) if is_html else raw


def source_hash(location: str) -> str:
    return "sha256:" + hashlib.sha256(read_source(location)).hexdigest()


def _cells(line: str):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def find_table(lines):
    """Return (column_map, row_indexes) of the external sources table, or None."""
    start = next((i for i, l in enumerate(lines) if l.strip().lower() in HEADINGS), None)
    if start is None:
        return None
    header = next((i for i in range(start + 1, len(lines)) if lines[i].lstrip().startswith("|")), None)
    if header is None:
        return None
    names = [c.lower() for c in _cells(lines[header])]
    columns = {}
    for key, aliases in COLUMNS.items():
        for index, name in enumerate(names):
            if name in aliases:
                columns[key] = index
    rows = []
    for i in range(header + 2, len(lines)):
        if not lines[i].lstrip().startswith("|"):
            break
        rows.append(i)
    return columns, rows


def strip_code(cell: str) -> str:
    return cell.strip().strip(BACKTICK).strip()


def check(catalog: Path, update: bool) -> int:
    lines = catalog.read_text(encoding="utf-8").split("\n")
    table = find_table(lines)
    if table is None:
        print(f"{catalog}: no external sources table")
        return 0
    columns, rows = table
    missing = [k for k in ("id", "location", "hash", "verification") if k not in columns]
    if missing:
        print(f"{catalog}: the external sources table lacks columns: {', '.join(missing)}")
        return 2
    today = datetime.date.today().isoformat()
    problems = 0
    for i in rows:
        cells = _cells(lines[i])
        source_id = cells[columns["id"]]
        used_by = cells[columns["used_by"]] if "used_by" in columns else "?"
        if cells[columns["verification"]].lower().startswith(ACCEPTED):
            print(f"SKIPPED   {source_id}: accepted as is ({cells[columns['verification']]})")
            continue
        location = strip_code(cells[columns["location"]])
        expected = strip_code(cells[columns["hash"]])
        try:
            actual = source_hash(location)
        except Exception as error:  # unreachable: a person must provide access or a copy
            problems += 1
            print(f"NO ACCESS {source_id}: {location} ({error}); used by {used_by}. Ask the person for access or a copy.")
            continue
        if actual == expected:
            print(f"OK        {source_id}")
            if update and "date" in columns:
                cells[columns["date"]] = today
                lines[i] = "| " + " | ".join(cells) + " |"
        else:
            problems += 1
            print(f"CHANGED   {source_id}: {location}; recorded {expected}, now {actual}; review it with the roles of {used_by}.")
    if update:
        catalog.write_text("\n".join(lines), encoding="utf-8")
    return 1 if problems else 0


def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(argv) >= 2 and argv[0] == "hash":
        try:
            print(source_hash(argv[1]))
            return 0
        except Exception as error:
            print(f"Cannot read {argv[1]}: {error}")
            return 1
    if len(argv) >= 2 and argv[0] == "check":
        return check(Path(argv[1]), "--update" in argv[2:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
