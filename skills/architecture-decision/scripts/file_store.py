"""File store of architecture decisions: one Markdown file per decision.

Each decision is a Markdown file with a YAML front matter header in the folder
architecture-decisions/ of the project, named DA-NN-title.md. This is the only
module that knows the support: another store (a model, a database) offers the
same methods and the rules in architecture_decision.py stay as they are.
Requires Python 3.8 or later; only the standard library is used.
"""

import re
import unicodedata
from pathlib import Path

from decision_model import SECTIONS, Decision

DEFAULT_FOLDER = "architecture-decisions"
FRONT_MATTER_PATTERN = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)(.*)\Z", re.S)
SECTION_TEMPLATE = r"^##[ \t]+(?:{})[ \t]*\r?$(.*?)(?=^##[ \t]|\Z)"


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
    return slug[:limit].rstrip("-") or "decision"


class FileStore:
    def __init__(self, folder=DEFAULT_FOLDER):
        self.folder = Path(folder)

    def describe(self):
        return f"folder: {self.folder.resolve()}"

    def _files(self):
        if not self.folder.is_dir():
            return []
        return sorted(path for path in self.folder.glob("*.md") if path.name.startswith("DA-"))

    def detect_language(self, languages):
        """Language of the existing decisions, from their Context heading; None when there are none."""
        for path in self._files():
            body = path.read_text(encoding="utf-8")
            for language in languages:
                if re.search(rf"^##[ \t]+{re.escape(SECTIONS['context'][language])}[ \t]*\r?$", body, re.M):
                    return language
        return None

    def load(self):
        """Every decision of the folder. Returns (decisions, issues); each issue is (text key, values)."""
        decisions, issues = [], []
        for path in self._files():
            data, body = parse_front_matter(path.read_text(encoding="utf-8"))
            if data is None or not data.get("id"):
                issues.append(("issue.no_id", {"name": path.name}))
                continue
            decisions.append(Decision(
                id=data["id"],
                title=data.get("title", ""),
                status=data.get("status", ""),
                date=data.get("date", ""),
                replaces=as_list(data.get("replaces")),
                replaced_by=data.get("replaced-by", "") or "",
                related=as_list(data.get("related")),
                sections=read_sections(body),
                ref=path.name,
            ))
        return decisions, issues

    def create(self, decision_id, title, replaces, related, today, texts):
        """Write a new proposed decision with its empty sections. Returns where it was written."""
        lines = [
            "---",
            f"id: {decision_id}",
            f"title: {title}",
            "status: proposed",
            f"date: {today}",
            f"replaces: [{', '.join(replaces)}]",
            "replaced-by:",
            f"related: [{', '.join(related)}]",
            "---",
            "",
            f"# {decision_id} · {title}",
            "",
        ]
        for key in SECTIONS:
            lines += [f"## {texts.heading(key)}", ""]
        self.folder.mkdir(parents=True, exist_ok=True)
        path = self.folder / f"{decision_id}-{slugify(title)}.md"
        path.write_text("\n".join(lines), encoding="utf-8")
        return str(path)
