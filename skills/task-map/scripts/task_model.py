"""Storage-independent model of a task, shared by the rules of task_map.py and by its stores.

A store reads and writes tasks in one support (files, an issue tracker, a database)
and hands the rules Task objects; the rules never see the support.
Requires Python 3.8 or later; only the standard library is used.
"""

import re
from dataclasses import dataclass, field

ID_PATTERN = re.compile(r"^T-(\d+)$")
ID_FORMAT = "T-{:03d}"
LOG_DATE_PATTERN = re.compile(r"^\s*-\s*(\d{4}-\d{2}-\d{2})", re.M)
STEP_PATTERN = re.compile(r"^\s*[-*+]\s+\[([ xX])\]\s+", re.M)

STATUSES = ("pending", "in-progress", "blocked", "done", "cancelled")
OPEN_STATUSES = ("pending", "in-progress", "blocked")
CLOSED_STATUSES = ("done", "cancelled")
PRIORITIES = ("high", "normal", "low")
# What set a task in motion: another task, a person, a decision, an event or a schedule.
TRIGGER_KINDS = ("task", "person", "decision", "event", "schedule")
# Why a blocked task stopped (C-048): an external wait, or what the work ran into.
CAUSES = ("external", "missing", "contradiction", "ambiguity", "scope", "failure")

# Sections of a task, with their heading per language. Stores read both languages.
SECTIONS = {
    "order": {"en": "Order", "es": "Orden"},
    "done_when": {"en": "Done when", "es": "Terminada cuando"},
    "steps": {"en": "Steps", "es": "Pasos"},
    "log": {"en": "Log", "es": "Registro"},
    "evidence": {"en": "Evidence", "es": "Evidencia"},
}


def id_number(task_id):
    """Number of a task id (T-NNN); 0 when it does not follow the pattern."""
    match = ID_PATTERN.match(task_id or "")
    return int(match.group(1)) if match else 0


def format_id(number):
    return ID_FORMAT.format(number)


@dataclass
class Task:
    id: str
    title: str
    status: str
    trigger: str  # "<kind> <reference>", for example "decision C-041" or "person Ana"
    depends_on: list
    part_of: str
    role: str
    skills: list
    priority: str
    due: str
    cause: str  # only when blocked
    unblocked_by: list  # only when blocked: ids or names of what releases it
    created: str
    sections: dict  # section key (see SECTIONS) -> content
    source: str  # the whole task as the store keeps it
    ref: str  # where the store keeps it (a file name, a URL, a key)
    modified: float = 0.0
    component: str = ""  # optional: the component folder the task works on, relative to the project root
    assignee: str = ""  # optional: the person who does it, when the organization assigns one
    extra: dict = field(default_factory=dict)

    @property
    def number(self):
        return id_number(self.id)

    @property
    def trigger_kind(self):
        return (self.trigger.split(None, 1) or [""])[0].lower()

    @property
    def last_activity(self):
        """Latest date in the log (for a blocked task, when it stopped), falling back to the creation date."""
        dates = LOG_DATE_PATTERN.findall(self.section("log"))
        return max(dates) if dates else self.created

    @property
    def steps(self):
        """(done, total) of the steps written with checkboxes."""
        marks = STEP_PATTERN.findall(self.section("steps"))
        return sum(1 for mark in marks if mark.strip()), len(marks)

    def section(self, section):
        return self.sections.get(section, "")
