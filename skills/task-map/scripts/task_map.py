#!/usr/bin/env python3
"""Task map: tasks as files, with their dependencies, subtasks, plan and checks.

A task is a piece of work with a verifiable result that lasts across sessions.
It depends only on other tasks; what it needs is split into other tasks. The
order and the parallelism are computed, not stored. Waiting for another task is
computed too: "blocked" is kept for external waits and for what the work runs
into (missing input, a contradiction, an ambiguity, a scope change, a failure),
each with its cause and what releases it.

Usage, from the project root (tasks live in tasks/):
    task_map.py [--lang en|es] new "Title" [--trigger "decision C-041"] [--order TEXT]
                [--depends-on T-001,T-002] [--part-of T-003] [--role ROLE] [--skills a,b]
                [--priority high|normal|low] [--due YYYY-MM-DD]
    task_map.py [--lang en|es] ready
    task_map.py [--lang en|es] plan
    task_map.py [--lang en|es] show T-NNN
    task_map.py [--lang en|es] check

The rules live here; file_store.py reads and writes the files. Another support
(an issue tracker, a database) gets its own store with the same methods.
Requires Python 3.8 or later; only the standard library is used.
"""

import argparse
import datetime
import sys
from pathlib import Path

from file_store import FileStore
from task_model import (CAUSES, CLOSED_STATUSES, ID_PATTERN, OPEN_STATUSES, PRIORITIES, SECTIONS, STATUSES,
                        TRIGGER_KINDS)

LANGUAGES = ("en", "es")
DEFAULT_LANGUAGE = "en"
TASKS_FOLDER = "tasks"
ERROR, WARNING = "error", "warning"
PRIORITY_RANK = {"high": 0, "normal": 1, "low": 2}

TEXTS = {
    "en": {
        "status.pending": "pending", "status.in-progress": "in progress", "status.blocked": "blocked",
        "status.done": "done", "status.cancelled": "cancelled",
        "new.created": "Created; trigger: {trigger}.",
        "created": "Created {path}",
        "ready.title": "What can be done",
        "ready.ready": "Ready to start",
        "ready.in_progress": "In progress",
        "ready.subtasks": "Waiting for their subtasks",
        "ready.waiting": "Waiting for other tasks",
        "ready.blocked": "Blocked",
        "ready.none": "None.",
        "ready.waits_for": "waits for {refs}",
        "ready.blocked_line": "cause {cause}; released by {by}; since {since}",
        "ready.released": "{ref} is {status}: read it and return the task to pending.",
        "ready.partly_released": "{ref} is {status}: read it and take it out of unblocked-by; {rest} still release it.",
        "ready.unknown_ref": "{ref}: no script knows its status; ask whether it is resolved.",
        "progress": "progress {done}/{total}",
        "plan.title": "Plan",
        "plan.wave": "Wave {n}",
        "plan.parallel": "The tasks of a wave can be done in parallel; each wave starts when the previous ones are done.",
        "plan.blocked": "Blocked, outside the waves until they are released",
        "plan.waiting_blocked": "Waiting for blocked tasks, outside the waves",
        "plan.waits_for": "waits for {refs}",
        "plan.written": "Plan written: {path}",
        "show.depends_on": "Depends on",
        "show.subtasks": "Subtasks",
        "show.dependents": "Waiting for it",
        "show.parent": "Part of",
        "show.unknown": "{id} does not exist.",
        "new.unknown_ref": "{ref} does not exist; no task was written.",
        "check.summary": "{tasks} tasks, {errors} errors, {warnings} warnings.",
        "issue.no_id": "{name}: has no header with an id; ignored.",
        "issue.duplicate_id": "{id}: duplicate id in {first} and {second}.",
        "issue.bad_id": "{id}: the id does not follow the T-NNN format.",
        "issue.bad_status": "{id}: unknown status '{value}'; expected one of {allowed}.",
        "issue.no_status": "{id}: has no status; expected one of {allowed}.",
        "issue.cancelled_parent": "{id}: is part of {ref}, which is cancelled; cancel it or move it (a person decides).",
        "issue.bad_priority": "{id}: unknown priority '{value}'; expected one of {allowed}.",
        "issue.bad_trigger": "{id}: the trigger '{value}' does not start with one of {allowed}.",
        "issue.no_trigger": "{id}: has no trigger.",
        "issue.no_order": "{id}: has no Order.",
        "issue.no_done_when": "{id}: has no Done when criterion.",
        "issue.unknown_dependency": "{id}: depends on {ref}, which does not exist.",
        "issue.self_dependency": "{id}: depends on itself.",
        "issue.cancelled_dependency": "{id}: depends on {ref}, which is cancelled; change the dependency or cancel this task (a person decides).",
        "issue.unknown_parent": "{id}: is part of {ref}, which does not exist.",
        "issue.cycle": "Circular dependency: {cycle}.",
        "issue.blocked_without_cause": "{id}: is blocked with no cause; expected one of {allowed}.",
        "issue.bad_cause": "{id}: unknown cause '{value}'; expected one of {allowed}.",
        "issue.blocked_without_release": "{id}: is blocked and does not name what releases it (unblocked-by).",
        "issue.blocked_by_task": "{id}: is blocked by the task {ref}; declare it in depends-on and return to pending.",
        "issue.done_without_evidence": "{id}: is done with no Evidence.",
        "issue.done_with_open_subtasks": "{id}: is done and its subtask {ref} is still open.",
        "issue.released": "{id}: {ref} is {status}; read it and return the task to pending.",
        "issue.partly_released": "{id}: {ref} is {status}; read it and take it out of unblocked-by ({rest} still release it).",
        "issue.bad_due": "{id}: due has '{value}'; expected YYYY-MM-DD.",
    },
    "es": {
        "status.pending": "pendiente", "status.in-progress": "en curso", "status.blocked": "bloqueada",
        "status.done": "terminada", "status.cancelled": "cancelada",
        "new.created": "Se crea; disparador: {trigger}.",
        "created": "Creada {path}",
        "ready.title": "Lo que se puede hacer",
        "ready.ready": "Listas para empezar",
        "ready.in_progress": "En curso",
        "ready.subtasks": "Esperan a sus subtareas",
        "ready.waiting": "Esperan a otras tareas",
        "ready.blocked": "Bloqueadas",
        "ready.none": "Ninguna.",
        "ready.waits_for": "espera a {refs}",
        "ready.blocked_line": "causa {cause}; la destraba {by}; desde {since}",
        "ready.released": "{ref} está {status}: leerla y volver la tarea a pendiente.",
        "ready.partly_released": "{ref} está {status}: leerla y sacarla de unblocked-by; todavía la destraban {rest}.",
        "ready.unknown_ref": "{ref}: ningún script conoce su estado; preguntar si ya se resolvió.",
        "progress": "avance {done}/{total}",
        "plan.title": "Plan",
        "plan.wave": "Tanda {n}",
        "plan.parallel": "Las tareas de una tanda pueden hacerse en paralelo; cada tanda empieza cuando terminan las anteriores.",
        "plan.blocked": "Bloqueadas, fuera de las tandas hasta que se destraben",
        "plan.waiting_blocked": "Esperan a tareas bloqueadas, fuera de las tandas",
        "plan.waits_for": "espera a {refs}",
        "plan.written": "Plan escrito: {path}",
        "show.depends_on": "Depende de",
        "show.subtasks": "Subtareas",
        "show.dependents": "La esperan",
        "show.parent": "Parte de",
        "show.unknown": "{id} no existe.",
        "new.unknown_ref": "{ref} no existe; no se escribió ninguna tarea.",
        "check.summary": "{tasks} tareas, {errors} errores, {warnings} avisos.",
        "issue.no_id": "{name}: no tiene encabezado con id; se ignora.",
        "issue.duplicate_id": "{id}: identificador repetido en {first} y {second}.",
        "issue.bad_id": "{id}: el identificador no sigue el formato T-NNN.",
        "issue.bad_status": "{id}: estado desconocido '{value}'; se espera uno de {allowed}.",
        "issue.no_status": "{id}: no tiene estado; se espera uno de {allowed}.",
        "issue.cancelled_parent": "{id}: es parte de {ref}, que está cancelada; cancelarla o moverla (decide una persona).",
        "issue.bad_priority": "{id}: prioridad desconocida '{value}'; se espera una de {allowed}.",
        "issue.bad_trigger": "{id}: el disparador '{value}' no empieza con uno de {allowed}.",
        "issue.no_trigger": "{id}: no tiene disparador.",
        "issue.no_order": "{id}: no tiene Orden.",
        "issue.no_done_when": "{id}: no tiene criterio de Terminada cuando.",
        "issue.unknown_dependency": "{id}: depende de {ref}, que no existe.",
        "issue.self_dependency": "{id}: depende de sí misma.",
        "issue.cancelled_dependency": "{id}: depende de {ref}, que está cancelada; cambiar la dependencia o cancelar esta tarea (decide una persona).",
        "issue.unknown_parent": "{id}: es parte de {ref}, que no existe.",
        "issue.cycle": "Dependencia circular: {cycle}.",
        "issue.blocked_without_cause": "{id}: está bloqueada sin causa; se espera una de {allowed}.",
        "issue.bad_cause": "{id}: causa desconocida '{value}'; se espera una de {allowed}.",
        "issue.blocked_without_release": "{id}: está bloqueada y no nombra lo que la destraba (unblocked-by).",
        "issue.blocked_by_task": "{id}: está bloqueada por la tarea {ref}; declararla en depends-on y volver a pendiente.",
        "issue.done_without_evidence": "{id}: está terminada sin Evidencia.",
        "issue.done_with_open_subtasks": "{id}: está terminada y su subtarea {ref} sigue abierta.",
        "issue.released": "{id}: {ref} está {status}; leerla y volver la tarea a pendiente.",
        "issue.partly_released": "{id}: {ref} está {status}; leerla y sacarla de unblocked-by (todavía la destraban {rest}).",
        "issue.bad_due": "{id}: due tiene '{value}'; se espera AAAA-MM-DD.",
    },
}


class Texts:
    def __init__(self, language):
        self.language = language
        self.table = TEXTS[language]

    def get(self, key, /, **values):  # positional-only: a text may take a value called "name"
        return self.table[key].format(**values)

    def status(self, status):
        return self.table.get(f"status.{status}", status)

    def heading(self, section):
        return SECTIONS[section][self.language]


class TaskMap:
    def __init__(self, store, texts):
        self.store, self.texts = store, texts
        loaded, self.load_issues = store.load()
        self.tasks, self.issues = {}, []
        for task in loaded:
            if task.id in self.tasks:
                self.issues.append((ERROR, texts.get("issue.duplicate_id", id=task.id, first=self.tasks[task.id].ref,
                                                     second=task.ref)))
                continue
            self.tasks[task.id] = task
        self.issues += [(ERROR, texts.get(key, **values)) for key, values in self.load_issues]

    # Relations

    def children(self, task_id):
        return sorted((t for t in self.tasks.values() if t.part_of == task_id), key=lambda t: t.number)

    def dependents(self, task_id):
        return sorted((t for t in self.tasks.values() if task_id in t.depends_on), key=lambda t: t.number)

    def status_of(self, task_id):
        task = self.tasks.get(task_id)
        return task.status if task else None

    def open_dependencies(self, task):
        return [ref for ref in task.depends_on if self.status_of(ref) != "done"]

    def open_children(self, task):
        return [child for child in self.children(task.id) if child.status in OPEN_STATUSES]

    def progress(self, task):
        children = self.children(task.id)
        if children:
            return sum(1 for child in children if child.status == "done"), len(children)
        return task.steps

    # Release of blocked tasks

    def releases(self, task):
        """For each thing that releases a blocked task: (ref, status or None, closed)."""
        found = []
        for ref in task.unblocked_by:
            if ID_PATTERN.match(ref):
                status = self.status_of(ref)
                found.append((ref, status, status in CLOSED_STATUSES if status else False))
                continue
            external = self.store.external_status(ref)
            found.append((ref, external[0], external[1]) if external else (ref, None, False))
        return found

    # Views

    def describe(self, task):
        done, total = self.progress(task)
        progress = f", {self.texts.get('progress', done=done, total=total)}" if total else ""
        role = f", {task.role}" if task.role else ""
        priority = f", {task.priority}" if task.priority and task.priority != "normal" else ""
        due = f", due {task.due}" if task.due else ""
        return f"**{task.id}** · {task.title} ({self.texts.status(task.status)}{role}{priority}{due}{progress})"

    def ordered(self, tasks):
        return sorted(tasks, key=lambda t: (PRIORITY_RANK.get(t.priority, 1), t.due or "9999-99-99", t.number))

    def classify(self):
        groups = {"ready": [], "in_progress": [], "subtasks": [], "waiting": [], "blocked": []}
        for task in self.tasks.values():
            if task.status == "in-progress":
                groups["in_progress"].append(task)
            elif task.status == "blocked":
                groups["blocked"].append(task)
            elif task.status == "pending":
                if self.open_dependencies(task):
                    groups["waiting"].append(task)
                elif self.open_children(task):
                    groups["subtasks"].append(task)
                else:
                    groups["ready"].append(task)
        return {key: self.ordered(value) for key, value in groups.items()}

    def render_ready(self):
        texts, groups = self.texts, self.classify()
        out = [f"# {texts.get('ready.title')}", ""]
        for key in ("ready", "in_progress", "subtasks", "waiting", "blocked"):
            out += [f"## {texts.get('ready.' + key)}", ""]
            if not groups[key]:
                out += [texts.get("ready.none"), ""]
                continue
            for task in groups[key]:
                out.append(f"- {self.describe(task)}")
                if key == "waiting":
                    out.append(f"  {texts.get('ready.waits_for', refs=', '.join(self.open_dependencies(task)))}")
                if key == "blocked":
                    out.append("  " + texts.get("ready.blocked_line", cause=task.cause or "—",
                                                by=", ".join(task.unblocked_by) or "—", since=task.last_activity or "—"))
                    releases = self.releases(task)
                    still = [ref for ref, _, closed in releases if not closed]
                    for ref, status, closed in releases:
                        if closed and still:
                            out.append("  " + texts.get("ready.partly_released", ref=ref, status=status, rest=", ".join(still)))
                        elif closed:
                            out.append("  " + texts.get("ready.released", ref=ref, status=status))
                        elif status is None and not ID_PATTERN.match(ref):
                            out.append("  " + texts.get("ready.unknown_ref", ref=ref))
            out.append("")
        return "\n".join(out).rstrip() + "\n"

    def waiting_for_blocked(self):
        """Pending and in-progress tasks that wait, directly or through other tasks, for a blocked task (C-055).

        Returns {task id: sorted ids of the blocked tasks it waits for}. A task waits for its dependencies and,
        when it is a parent, for its subtasks.
        """
        found, visiting = {}, set()

        def reached(task_id):
            if task_id in found:
                return found[task_id]
            task = self.tasks.get(task_id)
            if task is None or task_id in visiting or task.status not in ("pending", "in-progress", "blocked"):
                return set()
            if task.status == "blocked":
                return {task_id}
            visiting.add(task_id)
            before = [ref for ref in task.depends_on] + [child.id for child in self.children(task_id)]
            result = set()
            for ref in before:
                result |= reached(ref)
            visiting.discard(task_id)
            found[task_id] = result
            return result

        for task in self.tasks.values():
            if task.status in ("pending", "in-progress"):
                reached(task.id)
        return {task_id: sorted(refs, key=lambda ref: self.tasks[ref].number) for task_id, refs in found.items() if refs}

    def waves(self):
        """Open tasks that are not blocked, in waves by their dependencies; a parent comes after its subtasks.

        A task that waits for a blocked one stays out of the waves (C-055).
        """
        waiting = self.waiting_for_blocked()
        candidates = {t.id: t for t in self.tasks.values() if t.status in ("pending", "in-progress") and t.id not in waiting}
        level, visiting = {}, set()

        def wave_of(task_id):
            if task_id in level:
                return level[task_id]
            if task_id in visiting:
                return 0
            visiting.add(task_id)
            task = candidates[task_id]
            before = [ref for ref in task.depends_on if ref in candidates]
            before += [child.id for child in self.children(task_id) if child.id in candidates]
            level[task_id] = 1 + max((wave_of(ref) for ref in before), default=0)
            visiting.discard(task_id)
            return level[task_id]

        for task_id in candidates:
            wave_of(task_id)
        waves = {}
        for task_id, n in level.items():
            waves.setdefault(n, []).append(candidates[task_id])
        return [self.ordered(waves[n]) for n in sorted(waves)]

    def render_plan(self):
        texts = self.texts
        out = [f"# {texts.get('plan.title')}", "", texts.get("plan.parallel"), ""]
        shown = set()
        for n, wave in enumerate(self.waves(), start=1):
            out += [f"## {texts.get('plan.wave', n=n)}", ""] + [f"- {self.describe(task)}" for task in wave] + [""]
            shown.update(task.id for task in wave)
        blocked = self.ordered(t for t in self.tasks.values() if t.status == "blocked")
        if blocked:
            out += [f"## {texts.get('plan.blocked')}", ""] + [f"- {self.describe(task)}" for task in blocked] + [""]
            shown.update(task.id for task in blocked)
        waiting = self.waiting_for_blocked()
        if waiting:
            out += [f"## {texts.get('plan.waiting_blocked')}", ""]
            for task in self.ordered(self.tasks[task_id] for task_id in waiting):
                out += [f"- {self.describe(task)}", f"  {texts.get('plan.waits_for', refs=', '.join(waiting[task.id]))}"]
            out.append("")
            shown.update(waiting)
        out += ["```mermaid", "flowchart LR"]
        for task_id in sorted(shown):
            task = self.tasks[task_id]
            label = task.title.replace('"', "'")[:60]
            out.append(f'  {task_id.replace("-", "")}["{task_id} · {label}"]')
        for task_id in sorted(shown):
            task = self.tasks[task_id]
            for ref in task.depends_on:
                if ref in shown:
                    out.append(f"  {ref.replace('-', '')} --> {task_id.replace('-', '')}")
            if task.part_of in shown:
                out.append(f"  {task_id.replace('-', '')} -.-> {task.part_of.replace('-', '')}")
        out += ["```", ""]
        return "\n".join(out)

    def render_show(self, task_id):
        texts = self.texts
        task = self.tasks.get(task_id)
        if task is None:
            return texts.get("show.unknown", id=task_id)
        out = [task.source.rstrip(), ""]

        def listing(title, items):
            nonlocal out
            if items:
                out += [f"## {title}", ""] + [f"- {item}" for item in items] + [""]

        listing(texts.get("show.parent"), [self.describe(self.tasks[task.part_of])] if task.part_of in self.tasks else [])
        listing(texts.get("show.depends_on"),
                [self.describe(self.tasks[ref]) if ref in self.tasks else ref for ref in task.depends_on])
        listing(texts.get("show.subtasks"), [self.describe(child) for child in self.children(task_id)])
        listing(texts.get("show.dependents"), [self.describe(other) for other in self.dependents(task_id)])
        return "\n".join(out).rstrip() + "\n"

    # Checks

    def check(self):
        texts, issues = self.texts, list(self.issues)

        def add(severity, key, **values):
            issues.append((severity, texts.get(key, **values)))

        for task in sorted(self.tasks.values(), key=lambda t: t.number):
            tid = task.id
            if not ID_PATTERN.match(tid):
                add(ERROR, "issue.bad_id", id=tid)
            if not task.status:
                add(ERROR, "issue.no_status", id=tid, allowed=", ".join(STATUSES))
            elif task.status not in STATUSES:
                add(ERROR, "issue.bad_status", id=tid, value=task.status, allowed=", ".join(STATUSES))
            if task.priority not in PRIORITIES:
                add(ERROR, "issue.bad_priority", id=tid, value=task.priority, allowed=", ".join(PRIORITIES))
            if task.due and not _is_date(task.due):
                add(ERROR, "issue.bad_due", id=tid, value=task.due)
            if not task.trigger:
                add(WARNING, "issue.no_trigger", id=tid)
            elif task.trigger_kind not in TRIGGER_KINDS:
                add(ERROR, "issue.bad_trigger", id=tid, value=task.trigger, allowed=", ".join(TRIGGER_KINDS))
            if task.status in OPEN_STATUSES:
                if not task.section("order"):
                    add(WARNING, "issue.no_order", id=tid)
                if not task.section("done_when"):
                    add(WARNING, "issue.no_done_when", id=tid)
            for ref in task.depends_on:
                if ref == tid:
                    add(ERROR, "issue.self_dependency", id=tid)
                elif ref not in self.tasks:
                    add(ERROR, "issue.unknown_dependency", id=tid, ref=ref)
                elif self.tasks[ref].status == "cancelled" and task.status in OPEN_STATUSES:
                    add(ERROR, "issue.cancelled_dependency", id=tid, ref=ref)
            if task.part_of and task.part_of not in self.tasks:
                add(ERROR, "issue.unknown_parent", id=tid, ref=task.part_of)
            elif task.part_of and self.tasks[task.part_of].status == "cancelled" and task.status in OPEN_STATUSES:
                add(WARNING, "issue.cancelled_parent", id=tid, ref=task.part_of)
            if task.status == "blocked":
                if not task.cause:
                    add(ERROR, "issue.blocked_without_cause", id=tid, allowed=", ".join(CAUSES))
                elif task.cause not in CAUSES:
                    add(ERROR, "issue.bad_cause", id=tid, value=task.cause, allowed=", ".join(CAUSES))
                if not task.unblocked_by:
                    add(ERROR, "issue.blocked_without_release", id=tid)
                releases = self.releases(task)
                still = [ref for ref, _, closed in releases if not closed]
                for ref, status, closed in releases:
                    if ID_PATTERN.match(ref):
                        add(WARNING, "issue.blocked_by_task", id=tid, ref=ref)
                    elif closed and still:
                        add(WARNING, "issue.partly_released", id=tid, ref=ref, status=status, rest=", ".join(still))
                    elif closed:
                        add(WARNING, "issue.released", id=tid, ref=ref, status=status)
            if task.status == "done":
                if not task.section("evidence"):
                    add(ERROR, "issue.done_without_evidence", id=tid)
                for child in self.open_children(task):
                    add(ERROR, "issue.done_with_open_subtasks", id=tid, ref=child.id)
        issues += [(ERROR, texts.get("issue.cycle", cycle=" → ".join(cycle))) for cycle in self.cycles()]
        return issues

    def cycles(self):
        """Cycles through depends-on and part-of (a parent waits for its subtasks)."""
        edges = {tid: [ref for ref in t.depends_on if ref in self.tasks] for tid, t in self.tasks.items()}
        for tid, task in self.tasks.items():
            if task.part_of in self.tasks:
                edges[task.part_of].append(tid)
        found, state = [], {}

        def visit(node, stack):
            state[node] = "visiting"
            stack.append(node)
            for nxt in edges.get(node, []):
                if state.get(nxt) == "visiting":
                    found.append(stack[stack.index(nxt):] + [nxt])
                elif nxt not in state:
                    visit(nxt, stack)
            stack.pop()
            state[node] = "done"

        for node in sorted(edges):
            if node not in state:
                visit(node, [])
        return found


def _is_date(value):
    try:
        datetime.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def as_list(value):
    return [item.strip() for item in (value or "").split(",") if item.strip()]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Task map: tasks with dependencies, subtasks, plan and checks.")
    parser.add_argument("--lang", choices=LANGUAGES, help="language of the generated text (default: detected)")
    parser.add_argument("--root", default=".", help="project root (default: current folder)")
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("new", help="create a task")
    new.add_argument("title")
    new.add_argument("--trigger", help='what set it in motion: "<kind> <reference>", kind one of ' + ", ".join(TRIGGER_KINDS))
    new.add_argument("--order", help="the instruction, in the imperative")
    new.add_argument("--depends-on", default="")
    new.add_argument("--part-of", default="")
    new.add_argument("--role", default="")
    new.add_argument("--skills", default="")
    new.add_argument("--priority", choices=PRIORITIES, default="normal")
    new.add_argument("--due", default="")
    sub.add_parser("ready", help="what can be started, what is in progress, waiting and blocked")
    sub.add_parser("plan", help="waves of tasks by their dependencies; writes tasks/PLAN.md")
    show = sub.add_parser("show", help="a task with its dependencies, subtasks and what waits for it")
    show.add_argument("id")
    sub.add_parser("check", help="validate the tasks")
    args = parser.parse_args(argv)

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    store = FileStore(Path(args.root) / TASKS_FOLDER)
    language = args.lang or store.detect_language(LANGUAGES) or DEFAULT_LANGUAGE
    texts = Texts(language)

    if args.command == "new":
        known = {task.id for task in store.load()[0]}
        for ref in as_list(args.depends_on) + as_list(args.part_of):
            if ref not in known:
                print(texts.get("new.unknown_ref", ref=ref), file=sys.stderr)
                return 1
        fields = dict(title=args.title, trigger=args.trigger, order=args.order, depends_on=as_list(args.depends_on),
                      part_of=args.part_of, role=args.role, skills=as_list(args.skills), priority=args.priority,
                      due=args.due)
        task_id, path = store.create(fields, datetime.date.today().isoformat(), texts)
        print(texts.get("created", path=path))
        return 0
    tasks = TaskMap(store, texts)
    if args.command == "ready":
        print(tasks.render_ready(), end="")
        return 0
    if args.command == "plan":
        content = tasks.render_plan()
        print(content, end="")
        print(texts.get("plan.written", path=store.write_plan(content)))
        return 0
    if args.command == "show":
        output = tasks.render_show(args.id)
        print(output, end="" if output.endswith("\n") else "\n")
        return 0 if args.id in tasks.tasks else 1
    issues = tasks.check()
    for severity, text in sorted(issues, key=lambda item: item[0] != ERROR):
        print(f"{severity.upper()}: {text}")
    errors = sum(1 for severity, _ in issues if severity == ERROR)
    print(texts.get("check.summary", tasks=len(tasks.tasks), errors=errors, warnings=len(issues) - errors))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
