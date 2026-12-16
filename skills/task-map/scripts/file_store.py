"""File store of the task map: one Markdown file per task in the tasks/ folder.

Each task is a Markdown file with a YAML front matter header; the derived plan
is PLAN.md in the same folder. This is the only module that knows the support:
another store (an issue tracker, a database) offers the same methods and the
rules in task_map.py stay as they are. It also reads the status of what a
blocked task waits for (a question, an artifact) when the configuration
tasks/task-map.json says where those files are.
Requires Python 3.8 or later; only the standard library is used.
"""

import json
import os
import re
import time
import unicodedata
from pathlib import Path

from task_model import SECTIONS, Task, format_id, id_number

PLAN_FILENAME = "PLAN.md"
TODO_FILENAME = "TODO.md"
CONFIG_FILENAME = "task-map.json"
LOCK_FILENAME = ".create.lock"
LOCK_WAIT_SECONDS = 10
LOCK_STALE_SECONDS = 30
LOCK_POLL_SECONDS = 0.05
FRONT_MATTER_PATTERN = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)(.*)\Z", re.S)
SECTION_TEMPLATE = r"^##[ \t]+(?:{})[ \t]*\r?$(.*?)(?=^##[ \t]|\Z)"
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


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
    return slug[:limit].rstrip("-") or "task"


def read_roles_table(path):
    """Roles of the project from the first Markdown table of a file: {role: [people]}.

    The first column is the role, as the domain names it; the second, when there is one,
    the people who exercise it, separated by commas.
    """
    roles, in_table = {}, False
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            if in_table:
                break
            continue
        cells = [cell.strip().strip("*`").strip() for cell in stripped.strip("|").split("|")]
        if not in_table:
            in_table = True  # header row
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        if cells and cells[0]:
            people = cells[1] if len(cells) > 1 else ""
            roles[cells[0]] = [person.strip() for person in people.split(",") if person.strip()]
    return roles


class FileStore:
    def __init__(self, folder):
        self.folder = Path(folder)

    def describe(self):
        return f"folder: {self.folder.resolve()}"

    def _files(self):
        if not self.folder.is_dir():
            return []
        return [path for path in sorted(self.folder.glob("T-*.md"))]

    def config(self):
        """The optional configuration tasks/task-map.json; empty when it does not exist."""
        path = self.folder / CONFIG_FILENAME
        if not path.is_file():
            return {}
        return json.loads(path.read_text(encoding="utf-8"))

    def roles(self):
        """{role: [people]} from the roles file the configuration names (roles-file); None when it names none."""
        roles_file = self.config().get("roles-file")
        if not roles_file:
            return None
        path = (self.folder / roles_file).resolve()
        return read_roles_table(path) if path.is_file() else {}

    def detect_language(self, languages):
        for path in self._files():
            body = path.read_text(encoding="utf-8")
            for language in languages:
                if re.search(rf"^##[ \t]+{re.escape(SECTIONS['log'][language])}[ \t]*\r?$", body, re.M):
                    return language
        return None

    def load(self):
        """Every task of the folder. Returns (tasks, issues); each issue is (text key, values)."""
        tasks, issues = [], []
        for path in self._files():
            text = path.read_text(encoding="utf-8")
            data, body = parse_front_matter(text)
            if data is None or not data.get("id"):
                issues.append(("issue.no_id", {"name": path.name}))
                continue
            created = data.get("created", "")
            tasks.append(Task(
                id=data["id"],
                title=data.get("title", ""),
                status=data.get("status", "") or "",
                trigger=data.get("trigger", "") or "",
                depends_on=as_list(data.get("depends-on")),
                part_of=data.get("part-of", "") or "",
                role=data.get("role", "") or "",
                skills=as_list(data.get("skills")),
                priority=data.get("priority", "") or "normal",
                due=data.get("due", "") or "",
                cause=data.get("cause", "") or "",
                unblocked_by=as_list(data.get("unblocked-by")),
                created=created if DATE_PATTERN.match(created) else "",
                sections=read_sections(body),
                source=text,
                ref=path.name,
                modified=path.stat().st_mtime,
                component=(data.get("component", "") or "").strip("/"),
                assignee=data.get("assignee", "") or "",
            ))
        return tasks, issues

    def external_status(self, ref):
        """Status of something a task names (a question, an artifact), read with the configuration.

        Returns (status, closed) or None when the configuration does not say where that prefix lives.
        """
        prefix = ref.rpartition("/")[2].split("-", 1)[0]
        for source in self.config().get("references", []):
            if source.get("prefix") != prefix:
                continue
            root = (self.folder / source.get("root", "..")).resolve()
            local = ref.rpartition("/")[2]
            for pattern in source.get("paths", []):
                for path in sorted(root.glob(pattern)):
                    if not path.name.startswith(local):
                        continue
                    data, _ = parse_front_matter(path.read_text(encoding="utf-8"))
                    if not data or data.get("id") != local:
                        continue
                    status = data.get(source.get("field", "status"), "")
                    return status, status.lower() in {value.lower() for value in source.get("closed", [])}
        return None

    def _taken_numbers(self):
        numbers = set()
        for path in self._files():
            data, _ = parse_front_matter(path.read_text(encoding="utf-8"))
            if data and data.get("id"):
                numbers.add(id_number(data["id"]))
        return numbers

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
                    raise SystemExit(f"Another process is creating a task ({lock} exists); try again.")
                time.sleep(LOCK_POLL_SECONDS)

    def create(self, fields, today, texts):
        """Assign the next id and write a new task with its empty sections. Returns (id, where it was written)."""
        self.folder.mkdir(parents=True, exist_ok=True)
        lock = self._acquire_lock()
        try:
            number = max(self._taken_numbers(), default=0) + 1
            while True:
                task_id = format_id(number)
                path = self.folder / f"{task_id}-{slugify(fields['title'])}.md"
                try:
                    with path.open("x", encoding="utf-8") as handle:
                        handle.write(self._new_content(task_id, fields, today, texts))
                    return task_id, str(path)
                except FileExistsError:
                    number += 1
        finally:
            try:
                lock.unlink()
            except FileNotFoundError:
                pass

    @staticmethod
    def _new_content(task_id, fields, today, texts):
        def inline(values):
            return f"[{', '.join(values)}]"

        return "\n".join([
            "---",
            f"id: {task_id}",
            f"title: {fields['title']}",
            "status: pending",
            f"trigger: {fields.get('trigger') or ''}",
            f"role: {fields.get('role') or ''}",
            f"skills: {inline(fields.get('skills') or [])}",
            f"depends-on: {inline(fields.get('depends_on') or [])}",
            f"part-of: {fields.get('part_of') or ''}",
            f"priority: {fields.get('priority') or 'normal'}",
            f"due: {fields.get('due') or ''}",
            *([f"component: {fields['component']}"] if fields.get("component") else []),
            *([f"assignee: {fields['assignee']}"] if fields.get("assignee") else []),
            "cause: ",
            "unblocked-by: []",
            f"created: {today}",
            "---",
            "",
            f"# {task_id} · {fields['title']}",
            "",
            f"## {texts.heading('order')}",
            "",
            fields.get("order") or "",
            "",
            f"## {texts.heading('done_when')}",
            "",
            f"## {texts.heading('log')}",
            "",
            f"- {today}: {texts.get('new.created', trigger=fields.get('trigger') or '—')}",
            "",
        ])

    def write_todo(self, component, content):
        """Write the TODO.md of a component, a view generated from its open tasks."""
        folder = self.folder.parent / component
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / TODO_FILENAME
        path.write_text(content, encoding="utf-8")
        return str(path)

    def write_plan(self, content):
        self.folder.mkdir(parents=True, exist_ok=True)
        path = self.folder / PLAN_FILENAME
        path.write_text(content, encoding="utf-8")
        return str(path)
