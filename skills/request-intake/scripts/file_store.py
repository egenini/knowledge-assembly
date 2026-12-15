"""File store of the requests: one folder per request in the requests/ folder.

A request lives in requests/REQ-NNN-title/: the record REQ-NNN.md, the files
that came with it in originals/, and next to each original that is not plain
text its transcription, <original name>.md. The inbox requests/inbox/ holds
what arrived and was not processed yet. This is the only module that knows the
support; the rules live in request_map.py.
Requires Python 3.8 or later; only the standard library is used.
"""

import hashlib
import json
import os
import re
import shutil
import time
import unicodedata
import zipfile
from pathlib import Path, PurePosixPath

INBOX = "inbox"
ORIGINALS = "originals"
CONFIG_FILENAME = "request-map.json"
CONTAINERS = {".zip"}
CONTENTS_SUFFIX = ".contents"
MAX_NESTING = 3
REFERENCE = "reference"
LOCK_FILENAME = ".create.lock"
LOCK_WAIT_SECONDS = 10
LOCK_STALE_SECONDS = 30
LOCK_POLL_SECONDS = 0.05
FRONT_MATTER_PATTERN = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)(.*)\Z", re.S)
FOLDER_PATTERN = re.compile(r"^REQ-(\d{3,})(?:-|$)")
ID_PATTERN = re.compile(r"^REQ-\d{3,}$")
TABLE_ROW = re.compile(r"^\|(.+)\|\s*$")


def parse_front_matter(text):
    """Parse a flat YAML front matter with scalars only."""
    match = FRONT_MATTER_PATTERN.match(text)
    if not match:
        return None, text
    data = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if separator and line.strip() and not line.lstrip().startswith("#"):
            data[key.strip()] = value.strip().strip("'\"")
    return data, match.group(2)


def slugify(text, limit=50):
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    return slug[:limit].rstrip("-") or "request"


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 16), b""):
            digest.update(chunk)
    return digest.hexdigest()


def section(body, headings):
    """Text of the first section whose heading is one of headings, or None."""
    names = "|".join(re.escape(heading) for heading in headings)
    match = re.search(rf"^##[ \t]+(?:{names})[ \t]*\r?$(.*?)(?=^##[ \t]|\Z)", body, re.M | re.S)
    return match.group(1).strip() if match else None


def table_rows(text):
    """Cells of each data row of the first Markdown table in text."""
    rows = []
    for line in (text or "").splitlines():
        match = TABLE_ROW.match(line.strip())
        if not match:
            continue
        cells = [cell.strip() for cell in match.group(1).split("|")]
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells if cell):
            continue
        rows.append(cells)
    return rows[1:]


class Request:
    def __init__(self, folder, record, data, body):
        self.folder = folder
        self.record = record
        self.data = data or {}
        self.body = body
        self.id = self.data.get("id", "")
        self.status = self.data.get("status", "")
        self.title = self.data.get("title", "")


class FileStore:
    def __init__(self, root):
        self.root = Path(root)
        self.folder = self.root / "requests"

    @property
    def inbox(self):
        return self.folder / INBOX

    def inbox_entries(self):
        """Each entry of the inbox is one request that arrived: a file or a folder."""
        if not self.inbox.is_dir():
            return []
        return sorted(path for path in self.inbox.iterdir() if not path.name.startswith("."))

    def requests(self):
        """Every request folder, with its record parsed. Returns (requests, folders without a record)."""
        found, broken = [], []
        if not self.folder.is_dir():
            return found, broken
        for folder in sorted(self.folder.iterdir()):
            if not folder.is_dir() or not FOLDER_PATTERN.match(folder.name):
                continue
            records = sorted(folder.glob("REQ-*.md"))
            if not records:
                broken.append(folder)
                continue
            data, body = parse_front_matter(records[0].read_text(encoding="utf-8"))
            found.append(Request(folder, records[0], data, body))
        return found, broken

    def files_of(self, request):
        """Relative paths (POSIX) of the files in originals/, transcriptions included."""
        base = request.folder / ORIGINALS
        if not base.is_dir():
            return []
        return sorted(path.relative_to(request.folder).as_posix() for path in base.rglob("*") if path.is_file())

    def detect_language(self, log_headings):
        for request in self.requests()[0]:
            for language, heading in log_headings.items():
                if re.search(rf"^##[ \t]+{re.escape(heading)}[ \t]*\r?$", request.body, re.M):
                    return language
        return None

    def _acquire_lock(self):
        lock = self.folder / LOCK_FILENAME
        deadline = time.monotonic() + LOCK_WAIT_SECONDS
        while True:
            try:
                descriptor = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(descriptor, str(os.getpid()).encode())
                os.close(descriptor)
                return lock
            except FileExistsError:
                try:
                    if time.time() - lock.stat().st_mtime > LOCK_STALE_SECONDS:
                        lock.unlink()
                        continue
                except FileNotFoundError:
                    continue
                if time.monotonic() > deadline:
                    raise SystemExit(f"Another process is creating a request ({lock} exists); try again.")
                time.sleep(LOCK_POLL_SECONDS)

    def _taken_numbers(self):
        if not self.folder.is_dir():
            return set()
        return {int(match.group(1)) for match in (FOLDER_PATTERN.match(path.name) for path in self.folder.iterdir())
                if match}

    def _is_in_inbox(self, path):
        try:
            path.resolve().relative_to(self.inbox.resolve())
            return True
        except ValueError:
            return False

    def _place(self, source, target):
        """Move what comes from the inbox, copy what comes from elsewhere. Returns the final target."""
        target.parent.mkdir(parents=True, exist_ok=True)
        candidate, counter = target, 2
        while candidate.exists():
            candidate = target.with_name(f"{target.stem}-{counter}{target.suffix}")
            counter += 1
        if self._is_in_inbox(source):
            shutil.move(str(source), str(candidate))
        else:
            shutil.copy2(str(source), str(candidate))
        return candidate

    def create(self, title, sources, render, references=()):
        """Assign the next id, create the folder, place the originals and write the record.

        sources are paths of files or folders; render(id, rows) returns the record text,
        where rows are (relative path, sha256, where it came from).
        Returns (id, record path).
        """
        self.folder.mkdir(parents=True, exist_ok=True)
        lock = self._acquire_lock()
        try:
            number = max(self._taken_numbers(), default=0) + 1
            while True:
                request_id = f"REQ-{number:03d}"
                folder = self.folder / f"{request_id}-{slugify(title)}"
                try:
                    folder.mkdir()
                    break
                except FileExistsError:
                    number += 1
        finally:
            try:
                lock.unlink()
            except FileNotFoundError:
                pass
        placed = self.place(folder, sources) + [self.reference(location) for location in references]
        record = folder / f"{request_id}.md"
        record.write_text(render(request_id, placed), encoding="utf-8")
        return request_id, record

    def place(self, folder, sources):
        """Place files or folders in folder/originals/. Returns rows (relative path, sha256, where it came from)."""
        rows = []
        for source in sources:
            source = Path(source)
            origin = source.resolve().relative_to(self.root.resolve()).as_posix() if self._inside_root(source) else str(source)
            if source.is_dir():
                files = sorted(path for path in source.rglob("*") if path.is_file())
                for path in files:
                    rows.append((path, folder / ORIGINALS / source.name / path.relative_to(source), origin + "/" + path.relative_to(source).as_posix()))
            else:
                rows.append((source, folder / ORIGINALS / source.name, origin))
        placed = []
        for path, target, origin in rows:
            digest = sha256(path)
            final = self._place(path, target)
            placed.append((final.relative_to(folder).as_posix(), digest, origin))
            placed += self._extract(folder, final, 1)
        for source in sources:
            source = Path(source)
            if source.is_dir() and self._is_in_inbox(source):
                shutil.rmtree(source, ignore_errors=True)
        return placed

    def _extract(self, folder, archive, depth):
        """Extract a container next to itself, in ARCHIVE.contents/, and return the rows of its files."""
        if archive.suffix.lower() not in CONTAINERS or depth > MAX_NESTING:
            return []
        target = archive.with_name(archive.name + CONTENTS_SUFFIX)
        rows = []
        try:
            with zipfile.ZipFile(archive) as bundle:
                for member in bundle.infolist():
                    if member.is_dir():
                        continue
                    relative = PurePosixPath(member.filename.replace("\\", "/"))
                    if relative.is_absolute() or ".." in relative.parts or (relative.parts and ":" in relative.parts[0]):
                        continue
                    destination = target.joinpath(*relative.parts)
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    with bundle.open(member) as source, open(destination, "wb") as sink:
                        shutil.copyfileobj(source, sink)
                    origin = f"extracted from {archive.relative_to(folder).as_posix()}"
                    rows.append((destination.relative_to(folder).as_posix(), sha256(destination), origin))
                    rows += self._extract(folder, destination, depth + 1)
        except zipfile.BadZipFile:
            return []
        return rows

    def reference(self, location):
        """Row of an original registered by reference: (location, sha256 when it can be read here, 'reference')."""
        path = Path(location)
        digest = sha256(path) if path.is_file() else ""
        return (str(location), digest, REFERENCE)

    @staticmethod
    def readable_reference(location):
        """sha256 of a reference when it is a file this machine can read; None otherwise."""
        path = Path(location)
        try:
            return sha256(path) if path.is_file() else None
        except OSError:
            return None

    def config(self):
        path = self.folder / CONFIG_FILENAME
        if not path.is_file():
            return {}
        return json.loads(path.read_text(encoding="utf-8"))

    def write_record(self, request, text):
        request.record.write_text(text, encoding="utf-8")

    def _inside_root(self, path):
        try:
            Path(path).resolve().relative_to(self.root.resolve())
            return True
        except ValueError:
            return False
