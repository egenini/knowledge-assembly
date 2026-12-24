#!/usr/bin/env python3
"""Consumer registry of Knowledge Assembly (artifacts/ConsumerRegistry.md).

This script holds the rules of the registry: it validates that every required
interface points to a component of the registry and to an identifier that
exists in the producer, and answers who consumes an interface, the question an
impact analysis asks. The rules work on plain dicts; a store reads them from a
support. The file store (file_store.py) reads components/ and the local clones
of the producer repositories. Another support gets its own store with the same
methods; the rules do not change.

Interfaces:
  RC-NN    a RecursoCompartido; "uses" are the names of its resources.
  API-NN   an API whose specification declares x-artifact-id: API-NN; "uses"
           are operationIds, AsyncAPI 3 operations, gRPC rpc names or
           operations of a WSDL 1.1 portType.

A used part that the producer marked obsolete is a warning, with since when,
its retirement date and its replacement (Knowledge Assembly, section 6,
Obsolescence of a part): deprecated: true with x-deprecated-since,
x-retirement-date and x-replaced-by in OpenAPI and AsyncAPI; option
deprecated = true in the rpc of a .proto file, with the same data in // comments;
deprecated, deprecated-since, retirement-date and replaced-by in a resource of a
RecursoCompartido. replaced-by: none states that there is no replacement.
  other    packages (group:name@version), which are not checked.

Requires Python 3.8 or later; only the standard library is used.

Usage (from the root of the registry repository):
    python consumer_registry.py check [--repos-root DIR] [--lang en|es]
    python consumer_registry.py consumers CMP-NN INTERFACE [--uses NAME] [--lang en|es]
"""

import argparse
import re
import sys
from datetime import date
from pathlib import Path

from file_store import FOUND, UNAVAILABLE, FileStore

COMPONENT_ID = re.compile(r"^CMP-\d+$")
SHARED_RESOURCE_ID = re.compile(r"^RC-\d+$")
API_ID = re.compile(r"^API-\d+$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ORIGINS = {"registered", "model", "manifest"}

TEXTS = {
    "en": {
        "no_components": "There is no {folder}/ folder here: run the script from the root of the registry.",
        "no_front_matter": "{file}: has no YAML front matter.",
        "bad_id": "{file}: id '{id}' is not a component identifier (CMP-NN).",
        "file_name": "{file}: the file name does not start with its id {id}.",
        "duplicate": "{file}: id {id} is also used by {other}.",
        "missing_field": "{file}: field '{field}' is missing.",
        "entry_field": "{file}: requires[{index}] has no '{field}'.",
        "unknown_producer": "{file}: requires[{index}] names producer {producer}, which is not in the registry.",
        "self_producer": "{file}: requires[{index}] names the component itself as producer.",
        "bad_origin": "{file}: requires[{index}] has origin '{origin}'; valid values: registered, model, manifest.",
        "bad_date": "{file}: requires[{index}] has date '{date}'; expected YYYY-MM-DD.",
        "no_repository": "{file}: requires[{index}]: the repository of {producer} is not available locally ({repository}); {interface} was not checked.",
        "unknown_interface": "{file}: requires[{index}]: {interface} does not exist in the repository of {producer}.",
        "unknown_use": "{file}: requires[{index}]: '{use}' is not part of {interface} of {producer}.",
        "package": "{file}: requires[{index}]: {interface} is a package; it is not checked locally.",
        "obsolete_use": "{file}: requires[{index}]: '{use}' of {interface} of {producer} is obsolete {since}; {retirement}; {replacement}.",
        "obsolete_unlisted": "{file}: requires[{index}]: {interface} of {producer} has obsolete parts ({parts}) and the entry does not list what it uses; check whether it uses them.",
        "obs.since": "since {date}",
        "obs.no_since": "without a date",
        "obs.retires": "it can be used until {date}",
        "obs.retired": "its retirement date {date} has passed",
        "obs.no_retirement": "no retirement date",
        "obs.replaced_by": "replacement: {replacement}",
        "obs.no_replacement": "it has no replacement",
        "obs.replacement_missing": "the producer names no replacement",
        "summary": "{components} components, {links} required interfaces, {errors} errors, {warnings} warnings.",
        "consumers.none": "Nobody in the registry consumes {interface} of {producer}.",
        "consumers.title": "Consumers of {interface} of {producer}:",
        "consumers.uses": "uses",
        "consumers.all": "does not list what it uses",
        "error": "ERROR",
        "warning": "WARNING",
    },
    "es": {
        "no_components": "No hay una carpeta {folder}/ aquí: ejecutá el script desde la raíz del registro.",
        "no_front_matter": "{file}: no tiene encabezado YAML.",
        "bad_id": "{file}: el id '{id}' no es un identificador de componente (CMP-NN).",
        "file_name": "{file}: el nombre del archivo no empieza con su id {id}.",
        "duplicate": "{file}: el id {id} también lo usa {other}.",
        "missing_field": "{file}: falta el campo '{field}'.",
        "entry_field": "{file}: requires[{index}] no tiene '{field}'.",
        "unknown_producer": "{file}: requires[{index}] nombra al productor {producer}, que no está en el registro.",
        "self_producer": "{file}: requires[{index}] nombra al propio componente como productor.",
        "bad_origin": "{file}: requires[{index}] tiene origin '{origin}'; valores válidos: registered, model, manifest.",
        "bad_date": "{file}: requires[{index}] tiene date '{date}'; se espera AAAA-MM-DD.",
        "no_repository": "{file}: requires[{index}]: el repositorio de {producer} no está disponible localmente ({repository}); no se verificó {interface}.",
        "unknown_interface": "{file}: requires[{index}]: {interface} no existe en el repositorio de {producer}.",
        "unknown_use": "{file}: requires[{index}]: '{use}' no forma parte de {interface} de {producer}.",
        "package": "{file}: requires[{index}]: {interface} es un paquete; no se verifica localmente.",
        "obsolete_use": "{file}: requires[{index}]: '{use}' de {interface} de {producer} es obsoleto {since}; {retirement}; {replacement}.",
        "obsolete_unlisted": "{file}: requires[{index}]: {interface} de {producer} tiene partes obsoletas ({parts}) y la entrada no lista lo que usa; revisá si las usa.",
        "obs.since": "desde {date}",
        "obs.no_since": "sin fecha",
        "obs.retires": "puede usarse hasta {date}",
        "obs.retired": "ya se cumplió su fecha de retiro {date}",
        "obs.no_retirement": "sin fecha de retiro",
        "obs.replaced_by": "reemplazo: {replacement}",
        "obs.no_replacement": "no tiene reemplazo",
        "obs.replacement_missing": "el productor no nombra un reemplazo",
        "summary": "{components} componentes, {links} interfaces requeridas, {errors} errores, {warnings} advertencias.",
        "consumers.none": "Nadie en el registro consume {interface} de {producer}.",
        "consumers.title": "Consumidores de {interface} de {producer}:",
        "consumers.uses": "usa",
        "consumers.all": "no indica qué usa",
        "error": "ERROR",
        "warning": "ADVERTENCIA",
    },
}


class Report:
    def __init__(self, texts):
        self.texts, self.errors, self.warnings = texts, [], []

    def error(self, key, **values):
        self.errors.append(self.texts[key].format(**values))

    def warning(self, key, **values):
        self.warnings.append(self.texts[key].format(**values))


def index_components(items, report):
    """Components by id; reports invalid, duplicate and incomplete components."""
    components = {}
    for data in items:
        component_id, ref = data["id"], data["ref"]
        if not COMPONENT_ID.match(component_id):
            report.error("bad_id", file=ref, id=component_id)
            continue
        if component_id in components:
            report.error("duplicate", file=ref, id=component_id, other=components[component_id]["ref"])
            continue
        for field in ("name", "repository"):
            if not data.get(field):
                report.error("missing_field", file=ref, field=field)
        components[component_id] = data
    return components


def interface_kind(interface):
    if SHARED_RESOURCE_ID.match(interface):
        return "shared-resource"
    if API_ID.match(interface):
        return "api"
    return "package"


def check(components, store, report):
    for component_id, data in components.items():
        ref = data["ref"]
        for index, entry in enumerate(data["requires"]):
            for field in ("producer", "interface", "origin", "date"):
                if not entry.get(field):
                    report.error("entry_field", file=ref, index=index, field=field)
            producer, interface = entry.get("producer", ""), entry.get("interface", "")
            if entry.get("origin") and entry["origin"] not in ORIGINS:
                report.error("bad_origin", file=ref, index=index, origin=entry["origin"])
            if entry.get("date") and not DATE.match(str(entry["date"])):
                report.error("bad_date", file=ref, index=index, date=entry["date"])
            if not producer or not interface:
                continue
            if producer == component_id:
                report.error("self_producer", file=ref, index=index)
                continue
            if producer not in components:
                report.error("unknown_producer", file=ref, index=index, producer=producer)
                continue
            kind = interface_kind(interface)
            if kind == "package":
                report.warning("package", file=ref, index=index, interface=interface)
                continue
            result, names = store.interface_parts(components[producer], interface, kind)
            if result == UNAVAILABLE:
                report.warning("no_repository", file=ref, index=index, producer=producer,
                               repository=components[producer].get("repository", ""), interface=interface)
                continue
            if result != FOUND:
                report.error("unknown_interface", file=ref, index=index, interface=interface, producer=producer)
                continue
            for use in entry["uses"]:
                if use not in names:
                    report.error("unknown_use", file=ref, index=index, use=use, interface=interface, producer=producer)
                elif names[use]:
                    report.warning("obsolete_use", file=ref, index=index, use=use, interface=interface, producer=producer,
                                   **describe_obsolescence(names[use], report.texts))
            obsolete = sorted(name for name, data in names.items() if data)
            if not entry["uses"] and obsolete:
                report.warning("obsolete_unlisted", file=ref, index=index, interface=interface, producer=producer,
                               parts=", ".join(obsolete))


def describe_obsolescence(data, texts, today=None):
    """The since, retirement and replacement phrases of an obsolete part."""
    today = today or date.today().isoformat()
    since = texts["obs.since"].format(date=data["since"]) if data["since"] else texts["obs.no_since"]
    if not data["retirement"]:
        retirement = texts["obs.no_retirement"]
    elif data["retirement"] < today:
        retirement = texts["obs.retired"].format(date=data["retirement"])
    else:
        retirement = texts["obs.retires"].format(date=data["retirement"])
    if data["replacement"].lower() == "none":
        replacement = texts["obs.no_replacement"]
    elif data["replacement"]:
        replacement = texts["obs.replaced_by"].format(replacement=data["replacement"])
    else:
        replacement = texts["obs.replacement_missing"]
    return {"since": since, "retirement": retirement, "replacement": replacement}


def consumers_of(components, producer, interface, use):
    found = []
    for component_id, data in components.items():
        for entry in data["requires"]:
            if entry.get("producer") != producer or entry.get("interface") != interface:
                continue
            uses = entry["uses"]
            if use and uses and use not in uses:
                continue
            found.append((component_id, data.get("name", ""), uses))
    return found


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Validate and query the consumer registry.")
    parser.add_argument("--lang", choices=sorted(TEXTS), default="en")
    commands = parser.add_subparsers(dest="command", required=True)
    check_parser = commands.add_parser("check", help="validate every reference of the registry")
    check_parser.add_argument("--repos-root", help="folder with the local clones of the producer repositories")
    query = commands.add_parser("consumers", help="list who consumes an interface")
    query.add_argument("producer", help="component that provides the interface (CMP-NN)")
    query.add_argument("interface", help="identifier of the interface in the producer (RC-NN, API-NN or package)")
    query.add_argument("--uses", help="only consumers that use this resource or operation")
    args = parser.parse_args()
    texts = TEXTS[args.lang]

    store = FileStore(Path.cwd(), getattr(args, "repos_root", None))
    if not store.available():
        print(texts["no_components"].format(folder=store.describe().rstrip("/")), file=sys.stderr)
        return 2
    report = Report(texts)
    items, store_issues = store.load_components()
    for key, values in store_issues:
        report.error(key, **values)
    components = index_components(items, report)

    if args.command == "consumers":
        found = consumers_of(components, args.producer, args.interface, args.uses)
        if not found:
            print(texts["consumers.none"].format(interface=args.interface, producer=args.producer))
            return 0
        print(texts["consumers.title"].format(interface=args.interface, producer=args.producer))
        for component_id, name, uses in found:
            detail = f"{texts['consumers.uses']}: {', '.join(uses)}" if uses else texts["consumers.all"]
            print(f"- {component_id} {name} ({detail})")
        return 0

    check(components, store, report)
    for message in report.errors:
        print(f"{texts['error']}: {message}")
    for message in report.warnings:
        print(f"{texts['warning']}: {message}")
    links = sum(len(data["requires"]) for data in components.values())
    print(texts["summary"].format(components=len(components), links=links,
                                  errors=len(report.errors), warnings=len(report.warnings)))
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
