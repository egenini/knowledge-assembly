"""Storage-independent model of a question, shared by the rules of question_map.py and by its stores.

A store reads and writes questions in one support (files, a model, a database)
and hands the rules Question objects; the rules never see the support.
Requires Python 3.8 or later; only the standard library is used.
"""

import re
from dataclasses import dataclass

ID_PATTERN = re.compile(r"^C-(\d+)$")
PROJECT_KEY_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]*$")
PROJECT_SEPARATOR = "/"  # joins project keys into a project path and a path with a local id (product/module-x/C-003)
ID_FORMAT = "C-{:03d}"
LOG_DATE_PATTERN = re.compile(r"^\s*-\s*(\d{4}-\d{2}-\d{2})", re.M)

# Sections of a question, with their heading per language. Stores read both languages.
SECTIONS = {
    "context": {"en": "Context", "es": "Contexto"},
    "current_state": {"en": "Current state", "es": "Estado actual"},
    "positions": {"en": "Positions", "es": "Posiciones"},
    "decision": {"en": "Decision", "es": "Decisión"},
    "log": {"en": "Log", "es": "Registro"},
    "pending": {"en": "Pending", "es": "Pendientes"},
    "effect": {"en": "Expected effect", "es": "Efecto esperado"},
    "replaces": {"en": "Replaces", "es": "Reemplaza"},
}
# Lines of the Decision block that go with its answer (C-071), with their label per language.
DECISION_LINES = {
    "reason": {"en": "Reason", "es": "Motivo"},
    "changer": {"en": "Can be changed by", "es": "La puede cambiar"},
    "applies": {"en": "Applies to", "es": "Se aplica a"},
    "reconsider": {"en": "Reconsider if", "es": "Se reconsidera si"},
}
# The ones a decision needs: new leaves their place and check asks for them. The others are optional (C-074).
DECISION_REQUIRED = ("reason", "changer")
# Lines of the Expected effect block (C-056), with their label per language.
EFFECT_LINES = {
    "signal": {"en": "Signal", "es": "Señal"},
    "change": {"en": "Change", "es": "Cambio"},
    "expected": {"en": "Expected", "es": "Se espera"},
    "review": {"en": "Review", "es": "Se revisa"},
    "result": {"en": "Result", "es": "Resultado"},
}


def id_number(question_id):
    """Number of a question id (C-NNN); 0 when it does not follow the pattern."""
    match = ID_PATTERN.match(question_id or "")
    return int(match.group(1)) if match else 0


def format_id(number):
    return ID_FORMAT.format(number)


def split_ref(ref):
    """Split a question reference into (project path, local id); the path is empty for a local id."""
    path, _, local_id = (ref or "").strip().rpartition(PROJECT_SEPARATOR)
    return path, local_id


def qualify(project_path, question_id):
    """Reference to a question of another project: its project path and its local id."""
    return f"{project_path}{PROJECT_SEPARATOR}{question_id}"


@dataclass
class Question:
    id: str
    question: str
    status: str
    arises_from: str
    depends_on: list
    created: str
    sections: dict  # section key (see SECTIONS) -> content
    source: str  # the whole question as the store keeps it; shown when resuming
    ref: str  # where the store keeps it (a file name, a URL, a key); used for links
    modified: float  # last modification time; breaks ties between equal dates
    role: str = ""  # role that owns the topic, free text; empty when no single role owns it

    @property
    def number(self):
        return id_number(self.id)

    @property
    def last_activity(self):
        """Latest date in the log, falling back to the creation date; the modification time breaks ties."""
        dates = LOG_DATE_PATTERN.findall(self.section("log"))
        if self.created:
            dates.append(self.created)
        return (max(dates) if dates else "", self.modified)

    def section(self, section):
        return self.sections.get(section, "")
