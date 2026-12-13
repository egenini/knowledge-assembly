"""Storage-independent model of the artifact index, shared by the rules of artifact_index.py and by its stores.

A store reads artifacts and their relations from one support (files, a modeling
tool, a database) and hands the rules Artifact and Relation objects; the rules
never see the support. The configuration (load_config) says which identifiers
exist, where the artifacts are and which relations to read; its format is a
contract with its own version (references/configuration.md).
Requires Python 3.8 or later; only the standard library is used.
"""

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

FORMAT_NAME = "artifact-index"
FORMAT_MAJOR = 1
FORMAT_PATTERN = re.compile(r"^artifact-index/(\d+)(?:\.\d+)?$")
MENTIONS = "mentions"  # relation of an identifier written loose in the text
PREFIXED_ID = re.compile(r"^([A-Za-z][A-Za-z0-9]*)-\d+$")


class ConfigError(Exception):
    pass


@dataclass
class Location:
    ref: str  # file relative to the project root, or the place the catalog names
    block: str = ""  # heading of the block or name of the header field
    line: int = 0

    def to_dict(self):
        return {"ref": self.ref, "block": self.block, "line": self.line}


@dataclass
class Artifact:
    id: str
    type: str
    title: str = ""
    status: str = ""
    locations: list = field(default_factory=list)  # Location
    content: str = ""  # text shown with --content
    obsolete_in_catalog: bool = False  # listed in the Obsolete block of the catalog
    kind: str = "file"  # file, row, fixed, component or catalog: how the store found it
    fields: dict = field(default_factory=dict)  # header fields as written; empty when there is no header
    headings: list = field(default_factory=list)  # (level, title) of the headings of the body
    type_key: str = ""  # prefix, fixed id or type name of the configuration entry that defined it


@dataclass
class Relation:
    source: str
    target: str
    name: str
    location: Location


def prefix_of(artifact_id):
    match = PREFIXED_ID.match(artifact_id or "")
    return match.group(1) if match else ""


def id_pattern(prefixes):
    """Identifiers with one of the prefixes, not preceded by a path (product/C-003 belongs to another project)."""
    alternatives = "|".join(re.escape(prefix) for prefix in sorted(set(prefixes), key=len, reverse=True))
    return re.compile(r"(?<![\w/.-])(?:" + alternatives + r")-\d+(?!\w)")


def titles(value):
    """Titles of a block or a column, given as a string, a list or a mapping language -> title."""
    if isinstance(value, dict):
        return [str(item) for item in value.values()]
    if isinstance(value, list):
        return [str(item) for item in value]
    return [str(value)] if value else []


def type_key(spec):
    return spec.get("prefix") or spec.get("id") or spec.get("type")


MERGED_LISTS = {"types": type_key, "relations": lambda spec: spec.get("name")}
ACCUMULATED_LISTS = {"exclude"}  # lists the extending configuration adds to instead of replacing


def merge(base, override):
    """Override a configuration with another one: types by prefix, relations by name, mappings by key, exclusions added."""
    result = dict(base)
    for key, value in override.items():
        if key in MERGED_LISTS and isinstance(value, list):
            key_of = MERGED_LISTS[key]
            merged = list(base.get(key, []))
            positions = {key_of(item): index for index, item in enumerate(merged)}
            for item in value:
                item_key = key_of(item)
                if item_key in positions:
                    merged[positions[item_key]] = item
                else:
                    positions[item_key] = len(merged)
                    merged.append(item)
            result[key] = merged
        elif key in ACCUMULATED_LISTS and isinstance(value, list):
            inherited = list(base.get(key, []))
            result[key] = inherited + [item for item in value if item not in inherited]
        elif isinstance(value, dict) and isinstance(base.get(key), dict):
            result[key] = {**base[key], **value}
        else:
            result[key] = value
    return result


def load_config(path, seen=None):
    """Read a configuration and the ones it extends; paths in "extends" are relative to the file that names them."""
    path = Path(path).resolve()
    seen = set() if seen is None else seen
    if path in seen:
        raise ConfigError(f"{path}: the configurations extend each other in a cycle.")
    seen.add(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ConfigError(f"{path}: the configuration file does not exist.")
    except json.JSONDecodeError as error:
        raise ConfigError(f"{path}: invalid JSON ({error}).")
    match = FORMAT_PATTERN.match(str(data.get("format", "")))
    if not match:
        raise ConfigError(f"{path}: the field format must be '{FORMAT_NAME}/{FORMAT_MAJOR}'.")
    if int(match.group(1)) != FORMAT_MAJOR:
        raise ConfigError(f"{path}: format {data['format']} is not supported; this version reads {FORMAT_NAME}/{FORMAT_MAJOR}.")
    extends = data.pop("extends", None)
    if extends:
        data = merge(load_config(path.parent / extends, seen), data)
    return data
