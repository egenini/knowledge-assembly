"""File store of the question map: one Markdown file per question.

Each question is a Markdown file with a YAML front matter header in a folder
(questions/ by default); the derived map is MAP.md in the same folder. This is
the only module that knows the support: another store (a model, a database)
offers the same methods and the rules in question_map.py stay as they are.
Projects nest: a project is a folder with a questions folder, and its parent is
the nearest folder above it with a questions folder of its own. The project key
is declared in PROJECT.md inside the questions folder.
Requires Python 3.8 or later; only the standard library is used.
"""

import os
import re
import time
import unicodedata
from pathlib import Path

from question_model import DECISION_LINES, DECISION_REQUIRED, SECTIONS, Question, format_id, id_number

MAP_FILENAME = "MAP.md"
PROJECT_FILENAME = "PROJECT.md"
RESERVED_FILENAMES = {MAP_FILENAME, PROJECT_FILENAME}
# Folders not searched for contained projects by default: dependencies, builds and caches, besides the folders
# that start with a dot. The skip field of PROJECT.md adds names, and !name searches a folder anyway (C-051).
SKIPPED_FOLDERS = {"node_modules", "__pycache__", "venv", "env", "bin", "obj", "target", "dist", "build", "out"}
LOCK_FILENAME = ".create.lock"
LOCK_WAIT_SECONDS = 10  # how long a creation waits for another one to finish
LOCK_STALE_SECONDS = 30  # a lock older than this was left by a process that died
LOCK_POLL_SECONDS = 0.05
FRONT_MATTER_PATTERN = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)(.*)\Z", re.S)
SECTION_TEMPLATE = r"^##[ \t]+(?:{})[ \t]*\r?$(.*?)(?=^##[ \t]|\Z)"
CREATED_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def parse_front_matter(text):
    """Parse a flat YAML front matter with scalars and inline lists only."""
    match = FRONT_MATTER_PATTERN.match(text)
    if not match:
        return None, text
    data = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if not separator:
            continue
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            data[key.strip()] = [item.strip().strip("'\"") for item in value[1:-1].split(",") if item.strip()]
        else:
            data[key.strip()] = value.strip("'\"")
    return data, match.group(2)


def as_list(value):
    if isinstance(value, list):
        return value
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def read_sections(body):
    """Content of each section, written with its heading in any language."""
    sections = {}
    for key, headings in SECTIONS.items():
        pattern = SECTION_TEMPLATE.format("|".join(re.escape(heading) for heading in headings.values()))
        match = re.search(pattern, body, re.M | re.S)
        if match:
            sections[key] = match.group(1).strip()
    return sections


def slugify(text, limit=50):
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    return slug[:limit].rstrip("-") or "question"


def is_project_folder(path):
    """A questions folder that question-map already uses: it has a map or a project file."""
    return path.is_dir() and ((path / MAP_FILENAME).is_file() or (path / PROJECT_FILENAME).is_file())


class FileStore:
    def __init__(self, folder):
        self.folder = Path(folder)

    def describe(self):
        return f"folder: {self.folder.resolve()}"

    def identity(self):
        """Stable identity of the project, equal for two stores over the same folder."""
        return os.path.normcase(str(self.folder.resolve()))

    def _files(self):
        if not self.folder.is_dir():
            return []
        return [path for path in sorted(self.folder.glob("*.md")) if path.name not in RESERVED_FILENAMES]

    # Projects

    def _project_root(self):
        return self.folder.resolve().parent

    def locate(self, path):
        """Parts of the folder a path of this project names, comparable between projects; a pattern counts up to its first *."""
        kept = []
        for part in path.replace("\\", "/").split("/"):
            if "*" in part:
                break
            kept.append(part)
        folder = os.path.normpath(os.path.join(str(self._project_root()), "/".join(kept)))
        return Path(os.path.normcase(folder)).parts

    def project_key(self):
        """Key declared in PROJECT.md; None when it is not declared."""
        path = self.folder / PROJECT_FILENAME
        if not path.is_file():
            return None
        data, _ = parse_front_matter(path.read_text(encoding="utf-8"))
        return (data or {}).get("key") or None

    def project_skip(self):
        """The skip field of PROJECT.md: (names added to the skipped folders, names searched anyway)."""
        path = self.folder / PROJECT_FILENAME
        if not path.is_file():
            return set(), set()
        data, _ = parse_front_matter(path.read_text(encoding="utf-8"))
        names = as_list((data or {}).get("skip"))
        added = {name for name in names if not name.startswith("!")}
        kept = {name[1:].strip() for name in names if name.startswith("!") and name[1:].strip()}
        return added, kept

    def skips(self, folder):
        """True when the search for contained projects does not enter a folder with this name."""
        added, kept = self.project_skip()
        if folder in kept:
            return False
        return folder.startswith(".") or folder in SKIPPED_FOLDERS or folder in added

    def skip_summary(self):
        """The folders the search skips, for the project command: (skipped names, dot folders searched anyway)."""
        added, kept = self.project_skip()
        skipped = sorted((SKIPPED_FOLDERS | added) - kept)
        return skipped, sorted(name for name in kept if name.startswith("."))

    def default_project_key(self):
        """Key used while none is declared: the name of the project folder."""
        return slugify(self._project_root().name, limit=40)

    def set_project_key(self, key):
        """Declare the project key in PROJECT.md, keeping the rest of the file. Returns where it was written."""
        self.folder.mkdir(parents=True, exist_ok=True)
        path = self.folder / PROJECT_FILENAME
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            data, body = parse_front_matter(text)
            if data is not None:
                header = FRONT_MATTER_PATTERN.match(text).group(1)
                lines = [line for line in header.splitlines() if line.partition(":")[0].strip() != "key"]
                text = "\n".join(["---", f"key: {key}", *lines, "---", ""]) + body.lstrip("\r\n")
            else:
                text = "\n".join(["---", f"key: {key}", "---", "", text])
        else:
            text = "\n".join(["---", f"key: {key}", "---", "", f"# {key}", ""])
        path.write_text(text, encoding="utf-8")
        return str(path)

    def parent(self):
        """Store of the containing project: the nearest folder above with a questions folder; None at the top."""
        name = self.folder.resolve().name
        directory = self._project_root().parent
        while True:
            candidate = directory / name
            if is_project_folder(candidate):
                return FileStore(candidate)
            if directory.parent == directory:
                return None
            directory = directory.parent

    def children(self):
        """Stores of the projects directly contained: below the project folder, without entering a contained project."""
        name = self.folder.resolve().name
        root = self._project_root()
        found = []
        for current, folders, _ in os.walk(root):
            current = Path(current)
            kept = []
            for folder in sorted(folders):
                if self.skips(folder) or (current == root and folder == name):
                    continue
                candidate = current / folder / name
                if is_project_folder(candidate):
                    found.append(FileStore(candidate))
                else:
                    kept.append(folder)
            folders[:] = kept
        return found

    def detect_language(self, languages):
        """Language of the existing questions, from the heading of their log; None when there are none."""
        for path in self._files():
            body = path.read_text(encoding="utf-8")
            for language in languages:
                if re.search(rf"^##[ \t]+{re.escape(SECTIONS['log'][language])}[ \t]*\r?$", body, re.M):
                    return language
        return None

    def load(self):
        """Every question of the folder. Returns (questions, issues); each issue is (text key, values)."""
        questions, issues = [], []
        for path in self._files():
            text = path.read_text(encoding="utf-8")
            data, body = parse_front_matter(text)
            if data is None or not data.get("id"):
                issues.append(("issue.no_id", {"name": path.name}))
                continue
            created = data.get("created", "")
            questions.append(Question(
                id=data["id"],
                question=data.get("question", ""),
                status=data.get("status", "open"),
                arises_from=data.get("arises-from", "") or "",
                depends_on=as_list(data.get("depends-on")),
                created=created if CREATED_PATTERN.match(created) else "",
                sections=read_sections(body),
                source=text,
                ref=path.name,
                modified=path.stat().st_mtime,
                role=data.get("role", "") or "",
            ))
        return questions, issues

    def _taken_numbers(self):
        """Numbers of the ids already written, read from each file's front matter."""
        numbers = set()
        for path in self._files():
            data, _ = parse_front_matter(path.read_text(encoding="utf-8"))
            if data and data.get("id"):
                numbers.add(id_number(data["id"]))
        return numbers

    def _acquire_lock(self):
        """Exclusive creation lock of the folder: a file created only if it does not exist."""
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
                    raise SystemExit(f"Another process is creating a question ({lock} exists); try again.")
                time.sleep(LOCK_POLL_SECONDS)

    def create(self, question_text, arises_from, depends_on, role, today, texts):
        """Assign the next id and write a new question with its empty sections. Returns (id, where it was written).

        Two sessions creating at the same time take the lock in turns; the second one
        sees the file of the first and takes the next number. Exclusive creation of the
        file guards against a file with the same name written without the lock.
        """
        self.folder.mkdir(parents=True, exist_ok=True)
        lock = self._acquire_lock()
        try:
            number = max(self._taken_numbers(), default=0) + 1
            while True:
                question_id = format_id(number)
                path = self.folder / f"{question_id}-{slugify(question_text)}.md"
                try:
                    with path.open("x", encoding="utf-8") as handle:
                        handle.write(self._new_content(question_id, question_text, arises_from, depends_on, role, today, texts))
                    return question_id, str(path)
                except FileExistsError:
                    number += 1
        finally:
            try:
                lock.unlink()
            except FileNotFoundError:
                pass

    @staticmethod
    def _new_content(question_id, question_text, arises_from, depends_on, role, today, texts):
        opened = texts.get("new.opened_from", ref=arises_from) if arises_from else texts.get("new.opened")
        content = "\n".join([
            "---",
            f"id: {question_id}",
            f"question: {question_text}",
            "status: open",
            f"role: {role or ''}",
            f"arises-from: {arises_from or ''}",
            f"depends-on: [{', '.join(depends_on)}]",
            f"created: {today}",
            "---",
            "",
            f"# {question_id} · {question_text}",
            "",
            f"## {texts.heading('context')}",
            "",
            f"## {texts.heading('current_state')}",
            "",
            f"## {texts.heading('decision')}",
            "",
            *[f"- {DECISION_LINES[key][texts.language]}:" for key in DECISION_REQUIRED],
            "",
            f"## {texts.heading('log')}",
            "",
            f"- {today}: {opened}.",
            "",
        ])
        return content

    def write_map(self, content):
        """Write the derived map. Returns where it was written."""
        self.folder.mkdir(parents=True, exist_ok=True)
        path = self.folder / MAP_FILENAME
        path.write_text(content, encoding="utf-8")
        return str(path)
