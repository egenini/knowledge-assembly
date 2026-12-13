"""Rules of the authority guard: which changes to an artifact only a person may accept.

The rules are independent of where the change comes from. They receive the path of
the artifact, its text before the change and its text after it, and return the
authority changes found. Reading the hook input and the files is done by the
adapter (authority_guard.py).

Requires Python 3.8 or later; only the standard library is used.
"""

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional


@dataclass(frozen=True)
class AuthorityRule:
    artifact: str
    sheet: str
    path: "re.Pattern"
    pattern: "re.Pattern"
    authority_states: frozenset
    exclude: tuple = ()  # paths the rule does not cover, such as test fixtures
    recipient_field: Optional["re.Pattern"] = None  # header field that records the recipient check
    recipient_states: frozenset = frozenset()  # states that call for the recipient check


def covers(rule: AuthorityRule, path: str) -> bool:
    """True when the rule applies to the path (forward slashes) and no exclusion matches it."""
    return bool(rule.path.search(path)) and not any(pattern.search(path) for pattern in rule.exclude)


@dataclass(frozen=True)
class AuthorityChange:
    artifact: str
    path: str
    previous_state: Optional[str]
    new_state: str
    missing_recipient_check: bool = False  # the new state calls for a recipient check that the text does not record


def load_rules(rules_path: Path) -> List[AuthorityRule]:
    data = json.loads(rules_path.read_text(encoding="utf-8"))
    exclude = tuple(re.compile(pattern) for pattern in data.get("exclude", []))
    rules = []
    for entry in data.get("rules", []):
        recipient = entry.get("recipient_check") or {}
        rules.append(AuthorityRule(
            artifact=entry["artifact"],
            sheet=entry.get("sheet", ""),
            path=re.compile(entry["path"]),
            pattern=re.compile(entry["pattern"], re.MULTILINE),
            authority_states=frozenset(state.lower() for state in entry["authority_states"]),
            exclude=exclude,
            recipient_field=(re.compile(r"^" + re.escape(recipient["field"]) + r":[ \t]*\S", re.MULTILINE)
                             if recipient.get("field") else None),
            recipient_states=frozenset(state.lower() for state in recipient.get("states", [])),
        ))
    return rules


def normalize_path(path: str) -> str:
    return path.replace("\\", "/")


def first_state(rule: AuthorityRule, text: Optional[str]) -> Optional[str]:
    if text is None:
        return None
    match = rule.pattern.search(text)
    return match.group(1) if match else None


def header_of(text: str) -> str:
    """The YAML header of a Markdown artifact, or the whole text when it has none."""
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?$", text, re.DOTALL | re.MULTILINE)
    return match.group(1) if match else text


def authority_changes(rules: List[AuthorityRule], path: str, old_text: Optional[str], new_text: str) -> List[AuthorityChange]:
    """Return the changes that move an artifact into a state that carries authority."""
    normalized = normalize_path(path)
    changes = []
    for rule in rules:
        if not covers(rule, normalized):
            continue
        new_state = first_state(rule, new_text)
        if new_state is None or new_state.lower() not in rule.authority_states:
            continue
        previous_state = first_state(rule, old_text)
        if previous_state is not None and previous_state.lower() == new_state.lower():
            continue
        missing = (rule.recipient_field is not None and new_state.lower() in rule.recipient_states
                   and not rule.recipient_field.search(header_of(new_text)))
        changes.append(AuthorityChange(rule.artifact, normalized, previous_state, new_state, missing))
    return changes
