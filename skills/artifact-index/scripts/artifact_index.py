#!/usr/bin/env python3
"""Artifact index for the artifact-index skill.

This script holds the rules of the index: it follows the replacement chain to
the current artifact and answers two queries over the relations between the
artifacts of a project. The rules work on Artifact and Relation objects
(index_model.py); a store reads them from a support. The file store
(file_store.py) reads the files of the project as the configuration says.
Another support gets its own store with the same methods; the rules do not
change. Requires Python 3.8 or later; only the standard library is used.

  context  what an element needs to work on it: its outgoing relations, the
           replacement chain and the incoming constraints.
  impact   what must be reviewed if an element changes: the incoming relations,
           transitively and grouped by distance, the loose mentions and the
           consumers of other systems.

Both show only what is current and report the referenced identifiers that do
not exist. The configuration is artifact-index.json at the project root, the
file in ARTIFACT_INDEX_CONFIG, or --config. Generated text is in English or
Spanish: --lang, then ARTIFACT_INDEX_LANG, then English.

Commands:
    context ID|PATH [ID|PATH ...] [--depth N] [--content] [--json]
    impact ID|PATH [--depth N] [--content] [--json]
    check [ID|PATH ...] [--json]
    summary [--json]

check validates the graph, the currency, the catalog, the structure against
the rules of each type and the gross coverage; it exits with 1 when it finds
errors, so it can run in continuous integration or in a hook.
"""

import argparse
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

from file_store import FileStore
from index_checks import CHECK_TEXTS, ERROR, Checker
from index_model import MENTIONS, ConfigError, load_config, prefix_of

CONFIG_FILENAME = "artifact-index.json"
CONFIG_ENV_VAR = "ARTIFACT_INDEX_CONFIG"
LANG_ENV_VAR = "ARTIFACT_INDEX_LANG"
LANGUAGES = ("en", "es")
DEFAULT_LANGUAGE = "en"
DEFAULT_INTERFACES = ("API", "RC")
CONTENT_FENCE = "````"
SUMMARY_EXCLUDED_SHOWN = 10

TEXTS = {
    "en": {
        "context.title": "Context of {refs}",
        "context.artifact": "Artifact",
        "context.replaced": "{id} is obsolete; the chain of replacements leads to {chain}.",
        "context.replaced_none": "{id} is obsolete and has no current replacement.",
        "context.outgoing": "What it references",
        "context.outgoing_none": "It references no other artifact.",
        "context.constraints": "Constraints that reach it",
        "context.mentions": "Loose mentions (weaker signal)",
        "impact.title": "Impact of a change to {refs}",
        "impact.obsolete": "{id} is obsolete; chain of replacements up to the current one: {chain}. To change the replacement, ask for the impact of {current}.",
        "impact.obsolete_none": "{id} is obsolete and has no current replacement.",
        "impact.move_to": "still references {id}; move to {current}",
        "impact.none": "No current artifact references it.",
        "impact.mentions": "Loose mentions (weaker signal)",
        "impact.consumers": "Consumers in other systems",
        "impact.consumer": "{component} {name} ({system}) uses {uses} of {interface} — {file}",
        "impact.no_registry": "The consumer registry is not configured: the consumers of {interfaces} in other systems are unknown.",
        "distance": "Distance {n}",
        "from": "from {id}",
        "to": "to {id}",
        "line": "line {n}",
        "obsolete": "obsolete",
        "replaced_by": "replaced by {id}",
        "no_status": "no status",
        "nothing": "nothing",
        "missing": "Referenced identifiers that do not exist",
        "missing.item": "{id}: {relation} from {source} — {location}",
        "unresolved": "Not found in the index: {refs}. Check the identifier or the path.",
        "warnings.count": "The index has {n} warnings; run summary to see them.",
        "summary.title": "Artifact index",
        "summary.source": "Read from",
        "summary.types": "Artifacts by type",
        "summary.relations": "Relations by name",
        "summary.missing": "Typed references to identifiers that do not exist: {n}.",
        "summary.warnings": "Warnings",
        "summary.none": "None.",
        "summary.exclusions": "Exclusions",
        "summary.catalog_only": "(only in the catalog, without type)",
        "summary.patterns": "Patterns: {patterns}.",
        "summary.excluded": "Files a path pattern matched and an exclusion left out: {n}.",
        "summary.more": "… and {n} more (--json lists them all).",
        "issue.no_id": "{file}: no identifier of {type} found; ignored.",
        "issue.duplicate": "{id}: is {first} in {first_ref} and {second} in {second_ref}.",
        "issue.unreadable": "{file}: cannot be read ({error}).",
        "issue.no_registry": "The consumer registry folder {path} does not exist.",
        "issue.wrong_target": "{id}: {relation} names {target}, which is {actual}; expected {expected} (read as a mention).",
        "error.no_config": "There is no configuration: create {file} at the project root (it can extend a domain configuration with \"extends\"), set {env} or pass --config.",
    },
    "es": {
        "context.title": "Contexto de {refs}",
        "context.artifact": "Artefacto",
        "context.replaced": "{id} es obsoleto; la cadena de reemplazos lleva a {chain}.",
        "context.replaced_none": "{id} es obsoleto y no tiene un reemplazo vigente.",
        "context.outgoing": "Lo que referencia",
        "context.outgoing_none": "No referencia otros artefactos.",
        "context.constraints": "Restricciones que lo alcanzan",
        "context.mentions": "Menciones sueltas (señal más débil)",
        "impact.title": "Impacto de un cambio en {refs}",
        "impact.obsolete": "{id} es obsoleto; cadena de reemplazos hasta el vigente: {chain}. Para cambiar el reemplazo, consultar el impacto de {current}.",
        "impact.obsolete_none": "{id} es obsoleto y no tiene reemplazo vigente.",
        "impact.move_to": "sigue referenciando a {id}; pasar a {current}",
        "impact.none": "Ningún artefacto vigente lo referencia.",
        "impact.mentions": "Menciones sueltas (señal más débil)",
        "impact.consumers": "Consumidores en otros sistemas",
        "impact.consumer": "{component} {name} ({system}) usa {uses} de {interface} — {file}",
        "impact.no_registry": "El registro de consumidores no está configurado: se desconocen los consumidores de {interfaces} en otros sistemas.",
        "distance": "Distancia {n}",
        "from": "desde {id}",
        "to": "hacia {id}",
        "line": "línea {n}",
        "obsolete": "obsoleto",
        "replaced_by": "reemplazado por {id}",
        "no_status": "sin estado",
        "nothing": "nada",
        "missing": "Identificadores referenciados que no existen",
        "missing.item": "{id}: {relation} desde {source} — {location}",
        "unresolved": "No están en el índice: {refs}. Revisar el identificador o la ruta.",
        "warnings.count": "El índice tiene {n} avisos; summary los muestra.",
        "summary.title": "Índice de artefactos",
        "summary.source": "Leído de",
        "summary.types": "Artefactos por tipo",
        "summary.relations": "Relaciones por nombre",
        "summary.missing": "Referencias tipadas a identificadores que no existen: {n}.",
        "summary.warnings": "Avisos",
        "summary.none": "Ninguno.",
        "summary.exclusions": "Exclusiones",
        "summary.catalog_only": "(solo en el catálogo, sin tipo)",
        "summary.patterns": "Patrones: {patterns}.",
        "summary.excluded": "Archivos que tomaba un patrón de rutas y dejó afuera una exclusión: {n}.",
        "summary.more": "… y {n} más (--json los lista todos).",
        "issue.no_id": "{file}: no se encontró un identificador de {type}; se ignora.",
        "issue.duplicate": "{id}: es {first} en {first_ref} y {second} en {second_ref}.",
        "issue.unreadable": "{file}: no se puede leer ({error}).",
        "issue.no_registry": "No existe la carpeta del registro de consumidores {path}.",
        "issue.wrong_target": "{id}: {relation} nombra a {target}, que es {actual}; se espera {expected} (se lee como mención).",
        "error.no_config": "No hay configuración: crear {file} en la raíz del proyecto (puede extender la configuración de un dominio con \"extends\"), definir {env} o pasar --config.",
    },
}


for _language, _texts in CHECK_TEXTS.items():
    TEXTS[_language].update(_texts)


class Texts:
    def __init__(self, language):
        self.language = language

    def get(self, key, **values):
        return TEXTS[self.language][key].format(**values)


class Index:
    def __init__(self, store, config):
        self.store = store
        self.artifacts, relations, self.issues = store.load()
        self.relations = []
        self.outgoing, self.incoming = defaultdict(list), defaultdict(list)
        seen = set()
        for relation in relations:
            key = (relation.source, relation.target, relation.name)
            if key in seen:
                continue
            seen.add(key)
            self.relations.append(relation)
            self.outgoing[relation.source].append(relation)
            self.incoming[relation.target].append(relation)
        status = config.get("status") or {}
        self.obsolete_values = {str(value).lower() for value in status.get("obsolete", [])}
        self.replacement = config.get("replacement", "replaces")
        self.constraints = set(config.get("constraints", []))
        # Relations with "propagates": false are followed only from the element asked for (C-045).
        self.local_relations = {spec.get("name") for spec in config.get("relations", []) if spec.get("propagates") is False}
        types = config.get("types", [])
        self.external_prefixes = {spec["prefix"] for spec in types if spec.get("external") and spec.get("prefix")}
        registry = config.get("registry") or {}
        self.interface_prefixes = set(registry.get("interfaces", DEFAULT_INTERFACES))

    # Currency

    def is_obsolete(self, artifact_id):
        artifact = self.artifacts.get(artifact_id)
        return bool(artifact) and (artifact.status.lower() in self.obsolete_values or artifact.obsolete_in_catalog)

    def replacement_chain(self, artifact_id):
        """Replacements from an obsolete artifact; the last one is current when the chain reaches one."""
        chain, current, seen = [], artifact_id, {artifact_id}
        while self.is_obsolete(current):
            replacers = [relation.source for relation in self.incoming[current]
                         if relation.name == self.replacement and relation.source not in seen and relation.source in self.artifacts]
            if not replacers:
                break
            current = next((item for item in replacers if not self.is_obsolete(item)), replacers[0])
            chain.append(current)
            seen.add(current)
        return chain

    def current_of(self, artifact_id):
        chain = self.replacement_chain(artifact_id)
        return chain[-1] if chain and not self.is_obsolete(chain[-1]) else None

    def is_external(self, artifact_id):
        return prefix_of(artifact_id) in self.external_prefixes

    # Resolution

    def resolve(self, ref):
        if ref in self.artifacts:
            return [ref]
        for artifact_id in self.artifacts:
            if artifact_id.lower() == ref.lower():
                return [artifact_id]
        return self.store.owners_of_path(ref)

    # Serialization

    def describe(self, artifact_id, content=False):
        artifact = self.artifacts.get(artifact_id)
        if artifact is None:
            return {"id": artifact_id, "external": self.is_external(artifact_id)}
        result = {
            "id": artifact.id, "type": artifact.type, "title": artifact.title, "status": artifact.status,
            "obsolete": self.is_obsolete(artifact_id),
            "locations": [location.to_dict() for location in artifact.locations],
        }
        if result["obsolete"]:
            result["replaced-by"] = self.current_of(artifact_id)
        if content:
            result["content"] = artifact.content
        return result

    # Queries

    def context(self, refs, depth=1, content=False):
        result = {"query": "context", "refs": refs, "subjects": [], "missing": [], "unresolved": []}
        for ref in refs:
            artifact_ids = self.resolve(ref)
            if not artifact_ids:
                result["unresolved"].append(ref)
            for artifact_id in artifact_ids:
                result["subjects"].append(self._context_of(artifact_id, depth, content, result["missing"]))
        return result

    def _missing(self, missing, relation):
        item = {"id": relation.target, "relation": relation.name, "source": relation.source, "location": relation.location.to_dict()}
        if item not in missing:
            missing.append(item)

    def _context_of(self, artifact_id, depth, content, missing):
        chain = self.replacement_chain(artifact_id)
        current = chain[-1] if chain and not self.is_obsolete(chain[-1]) else None
        subject = current or artifact_id
        entry = {"requested": artifact_id, "replacement-chain": chain, "artifact": self.describe(subject, content),
                 "outgoing": [], "constraints": [], "mentions": []}
        visited, frontier = {subject}, [subject]
        for distance in range(1, depth + 1):
            following = []
            for source in frontier:
                for relation in self.outgoing[source]:
                    if relation.name in (MENTIONS, self.replacement):
                        continue
                    target = relation.target
                    if target not in self.artifacts:
                        if self.is_external(target):
                            if target not in visited:
                                visited.add(target)
                                entry["outgoing"].append({"distance": distance, "relation": relation.name, "from": source,
                                                          "location": relation.location.to_dict(), "artifact": self.describe(target)})
                        else:
                            self._missing(missing, relation)
                        continue
                    if target in visited:
                        continue
                    visited.add(target)
                    entry["outgoing"].append({"distance": distance, "relation": relation.name, "from": source,
                                              "location": relation.location.to_dict(), "artifact": self.describe(target, content)})
                    replacement = self.current_of(target) if self.is_obsolete(target) else None
                    if replacement and replacement not in visited:
                        visited.add(replacement)
                        entry["outgoing"].append({"distance": distance, "relation": self.replacement, "from": target,
                                                  "location": None, "artifact": self.describe(replacement, content),
                                                  "replaces": target})
                        following.append(replacement)
                    elif not self.is_obsolete(target):
                        following.append(target)
            frontier = following
        for relation in self.incoming[subject]:
            source = relation.source
            if relation.name in (MENTIONS, self.replacement) or source in visited or source not in self.artifacts:
                continue
            if self.is_obsolete(source):
                continue
            if prefix_of(source) in self.constraints or self.artifacts[source].type in self.constraints:
                visited.add(source)
                entry["constraints"].append({"relation": relation.name, "location": relation.location.to_dict(),
                                             "artifact": self.describe(source, content)})
        for relation in self.outgoing[subject]:
            if relation.name == MENTIONS and relation.target in self.artifacts and relation.target not in visited:
                entry["mentions"].append({"location": relation.location.to_dict(), "artifact": self.describe(relation.target)})
        return entry

    def impact(self, refs, depth=None, content=False):
        result = {"query": "impact", "refs": refs, "subjects": [], "unresolved": []}
        for ref in refs:
            artifact_ids = self.resolve(ref)
            if not artifact_ids:
                result["unresolved"].append(ref)
            for artifact_id in artifact_ids:
                result["subjects"].append(self._impact_of(artifact_id, depth, content))
        return result

    def _impact_of(self, artifact_id, depth, content):
        entry = {"artifact": self.describe(artifact_id, content), "levels": [], "mentions": [], "consumers": [],
                 "registry": True}
        current = None
        if self.is_obsolete(artifact_id):
            # Who still uses an obsolete artifact must move to its replacement (C-044).
            entry["obsolete"] = True
            entry["replacement-chain"] = self.replacement_chain(artifact_id)
            current = self.current_of(artifact_id)
            entry["current"] = current
        visited, frontier, distance = {artifact_id}, [artifact_id], 0
        while frontier and (depth is None or distance < depth):
            distance += 1
            following = []
            for target in frontier:
                # Propagating relations first, so an artifact reached by both kinds keeps walking.
                for relation in sorted(self.incoming[target], key=lambda item: item.name in self.local_relations):
                    source = relation.source
                    if relation.name in (MENTIONS, self.replacement) or source in visited or source not in self.artifacts:
                        continue
                    if self.is_obsolete(source):
                        continue
                    local = relation.name in self.local_relations
                    if local and distance > 1:
                        continue
                    visited.add(source)
                    if not local:
                        following.append(source)
                    level = {"distance": distance, "relation": relation.name, "to": target,
                             "location": relation.location.to_dict(), "artifact": self.describe(source, content)}
                    if distance == 1 and entry.get("obsolete"):
                        level["move-to"] = current
                    entry["levels"].append(level)
            frontier = following
        for relation in self.incoming[artifact_id]:
            source = relation.source
            if relation.name == MENTIONS and source in self.artifacts and source not in visited and not self.is_obsolete(source):
                entry["mentions"].append({"location": relation.location.to_dict(), "artifact": self.describe(source)})
        interfaces = [item for item in [artifact_id] + [level["artifact"]["id"] for level in entry["levels"]]
                      if prefix_of(item) in self.interface_prefixes]
        for interface in interfaces:
            consumers = self.store.consumers(interface)
            if consumers is None:
                entry["registry"] = False
                entry["unknown-interfaces"] = interfaces
                break
            if consumers:
                entry["consumers"].append({"interface": interface, "consumers": consumers})
        return entry

    def missing_references(self):
        return [relation for relation in self.relations
                if relation.name != MENTIONS and relation.target not in self.artifacts and not self.is_external(relation.target)]


# Rendering

def format_location(location, texts):
    if not location:
        return ""
    parts = [location["ref"]]
    if location.get("block"):
        parts.append(location["block"])
    text = " › ".join(parts)
    if location.get("line"):
        text += ", " + texts.get("line", n=location["line"])
    return text


def format_artifact(described, texts):
    if "type" not in described:
        return f"**{described['id']}**"
    text = f"**{described['id']}** · {described['type'] or '?'}"
    if described.get("title"):
        text += f" · {described['title']}"
    status = described.get("status") or texts.get("no_status")
    if described.get("obsolete") and not described.get("status"):
        status = texts.get("obsolete")
    text += f" ({status})"
    if described.get("obsolete") and described.get("replaced-by"):
        text += " — " + texts.get("replaced_by", id=described["replaced-by"])
    if described.get("locations"):
        text += " — " + format_location(described["locations"][0], texts)
    return text


def content_lines(described, indent="  "):
    if not described.get("content"):
        return []
    lines = [indent + CONTENT_FENCE + "markdown"]
    lines += [indent + line if line else "" for line in described["content"].splitlines()]
    lines.append(indent + CONTENT_FENCE)
    return lines


def render_context(result, texts, warnings):
    lines = [f"# {texts.get('context.title', refs=', '.join(result['refs']))}", ""]
    for entry in result["subjects"]:
        artifact = entry["artifact"]
        lines += [f"## {artifact['id']}", ""]
        if entry["replacement-chain"]:
            chain = " → ".join(entry["replacement-chain"])
            current = entry["replacement-chain"][-1]
            key = "context.replaced" if current == artifact["id"] else "context.replaced_none"
            lines += [texts.get(key, id=entry["requested"], chain=chain), ""]
        lines += [f"- {texts.get('context.artifact')}: {format_artifact(artifact, texts)}"]
        lines += content_lines(artifact)
        lines.append("")
        lines += [f"### {texts.get('context.outgoing')}", ""]
        if not entry["outgoing"]:
            lines += [texts.get("context.outgoing_none"), ""]
        by_distance = defaultdict(list)
        for item in entry["outgoing"]:
            by_distance[item["distance"]].append(item)
        several = len(by_distance) > 1
        for distance in sorted(by_distance):
            if several:
                lines += [f"#### {texts.get('distance', n=distance)}", ""]
            for item in by_distance[distance]:
                via = item["relation"]
                if item["from"] != artifact["id"]:
                    via += " " + texts.get("from", id=item["from"])
                where = format_location(item["location"], texts)
                lines.append(f"- {via}{' (' + where + ')' if where else ''}: {format_artifact(item['artifact'], texts)}")
                lines += content_lines(item["artifact"], "  ")
            lines.append("")
        if entry["constraints"]:
            lines += [f"### {texts.get('context.constraints')}", ""]
            for item in entry["constraints"]:
                where = format_location(item["location"], texts)
                lines.append(f"- {item['relation']} ({where}): {format_artifact(item['artifact'], texts)}")
                lines += content_lines(item["artifact"], "  ")
            lines.append("")
        if entry["mentions"]:
            lines += [f"### {texts.get('context.mentions')}", ""]
            for item in entry["mentions"]:
                lines.append(f"- {format_location(item['location'], texts)}: {format_artifact(item['artifact'], texts)}")
            lines.append("")
    render_tail(lines, result, texts, warnings)
    return "\n".join(lines).rstrip() + "\n"


def render_impact(result, texts, warnings):
    lines = [f"# {texts.get('impact.title', refs=', '.join(result['refs']))}", ""]
    for entry in result["subjects"]:
        artifact = entry["artifact"]
        lines += [f"## {artifact['id']}", "", f"- {format_artifact(artifact, texts)}"]
        lines += content_lines(artifact)
        lines.append("")
        if entry.get("obsolete"):
            if entry.get("current"):
                lines += [texts.get("impact.obsolete", id=artifact["id"], current=entry["current"],
                                    chain=" → ".join([artifact["id"]] + entry["replacement-chain"])), ""]
            else:
                lines += [texts.get("impact.obsolete_none", id=artifact["id"]), ""]
        if not entry["levels"]:
            lines += [texts.get("impact.none"), ""]
        by_distance = defaultdict(list)
        for item in entry["levels"]:
            by_distance[item["distance"]].append(item)
        for distance in sorted(by_distance):
            lines += [f"### {texts.get('distance', n=distance)}", ""]
            for item in by_distance[distance]:
                via = item["relation"] + " " + texts.get("to", id=item["to"])
                move = ""
                if item.get("move-to"):
                    move = " — " + texts.get("impact.move_to", id=item["to"], current=item["move-to"])
                lines.append(f"- {via} ({format_location(item['location'], texts)}): {format_artifact(item['artifact'], texts)}{move}")
                lines += content_lines(item["artifact"], "  ")
            lines.append("")
        if entry["mentions"]:
            lines += [f"### {texts.get('impact.mentions')}", ""]
            for item in entry["mentions"]:
                lines.append(f"- {format_location(item['location'], texts)}: {format_artifact(item['artifact'], texts)}")
            lines.append("")
        if entry["consumers"]:
            lines += [f"### {texts.get('impact.consumers')}", ""]
            for group in entry["consumers"]:
                for consumer in group["consumers"]:
                    lines.append("- " + texts.get("impact.consumer", interface=group["interface"],
                                                  uses=", ".join(consumer["uses"]) or texts.get("nothing"),
                                                  **{key: consumer[key] for key in ("component", "name", "system", "file")}))
            lines.append("")
        if not entry["registry"]:
            lines += [texts.get("impact.no_registry", interfaces=", ".join(entry["unknown-interfaces"])), ""]
    render_tail(lines, result, texts, warnings)
    return "\n".join(lines).rstrip() + "\n"


def render_tail(lines, result, texts, warnings):
    if result.get("missing"):
        lines += [f"## {texts.get('missing')}", ""]
        for item in result["missing"]:
            lines.append("- " + texts.get("missing.item", id=item["id"], relation=item["relation"], source=item["source"],
                                          location=format_location(item["location"], texts)))
        lines.append("")
    if result["unresolved"]:
        lines += [texts.get("unresolved", refs=", ".join(result["unresolved"])), ""]
    if warnings:
        lines += [texts.get("warnings.count", n=warnings), ""]


def render_summary(index, texts):
    types, names = defaultdict(int), defaultdict(int)
    for artifact in index.artifacts.values():
        types[artifact.type or texts.get("summary.catalog_only")] += 1
    for relation in index.relations:
        names[relation.name] += 1
    lines = [f"# {texts.get('summary.title')}", "", f"{texts.get('summary.source')}: {index.store.describe()}", "",
             f"## {texts.get('summary.types')}", ""]
    lines += [f"- {name}: {count}" for name, count in sorted(types.items())] or [texts.get("summary.none")]
    lines += ["", f"## {texts.get('summary.relations')}", ""]
    lines += [f"- {name}: {count}" for name, count in sorted(names.items())] or [texts.get("summary.none")]
    missing = index.missing_references()
    lines += ["", texts.get("summary.missing", n=len(missing)), ""]
    for relation in missing:
        lines.append("- " + texts.get("missing.item", id=relation.target, relation=relation.name, source=relation.source,
                                      location=format_location(relation.location.to_dict(), texts)))
    exclusions = store_exclusions(index)
    lines += ["", f"## {texts.get('summary.exclusions')}", "",
              texts.get("summary.patterns", patterns=", ".join(f"`{pattern}`" for pattern in exclusions["patterns"])
                        or texts.get("summary.none")), "",
              texts.get("summary.excluded", n=len(exclusions["excluded"]))]
    if exclusions["excluded"]:
        lines.append("")
    lines += [f"- {path}" for path in exclusions["excluded"][:SUMMARY_EXCLUDED_SHOWN]]
    if len(exclusions["excluded"]) > SUMMARY_EXCLUDED_SHOWN:
        lines.append(texts.get("summary.more", n=len(exclusions["excluded"]) - SUMMARY_EXCLUDED_SHOWN))
    lines += ["", f"## {texts.get('summary.warnings')}", ""]
    lines += ["- " + texts.get(key, **values) for key, values in index.issues] or [texts.get("summary.none")]
    return "\n".join(lines).rstrip() + "\n"


def issue_data(key, values):
    """An issue of the store as JSON: locations become mappings."""
    return {"key": key, **{name: value.to_dict() if hasattr(value, "to_dict") else value for name, value in values.items()}}


def store_exclusions(index):
    """What the store left out; a store without exclusions reports none."""
    exclusions = getattr(index.store, "exclusions", None)
    return exclusions() if exclusions else {"patterns": [], "excluded": []}


def summary_data(index):
    return {
        "source": index.store.describe(),
        "artifacts": {artifact_id: index.describe(artifact_id) for artifact_id in sorted(index.artifacts)},
        "relations": [{"source": relation.source, "target": relation.target, "name": relation.name,
                       "location": relation.location.to_dict()} for relation in index.relations],
        "missing": [{"id": relation.target, "relation": relation.name, "source": relation.source,
                     "location": relation.location.to_dict()} for relation in index.missing_references()],
        "issues": [issue_data(key, values) for key, values in index.issues],
        "exclusions": store_exclusions(index),
    }


def check_scope(index, refs):
    """The artifacts named and what they reference directly; None for the whole project."""
    if not refs:
        return None, []
    scope, unresolved = set(), []
    for ref in refs:
        artifact_ids = index.resolve(ref)
        if not artifact_ids:
            unresolved.append(ref)
        for artifact_id in artifact_ids:
            scope.add(artifact_id)
            scope.update(relation.target for relation in index.outgoing[artifact_id]
                         if relation.name not in (MENTIONS, index.replacement) and relation.target in index.artifacts)
    return scope, unresolved


def render_check(findings, texts, refs, scope, total, unresolved):
    lines = [f"# {texts.get('check.title')}", ""]
    if scope is None:
        lines += [texts.get("check.all", n=total), ""]
    else:
        lines += [texts.get("check.scope", refs=", ".join(refs), n=len(scope)), ""]
    errors = [finding for finding in findings if finding["severity"] == ERROR]
    warnings = [finding for finding in findings if finding["severity"] != ERROR]
    if not findings:
        lines += [texts.get("check.none"), ""]
    for title, group in ((texts.get("check.errors"), errors), (texts.get("check.warnings"), warnings)):
        if not group:
            continue
        lines += [f"## {title} ({len(group)})", ""]
        for finding in group:
            message = texts.get(finding["code"], **finding["values"])
            where = format_location(finding["location"], texts)
            subject = f"**{finding['id']}**: " if finding["id"] else ""
            lines.append(f"- {subject}{message}{' — ' + where if where else ''}")
        lines.append("")
    lines += [texts.get("check.totals", errors=len(errors), warnings=len(warnings)), ""]
    if unresolved:
        lines += [texts.get("unresolved", refs=", ".join(unresolved)), ""]
    return "\n".join(lines).rstrip() + "\n"


def find_config(root, given):
    if given:
        return Path(given)
    if os.environ.get(CONFIG_ENV_VAR):
        return Path(os.environ[CONFIG_ENV_VAR])
    candidate = Path(root) / CONFIG_FILENAME
    return candidate if candidate.is_file() else None


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Artifact index: context and impact queries over the artifacts of a project.")
    parser.add_argument("--root", default=".", help="project root (default: the current folder)")
    parser.add_argument("--config", help=f"configuration file (default: {CONFIG_FILENAME} at the root)")
    parser.add_argument("--lang", choices=LANGUAGES, help="language of the generated text")
    commands = parser.add_subparsers(dest="command", required=True)
    context = commands.add_parser("context", help="what an element needs to work on it")
    context.add_argument("refs", nargs="+", metavar="ID|PATH")
    context.add_argument("--depth", type=int, default=1, help="steps of outgoing relations (default 1)")
    impact = commands.add_parser("impact", help="what must be reviewed if an element changes")
    impact.add_argument("refs", nargs="+", metavar="ID|PATH")
    impact.add_argument("--depth", type=int, help="limit the distance (default: no limit)")
    for command in (context, impact):
        command.add_argument("--content", action="store_true", help="include the text of each artifact reached")
        command.add_argument("--json", action="store_true", help="JSON output for other tools")
    check = commands.add_parser("check", help="validate the artifacts of the project, or the ones named and what they reference")
    check.add_argument("refs", nargs="*", metavar="ID|PATH")
    check.add_argument("--json", action="store_true", help="JSON output for other tools")
    summary = commands.add_parser("summary", help="what the index read, with its warnings")
    summary.add_argument("--json", action="store_true", help="JSON output for other tools")
    args = parser.parse_args(argv)

    language = args.lang or os.environ.get(LANG_ENV_VAR) or DEFAULT_LANGUAGE
    texts = Texts(language if language in LANGUAGES else DEFAULT_LANGUAGE)
    config_path = find_config(args.root, args.config)
    if config_path is None:
        print(texts.get("error.no_config", file=CONFIG_FILENAME, env=CONFIG_ENV_VAR), file=sys.stderr)
        return 2
    try:
        config = load_config(config_path)
    except ConfigError as error:
        print(error, file=sys.stderr)
        return 2
    index = Index(FileStore(args.root, config), config)

    if args.command == "check":
        scope, unresolved = check_scope(index, args.refs)
        findings = Checker(index, config).run(texts, scope)
        if args.json:
            print(json.dumps({"query": "check", "refs": args.refs, "scope": sorted(scope) if scope is not None else None,
                              "findings": findings, "unresolved": unresolved}, ensure_ascii=False, indent=2))
        else:
            print(render_check(findings, texts, args.refs, scope, len(index.artifacts), unresolved), end="")
        return 1 if any(finding["severity"] == ERROR for finding in findings) else 0
    if args.command == "summary":
        print(json.dumps(summary_data(index), ensure_ascii=False, indent=2) if args.json else render_summary(index, texts))
        return 0
    if args.command == "context":
        result = index.context(args.refs, depth=max(args.depth, 1), content=args.content)
        renderer = render_context
    else:
        result = index.impact(args.refs, depth=args.depth if args.depth is None else max(args.depth, 1), content=args.content)
        renderer = render_impact
    if args.json:
        result["warnings"] = [issue_data(key, values) for key, values in index.issues]
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(renderer(result, texts, len(index.issues)), end="")
    return 1 if result["unresolved"] and not result["subjects"] else 0


if __name__ == "__main__":
    sys.exit(main())
