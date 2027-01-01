#!/usr/bin/env python3
"""Question map for the question-map skill.

This script holds the rules of the question map: it validates the relations
between questions, renders the derived map and assembles the minimal context
needed to resume a question. The rules work on Question objects
(question_model.py); a store reads and writes them in a support. The file
store (file_store.py) keeps each question as a Markdown file with a YAML front
matter header in a folder (questions/ by default) and the map as MAP.md.
Another support gets its own store with the same methods; the rules do not
change. Requires Python 3.8 or later; only the standard library is used.

Generated text is available in English and Spanish. The language is taken from
--lang; when it is not given, it is detected from the existing questions,
then from the QUESTION_MAP_LANG environment variable, and defaults to English.

Projects nest: the store tells which project contains the current one and
which projects it contains. Inside a project a question is referenced by its id
(C-003); a question of another project, by the project path and its id
(product/C-003). A question depends only on questions of its project or of the
projects that contain it.

Commands:
    new "question" [--arises-from C-001] [--depends-on C-002,product/C-003] [--role ROLE]
    overview [--role ROLE]
    find WORDS [--path FOLDER]
    context C-001
    map
    check [--all]
    project [--key KEY]
"""

import argparse
import datetime
import os
import re
import sys
import unicodedata

from file_store import FileStore
from question_model import (DECISION_LINES, DECISION_REQUIRED, EFFECT_LINES, ID_PATTERN, PROJECT_KEY_PATTERN, SECTIONS, qualify,
                            split_ref)

DEFAULT_FOLDER = "questions"
LANG_ENV_VAR = "QUESTION_MAP_LANG"
LANGUAGES = ("en", "es")
DEFAULT_LANGUAGE = "en"
CODE_FENCE = "\x60" * 3
MAX_LABEL_LENGTH = 60
ACTIVE_STATUSES = ("open", "waiting", "proposed")

STATUSES = ("open", "waiting", "proposed", "decided", "discarded")
CLOSED_STATUSES = {"decided", "discarded"}
STATUS_ICONS = {"open": "●", "waiting": "⏸", "proposed": "?", "decided": "✔", "discarded": "✖"}
MERMAID_STYLES = {
    "open": "fill:#ffffff,stroke:#1f6feb,stroke-width:2px",
    "waiting": "fill:#fff8e5,stroke:#d29922,stroke-dasharray:4 3",
    "proposed": "fill:#f5f0ff,stroke:#8250df",
    "decided": "fill:#e6f7ea,stroke:#1a7f37",
    "discarded": "fill:#f2f2f2,stroke:#999999,color:#777777",
}

TEXTS = {
    "en": {
        "status.open": "open",
        "status.waiting": "waiting",
        "status.proposed": "proposed",
        "status.decided": "decided",
        "status.discarded": "discarded",
        "issue.no_id": "{name}: has no header with an id; ignored.",
        "issue.duplicate_id": "{id}: duplicate id in {first} and {second}.",
        "issue.bad_id": "{id}: the id does not follow the C-NNN format.",
        "issue.unknown_status": "{id}: unknown status '{status}'.",
        "issue.unknown_origin": "{id}: arises from {ref}, which does not exist.",
        "issue.self_dependency": "{id}: depends on itself.",
        "issue.unknown_dependency": "{id}: depends on {ref}, which does not exist.",
        "issue.waiting_without_dependencies": "{id}: is waiting with no declared dependencies; its current state must name by its id what it waits for (a task, an artifact).",
        "issue.pending_is_decision": "{id}: the pending item \"{item}\" asks for a decision; it is a question: open it with new --arises-from {id} and remove it from Pending.",
        "issue.missing_decision": "{id}: is {status} and has no Decision block.",
        "issue.decision_incomplete": "{id}: its decision does not say {missing}.",
        "issue.empty_current_state": "{id}: is {status} and its current state is empty.",
        "issue.effect_overdue": "{id}: the review of its expected effect was due on {date} and it has no result.",
        "issue.effect_incomplete": "{id}: its expected effect does not say {missing}.",
        "issue.cycle": "Circular dependency: {cycle}.",
        "issue.replaces_unknown": "{id}: replaces {ref}, which does not exist.",
        "issue.replaces_self": "{id}: replaces itself.",
        "issue.replaces_outside": "{id}: replaces {ref}, which is neither in this project, nor in one that contains it, nor in one it contains; that replacement belongs to a project that contains both.",
        "issue.replaces_cycle": "Circular replacement: {cycle}.",
        "issue.replaces_unreadable": "{id}: the line \"{item}\" of Replaces does not start with the id of a question.",
        "issue.replaces_without_part": "{id}: does not say what it replaces of {ref}.",
        "replaces.decided": "Replaced by: {question} ({ref}). What it replaces: {part}.",
        "replaces.review": "Under review in: {question} ({ref}, {status}). What it may replace: {part}. It stays in force meanwhile.",
        "replaces.new_decision": "New decision: {decision}",
        "replaces.no_part": "not stated",
        "context.replacements": "Changes to its decision",
        "map.replacements": "Decisions replaced or under review",
        "issue.dependency_outside": "{id}: depends on {ref}, which is neither in this project nor in a project that contains it; that question belongs to a project that contains both.",
        "issue.undeclared_key": "The project {path} has no declared key; it uses the name of its folder. Declare it with: project --key KEY.",
        "issue.bad_key": "The project key '{key}' must use lowercase letters, digits and hyphens only.",
        "issue.duplicate_key": "Two projects contained in {path} use the key '{key}'.",
        "project.title": "Project {path}",
        "project.key": "Key",
        "project.undeclared": "not declared; the name of the folder is used",
        "project.parent": "Contained in",
        "project.children": "Contains",
        "project.none": "none",
        "project.skip": "Not searched for contained projects",
        "project.skip_dot": "folders that start with a dot",
        "project.skip_except": "except",
        "project.key_set": "Project key declared",
        "map.title": "Question map",
        "map.note": "Derived support: generated by question_map.py from the files in this folder. Regenerate it; do not edit it by hand.",
        "map.empty": "There are no questions.",
        "map.depends_edge": "waits",
        "map.legend": "Solid arrow: from the originating question to the question that arises from it. Dotted arrow: waits for the decision of.",
        "map.questions": "Questions",
        "map.header": "| Question | Text | Status | Role | Arises from | Waits for |",
        "map.ready": "Ready to resume",
        "map.ready_item": "{id}: the questions it depends on are closed.",
        "map.proposed": "Decisions to accept",
        "map.warnings": "Errors and warnings",
        "severity.error": "Error",
        "severity.warning": "Warning",
        "context.title": "Context to resume {id}",
        "context.question": "Question",
        "context.path": "Path from the root",
        "context.dependencies": "Questions it depends on",
        "context.missing": "does not exist.",
        "context.children": "Questions that arise from this one",
        "context.dependents": "Questions waiting for its decision",
        "context.decision": "Decision",
        "context.current_state": "Current state",
        "context.project": "Project: {path}.",
        "context.ancestor_decisions": "Decisions of the projects that contain this one",
        "find.title": "Decisions about {what}",
        "find.path": "the folder {path}",
        "find.none": "No decision found. A decision may use other words: try fewer words or a synonym.",
        "find.without_path": "{count} more decisions do not say which folders they apply to; search them by words.",
        "overview.title": "Where we left off",
        "overview.ancestor_decisions": "Decisions of the projects that contain this one",
        "overview.children": "Contained projects",
        "overview.child": "{path}: {active} active, {proposed} to accept, last activity {date}.",
        "overview.child_nested": "{path}: {active} active, {proposed} to accept, last activity {date}; contains {count} more projects.",
        "overview.empty": "There are no active questions.",
        "overview.last": "Last worked on",
        "overview.ready": "Ready to resume: their dependencies are closed",
        "overview.proposed": "Decisions waiting for acceptance",
        "overview.others": "Other active questions, most recent first",
        "overview.activity": "last activity",
        "overview.role": "role",
        "overview.filtered": "Only questions of the role {role}.",
        "overview.waits_for": "Waits for",
        "overview.closed_pending": "Pending tasks of closed questions",
        "overview.pending": "Pending",
        "overview.effects": "Effects to check",
        "overview.effect_entry": "review: {review}; expected: {expected}",
        "new.opened": "Question opened",
        "new.opened_from": "Question opened from {ref}",
    },
    "es": {
        "status.open": "abierta",
        "status.waiting": "en espera",
        "status.proposed": "propuesta",
        "status.decided": "decidida",
        "status.discarded": "descartada",
        "issue.no_id": "{name}: no tiene encabezado con id; se ignora.",
        "issue.duplicate_id": "{id}: identificador repetido en {first} y {second}.",
        "issue.bad_id": "{id}: el identificador no sigue el formato C-NNN.",
        "issue.unknown_status": "{id}: estado desconocido '{status}'.",
        "issue.unknown_origin": "{id}: surge de {ref}, que no existe.",
        "issue.self_dependency": "{id}: depende de sí misma.",
        "issue.unknown_dependency": "{id}: depende de {ref}, que no existe.",
        "issue.waiting_without_dependencies": "{id}: está en espera sin dependencias declaradas; el estado actual debe nombrar por su id lo que espera (una tarea, un artefacto).",
        "issue.pending_is_decision": "{id}: el pendiente \"{item}\" pide una decisión; es una cuestión: abrirla con new --arises-from {id} y quitarla de Pendientes.",
        "issue.missing_decision": "{id}: está {status} y no tiene bloque Decisión.",
        "issue.decision_incomplete": "{id}: su decisión no dice {missing}.",
        "issue.empty_current_state": "{id}: está {status} y su estado actual está vacío.",
        "issue.effect_overdue": "{id}: la revisión de su efecto esperado vencía el {date} y no tiene resultado.",
        "issue.effect_incomplete": "{id}: su efecto esperado no dice {missing}.",
        "issue.cycle": "Dependencia circular: {cycle}.",
        "issue.replaces_unknown": "{id}: reemplaza a {ref}, que no existe.",
        "issue.replaces_self": "{id}: se reemplaza a sí misma.",
        "issue.replaces_outside": "{id}: reemplaza a {ref}, que no está en este proyecto, ni en uno que lo contenga, ni en uno que este contenga; ese reemplazo pertenece a un proyecto que contenga a ambos.",
        "issue.replaces_cycle": "Reemplazo circular: {cycle}.",
        "issue.replaces_unreadable": "{id}: la línea \"{item}\" de Reemplaza no empieza con el id de una cuestión.",
        "issue.replaces_without_part": "{id}: no dice qué reemplaza de {ref}.",
        "replaces.decided": "Reemplazada por: {question} ({ref}). Qué reemplaza: {part}.",
        "replaces.review": "En revisión en: {question} ({ref}, {status}). Qué puede reemplazar: {part}. Mientras tanto sigue vigente.",
        "replaces.new_decision": "Decisión nueva: {decision}",
        "replaces.no_part": "no lo dice",
        "context.replacements": "Cambios a su decisión",
        "map.replacements": "Decisiones reemplazadas o en revisión",
        "issue.dependency_outside": "{id}: depende de {ref}, que no está en este proyecto ni en uno que lo contenga; esa cuestión pertenece a un proyecto que contenga a ambos.",
        "issue.undeclared_key": "El proyecto {path} no tiene clave declarada; usa el nombre de su carpeta. Se declara con: project --key CLAVE.",
        "issue.bad_key": "La clave de proyecto '{key}' usa solo minúsculas, dígitos y guiones.",
        "issue.duplicate_key": "Dos proyectos contenidos en {path} usan la clave '{key}'.",
        "project.title": "Proyecto {path}",
        "project.key": "Clave",
        "project.undeclared": "sin declarar; se usa el nombre de la carpeta",
        "project.parent": "Contenido en",
        "project.children": "Contiene",
        "project.none": "ninguno",
        "project.skip": "No se buscan proyectos contenidos en",
        "project.skip_dot": "carpetas que empiezan con punto",
        "project.skip_except": "salvo",
        "project.key_set": "Clave de proyecto declarada",
        "map.title": "Mapa de cuestiones",
        "map.note": "Soporte derivado: lo genera question_map.py a partir de los archivos de esta carpeta. Se regenera; no se edita a mano.",
        "map.empty": "No hay cuestiones.",
        "map.depends_edge": "espera",
        "map.legend": "Flecha continua: de la cuestión de origen a la que surge de ella. Flecha punteada: espera la decisión de.",
        "map.questions": "Cuestiones",
        "map.header": "| Cuestión | Pregunta | Estado | Rol | Surge de | Espera a |",
        "map.ready": "Para retomar",
        "map.ready_item": "{id}: las cuestiones de las que depende ya están cerradas.",
        "map.proposed": "Decisiones por aceptar",
        "map.warnings": "Errores y avisos",
        "severity.error": "Error",
        "severity.warning": "Aviso",
        "context.title": "Contexto para retomar {id}",
        "context.question": "Cuestión",
        "context.path": "Camino desde la raíz",
        "context.dependencies": "Cuestiones de las que depende",
        "context.missing": "no existe.",
        "context.children": "Cuestiones que surgen de esta",
        "context.dependents": "Cuestiones que esperan su decisión",
        "context.decision": "Decisión",
        "context.current_state": "Estado actual",
        "context.project": "Proyecto: {path}.",
        "context.ancestor_decisions": "Decisiones de los proyectos que contienen a este",
        "find.title": "Decisiones sobre {what}",
        "find.path": "la carpeta {path}",
        "find.none": "No se encontró ninguna decisión. Puede estar escrita con otras palabras: probar con menos palabras o con un sinónimo.",
        "find.without_path": "Otras {count} decisiones no dicen a qué carpetas se aplican; buscarlas por palabras.",
        "overview.title": "Dónde nos quedamos",
        "overview.ancestor_decisions": "Decisiones de los proyectos que contienen a este",
        "overview.children": "Proyectos contenidos",
        "overview.child": "{path}: {active} activas, {proposed} por aceptar, última actividad {date}.",
        "overview.child_nested": "{path}: {active} activas, {proposed} por aceptar, última actividad {date}; contiene {count} proyectos más.",
        "overview.empty": "No hay cuestiones activas.",
        "overview.last": "Lo último que se trabajó",
        "overview.ready": "Para retomar: sus dependencias ya están cerradas",
        "overview.proposed": "Decisiones que esperan aceptación",
        "overview.others": "Otras cuestiones activas, de la más reciente a la más antigua",
        "overview.activity": "última actividad",
        "overview.role": "rol",
        "overview.filtered": "Solo las cuestiones del rol {role}.",
        "overview.waits_for": "Espera a",
        "overview.closed_pending": "Pendientes de cuestiones cerradas",
        "overview.pending": "Pendientes",
        "overview.effects": "Efectos a comprobar",
        "overview.effect_entry": "se revisa: {review}; se espera: {expected}",
        "new.opened": "Se abre la cuestión",
        "new.opened_from": "Se abre la cuestión a partir de {ref}",
    },
}


ERROR, WARNING = "error", "warning"
# What breaks the graph or the format is an error; what asks for a review is a warning (C-052).
ERROR_ISSUES = {"issue.no_id", "issue.duplicate_id", "issue.bad_id", "issue.unknown_status", "issue.unknown_origin",
                "issue.self_dependency", "issue.unknown_dependency", "issue.dependency_outside", "issue.cycle",
                "issue.bad_key", "issue.duplicate_key", "issue.replaces_unknown", "issue.replaces_self",
                "issue.replaces_outside", "issue.replaces_cycle"}


class Issue(str):
    """Text of a finding that also carries its severity."""

    def __new__(cls, text, severity):
        item = super().__new__(cls, text)
        item.severity = severity
        return item


class Texts:
    def __init__(self, language):
        self.language = language

    def get(self, name, /, **values):
        return TEXTS[self.language][name].format(**values)

    def issue(self, name, /, **values):
        """A finding of the check: its text, with the severity of its kind."""
        return Issue(self.get(name, **values), ERROR if name in ERROR_ISSUES else WARNING)

    def status(self, status):
        return TEXTS[self.language].get(f"status.{status}", status)

    def heading(self, section):
        return SECTIONS[section][self.language]


class Project:
    """A project of the tree: its store, its key and its place among the projects that contain it."""

    def __init__(self, tree, store, parent):
        self.tree = tree
        self.store = store
        self.parent = parent
        declared = store.project_key()
        self.declared = bool(declared)
        self.key = declared or store.default_project_key()
        self._children = None
        self._questions = None
        self._load_issues = None

    @property
    def path(self):
        return f"{self.parent.path}/{self.key}" if self.parent else self.key

    def ancestors(self):
        """Projects that contain this one, from the nearest to the top."""
        result, current = [], self.parent
        while current is not None:
            result.append(current)
            current = current.parent
        return result

    @property
    def children(self):
        if self._children is None:
            found = [self.tree.project(store, self) for store in self.store.children()]
            # A project reached from below stays a child even when the search skipped its folder.
            for project in self.tree.known():
                if project.parent is self and project not in found:
                    found.append(project)
            self._children = found
        return self._children

    def descendants(self):
        result = []
        for child in self.children:
            result.append(child)
            result.extend(child.descendants())
        return result

    def _load(self):
        if self._questions is None:
            self._questions, self._load_issues = load_questions(self.store, self.tree.texts)

    @property
    def questions(self):
        self._load()
        return self._questions

    @property
    def load_issues(self):
        self._load()
        return self._load_issues

    def label(self, question_id, viewer):
        """How the viewer project writes a reference to a question of this project."""
        return question_id if self is viewer else qualify(self.path, question_id)


class ProjectTree:
    """The current project, the projects that contain it and, on demand, the projects they contain."""

    def __init__(self, store, texts):
        self.texts = texts
        self._by_identity = {}
        chain = [store]
        parent = store.parent()
        while parent is not None and parent.identity() not in {item.identity() for item in chain}:
            chain.append(parent)
            parent = parent.parent()
        project = None
        for item in reversed(chain):
            project = self.project(item, project)
        self.current = project
        self.root = self._by_identity[chain[-1].identity()]

    def project(self, store, parent):
        identity = store.identity()
        if identity not in self._by_identity:
            self._by_identity[identity] = Project(self, store, parent)
        return self._by_identity[identity]

    def known(self):
        return list(self._by_identity.values())

    def find(self, path):
        """Project with the given path of keys; None when no project has it."""
        keys = [key for key in path.split("/") if key]
        if not keys or keys[0] != self.root.key:
            return None
        project = self.root
        for key in keys[1:]:
            project = next((child for child in project.children if child.key == key), None)
            if project is None:
                return None
        return project

    def select(self, reference, base):
        """Project named by a path from the top, a path from the base project or a key found once below the top."""
        reference = reference.strip().strip("/")
        for candidate in (reference, f"{base.path}/{reference}"):
            project = self.find(candidate)
            if project is not None:
                return project, []
        matches = [project for project in [self.root] + self.root.descendants() if project.key == reference]
        return (matches[0], []) if len(matches) == 1 else (None, matches)

    def resolve(self, ref, viewer):
        """(project, question) a reference written in the viewer project points to; question is None when it does not exist."""
        path, local_id = split_ref(ref)
        project = self.find(path) if path else viewer
        if project is None:
            return None, None
        return project, project.questions.get(local_id)


def local_ref(ref, project):
    """Local id when the reference points to the project itself; None otherwise."""
    path, local_id = split_ref(ref)
    return local_id if not path or path == project.path else None


def find_cycles(project, texts, targets_of, issue_name):
    """Cycles that pass through a question of the project, following the (project, question) pairs targets_of gives."""
    issues, state = [], {}

    def visit(owner, q, stack):
        state[id(q)] = "visiting"
        stack.append((owner, q))
        for target_owner, target in targets_of(owner, q):
            if state.get(id(target)) == "visiting":
                start = next(index for index, (_, item) in enumerate(stack) if item is target)
                cycle = stack[start:] + [(target_owner, target)]
                if any(item_owner is project for item_owner, _ in cycle):
                    issues.append(texts.issue(issue_name, cycle=" → ".join(
                        item_owner.label(item.id, project) for item_owner, item in cycle)))
            elif id(target) not in state:
                visit(target_owner, target, stack)
        stack.pop()
        state[id(q)] = "done"

    for q in project.questions.values():
        if id(q) not in state:
            visit(project, q, [])
    return issues


def local_dependencies(project, q):
    """(project, question) of the dependencies of q in its own project; one on a containing project forms no cycle."""
    ids = [local_ref(ref, project) for ref in q.depends_on]
    return [(project, project.questions[item]) for item in ids if item in project.questions]


def replaced_questions(project, q):
    """(project, question) of the other questions that the Replaces block of q names, in any project."""
    targets = [project.tree.resolve(ref, project) for ref, _ in replaced_parts(q)[0]]
    return [(owner, target) for owner, target in targets if target is not None and target is not q]


def validate_project(project, texts):
    """Issues of the project itself: its key and the keys of the projects it contains."""
    issues = []
    if not PROJECT_KEY_PATTERN.match(project.key):
        issues.append(texts.issue("issue.bad_key", key=project.key))
    if not project.declared and (project.parent is not None or project.children):
        issues.append(texts.issue("issue.undeclared_key", path=project.path))
    seen = set()
    for child in project.children:
        if child.key in seen:
            issues.append(texts.issue("issue.duplicate_key", path=project.path, key=child.key))
        seen.add(child.key)
    return issues


def validate(project, texts):
    tree, questions = project.tree, project.questions
    allowed = [project] + project.ancestors()
    issues = validate_project(project, texts)
    for q in by_number(questions):
        status = texts.status(q.status)
        if not ID_PATTERN.match(q.id):
            issues.append(texts.issue("issue.bad_id", id=q.id))
        if q.status not in STATUSES:
            issues.append(texts.issue("issue.unknown_status", id=q.id, status=q.status))
        if q.arises_from and tree.resolve(q.arises_from, project)[1] is None:
            issues.append(texts.issue("issue.unknown_origin", id=q.id, ref=q.arises_from))
        for ref in q.depends_on:
            owner, target = tree.resolve(ref, project)
            if owner is project and target is not None and target.id == q.id:
                issues.append(texts.issue("issue.self_dependency", id=q.id))
            elif target is None:
                issues.append(texts.issue("issue.unknown_dependency", id=q.id, ref=ref))
            elif owner not in allowed:
                issues.append(texts.issue("issue.dependency_outside", id=q.id, ref=ref))
        if q.status == "waiting" and not q.depends_on and not names_external_wait(q):
            issues.append(texts.issue("issue.waiting_without_dependencies", id=q.id))
        for item in pending_items(q):
            if DECISION_WORDING.match(item):
                issues.append(texts.issue("issue.pending_is_decision", id=q.id, item=shorten(item)))
        answer, details, _ = decision_parts(q)
        if q.status in ("proposed", "decided") and not answer:
            issues.append(texts.issue("issue.missing_decision", id=q.id, status=status))
        elif q.status == "proposed":
            # Only while it is proposed: the questions decided before these lines existed stay as they are.
            missing = [DECISION_LINES[key][texts.language] for key in DECISION_REQUIRED
                       if not details.get(key) and not (key == "changer" and q.role)]
            if missing:
                issues.append(texts.issue("issue.decision_incomplete", id=q.id, missing=", ".join(missing)))
        if q.status in ("open", "waiting") and not q.section("current_state"):
            issues.append(texts.issue("issue.empty_current_state", id=q.id, status=status))
        if q.section("effect"):
            effect = effect_lines(q)
            missing = [EFFECT_LINES[key][texts.language] for key in ("expected", "review") if not effect.get(key)]
            if missing:
                issues.append(texts.issue("issue.effect_incomplete", id=q.id, missing=", ".join(missing)))
            elif effect_pending(q) and DATE_VALUE.match(effect["review"]) and effect["review"][:10] < today():
                issues.append(texts.issue("issue.effect_overdue", id=q.id, date=effect["review"][:10]))
        issues.extend(validate_replacements(q, project, texts))
    issues.extend(find_cycles(project, texts, local_dependencies, "issue.cycle"))
    issues.extend(find_cycles(project, texts, replaced_questions, "issue.replaces_cycle"))
    return issues


def validate_replacements(q, project, texts):
    """Issues of the Replaces block: each line names an existing question this one may replace, and what part."""
    issues = []
    parts, unreadable = replaced_parts(q)
    for ref, part in parts:
        owner, target = project.tree.resolve(ref, project)
        if target is None:
            issues.append(texts.issue("issue.replaces_unknown", id=q.id, ref=ref))
        elif target is q:
            issues.append(texts.issue("issue.replaces_self", id=q.id))
        elif owner is not project and project not in owner.ancestors() and owner not in project.ancestors():
            issues.append(texts.issue("issue.replaces_outside", id=q.id, ref=ref))
        elif not part:
            issues.append(texts.issue("issue.replaces_without_part", id=q.id, ref=ref))
    issues.extend(texts.issue("issue.replaces_unreadable", id=q.id, item=shorten(item)) for item in unreadable)
    return issues


# A pending item worded as a decision is a question (English and Spanish wordings).
DECISION_WORDING = re.compile(
    r"^(decide|choose|define whether|evaluate whether|determine whether|decidir|elegir|definir si|evaluar si"
    r"|determinar si|resolver si)\b", re.IGNORECASE)
# An identifier of something other than a question (a task, an artifact), possibly with a project path.
EXTERNAL_ID = re.compile(r"(?<![\w-])(?:[\w-]+/)*([A-Z][A-Za-z]*)-\d+\b")


DATE_VALUE = re.compile(r"^\d{4}-\d{2}-\d{2}\b")


def today():
    return datetime.date.today().isoformat()


def labeled_line(line, lines):
    """(key, value) of a line that starts with one of the labels of lines, in any language; (None, "") for another."""
    match = re.match(r"^\s*(?:[-*+]\s+)?(?:\*\*)?([^:*]+?)(?:\*\*)?\s*:(?:\*\*)?\s*(.*)$", line)
    if match:
        label = match.group(1).strip().casefold()
        for key, labels in lines.items():
            if label in (value.casefold() for value in labels.values()):
                return key, match.group(2).strip()
    return None, ""


def effect_lines(q):
    """The lines of the Expected effect block by key (C-056), written with their label in any language."""
    found = {}
    for line in q.section("effect").splitlines():
        key, value = labeled_line(line, EFFECT_LINES)
        if key:
            found[key] = value
    return found


def decision_parts(q):
    """The Decision block: (the answer, its reason and who can change it by key, the block without its empty lines).

    new leaves the labels of the two lines empty, so a block with nothing else has no answer yet. A value may
    go on in indented lines under its label.
    """
    answer, details, blocks, current = [], {}, [], None
    for line in q.section("decision").splitlines():
        key, value = labeled_line(line, DECISION_LINES)
        if key:
            current = key
            details[key] = value
            blocks.append((key, [line]))
        elif current and line.strip() and line[0] in " \t":
            details[current] = f"{details[current]} {line.strip()}".strip()
            blocks[-1][1].append(line)
        else:
            current = None
            answer.append(line)
            blocks.append((None, [line]))
    shown = [line for key, lines in blocks if key is None or details[key] for line in lines]
    return "\n".join(answer).strip(), details, "\n".join(shown).strip()


def effect_pending(q):
    """A decided question whose expected effect has not been checked yet."""
    return q.status == "decided" and bool(q.section("effect")) and not effect_lines(q).get("result")


# A line of the Replaces block: the id of a question, with its project path when it has one, and what is replaced of it.
REPLACES_ITEM = re.compile(r"^(?:\*\*)?((?:[a-z0-9][a-z0-9-]*/)*C-\d+)\b(?:\*\*)?\s*(?:[·:—–-]\s*)?(.*)$")


def replaced_parts(q):
    """The Replaces block (C-072): ([(reference, what is replaced)], [items that name no question])."""
    parts, unreadable = [], []
    for item in list_items(q, "replaces"):
        match = REPLACES_ITEM.match(item)
        if match:
            parts.append((match.group(1), match.group(2).strip().rstrip(".")))
        else:
            unreadable.append(item)
    return parts, unreadable


def replacement_notices(q, project, texts, viewer, with_decision=True, seen=()):
    """What a reader of the decision of q must know: which questions replaced it, or may replace it, and in what.

    A question replaces decisions of its project, of the ones that contain it (a detail found in a module can
    change a decision of the product) or of the ones it contains, so the search covers all of them. When the new decision was replaced in turn, its notices follow.
    """
    lines = []
    for owner in [project] + project.ancestors() + project.descendants():
        for other in by_number(owner.questions):
            if other.status == "discarded" or other is q:
                continue
            for ref, part in replaced_parts(other)[0]:
                if project.tree.resolve(ref, owner)[1] is not q:
                    continue
                values = dict(question=other.question, ref=owner.label(other.id, viewer),
                              part=part or texts.get("replaces.no_part"))
                if other.status != "decided":
                    lines.append(texts.get("replaces.review", status=texts.status(other.status), **values))
                    continue
                lines.append(texts.get("replaces.decided", **values))
                new_decision = decision_parts(other)[2]
                if with_decision and new_decision:
                    lines.append(indent(texts.get("replaces.new_decision", decision=new_decision)))
                if id(other) not in seen:
                    lines += [indent(line) for line in replacement_notices(other, owner, texts, viewer, with_decision,
                                                                           (*seen, id(q)))]
    return lines


def pending_items(q):
    """The items of the Pending block, without their list markers."""
    return list_items(q, "pending")


def list_items(q, section):
    """The items of a list block, without their list markers."""
    items = []
    for line in q.section(section).splitlines():
        match = re.match(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?(.+)$", line)
        if match:
            items.append(match.group(1).strip())
    return items


def names_external_wait(q):
    """True when the current state names by its id something other than a question, such as a task."""
    return any(match.group(1) != "C" for match in EXTERNAL_ID.finditer(q.section("current_state")))


def is_closed(ref, project):
    target = project.tree.resolve(ref, project)[1]
    return target is not None and target.status in CLOSED_STATUSES


def ready_to_resume(project):
    """Waiting questions whose dependencies are all closed."""
    return [
        q for q in by_number(project.questions)
        if q.status == "waiting" and q.depends_on and all(is_closed(ref, project) for ref in q.depends_on)
    ]


def node_key(question_id):
    return re.sub(r"[^A-Za-z0-9]", "", question_id)


def shorten(text, limit=MAX_LABEL_LENGTH):
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "…"


def escape_cell(text):
    return text.replace("|", "\\|")


def mermaid_node(key, label_id, q):
    label = f"{label_id} {STATUS_ICONS.get(q.status, '')}<br/>{shorten(q.question)}".replace('"', "#quot;")
    style_class = q.status if q.status in MERMAID_STYLES else "open"
    return f'    {key}["{label}"]:::{style_class}'


def render_map(project, issues, texts):
    tree, questions = project.tree, project.questions
    ordered = by_number(questions)
    lines = [f"# {texts.get('map.title')}", "", f"> {texts.get('map.note')}", ""]
    if project.parent is not None or project.children:
        lines += [texts.get("context.project", path=project.path), ""]
    if not ordered:
        return "\n".join(lines + [texts.get("map.empty"), ""])

    def key_of(ref):
        """Mermaid node of a reference, adding a node for questions of other projects; None when it does not resolve."""
        owner, target = tree.resolve(ref, project)
        if target is None:
            return None
        if owner is project:
            return node_key(target.id)
        label = owner.label(target.id, project)
        key = node_key(label)
        if key not in external:
            external[key] = mermaid_node(key, label, target)
        return key

    external, edges = {}, []
    for q in ordered:
        origin = key_of(q.arises_from) if q.arises_from else None
        if origin:
            edges.append(f"    {origin} --> {node_key(q.id)}")
        for ref in q.depends_on:
            target = key_of(ref)
            if target and target != node_key(q.id):
                edges.append(f"    {node_key(q.id)} -. {texts.get('map.depends_edge')} .-> {target}")

    lines += [f"{CODE_FENCE}mermaid", "flowchart LR"]
    for status, style in MERMAID_STYLES.items():
        lines.append(f"    classDef {status} {style}")
    lines += [mermaid_node(node_key(q.id), q.id, q) for q in ordered]
    lines += list(external.values())
    lines += edges
    icons = " · ".join(f"{STATUS_ICONS[status]} {texts.status(status)}" for status in STATUSES)
    lines += [
        CODE_FENCE,
        "",
        f"{texts.get('map.legend')} {icons}.",
        "",
        f"## {texts.get('map.questions')}",
        "",
        texts.get("map.header"),
        "|---|---|---|---|---|---|",
    ]
    for q in ordered:
        lines.append(
            f"| [{q.id}]({q.ref}) | {escape_cell(q.question)} | {texts.status(q.status)} | {escape_cell(q.role) or '—'} "
            f"| {q.arises_from or '—'} | {', '.join(q.depends_on) or '—'} |"
        )
    lines.append("")

    ready = ready_to_resume(project)
    if ready:
        lines += [f"## {texts.get('map.ready')}", ""]
        lines += [f"- {texts.get('map.ready_item', id=q.id)}" for q in ready]
        lines.append("")
    proposed = [q for q in ordered if q.status == "proposed"]
    if proposed:
        lines += [f"## {texts.get('map.proposed')}", ""]
        lines += [f"- {q.id}: {q.question}" for q in proposed]
        lines.append("")
    replaced = [(q, replacement_notices(q, project, texts, project, with_decision=False)) for q in ordered]
    if any(notices for _, notices in replaced):
        lines += [f"## {texts.get('map.replacements')}", ""]
        for q, notices in replaced:
            if notices:
                lines += [f"- {q.id}: {q.question}"] + [indent(f"- {notice.strip()}") for notice in notices]
        lines.append("")
    if issues:
        lines += [f"## {texts.get('map.warnings')}", ""]
        lines += [f"- {texts.get('severity.' + severity_of(issue))}: {issue}" for issue in ordered_issues(issues)]
        lines.append("")
    return "\n".join(lines)


def indent(text, prefix="  "):
    return "\n".join(prefix + line if line.strip() else line for line in text.splitlines())


def summary_entry(q, project, texts, viewer):
    """Entry of a question of the project, as the viewer project writes its references."""
    lines = [f"- **{project.label(q.id, viewer)}** · {q.question} — {texts.status(q.status)}."]
    _, details, decision = decision_parts(q)
    current = q.section("current_state")
    if decision:
        lines.append(indent(f"{texts.get('context.decision')}: {decision}"))
        if q.role and not details.get("changer"):
            lines.append(indent(f"- {DECISION_LINES['changer'][texts.language]}: {q.role}"))
        lines += [indent(notice) for notice in replacement_notices(q, project, texts, viewer)]
    elif current and q.status not in CLOSED_STATUSES:
        lines.append(indent(f"{texts.get('context.current_state')}: {current}"))
    return "\n".join(lines)


def related_questions(project):
    """(project, question) of this project, the projects that contain it and the ones it contains."""
    projects = [project] + project.ancestors() + project.descendants()
    return [(owner, q) for owner in projects for q in by_number(owner.questions)]


def ancestor_decisions(project, role=None):
    """(ancestor, question) of every decided question of the projects that contain this one, from the top down."""
    return [
        (ancestor, q)
        for ancestor in reversed(project.ancestors())
        for q in by_number(ancestor.questions)
        if q.status == "decided" and (not role or same_role(q.role, role))
    ]


def render_context(project, issues, question_id, texts):
    tree, questions = project.tree, project.questions
    q = questions[question_id]
    out = [f"# {texts.get('context.title', id=q.id)}", ""]
    if project.parent is not None or project.children:
        out += [texts.get("context.project", path=project.path), ""]
    notices = replacement_notices(q, project, texts, project)
    if notices:
        out += [f"## {texts.get('context.replacements')}", ""]
        out += [line if line.startswith(" ") else f"- {line}" for line in notices] + [""]
    out += [f"## {texts.get('context.question')}", "", q.source.strip(), ""]

    chain, owner, ref, seen = [], project, q.arises_from, set()
    while ref:
        origin_project, origin = tree.resolve(ref, owner)
        if origin is None or (origin_project.path, origin.id) in seen:
            break
        seen.add((origin_project.path, origin.id))
        chain.append((origin_project, origin))
        owner, ref = origin_project, origin.arises_from
    if chain:
        out += [f"## {texts.get('context.path')}", ""]
        out += [summary_entry(item, item_project, texts, project) for item_project, item in reversed(chain)]
        out.append("")

    if q.depends_on:
        out += [f"## {texts.get('context.dependencies')}", ""]
        for ref in q.depends_on:
            owner, target = tree.resolve(ref, project)
            if target is not None:
                out.append(summary_entry(target, owner, texts, project))
            else:
                out.append(f"- **{ref}**: {texts.get('context.missing')}")
        out.append("")

    listed = {id(tree.resolve(ref, project)[1]) for ref in q.depends_on}
    decisions = [(owner, item) for owner, item in ancestor_decisions(project) if id(item) not in listed]
    if decisions:
        out += [f"## {texts.get('context.ancestor_decisions')}", ""]
        out += [summary_entry(item, owner, texts, project) for owner, item in decisions]
        out.append("")

    def points_here(owner, ref):
        target_project, target = tree.resolve(ref, owner)
        return target is q and target_project is project

    related = related_questions(project)
    children = [(owner, c) for owner, c in related if c.arises_from and points_here(owner, c.arises_from)]
    if children:
        out += [f"## {texts.get('context.children')}", ""]
        out += [summary_entry(child, owner, texts, project) for owner, child in children]
        out.append("")

    dependents = [(owner, d) for owner, d in related if any(points_here(owner, ref) for ref in d.depends_on)]
    if dependents:
        out += [f"## {texts.get('context.dependents')}", ""]
        out += [f"- **{owner.label(d.id, project)}** · {d.question} — {texts.status(d.status)}." for owner, d in dependents]
        out.append("")

    own_issues = [issue for issue in issues if re.search(rf"\b{re.escape(q.id)}\b", issue)]
    if own_issues:
        out += [f"## {texts.get('map.warnings')}", ""]
        out += [f"- {texts.get('severity.' + severity_of(issue))}: {issue}" for issue in ordered_issues(own_issues)] + [""]
    return "\n".join(out)


def fold(text):
    """Text without accents or case, to compare words."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(char for char in decomposed if not unicodedata.combining(char)).casefold()


def applies_to(details):
    """The folders of the Applies to line of a decision, separated by commas."""
    return [item.strip().strip("`").strip() for item in details.get("applies", "").split(",") if item.strip().strip("`").strip()]


def render_find(project, texts, words, path=""):
    """Decisions, accepted or proposed, that have every word and apply to the folder (C-074).

    They come from the project, the ones that contain it and the ones it contains. A decision applies to the
    folder when it names it, a folder that contains it or one inside it.
    """
    wanted = [fold(word) for word in words]
    folder = project.store.locate(path) if path else None
    found, without_path = [], 0
    for owner, q in related_questions(project):
        answer, details, _ = decision_parts(q)
        if q.status not in ("decided", "proposed") or not answer:
            continue
        text = fold(f"{q.question}\n{q.section('decision')}")
        if not all(word in text for word in wanted):
            continue
        if folder is not None:
            folders = [owner.store.locate(item) for item in applies_to(details)]
            if not folders:
                without_path += 1
                continue
            if not any(item[:len(folder)] == folder or folder[:len(item)] == item for item in folders):
                continue
        found.append(summary_entry(q, owner, texts, project))
    what = [" ".join(words)] if words else []
    what += [texts.get("find.path", path=path)] if path else []
    out = [f"# {texts.get('find.title', what=', '.join(what))}", ""]
    out += found or [texts.get("find.none")]
    if without_path:
        out += ["", texts.get("find.without_path", count=without_path)]
    return "\n".join(out + [""])


def overview_entry(q, project, texts, viewer=None):
    """Entry of a question of the project, as the viewer project writes its references."""
    tree, viewer = project.tree, viewer or project
    role = f"{texts.get('overview.role')} {q.role}, " if q.role else ""
    lines = [f"- {q.question} ({project.label(q.id, viewer)}) — {texts.status(q.status)}, {role}{texts.get('overview.activity')} {q.last_activity[0] or '—'}."]
    pending = []
    for ref in q.depends_on:
        owner, target = tree.resolve(ref, project)
        if target is not None and target.status not in CLOSED_STATUSES:
            pending.append(f"{target.question} ({owner.label(target.id, viewer)})")
    if pending:
        lines.append(indent(f"{texts.get('overview.waits_for')}: {'; '.join(pending)}"))
    current = q.section("current_state")
    if current:
        lines.append(indent(f"{texts.get('context.current_state')}: {current}"))
    pending_tasks = q.section("pending")
    if pending_tasks:
        lines.append(indent(f"{texts.get('overview.pending')}:"))
        lines.append(indent(pending_tasks, "    "))
    return "\n".join(lines)


def same_role(first, second):
    return first.strip().casefold() == second.strip().casefold()


def child_entry(child, texts):
    active = [q for q in child.questions.values() if q.status in ACTIVE_STATUSES]
    proposed = sum(1 for q in active if q.status == "proposed")
    dates = [q.last_activity[0] for q in child.questions.values() if q.last_activity[0]]
    nested = len(child.descendants())
    values = dict(path=child.path, active=len(active), proposed=proposed, date=max(dates) if dates else "—")
    if nested:
        return "- " + texts.get("overview.child_nested", count=nested, **values)
    return "- " + texts.get("overview.child", **values)


def render_overview(project, texts, role=None):
    """Active questions grouped so a person can resume without remembering ids; optionally only those of a role."""
    questions = project.questions
    selected = [q for q in questions.values() if not role or same_role(q.role, role)]
    active = sorted((q for q in selected if q.status in ACTIVE_STATUSES),
                    key=lambda item: item.last_activity, reverse=True)
    closed_with_pending = sorted((q for q in selected
                                  if q.status in CLOSED_STATUSES and q.section("pending")),
                                 key=lambda item: item.last_activity, reverse=True)
    out = [f"# {texts.get('overview.title')}", ""]
    if project.parent is not None or project.children:
        out += [texts.get("context.project", path=project.path), ""]
    if role:
        out += [texts.get("overview.filtered", role=role), ""]
    if not active:
        out += [texts.get("overview.empty"), ""]
    shown = set()

    def add_group(title, group):
        group = [q for q in group if q.id not in shown]
        if not group:
            return
        nonlocal out
        out += [f"## {title}", ""] + [overview_entry(q, project, texts) for q in group] + [""]
        shown.update(q.id for q in group)

    # The last question worked on may belong to a contained project: sessions start at the top project.
    latest = sorted(((owner, q) for owner in [project] + project.descendants() for q in owner.questions.values()
                     if q.status in ACTIVE_STATUSES and (not role or same_role(q.role, role))),
                    key=lambda item: item[1].last_activity, reverse=True)[:1]
    if latest and latest[0][0] is not project:
        owner, q = latest[0]
        out += [f"## {texts.get('overview.last')}", "", overview_entry(q, owner, texts, project), ""]
    else:
        add_group(texts.get("overview.last"), active[:1])
    add_group(texts.get("overview.ready"), [q for q in ready_to_resume(project) if not role or same_role(q.role, role)])
    add_group(texts.get("overview.proposed"), [q for q in active if q.status == "proposed"])
    add_group(texts.get("overview.others"), active)
    if closed_with_pending:
        out += [f"## {texts.get('overview.closed_pending')}", ""]
        for q in closed_with_pending:
            out.append(f"- {q.question} ({q.id}) — {texts.status(q.status)}.")
            out += [indent(notice) for notice in replacement_notices(q, project, texts, project, with_decision=False)]
            out += [indent(q.section("pending")), ""]
    effects = sorted((q for q in selected if effect_pending(q)), key=lambda item: effect_lines(item).get("review", ""))
    if effects:
        out += [f"## {texts.get('overview.effects')}", ""]
        for q in effects:
            effect = effect_lines(q)
            out += [f"- {q.question} ({q.id})", indent(texts.get("overview.effect_entry", review=(effect.get("review") or "—").rstrip("."),
                                                                  expected=(effect.get("expected") or "—").rstrip(".")))]
            out += [indent(notice) for notice in replacement_notices(q, project, texts, project, with_decision=False)]
        out.append("")
    decisions = ancestor_decisions(project, role)
    if decisions:
        out += [f"## {texts.get('overview.ancestor_decisions')}", ""]
        for owner, q in decisions:
            out.append(f"- {q.question} ({owner.label(q.id, project)})")
            out += [indent(notice) for notice in replacement_notices(q, owner, texts, project, with_decision=False)]
        out.append("")
    if project.children:
        out += [f"## {texts.get('overview.children')}", ""]
        out += [child_entry(child, texts) for child in project.children]
        out.append("")
    return "\n".join(out)


def render_project(project, texts):
    key = project.key if project.declared else f"{project.key} ({texts.get('project.undeclared')})"
    parent = project.parent.path if project.parent else texts.get("project.none")
    children = ", ".join(child.path for child in project.children) or texts.get("project.none")
    skipped, dot_kept = project.store.skip_summary()
    dot = texts.get("project.skip_dot") + (f" ({texts.get('project.skip_except')} {', '.join(dot_kept)})" if dot_kept else "")
    return "\n".join([
        f"# {texts.get('project.title', path=project.path)}",
        "",
        f"- {texts.get('project.key')}: {key}",
        f"- {texts.get('project.parent')}: {parent}",
        f"- {texts.get('project.children')}: {children}",
        f"- {texts.get('project.skip')}: {', '.join([dot] + skipped)}",
        f"- {project.store.describe()}",
        "",
    ])


def as_list(value):
    if isinstance(value, list):
        return value
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def by_number(questions):
    return sorted(questions.values(), key=lambda item: item.number)


def detect_language(store, requested):
    """Pick the language: --lang, then the existing questions, then the environment, then English."""
    if requested:
        return requested
    detected = store.detect_language(LANGUAGES)
    if detected:
        return detected
    environment = os.environ.get(LANG_ENV_VAR, "").strip().lower()
    return environment if environment in LANGUAGES else DEFAULT_LANGUAGE


def load_questions(store, texts):
    """Load every question of the store. Returns (questions by id, issues)."""
    items, store_issues = store.load()
    issues = [texts.issue(key, **values) for key, values in store_issues]
    questions = {}
    for question in items:
        if question.id in questions:
            issues.append(texts.issue("issue.duplicate_id", id=question.id,
                                    first=questions[question.id].ref, second=question.ref))
            continue
        questions[question.id] = question
    return questions, issues


def create_question(project, question_text, arises_from, depends_on, role, texts):
    tree = project.tree
    allowed = [project] + project.ancestors()
    unknown = [ref for ref in [arises_from, *depends_on] if ref and tree.resolve(ref, project)[1] is None]
    if unknown:
        raise SystemExit(f"Unknown question id(s): {', '.join(unknown)}")
    outside = [ref for ref in depends_on if tree.resolve(ref, project)[0] not in allowed]
    if outside:
        raise SystemExit(f"A question depends only on questions of its project or of a project that contains it: {', '.join(outside)}")
    today = datetime.date.today().isoformat()
    _, ref = project.store.create(question_text, arises_from, depends_on, role, today, texts)
    project._questions = None
    return ref


def load_and_validate(project, texts):
    return project.questions, project.load_issues + validate(project, texts)


def write_map(project, texts):
    questions, issues = load_and_validate(project, texts)
    map_ref = project.store.write_map(render_map(project, issues, texts))
    return map_ref, questions, issues


def severity_of(issue):
    return getattr(issue, "severity", WARNING)


def ordered_issues(issues):
    """Errors first, keeping the order of each severity."""
    return sorted(issues, key=lambda issue: severity_of(issue) != ERROR)


def print_issues(issues, prefix=""):
    for issue in ordered_issues(issues):
        print(f"{severity_of(issue).upper()}: {prefix}{issue}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Question map: questions that arise from and depend on each other.")
    parser.add_argument("--dir", default=DEFAULT_FOLDER, help=f"questions folder of the file store (default: ./{DEFAULT_FOLDER})")
    parser.add_argument("--lang", choices=LANGUAGES, help="language of generated text (default: detected)")
    parser.add_argument("--project", default="", help="project to work on: its path (product/module-x), its path from the current project or its key (default: the current folder)")
    commands = parser.add_subparsers(dest="command", required=True)

    new_parser = commands.add_parser("new", help="create a question and refresh the map")
    new_parser.add_argument("question", help="the question, phrased as a question")
    new_parser.add_argument("--arises-from", default="", help="id of the question it arises from (path/C-NNN for another project)")
    new_parser.add_argument("--depends-on", default="", help="comma-separated ids it depends on (path/C-NNN for a containing project)")
    new_parser.add_argument("--role", default="", help="role that owns the topic (free text)")

    overview_parser = commands.add_parser("overview", help="active questions, most recent first, to resume without an id")
    overview_parser.add_argument("--role", default="", help="show only the questions of this role")
    find_parser = commands.add_parser("find", help="decisions, accepted or proposed, that affect a change, by words or by folder")
    find_parser.add_argument("words", nargs="*", help="words the question or its decision must have, without regard to case or accents")
    find_parser.add_argument("--path", default="", help="folder, relative to the project root, the decisions apply to")
    commands.add_parser("map", help="regenerate MAP.md")
    check_parser = commands.add_parser("check", help="validate questions; exit code 1 when there are errors")
    check_parser.add_argument("--all", action="store_true", help="validate every project of the tree, from the top project down")
    context_parser = commands.add_parser("context", help="print the minimal context to resume a question")
    context_parser.add_argument("id")
    project_parser = commands.add_parser("project", help="show the project, its key, the project that contains it and the ones it contains")
    project_parser.add_argument("--key", default="", help="declare the project key (lowercase letters, digits and hyphens)")

    args = parser.parse_args()
    store = FileStore(args.dir)
    texts = Texts(detect_language(store, args.lang))
    tree = ProjectTree(store, texts)
    project = tree.current
    if args.project.strip():
        project, candidates = tree.select(args.project, tree.current)
        if project is None:
            known = ", ".join(item.path for item in candidates or [tree.root] + tree.root.descendants())
            raise SystemExit(f"Project not found or ambiguous: {args.project} (projects: {known})")
        store = project.store
        texts = Texts(detect_language(store, args.lang))
        tree.texts = texts

    if args.command == "new":
        ref = create_question(project, args.question.strip(), args.arises_from.strip(),
                              as_list(args.depends_on), args.role.strip(), texts)
        map_ref, _, issues = write_map(project, texts)
        print(f"Created {ref}")
        print(f"Map updated: {map_ref}")
        print_issues(issues)
    elif args.command == "map":
        map_ref, questions, issues = write_map(project, texts)
        counts = {}
        for q in questions.values():
            counts[q.status] = counts.get(q.status, 0) + 1
        summary = ", ".join(f"{count} {status}" for status, count in sorted(counts.items())) or "none"
        print(f"Map written: {map_ref} ({len(questions)} questions: {summary})")
        for q in ready_to_resume(project):
            print(f"READY: {q.id} can be resumed; its dependencies are closed.")
        print_issues(issues)
    elif args.command == "check":
        projects = [tree.root] + tree.root.descendants() if args.all else [project]
        total_questions, errors, warnings = 0, 0, 0
        for item in projects:
            questions, issues = load_and_validate(item, texts)
            print_issues(issues, f"{item.path}: " if args.all else "")
            total_questions += len(questions)
            errors += sum(1 for issue in issues if severity_of(issue) == ERROR)
            warnings += sum(1 for issue in issues if severity_of(issue) != ERROR)
        scope = f"{len(projects)} projects, " if args.all else ""
        print(f"{scope}{total_questions} questions, {errors} errors, {warnings} warnings.")
        sys.exit(1 if errors else 0)
    elif args.command == "overview":
        print(render_overview(project, texts, args.role.strip() or None))
    elif args.command == "find":
        words = " ".join(args.words).split()
        if not words and not args.path.strip():
            parser.error("find needs words, --path or both")
        print(render_find(project, texts, words, args.path.strip()))
    elif args.command == "context":
        questions, issues = load_and_validate(project, texts)
        if args.id not in questions:
            raise SystemExit(f"Question not found: {args.id} ({store.describe()})")
        print(render_context(project, issues, args.id, texts))
    elif args.command == "project":
        key = args.key.strip()
        if key:
            if not PROJECT_KEY_PATTERN.match(key):
                raise SystemExit(texts.issue("issue.bad_key", key=key))
            print(f"{texts.get('project.key_set')}: {store.set_project_key(key)}")
            tree = ProjectTree(store, texts)
            project = tree.current
        print(render_project(project, texts))
        print_issues(validate_project(project, texts))


if __name__ == "__main__":
    main()
