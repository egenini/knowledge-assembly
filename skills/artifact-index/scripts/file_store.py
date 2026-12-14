"""File store of the artifact index: artifacts as files in the project repository.

It finds each artifact by the paths of its type in the configuration, or by the
artifact catalog, and reads its relations from the YAML header, from the blocks
of known meaning and from the identifiers written loose in the text. It also
reads the identifiers declared inside contracts (x-artifact-id), the folders of
the components that have an implementation specification, and the consumer
registry. This is the only module that knows the support: another store (a
modeling tool, a database) offers the same methods and the rules in
artifact_index.py stay as they are.
Requires Python 3.8 or later; only the standard library is used.
"""

import re
from collections import defaultdict
from pathlib import Path

from index_model import MENTIONS, Artifact, Location, Relation, id_pattern, prefix_of, titles

# The only folder never searched; every other exclusion is in the "exclude" list of the configuration.
SKIPPED_FOLDERS = {".git"}
FRONT_MATTER = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$")
FENCE = re.compile(r"^\s*(```|~~~)")
GHERKIN_SCENARIO = re.compile(r"^\s*(?:Scenario|Scenario Outline|Escenario|Esquema del escenario):\s*(.+?)\s*$")
TABLE_ROW = re.compile(r"^\s*\|(.+)\|\s*$")
SEPARATOR_ROW = re.compile(r"^\s*\|?[\s:|-]*-{3,}[\s:|-]*$")
YAML_TITLE = re.compile(r"^[ \t]+title:[ \t]*['\"]?(.+?)['\"]?[ \t]*$", re.M)
DMN_NAME = re.compile(r"<decision\b[^>]*\bname=\"([^\"]+)\"")
TITLE_ID_SEPARATOR = re.compile(r"^[A-Za-z][A-Za-z0-9]*-\d+\s*[·:\-–—]\s*")
MAPPING_KEY = re.compile(r"^[A-Za-z_][\w-]*$")
MARKDOWN_SUFFIXES = {".md", ".markdown"}
DEFAULT_COMPONENT_TYPE = "ImplementationSpecification"
DEFAULT_COMPONENT_RELATION = "gathers"
DEFAULT_REPLACEMENT = "replaces"


def glob_regex(pattern):
    """Regular expression for a glob over a path relative to the root: ** crosses folders, * and ? do not."""
    pattern = pattern.replace("\\", "/").lstrip("/")
    out, i = [], 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif pattern.startswith("/**", i) and i + 3 == len(pattern):
            out.append("(?:/.*)?")
            i += 3
        elif pattern.startswith("**", i):
            out.append(".*")
            i += 2
        elif pattern[i] == "*":
            out.append("[^/]*")
            i += 1
        elif pattern[i] == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return re.compile("".join(out) + r"\Z")


def unquote(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def parse_scalar(value):
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        return [unquote(item.strip()) for item in value[1:-1].split(",") if item.strip()]
    return unquote(value)


def split_front_matter(text):
    """Return (header data or None, body, line number where the body starts).

    The header is the subset of YAML the artifacts use: scalars, inline lists,
    block lists and lists of flat mappings.
    """
    match = FRONT_MATTER.match(text)
    if not match:
        return None, text, 1
    data, key, item = {}, None, None
    for raw in match.group(1).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        line = raw.strip()
        if indent == 0:
            name, separator, value = line.partition(":")
            if not separator:
                continue
            key, item = name.strip(), None
            data[key] = parse_scalar(value) if value.strip() else []
        elif key is not None and (line.startswith("- ") or line == "-"):
            rest = line[1:].strip()
            if not isinstance(data[key], list):
                data[key] = [data[key]] if data[key] else []
            name, separator, value = rest.partition(":")
            if separator and MAPPING_KEY.match(name.strip()) and not value.startswith("/"):
                item = {name.strip(): parse_scalar(value)}
                data[key].append(item)
            else:
                item = None
                data[key].append(parse_scalar(rest))
        elif item is not None:
            name, separator, value = line.partition(":")
            if separator:
                item[name.strip()] = parse_scalar(value)
    body = text[match.end():]
    return data, body, text[:match.end()].count("\n") + 1


def flatten(value):
    """Every string inside a header value."""
    if isinstance(value, dict):
        return [text for item in value.values() for text in flatten(item)]
    if isinstance(value, list):
        return [text for item in value for text in flatten(item)]
    return [str(value)] if value not in (None, "") else []


def clean(text):
    return text.replace("**", "").replace("`", "").strip()


def headings_of(body):
    """(level, title) of each heading of a Markdown body, outside code blocks."""
    found, in_fence = [], False
    for line in body.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
        elif not in_fence:
            match = HEADING.match(line)
            if match:
                found.append((len(match.group(1)), clean(match.group(2))))
    return found


def table_cells(line):
    match = TABLE_ROW.match(line)
    if not match or SEPARATOR_ROW.match(line):
        return None
    return [clean(cell) for cell in match.group(1).split("|")]


class FileStore:
    def __init__(self, root, config):
        self.root = Path(root).resolve()
        self.config = config
        self.types = config.get("types", [])
        prefixes = [spec["prefix"] for spec in self.types if spec.get("prefix")]
        self.pattern = id_pattern(prefixes) if prefixes else None
        self.status_field = (config.get("status") or {}).get("field", "status")
        self.relations = config.get("relations", [])
        self._target_rules = self._target_rules_of(self.relations)
        self.mentions = config.get("mentions", True)
        self.replacement = config.get("replacement", DEFAULT_REPLACEMENT)
        patterns = config.get("exclude", [])
        self.exclude = [(pattern, glob_regex(pattern)) for pattern in patterns if not pattern.startswith("!")]
        self.include = [(pattern, glob_regex(pattern[1:])) for pattern in patterns if pattern.startswith("!")]
        self._excluded = set()  # files a path pattern matched and an exclusion left out
        self._artifacts, self._relations, self._issues = {}, [], []
        self._targets = defaultdict(set)  # source -> targets of its typed relations
        self._component_folders = {}  # folder relative to the root -> id of its implementation specification
        self._catalog = {"configured": False, "found": False, "ref": "", "entries": [], "obsolete": []}

    def describe(self):
        return f"folder: {self.root}"

    # Reading helpers

    def _relative(self, path):
        try:
            return Path(path).resolve().relative_to(self.root).as_posix()
        except ValueError:
            return str(path)

    def _glob(self, pattern):
        found = []
        for path in sorted(self.root.glob(pattern)):
            relative = path.relative_to(self.root)
            if not path.is_file() or SKIPPED_FOLDERS.intersection(relative.parts[:-1]):
                continue
            if (any(regex.match(relative.as_posix()) for _, regex in self.exclude)
                    and not any(regex.match(relative.as_posix()) for _, regex in self.include)):
                self._excluded.add(relative.as_posix())
                continue
            found.append(path)
        return found

    def exclusions(self):
        """The exclusion patterns (the fixed folders first) and the files they left out."""
        return {"patterns": sorted(SKIPPED_FOLDERS) + [pattern for pattern, _ in self.exclude + self.include],
                "excluded": sorted(self._excluded)}

    def _read(self, path):
        try:
            return path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            self._issues.append(("issue.unreadable", {"file": self._relative(path), "error": str(error)}))
            return None

    def _ids(self, text):
        if not self.pattern or not text:
            return []
        return list(dict.fromkeys(self.pattern.findall(text)))

    @staticmethod
    def _applies(spec, *keys):
        wanted = spec.get("in-types")
        return not wanted or any(key in wanted for key in keys if key)

    # Building the index

    def _add(self, artifact, location):
        existing = self._artifacts.get(artifact.id)
        if existing is None:
            if location is not None:
                artifact.locations.append(location)
            self._artifacts[artifact.id] = artifact
            return existing
        if artifact.type and existing.type and artifact.type != existing.type:
            self._issues.append(("issue.duplicate", {
                "id": artifact.id, "first": existing.type, "first_ref": existing.locations[0].ref if existing.locations else "",
                "second": artifact.type, "second_ref": location.ref if location else ""}))
        if location is not None:
            existing.locations.append(location)
        existing.title = existing.title or artifact.title
        existing.status = existing.status or artifact.status
        existing.content = existing.content or artifact.content
        return existing

    def _target_rules_of(self, relations):
        """For each relation that restricts its target: (allowed prefixes or None, whether it must be the same type)."""
        prefix_by_type = {spec.get("type"): spec.get("prefix") for spec in self.types if spec.get("prefix")}
        rules = {}
        for spec in relations:
            allowed = spec.get("target-types")
            if allowed is None and not spec.get("same-type"):
                continue
            prefixes = {prefix_by_type.get(value, value) for value in allowed} if allowed is not None else None
            rules[spec["name"]] = (prefixes, bool(spec.get("same-type")))
        return rules

    def _type_name(self, prefix):
        return next((spec.get("type") for spec in self.types if spec.get("prefix") == prefix), prefix or "?")

    def _relate(self, source, target, name, location, written_as=None, typed_check=True):
        """Add a relation; written_as is (artifact, field) when it was written as the inverse field of the target.

        typed_check is False for the replacements the catalog declares: an incorporated document can be
        replaced by an artifact of the framework, of another type.
        """
        if source == target:
            return
        rule = self._target_rules.get(name) if typed_check else None
        if rule:
            prefixes, same_type = rule
            target_prefix = prefix_of(target)
            expected = {prefix_of(source)} if same_type else prefixes
            if target_prefix not in expected:
                # A target of another type is not that relation: it stays as a mention, and check warns,
                # naming the artifact and the field where it is written.
                writer, label, other = (written_as[0], written_as[1], source) if written_as else (source, name, target)
                wanted = {prefix_of(writer)} if same_type else expected
                self._issues.append(("issue.wrong_target", {
                    "id": writer, "relation": label, "target": other, "actual": self._type_name(prefix_of(other)),
                    "expected": ", ".join(sorted(self._type_name(prefix) for prefix in wanted)), "at": location}))
                if self.mentions:
                    self._relations.append(Relation(source, target, MENTIONS, location))
                return
        self._relations.append(Relation(source, target, name, location))
        if name != MENTIONS:
            self._targets[source].add(target)

    def load(self):
        """Every artifact and relation of the project. Returns (artifacts by id, relations, issues)."""
        self._artifacts, self._relations, self._issues = {}, [], []
        self._targets = defaultdict(set)
        self._component_folders = {}
        self._excluded = set()
        self._catalog = {"configured": False, "found": False, "ref": "", "entries": [], "obsolete": []}
        for spec in self.types:
            if spec.get("external"):
                continue
            if spec.get("rows"):
                self._load_rows(spec)
            elif spec.get("id"):
                self._load_fixed(spec)
            elif spec.get("prefix"):
                self._load_prefixed(spec)
        self._load_component_specs()
        self._load_catalog()
        return self._artifacts, self._relations, self._issues

    def _title(self, data, body, path, text):
        for key in ("title", "question", "name"):
            value = (data or {}).get(key)
            if isinstance(value, str) and value:
                return clean(value)
        suffix = path.suffix.lower()
        if suffix in {".yaml", ".yml", ".json"}:
            match = YAML_TITLE.search(text) or re.search(r'"title"\s*:\s*"([^"]+)"', text)
            return clean(match.group(1)) if match else ""
        if suffix == ".dmn":
            match = DMN_NAME.search(text)
            return match.group(1) if match else ""
        for line in body.splitlines():
            heading = HEADING.match(line)
            if heading and len(heading.group(1)) == 1:
                return TITLE_ID_SEPARATOR.sub("", clean(heading.group(2)))
        return ""

    def _identify(self, spec, path, data, text):
        prefix = re.escape(spec["prefix"])
        declared = (data or {}).get("id")
        if isinstance(declared, str) and declared:
            return declared
        if spec.get("id-in"):
            match = re.search(re.escape(spec["id-in"]) + r"['\"]?\s*[:=]\s*['\"]?(" + prefix + r"-\d+)", text)
            if match:
                return match.group(1)
        match = re.match("(" + prefix + r"-\d+)(?!\d)", path.name)
        if match:
            return match.group(1)
        if path.suffix.lower() == ".dmn":
            match = re.search(r"<decision\b[^>]*\bid=\"(" + prefix + r"-\d+)\"", text)
            if match:
                return match.group(1)
        return None

    def _load_prefixed(self, spec):
        prefix, type_name = spec["prefix"], spec.get("type", spec["prefix"])
        for pattern in spec.get("paths", []):
            for path in self._glob(pattern):
                text = self._read(path)
                if text is None:
                    continue
                data, body, body_line = split_front_matter(text)
                relative = self._relative(path)
                artifact_id = self._identify(spec, path, data, text)
                if not artifact_id:
                    self._issues.append(("issue.no_id", {"file": relative, "type": type_name}))
                    continue
                markdown = path.suffix.lower() in MARKDOWN_SUFFIXES
                status = (data or {}).get(self.status_field, "")
                self._add(Artifact(
                    id=artifact_id, type=type_name, title=self._title(data, body, path, text),
                    status=status if isinstance(status, str) else "",
                    content=body.strip() if markdown else text.strip(),
                    kind="file", fields=data or {}, headings=headings_of(body) if markdown else [],
                    type_key=prefix), Location(relative))
                if data:
                    self._header_relations(artifact_id, (prefix, type_name), data, relative)
                if markdown:
                    self._body_relations(artifact_id, (prefix, type_name), body, body_line, relative)

    def _load_fixed(self, spec):
        artifact_id, type_name = spec["id"], spec.get("type", spec["id"])
        for pattern in spec.get("paths", []):
            for path in self._glob(pattern):
                text = self._read(path)
                if text is None:
                    continue
                data, body, body_line = split_front_matter(text)
                relative = self._relative(path)
                self._add(Artifact(id=artifact_id, type=type_name, title=self._title(data, body, path, text) or type_name,
                                   content=body.strip(), kind="fixed", fields=data or {}, headings=headings_of(body),
                                   type_key=artifact_id), Location(relative))
                if data:
                    self._header_relations(artifact_id, (artifact_id, type_name), data, relative)
                self._body_relations(artifact_id, (artifact_id, type_name), body, body_line, relative)

    def _load_rows(self, spec):
        """Artifacts defined as rows of a table: the identifier in the first cell, the title in the second."""
        prefix, type_name = spec["prefix"], spec.get("type", spec["prefix"])
        own = re.compile(re.escape(prefix) + r"-\d+")
        row_relation = spec.get("row-relation") or {}
        name, reverse = row_relation.get("name", MENTIONS), bool(row_relation.get("reverse"))
        for pattern in spec.get("paths", []):
            for path in self._glob(pattern):
                text = self._read(path)
                if text is None:
                    continue
                relative, heading = self._relative(path), ""
                for number, line in enumerate(text.splitlines(), 1):
                    match = HEADING.match(line)
                    if match:
                        heading = clean(match.group(2))
                        continue
                    cells = table_cells(line)
                    if not cells or not own.fullmatch(cells[0]):
                        continue
                    artifact_id = cells[0]
                    location = Location(relative, heading, number)
                    self._add(Artifact(id=artifact_id, type=type_name, title=cells[1] if len(cells) > 1 else "",
                                       content=line.strip(), kind="row", type_key=prefix), location)
                    for target in self._ids("|".join(cells[1:])):
                        source, destination = (target, artifact_id) if reverse else (artifact_id, target)
                        self._relate(source, destination, name, location)

    def _header_relations(self, source, keys, data, relative):
        for spec in self.relations:
            if not self._applies(spec, *keys):
                continue
            for field_name, inverse in ((spec.get("field"), False), (spec.get("inverse-field"), True)):
                if not field_name or field_name not in data:
                    continue
                for target in self._ids(" ".join(flatten(data[field_name]))):
                    origin, destination = (target, source) if inverse else (source, target)
                    self._relate(origin, destination, spec["name"], Location(relative, field_name),
                                 written_as=(source, field_name) if inverse else None)

    def _body_relations(self, source, keys, body, first_line, relative, default_relation=None):
        """Typed relations from the blocks of known meaning; the other identifiers are mentions."""
        blocks = [(spec["name"], {title.lower() for title in titles(spec["block"])})
                  for spec in self.relations if spec.get("block") and self._applies(spec, *keys)]
        heading, active, in_fence, mentions = "", None, False, []
        for offset, line in enumerate(body.splitlines()):
            number = first_line + offset
            if FENCE.match(line):
                in_fence = not in_fence
            elif not in_fence:
                match = HEADING.match(line)
                if match:
                    level, heading = len(match.group(1)), clean(match.group(2))
                    if active and level <= active[0]:
                        active = None
                    names = [name for name, block_titles in blocks if heading.lower() in block_titles]
                    if names:
                        active = (level, names, heading)
                    continue
            for target in self._ids(line):
                if target == source:
                    continue
                if active:
                    for name in active[1]:
                        self._relate(source, target, name, Location(relative, active[2], number))
                elif default_relation:
                    self._relate(source, target, default_relation, Location(relative, heading, number))
                elif self.mentions:
                    mentions.append((target, Location(relative, heading, number)))
        seen = set()
        for target, location in mentions:
            if target in self._targets[source] or target in seen:
                continue
            seen.add(target)
            self._relate(source, target, MENTIONS, location)

    def _load_component_specs(self):
        """Each implementation specification is the artifact of its component; its id is the component folder."""
        code = self.config.get("code") or {}
        file_name = code.get("component-spec")
        if not file_name:
            return
        type_name = code.get("component-type", DEFAULT_COMPONENT_TYPE)
        relation = code.get("component-relation", DEFAULT_COMPONENT_RELATION)
        for path in self._glob(f"**/{file_name}"):
            text = self._read(path)
            if text is None:
                continue
            data, body, body_line = split_front_matter(text)
            folder = self._relative(path.parent)
            folder = "." if folder in ("", ".") else folder
            relative = self._relative(path)
            self._add(Artifact(id=folder, type=type_name, title=self._title(data, body, path, text) or folder,
                               content=body.strip(), kind="component", fields=data or {}, headings=headings_of(body),
                               type_key=type_name), Location(relative))
            self._component_folders[folder] = folder
            if data:
                self._header_relations(folder, (type_name,), data, relative)
            self._body_relations(folder, (type_name,), body, body_line, relative, default_relation=relation)

    def _load_catalog(self):
        """Location and currency from the artifact catalog; the Obsolete block gives replacements."""
        catalog = self.config.get("catalog") or {}
        if not catalog.get("path"):
            return
        path = self.root / catalog["path"]
        self._catalog.update(configured=True, ref=catalog["path"])
        if not path.is_file():
            return
        text = self._read(path)
        if text is None:
            return
        relative = self._relative(path)
        self._catalog["found"] = True
        columns = {key: {title.lower() for title in titles(value)} for key, value in (catalog.get("columns") or {}).items()}
        sections = {
            "entries": {title.lower() for title in titles(catalog.get("entries"))},
            "obsolete": {title.lower() for title in titles(catalog.get("obsolete"))},
        }
        heading, section, header = "", None, None
        for number, line in enumerate(text.splitlines(), 1):
            match = HEADING.match(line)
            if match:
                heading = clean(match.group(2))
                section = next((name for name, block_titles in sections.items() if heading.lower() in block_titles), None)
                header = None
                continue
            if section is None:
                continue
            if not TABLE_ROW.match(line):
                if line.strip():
                    header = None
                continue
            cells = table_cells(line)
            if cells is None:
                continue
            if header is None:
                header = {key: index for index, cell in enumerate(cells) for key, values in columns.items() if cell.lower() in values}
                continue

            def cell(key):
                index = header.get(key)
                return cells[index] if index is not None and index < len(cells) else ""

            artifact_id = cell("id")
            if not artifact_id:
                continue
            location = Location(relative, heading, number)
            if section == "entries":
                place = cell("location")
                self._catalog["entries"].append({"id": artifact_id, "location": place, "currency": cell("currency"),
                                                 "at": location})
                existing = self._artifacts.get(artifact_id)
                if existing:
                    existing.title = existing.title or cell("title")
                    existing.status = existing.status or cell("currency")
                else:
                    self._add(Artifact(id=artifact_id, type=cell("type"), title=cell("title"), status=cell("currency"),
                                       content=line.strip(), kind="catalog"), Location(place) if place else location)
            else:
                self._catalog["obsolete"].append({"id": artifact_id, "replacement": cell("replacement"),
                                                  "date": cell("date"), "at": location})
                if artifact_id not in self._artifacts:
                    self._add(Artifact(id=artifact_id, type="", content=line.strip(), kind="catalog"), location)
                artifact = self._artifacts[artifact_id]
                artifact.obsolete_in_catalog = True
                for replacement in self._ids(cell("replacement")):
                    self._relate(replacement, artifact_id, self.replacement, location, typed_check=False)

    # Queries the rules ask the store

    def _text_of(self, artifact_id):
        artifact = self._artifacts.get(artifact_id)
        if not artifact or artifact.kind not in ("file", "fixed", "component") or not artifact.locations:
            return None
        path = self.root / artifact.locations[0].ref
        return self._read(path) if path.is_file() else None

    def block_lines(self, artifact_id, block_names=None):
        """Lines of the blocks whose heading is one of the names, with their subsections; every line without names."""
        text = self._text_of(artifact_id)
        if text is None:
            return []
        lines = text.splitlines()
        if not block_names:
            return lines
        wanted = {name.lower() for name in block_names}
        found, level, in_fence = [], None, False
        for line in lines:
            if FENCE.match(line):
                in_fence = not in_fence
            heading = None if in_fence else HEADING.match(line)
            if heading:
                depth = len(heading.group(1))
                if level is not None and depth <= level:
                    level = None
                if level is None and clean(heading.group(2)).lower() in wanted:
                    level = depth
                    continue
            if level is not None:
                found.append(line)
        return found

    def elements(self, artifact_id, spec):
        """Names of the elements of an artifact that fine coverage counts (C-040), read as the spec says."""
        source = spec.get("from")
        if source == "pattern":
            text = self._text_of(artifact_id) or ""
            names = re.findall(spec.get("pattern", ""), text) if spec.get("pattern") else []
        else:
            lines = self.block_lines(artifact_id, titles(spec["block"]) if spec.get("block") else None)
            names = []
            if source == "subheadings":
                levels = [len(m.group(1)) for m in (HEADING.match(line) for line in lines) if m]
                top = min(levels) if levels else None
                in_fence = False
                for line in lines:
                    if FENCE.match(line):
                        in_fence = not in_fence
                        continue
                    match = None if in_fence else HEADING.match(line)
                    if match and len(match.group(1)) == top:
                        names.append(clean(match.group(2)))
                    scenario = GHERKIN_SCENARIO.match(line)
                    if scenario:
                        names.append(clean(scenario.group(1)))
            elif source == "table-column":
                column, header, row_number = spec.get("column"), None, 0
                for line in lines:
                    cells = table_cells(line)
                    if cells is None:
                        if not SEPARATOR_ROW.match(line):
                            header = None
                        continue
                    if header is None:
                        header = [cell.lower() for cell in cells]
                        row_number = 0
                        continue
                    row_number += 1
                    if column and column.lower() in header:
                        value = cells[header.index(column.lower())] if header.index(column.lower()) < len(cells) else ""
                        if value:
                            names.append(value)
                    else:
                        names.append(str(row_number))
        seen, unique = set(), []
        for name in names:
            name = (name[0] if isinstance(name, tuple) else name).strip()
            if name and name not in seen:
                seen.add(name)
                unique.append(name)
        return unique

    def catalog(self):
        """What the catalog says: its entries and its obsolete rows, each with where it is written."""
        return self._catalog

    def exists(self, ref):
        """Whether a location names a file or folder of the project."""
        return (self.root / ref).exists()

    def owners_of_path(self, path):
        """Artifacts kept in a file, and the component whose folder contains it."""
        candidate = Path(path)
        if not candidate.is_absolute():
            candidate = self.root / candidate if (self.root / candidate).exists() else Path.cwd() / candidate
        if not candidate.exists():
            return []
        candidate = candidate.resolve()
        relative = self._relative(candidate)
        owners = [artifact.id for artifact in self._artifacts.values()
                  if any(location.ref == relative for location in artifact.locations)]
        folder = candidate if candidate.is_dir() else candidate.parent
        while True:
            key = self._relative(folder)
            key = "." if key in ("", ".") else key
            if key in self._component_folders:
                if self._component_folders[key] not in owners:
                    owners.append(self._component_folders[key])
                break
            if folder == self.root or folder.parent == folder or self.root not in folder.parents:
                break
            folder = folder.parent
        return owners

    def consumers(self, interface_id):
        """Components of other systems that consume an interface of this project; None when the registry is not configured."""
        registry = self.config.get("registry") or {}
        folder, components = registry.get("path"), registry.get("component")
        if not folder or not components:
            return None
        producers = {components} if isinstance(components, str) else set(components)
        directory = (self.root / folder).resolve()
        if not directory.is_dir():
            self._issues.append(("issue.no_registry", {"path": str(directory)}))
            return None
        found = []
        for path in sorted(directory.glob("*.md")):
            text = self._read(path)
            if text is None:
                continue
            data, _, _ = split_front_matter(text)
            for entry in (data or {}).get("requires") or []:
                if isinstance(entry, dict) and entry.get("producer") in producers and entry.get("interface") == interface_id:
                    uses = entry.get("uses")
                    found.append({
                        "component": data.get("id", ""), "name": data.get("name", ""), "system": data.get("system", ""),
                        "uses": uses if isinstance(uses, list) else ([uses] if uses else []),
                        "file": self._relative(path)})
        return found
