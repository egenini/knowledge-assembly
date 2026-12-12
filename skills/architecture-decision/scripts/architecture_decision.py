#!/usr/bin/env python3
"""Architecture decisions (DecisiónArquitectura): create, list and check them.

The rules (numbering, statuses, references between decisions, required
sections) live here; file_store.py reads and writes the files. Another support
gets its own store with the same methods.

Requires Python 3.8 or later; only the standard library is used.

Usage, from the project root:
    python architecture_decision.py [--lang en|es] [--folder DIR] new "Title" [--replaces DA-NN] [--related DA-NN,DA-NN]
    python architecture_decision.py [--lang en|es] [--folder DIR] list [--status accepted]
    python architecture_decision.py [--lang en|es] [--folder DIR] check
"""

import argparse
import datetime
import sys

from decision_model import ID_PATTERN, REQUIRED_SECTIONS, SECTIONS, STATUSES
from file_store import DEFAULT_FOLDER, FileStore

LANGUAGES = ("en", "es")

TEXTS = {
    "en": {
        "new.written": "Decision written: {path} (status proposed)",
        "list.header": "| Id | Status | Title | Replaces | Replaced by |",
        "list.none": "There are no decisions in {where}.",
        "check.ok": "{count} decisions, {errors} errors, {warnings} warnings.",
        "issue.no_id": "{name}: has no front matter with an id.",
        "issue.bad_id": "{ref}: the id '{id}' does not have the form DA-NN.",
        "issue.duplicate": "{id}: the id appears in {refs}.",
        "issue.file_name": "{ref}: the file name does not start with its id {id}.",
        "issue.status": "{id}: the status '{status}' is not one of {statuses}.",
        "issue.unknown_ref": "{id}: {field} references {ref}, which does not exist.",
        "issue.superseded_without_ref": "{id}: is superseded but has no replaced-by.",
        "issue.replaced_by_not_superseded": "{id}: has replaced-by {ref} but its status is '{status}', not superseded.",
        "issue.not_reciprocal": "{id}: replaced-by {ref}, but {ref} does not list {id} in replaces.",
        "issue.replaced_still_in_force": "{id}: is accepted and replaces {ref}, which is still '{status}'; set it to superseded with replaced-by {id}.",
        "issue.empty_section": "{id}: the section {section} is empty.",
        "issue.no_title": "{id}: has no title.",
    },
    "es": {
        "new.written": "Decisión escrita: {path} (estado proposed)",
        "list.header": "| Id | Estado | Título | Reemplaza a | Reemplazada por |",
        "list.none": "No hay decisiones en {where}.",
        "check.ok": "{count} decisiones, {errors} errores, {warnings} avisos.",
        "issue.no_id": "{name}: no tiene encabezado con id.",
        "issue.bad_id": "{ref}: el id '{id}' no tiene la forma DA-NN.",
        "issue.duplicate": "{id}: el id aparece en {refs}.",
        "issue.file_name": "{ref}: el nombre del archivo no empieza con su id {id}.",
        "issue.status": "{id}: el estado '{status}' no es uno de {statuses}.",
        "issue.unknown_ref": "{id}: {field} referencia a {ref}, que no existe.",
        "issue.superseded_without_ref": "{id}: está reemplazada pero no tiene replaced-by.",
        "issue.replaced_by_not_superseded": "{id}: tiene replaced-by {ref} pero su estado es '{status}', no superseded.",
        "issue.not_reciprocal": "{id}: replaced-by {ref}, pero {ref} no lista a {id} en replaces.",
        "issue.replaced_still_in_force": "{id}: está aceptada y reemplaza a {ref}, que sigue '{status}'; pasala a superseded con replaced-by {id}.",
        "issue.empty_section": "{id}: la sección {section} está vacía.",
        "issue.no_title": "{id}: no tiene título.",
    },
}


class Texts:
    def __init__(self, language):
        self.language = language

    def get(self, key, **values):
        return TEXTS[self.language][key].format(**values)

    def heading(self, section):
        return SECTIONS[section][self.language]


def detect_language(store, requested):
    if requested:
        return requested
    return store.detect_language(LANGUAGES) or "en"


def next_id(decisions):
    numbers = [decision.number for decision in decisions]
    return f"DA-{(max(numbers) if numbers else 0) + 1:02d}"


def check(decisions, load_issues, texts):
    """Return (errors, warnings) as lists of messages."""
    errors = [texts.get(key, **values) for key, values in load_issues]
    warnings = []
    by_id = {}
    for decision in decisions:
        by_id.setdefault(decision.id, []).append(decision)
    for decision_id, same in by_id.items():
        if len(same) > 1:
            errors.append(texts.get("issue.duplicate", id=decision_id, refs=", ".join(item.ref for item in same)))
    for decision in decisions:
        if not ID_PATTERN.match(decision.id):
            errors.append(texts.get("issue.bad_id", ref=decision.ref, id=decision.id))
        if decision.ref and not decision.ref.startswith(decision.id + "-") and decision.ref != decision.id + ".md":
            errors.append(texts.get("issue.file_name", ref=decision.ref, id=decision.id))
        if decision.status not in STATUSES:
            errors.append(texts.get("issue.status", id=decision.id, status=decision.status, statuses=", ".join(STATUSES)))
        if not decision.title:
            errors.append(texts.get("issue.no_title", id=decision.id))
        references = [("replaces", ref) for ref in decision.replaces] + [("related", ref) for ref in decision.related]
        if decision.replaced_by:
            references.append(("replaced-by", decision.replaced_by))
        for field_name, ref in references:
            if ref not in by_id:
                errors.append(texts.get("issue.unknown_ref", id=decision.id, field=field_name, ref=ref))
        if decision.status == "superseded" and not decision.replaced_by:
            errors.append(texts.get("issue.superseded_without_ref", id=decision.id))
        if decision.replaced_by and decision.status != "superseded":
            errors.append(texts.get("issue.replaced_by_not_superseded", id=decision.id, ref=decision.replaced_by, status=decision.status))
        if decision.replaced_by in by_id and decision.id not in by_id[decision.replaced_by][0].replaces:
            warnings.append(texts.get("issue.not_reciprocal", id=decision.id, ref=decision.replaced_by))
        if decision.status == "accepted":
            for ref in decision.replaces:
                if ref in by_id and by_id[ref][0].status != "superseded":
                    warnings.append(texts.get("issue.replaced_still_in_force", id=decision.id, ref=ref, status=by_id[ref][0].status))
        for section in REQUIRED_SECTIONS:
            if not decision.section(section):
                warnings.append(texts.get("issue.empty_section", id=decision.id, section=texts.heading(section)))
    return errors, warnings


def render_list(decisions, status, texts, where):
    selected = [decision for decision in sorted(decisions, key=lambda item: item.number) if not status or decision.status == status]
    if not selected:
        return texts.get("list.none", where=where)
    lines = [texts.get("list.header"), "|---|---|---|---|---|"]
    for decision in selected:
        lines.append(f"| {decision.id} | {decision.status} | {decision.title} | {', '.join(decision.replaces) or '—'} | {decision.replaced_by or '—'} |")
    return "\n".join(lines)


def split_ids(value):
    return [item.strip() for item in (value or "").split(",") if item.strip()]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Create, list and check architecture decisions.")
    parser.add_argument("--lang", choices=LANGUAGES, help="language of headings and messages (default: detected)")
    parser.add_argument("--folder", default=DEFAULT_FOLDER, help=f"decisions folder (default: {DEFAULT_FOLDER})")
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new", help="create a proposed decision with the next id")
    new.add_argument("title")
    new.add_argument("--replaces", default="", help="ids of the decisions it replaces, comma separated")
    new.add_argument("--related", default="", help="ids of related decisions, comma separated")
    listing = commands.add_parser("list", help="list the decisions")
    listing.add_argument("--status", choices=STATUSES)
    commands.add_parser("check", help="validate the decisions")
    args = parser.parse_args()

    store = FileStore(args.folder)
    texts = Texts(detect_language(store, args.lang))
    decisions, load_issues = store.load()

    if args.command == "new":
        decision_id = next_id(decisions)
        today = datetime.date.today().isoformat()
        path = store.create(decision_id, args.title, split_ids(args.replaces), split_ids(args.related), today, texts)
        print(texts.get("new.written", path=path))
        return 0
    if args.command == "list":
        print(render_list(decisions, args.status, texts, store.describe()))
        return 0
    errors, warnings = check(decisions, load_issues, texts)
    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARNING: {message}")
    print(texts.get("check.ok", count=len(decisions), errors=len(errors), warnings=len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
