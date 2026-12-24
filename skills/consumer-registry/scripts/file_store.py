"""File store of the consumer registry.

The registry is a folder components/ with one Markdown file per component,
CMP-NN-name.md, whose YAML front matter lists the interfaces the component
requires. The interfaces are looked up in the local clone of each producer
repository: a local path in the "repository" field is used as is; a URL is
resolved to <repos-root>/<last segment of the URL>.

This is the only module that knows the support: another store (a model, a
graph, a database) offers the same methods and the rules in
consumer_registry.py stay as they are. Requires Python 3.8 or later; only the
standard library is used.
"""

import re
import xml.etree.ElementTree as ElementTree
from pathlib import Path

COMPONENTS_DIR = "components"
SHARED_RESOURCES_DIR = "shared-resources"
FRONT_MATTER = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---", re.S)
SPEC_SUFFIXES = {".yaml", ".yml", ".json", ".proto", ".wsdl"}
SKIPPED_DIRS = {".git", "node_modules", "target", "build", "dist", ".venv", "venv"}

# Results of interface_parts
FOUND, MISSING, UNAVAILABLE = "found", "missing", "unavailable"


def strip_comment(value):
    """Drop a trailing ' # comment'; a '#' inside a URL or a quoted string stays."""
    if value.startswith(("'", '"')):
        return value
    return re.split(r"\s+#", value, maxsplit=1)[0].strip()


def unquote(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def parse_scalar(value):
    value = strip_comment(value.strip())
    if value.startswith("[") and value.endswith("]"):
        return [unquote(item.strip()) for item in value[1:-1].split(",") if item.strip()]
    return unquote(value)


def parse_front_matter(text):
    """Parse the subset of YAML the registry uses: scalars, inline lists and a list of flat mappings."""
    match = FRONT_MATTER.match(text)
    if not match:
        return None
    data, current_list, current_item = {}, None, None
    for raw in match.group(1).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        line = raw.strip()
        if indent == 0:
            key, _, value = line.partition(":")
            value = strip_comment(value.strip())
            if value:
                data[key.strip()] = parse_scalar(value)
                current_list = None
            else:
                current_list = data.setdefault(key.strip(), [])
            current_item = None
        elif current_list is not None and line.startswith("- "):
            entry = line[2:].strip()
            if ":" in entry and not entry.startswith(("'", '"')):
                key, _, value = entry.partition(":")
                current_item = {key.strip(): parse_scalar(value)}
                current_list.append(current_item)
            else:
                current_item = None
                current_list.append(parse_scalar(entry))
        elif current_item is not None and ":" in line:
            key, _, value = line.partition(":")
            current_item[key.strip()] = parse_scalar(value)
    return data


KEY_LINE = re.compile(r"""^(\s*)["']?([\w.\-]+)["']?\s*:\s*(.*?)\s*,?\s*$""")
COMMENT_FIELD = re.compile(r"//\s*(x-deprecated-since|x-retirement-date|x-replaced-by)\s*:\s*(\S+)")
RPC = re.compile(r"((?:^[ \t]*//.*\n)*)^[ \t]*rpc\s+(\w+)\s*\([^)]*\)\s*returns\s*\([^)]*\)\s*(?:\{(.*?)\}|;)", re.M | re.S)


WSDL = "{http://schemas.xmlsoap.org/wsdl/}"
DOCUMENTATION_FIELD = re.compile(r"^[ \t]*(deprecated|x-deprecated-since|x-retirement-date|x-replaced-by)[ \t]*:[ \t]*(\S+)", re.M)


def indent_of(line):
    return len(line) - len(line.lstrip())


def obsolescence(fields, prefix):
    """Obsolescence data from the keys of a part, or None when the part is current."""
    if str(fields.get("deprecated", "")).strip("'\"").lower() != "true":
        return None
    return {"since": fields.get(prefix + "deprecated-since", ""),
            "retirement": fields.get(prefix + "retirement-date", ""),
            "replacement": fields.get(prefix + "replaced-by", "")}


def resource_obsolescence(entry):
    return obsolescence({key: str(value) for key, value in entry.items()}, "")


def block_fields(lines, start, indent):
    """The keys written at exactly this indent in the block that starts at line start."""
    fields = {}
    for line in lines[start:]:
        if line.strip() and indent_of(line) < indent:
            break
        match = KEY_LINE.match(line)
        if match and len(match.group(1)) == indent:
            fields[match.group(2)] = unquote(strip_comment(match.group(3)).rstrip(",").strip())
    return fields


def openapi_operations(text):
    """operationId of each OpenAPI operation, with the obsolescence of the operation."""
    lines, parts = text.splitlines(), {}
    for number, line in enumerate(lines):
        match = KEY_LINE.match(line)
        if not match or match.group(2) != "operationId":
            continue
        indent, start = len(match.group(1)), number
        while start > 0 and (not lines[start - 1].strip() or indent_of(lines[start - 1]) >= indent):
            start -= 1
        name = unquote(strip_comment(match.group(3)).rstrip(",").strip())
        parts[name] = obsolescence(block_fields(lines, start, indent), "x-")
    return parts


def asyncapi_operations(text):
    """Each AsyncAPI 3 operation under the top-level operations key, with its obsolescence."""
    lines, parts = text.splitlines(), {}
    inside = False
    for number, line in enumerate(lines):
        if not line.strip():
            continue
        if indent_of(line) == 0:
            inside = line.startswith("operations:")
            continue
        match = KEY_LINE.match(line)
        if inside and match and len(match.group(1)) == 2:
            following = next((indent_of(item) for item in lines[number + 1:] if item.strip()), 0)
            fields = block_fields(lines, number + 1, following) if following > 2 else {}
            parts[match.group(2)] = obsolescence(fields, "x-")
    return parts


def proto_operations(text):
    """Each rpc of a Protocol Buffers file; option deprecated = true marks it obsolete, comments carry the data."""
    parts = {}
    for comments, name, body in RPC.findall(text):
        body = body or ""
        fields = dict(COMMENT_FIELD.findall(comments + body))
        if re.search(r"option\s+deprecated\s*=\s*true", body):
            fields["deprecated"] = "true"
        parts[name] = obsolescence(fields, "x-")
    return parts


def wsdl_operations(text):
    """Each operation of the portTypes of a WSDL 1.1 file; the lines of its documentation carry the obsolescence."""
    try:
        root = ElementTree.fromstring(text.encode("utf-8"))
    except ElementTree.ParseError:
        return {}
    parts = {}
    for operation in root.findall(f"{WSDL}portType/{WSDL}operation"):
        documentation = operation.find(f"{WSDL}documentation")
        content = "" if documentation is None else "".join(documentation.itertext())
        data = obsolescence(dict(DOCUMENTATION_FIELD.findall(content)), "x-")
        name = operation.get("name")
        # The same operation can appear in several portTypes: a mark in one of them is kept.
        parts[name] = parts.get(name) or data
    return parts


def as_list(value):
    if value in (None, ""):
        return []
    return value if isinstance(value, list) else [value]


class FileStore:
    def __init__(self, root, repos_root=None):
        self.root = Path(root)
        self.folder = self.root / COMPONENTS_DIR
        self.repos_root = Path(repos_root) if repos_root else self.root.resolve().parent

    def available(self):
        return self.folder.is_dir()

    def describe(self):
        return f"{COMPONENTS_DIR}/"

    def load_components(self):
        """Every component of the registry. Returns (components, issues); each issue is (text key, values).

        A component is a dict with id, name, system, repository, requires (a list of
        dicts with producer, interface, uses, origin, date) and ref (where it is kept).
        """
        components, issues = [], []
        for path in sorted(self.folder.glob("*.md")):
            data = parse_front_matter(path.read_text(encoding="utf-8"))
            if data is None:
                issues.append(("no_front_matter", {"file": path.name}))
                continue
            component_id = str(data.get("id", ""))
            if component_id and not path.name.startswith(component_id + "-") and path.stem != component_id:
                issues.append(("file_name", {"file": path.name, "id": component_id}))
            data["id"] = component_id
            data["ref"] = path.name
            data["requires"] = [entry for entry in as_list(data.get("requires")) if isinstance(entry, dict)]
            for entry in data["requires"]:
                entry["uses"] = as_list(entry.get("uses"))
            components.append(data)
        return components, issues

    def _repository(self, repository):
        if not repository:
            return None
        local = Path(repository)
        if "://" not in repository and local.is_dir():
            return local
        name = repository.rstrip("/").split("/")[-1]
        if name.endswith(".git"):
            name = name[:-4]
        candidate = self.repos_root / name
        return candidate if candidate.is_dir() else None

    def interface_parts(self, producer, interface, kind):
        """Parts an interface of a producer offers. Returns (FOUND, parts), (MISSING, None) or (UNAVAILABLE, None).

        parts maps each name to None when the part is current, or to its obsolescence
        data, a dict with since, retirement and replacement ("" when not declared;
        replacement "none" when the producer states there is none).
        kind is "shared-resource" (RC-NN) or "api" (API-NN); producer is the component dict.
        """
        repo = self._repository(producer.get("repository", ""))
        if repo is None:
            return UNAVAILABLE, None
        names = self._shared_resource_names(repo, interface) if kind == "shared-resource" else self._api_operations(repo, interface)
        return (MISSING, None) if names is None else (FOUND, names)

    @staticmethod
    def _shared_resource_names(repo, interface):
        folder = repo / SHARED_RESOURCES_DIR
        for path in sorted(folder.glob(interface + "-*.md")) if folder.is_dir() else []:
            data = parse_front_matter(path.read_text(encoding="utf-8")) or {}
            if str(data.get("id", "")) == interface:
                return {entry.get("name"): resource_obsolescence(entry)
                        for entry in as_list(data.get("resources")) if isinstance(entry, dict)}
        return None

    @staticmethod
    def _api_operations(repo, interface):
        marker = re.compile(r"""["']?x-artifact-id["']?\s*[:=]\s*["']?""" + re.escape(interface) + r"""\b""")
        for path in repo.rglob("*"):
            if path.suffix.lower() not in SPEC_SUFFIXES or not path.is_file():
                continue
            if SKIPPED_DIRS.intersection(path.relative_to(repo).parts):
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            if not marker.search(text):
                continue
            if path.suffix.lower() == ".proto":
                return proto_operations(text)
            if path.suffix.lower() == ".wsdl":
                return wsdl_operations(text)
            parts = openapi_operations(text)
            parts.update(asyncapi_operations(text))
            return parts
        return None
