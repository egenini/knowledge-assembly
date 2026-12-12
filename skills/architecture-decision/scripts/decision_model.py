"""Storage-independent model of an architecture decision (DecisiónArquitectura).

A store reads and writes decisions in one support (files, a model, a database)
and hands the rules Decision objects; the rules never see the support.
Requires Python 3.8 or later; only the standard library is used.
"""

import re
from dataclasses import dataclass, field

ID_PATTERN = re.compile(r"^DA-(\d+)$")

# Status values follow Nygard's ADR lifecycle. Only a person sets "accepted".
STATUSES = ("proposed", "accepted", "deprecated", "superseded")

# Body sections, with their heading per language. Stores read both languages.
SECTIONS = {
    "context": {"en": "Context", "es": "Contexto"},
    "options": {"en": "Considered options", "es": "Opciones consideradas"},
    "decision": {"en": "Decision", "es": "Decisión"},
    "rationale": {"en": "Rationale", "es": "Justificación"},
    "consequences": {"en": "Consequences", "es": "Consecuencias"},
}

# Sections every decision fills; "options" is conditional (more than one viable option).
REQUIRED_SECTIONS = ("context", "decision", "rationale", "consequences")


@dataclass
class Decision:
    id: str
    title: str
    status: str
    date: str
    replaces: list = field(default_factory=list)
    replaced_by: str = ""
    related: list = field(default_factory=list)
    sections: dict = field(default_factory=dict)  # section key (see SECTIONS) -> content
    ref: str = ""  # where the store keeps it (a file name, a URL, a key)

    @property
    def number(self):
        match = ID_PATTERN.match(self.id)
        return int(match.group(1)) if match else 0

    def section(self, key):
        return self.sections.get(key, "")
