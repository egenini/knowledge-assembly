"""Validation rules of the artifact index: the check command.

They run on the same index as the queries (artifact_index.Index) and on what
the store says of the catalog. Each finding is an error or a warning, with a
code, the artifact it concerns, the values of its message and where it is.
The families: graph, currency, catalog, structure against the rules each type
declares in the configuration, gross coverage (a current requirement that
no test case verifies) and fine coverage (an acceptance criterion, a rule or an
operation that the coverage of its test cases does not name). Requires Python
3.8 or later; only the standard library is used.
"""

import datetime
import re

from index_model import MENTIONS, titles

ERROR, WARNING = "error", "warning"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
WHEN_STATUS = "when-status"
LOOKS_LIKE_PATH = re.compile(r"^[^\s]+(/[^\s]*|\.[A-Za-z0-9]+)$")
EMPTY_CELLS = {"", "-", "—", "–"}

CHECK_TEXTS = {
    "en": {
        "check.title": "Check of the artifacts",
        "check.scope": "Scope: {refs} and what they reference. Artifacts checked: {n}.",
        "check.all": "Scope: the whole project. Artifacts checked: {n}.",
        "check.errors": "Errors",
        "check.warnings": "Warnings",
        "check.none": "No findings.",
        "check.totals": "Errors: {errors}. Warnings: {warnings}.",
        "broken-reference": "{relation} to {target}, which does not exist",
        "wrong-target-type": "{relation} names {target}, which is {actual}; expected {expected} (read as a mention)",
        "broken-source": "names {source} in {field}, and {source} does not exist",
        "duplicate-id": "is {first} in {first_ref} and {second} in {second_ref}",
        "no-id": "{file}: no identifier of {type} found",
        "unreadable": "{file}: cannot be read ({error})",
        "no-registry": "the consumer registry folder {path} does not exist",
        "replacement-cycle": "the chain of replacements returns to it: {chain}",
        "reference-to-obsolete": "{relation} to {target}, which is obsolete{replacement}",
        "mention-of-obsolete": "mentions {target}, which is obsolete{replacement}",
        "replacement-hint": "; its current replacement is {id}",
        "obsolete-without-replacement": "is {status} and names no replacement",
        "catalog-obsolete-without-replacement": "is listed as obsolete in the catalog with no replacement and without saying it has none",
        "replacement-not-current": "is obsolete and its chain of replacements reaches no current artifact: {chain}",
        "bad-date": "field {field} has '{value}'; expected YYYY-MM-DD",
        "catalog-bad-date": "the catalog gives the date '{value}'; expected YYYY-MM-DD",
        "retirement-passed": "its retirement date {date} has passed and current artifacts still reference it: {users}",
        "catalog-missing": "the catalog {ref} is configured and does not exist",
        "not-in-catalog": "is not in the catalog",
        "catalog-location-missing": "the catalog locates it in {location}, which does not exist",
        "catalog-currency-mismatch": "the catalog says '{currency}' and its header says '{status}'",
        "missing-field": "the header has no {field}",
        "bad-status": "status '{status}' is not one of {allowed}",
        "missing-block": "has no block {block}",
        "file-name": "the file name {file} does not start with its identifier",
        "not-verified": "no current test case verifies it ({relations})",
        "element-not-verified": "{element} '{name}' is not named in the coverage of {sources}",
    },
    "es": {
        "check.title": "Validación de los artefactos",
        "check.scope": "Alcance: {refs} y lo que referencian. Artefactos validados: {n}.",
        "check.all": "Alcance: todo el proyecto. Artefactos validados: {n}.",
        "check.errors": "Errores",
        "check.warnings": "Avisos",
        "check.none": "Sin hallazgos.",
        "check.totals": "Errores: {errors}. Avisos: {warnings}.",
        "broken-reference": "{relation} hacia {target}, que no existe",
        "wrong-target-type": "{relation} nombra a {target}, que es {actual}; se espera {expected} (se lee como mención)",
        "broken-source": "nombra a {source} en {field}, y {source} no existe",
        "duplicate-id": "es {first} en {first_ref} y {second} en {second_ref}",
        "no-id": "{file}: no se encontró un identificador de {type}",
        "unreadable": "{file}: no se puede leer ({error})",
        "no-registry": "no existe la carpeta del registro de consumidores {path}",
        "replacement-cycle": "la cadena de reemplazos vuelve a él: {chain}",
        "reference-to-obsolete": "{relation} hacia {target}, que es obsoleto{replacement}",
        "mention-of-obsolete": "menciona {target}, que es obsoleto{replacement}",
        "replacement-hint": "; su reemplazo vigente es {id}",
        "obsolete-without-replacement": "está {status} y no nombra un reemplazo",
        "catalog-obsolete-without-replacement": "figura como obsoleto en el catálogo sin reemplazo y sin decir que no lo tiene",
        "replacement-not-current": "es obsoleto y su cadena de reemplazos no llega a un artefacto vigente: {chain}",
        "bad-date": "el campo {field} tiene '{value}'; se espera AAAA-MM-DD",
        "catalog-bad-date": "el catálogo da la fecha '{value}'; se espera AAAA-MM-DD",
        "retirement-passed": "su fecha de retiro {date} ya pasó y artefactos vigentes todavía lo referencian: {users}",
        "catalog-missing": "el catálogo {ref} está configurado y no existe",
        "not-in-catalog": "no figura en el catálogo",
        "catalog-location-missing": "el catálogo lo ubica en {location}, que no existe",
        "catalog-currency-mismatch": "el catálogo dice '{currency}' y su encabezado dice '{status}'",
        "missing-field": "el encabezado no tiene {field}",
        "bad-status": "el estado '{status}' no es uno de {allowed}",
        "missing-block": "no tiene el bloque {block}",
        "file-name": "el nombre del archivo {file} no empieza con su identificador",
        "not-verified": "ningún caso de prueba vigente lo verifica ({relations})",
        "element-not-verified": "{element} '{name}' no figura en la cobertura de {sources}",
    },
}

ISSUE_CHECKS = {
    "issue.duplicate": (ERROR, "duplicate-id"),
    "issue.no_id": (WARNING, "no-id"),
    "issue.unreadable": (WARNING, "unreadable"),
    "issue.no_registry": (WARNING, "no-registry"),
    "issue.wrong_target": (WARNING, "wrong-target-type"),
}


def block_titles(block):
    if isinstance(block, dict):
        return [str(value) for key, value in block.items() if key != WHEN_STATUS]
    return titles(block)


class Checker:
    def __init__(self, index, config, today=None):
        self.index = index
        self.config = config
        self.store = index.store
        self.today = today or datetime.date.today().isoformat()
        self.findings = []
        status = config.get("status") or {}
        self.status_field = status.get("field", "status")
        self.needs_replacement = {str(value).lower() for value in status.get("needs-replacement", [])}
        self.retirement_field = status.get("retirement-field")
        self.rules = {}
        for spec in config.get("types", []):
            key = spec.get("prefix") or spec.get("id") or spec.get("type")
            self.rules[key] = spec
        code = config.get("code") or {}
        if code.get("component-rules"):
            self.rules[code.get("component-type", "ImplementationSpecification")] = code["component-rules"]

    def add(self, severity, code, artifact_id, where, **values):
        self.findings.append({"severity": severity, "code": code, "id": artifact_id,
                              "location": where.to_dict() if where is not None else None, "values": values})

    def first_location(self, artifact_id):
        artifact = self.index.artifacts.get(artifact_id)
        return artifact.locations[0] if artifact and artifact.locations else None

    def replacement_hint(self, artifact_id, texts):
        current = self.index.current_of(artifact_id)
        return texts.get("replacement-hint", id=current) if current else ""

    def run(self, texts, scope=None):
        self.check_issues()
        self.check_graph(texts)
        self.check_currency()
        self.check_catalog()
        self.check_structure()
        self.check_coverage()
        self.check_fine_coverage(texts)
        if scope is not None:
            self.findings = [finding for finding in self.findings if finding["id"] in scope]
        order = {ERROR: 0, WARNING: 1}
        self.findings.sort(key=lambda finding: (order[finding["severity"]], finding["id"], finding["code"]))
        return self.findings

    # Families

    def check_issues(self):
        for key, values in self.index.issues:
            if key not in ISSUE_CHECKS:
                continue
            severity, code = ISSUE_CHECKS[key]
            artifact_id = values.get("id", "")
            where = values.get("at") or (self.first_location(artifact_id) if artifact_id else None)
            self.add(severity, code, artifact_id, where, **{name: value for name, value in values.items() if name != "at"})

    def check_graph(self, texts):
        index = self.index
        for relation in index.relations:
            source_known, target_known = relation.source in index.artifacts, relation.target in index.artifacts
            if relation.name == MENTIONS:
                if source_known and target_known and index.is_obsolete(relation.target) and not index.is_obsolete(relation.source):
                    self.add(WARNING, "mention-of-obsolete", relation.source, relation.location, target=relation.target,
                             replacement=self.replacement_hint(relation.target, texts))
                continue
            if not target_known and not index.is_external(relation.target):
                if source_known:
                    self.add(ERROR, "broken-reference", relation.source, relation.location,
                             relation=relation.name, target=relation.target)
            elif not source_known and not index.is_external(relation.source):
                self.add(ERROR, "broken-source", relation.target, relation.location,
                         field=relation.location.block or relation.name, source=relation.source)
            elif (relation.name != index.replacement and source_known and target_known
                  and index.is_obsolete(relation.target) and not index.is_obsolete(relation.source)):
                self.add(WARNING, "reference-to-obsolete", relation.source, relation.location, relation=relation.name,
                         target=relation.target, replacement=self.replacement_hint(relation.target, texts))
        replaced_by = {}
        for relation in index.relations:
            if relation.name == index.replacement:
                replaced_by.setdefault(relation.target, []).append(relation.source)
        reported = set()
        for start in replaced_by:
            path, current = [start], start
            while current in replaced_by:
                current = replaced_by[current][0]
                if current in path:
                    cycle = path[path.index(current):] + [current]
                    if not reported.intersection(cycle):
                        reported.update(cycle)
                        self.add(ERROR, "replacement-cycle", current, self.first_location(current), chain=" → ".join(cycle))
                    break
                path.append(current)

    def check_currency(self):
        index = self.index
        for artifact_id, artifact in index.artifacts.items():
            if index.is_obsolete(artifact_id):
                has_replacement = any(relation.name == index.replacement for relation in index.incoming[artifact_id])
                if artifact.status.lower() in self.needs_replacement and not has_replacement:
                    self.add(ERROR, "obsolete-without-replacement", artifact_id, self.first_location(artifact_id),
                             status=artifact.status)
                elif has_replacement:
                    chain = index.replacement_chain(artifact_id)
                    if chain and index.is_obsolete(chain[-1]):
                        self.add(WARNING, "replacement-not-current", artifact_id, self.first_location(artifact_id),
                                 chain=" → ".join([artifact_id] + chain))
            rules = self.rules.get(artifact.type_key) or {}
            for field_name in rules.get("date-fields", []):
                value = artifact.fields.get(field_name)
                if isinstance(value, str) and value and not DATE.match(value):
                    self.add(ERROR, "bad-date", artifact_id, self.first_location(artifact_id), field=field_name, value=value)
            if self.retirement_field:
                value = artifact.fields.get(self.retirement_field)
                if isinstance(value, str) and DATE.match(value) and value < self.today:
                    users = sorted({relation.source for relation in index.incoming[artifact_id]
                                    if relation.name not in (MENTIONS, index.replacement)
                                    and relation.source in index.artifacts and not index.is_obsolete(relation.source)})
                    if users:
                        self.add(ERROR, "retirement-passed", artifact_id, self.first_location(artifact_id),
                                 date=value, users=", ".join(users))
                elif isinstance(value, str) and value and not DATE.match(value):
                    self.add(ERROR, "bad-date", artifact_id, self.first_location(artifact_id),
                             field=self.retirement_field, value=value)

    def check_catalog(self):
        catalog = self.store.catalog()
        if not catalog["configured"]:
            return
        if not catalog["found"]:
            self.add(WARNING, "catalog-missing", "", None, ref=catalog["ref"])
            return
        index = self.index
        listed = {entry["id"] for entry in catalog["entries"]} | {row["id"] for row in catalog["obsolete"]}
        obsolete_values = index.obsolete_values
        for artifact_id, artifact in index.artifacts.items():
            if artifact.kind == "file" and artifact_id not in listed:
                self.add(WARNING, "not-in-catalog", artifact_id, self.first_location(artifact_id))
        for entry in catalog["entries"]:
            location = entry["location"]
            if location and LOOKS_LIKE_PATH.match(location) and not self.store.exists(location):
                self.add(ERROR, "catalog-location-missing", entry["id"], entry["at"], location=location)
            artifact = index.artifacts.get(entry["id"])
            header_status = artifact.fields.get(self.status_field) if artifact else None
            if isinstance(header_status, str) and header_status and entry["currency"]:
                if (entry["currency"].lower() in obsolete_values) != (header_status.lower() in obsolete_values):
                    self.add(WARNING, "catalog-currency-mismatch", entry["id"], entry["at"],
                             currency=entry["currency"], status=header_status)
        for row in catalog["obsolete"]:
            if row["replacement"] in EMPTY_CELLS:
                self.add(ERROR, "catalog-obsolete-without-replacement", row["id"], row["at"])
            if row["date"] and row["date"] not in EMPTY_CELLS and not DATE.match(row["date"]):
                self.add(ERROR, "catalog-bad-date", row["id"], row["at"], value=row["date"])

    def check_structure(self):
        for artifact_id, artifact in self.index.artifacts.items():
            if artifact.kind not in ("file", "fixed", "component") or self.index.is_obsolete(artifact_id):
                continue  # an obsolete artifact keeps its content as history
            rules = self.rules.get(artifact.type_key) or {}
            location = self.first_location(artifact_id)
            markdown = location is not None and location.ref.lower().endswith((".md", ".markdown"))
            for field_name in rules.get("required-fields", []):
                if field_name not in artifact.fields or artifact.fields[field_name] in ("", []):
                    if markdown:
                        self.add(ERROR, "missing-field", artifact_id, location, field=field_name)
            allowed = rules.get("statuses")
            status = artifact.fields.get(self.status_field)
            if allowed and isinstance(status, str) and status and status not in allowed:
                self.add(ERROR, "bad-status", artifact_id, location, status=status, allowed=", ".join(allowed))
            if markdown:
                headings = {title.lower() for _, title in artifact.headings}
                for block in rules.get("required-blocks", []):
                    when = block.get(WHEN_STATUS) if isinstance(block, dict) else None
                    if when and status not in when:
                        continue
                    names = block_titles(block)
                    if not any(name.lower() in headings for name in names):
                        self.add(ERROR, "missing-block", artifact_id, location, block=" / ".join(names))
                file_name = location.ref.rsplit("/", 1)[-1]
                if (artifact.kind == "file" and rules.get("id-in-file-name", True)
                        and not re.match(re.escape(artifact_id) + r"(?!\d)", file_name)):
                    self.add(WARNING, "file-name", artifact_id, location, file=file_name)

    def check_coverage(self):
        coverage = self.config.get("coverage") or {}
        types, relations = set(coverage.get("types", [])), set(coverage.get("relations", []))
        statuses = {str(value).lower() for value in coverage.get("statuses", [])}
        if not types or not relations:
            return
        index = self.index
        for artifact_id, artifact in index.artifacts.items():
            if artifact.type_key not in types and artifact.type not in types:
                continue
            if index.is_obsolete(artifact_id) or (statuses and artifact.status.lower() not in statuses):
                continue
            verified = any(relation.name in relations and relation.source in index.artifacts
                           and not index.is_obsolete(relation.source) for relation in index.incoming[artifact_id])
            if not verified:
                self.add(WARNING, "not-verified", artifact_id, self.first_location(artifact_id),
                         relations=", ".join(sorted(relations)))

    def check_fine_coverage(self, texts):
        """Each element (criterion, rule, operation) named in the coverage of a case that verifies its artifact (C-040)."""
        coverage = self.config.get("coverage") or {}
        relations = set(coverage.get("relations", []))
        if not relations or not hasattr(self.store, "elements"):
            return
        gross_types = set(coverage.get("types", []))
        blocks = {spec["name"]: titles(spec["block"]) for spec in self.config.get("relations", [])
                  if spec.get("name") in relations and spec.get("block")}
        index = self.index
        for spec in coverage.get("fine", []):
            types = set(spec.get("types", []))
            statuses = {str(value).lower() for value in spec.get("statuses", [])}
            label = spec.get("element", "element")
            if isinstance(label, dict):
                label = label.get(texts.language) or next(iter(label.values()), "element")
            pattern = spec.get("name-pattern", "{name}")
            for artifact_id, artifact in index.artifacts.items():
                if artifact.type_key not in types and artifact.type not in types:
                    continue
                if index.is_obsolete(artifact_id) or (statuses and artifact.status.lower() not in statuses):
                    continue
                sources = sorted({relation.source for relation in index.incoming[artifact_id]
                                  if relation.name in relations and relation.source in index.artifacts
                                  and not index.is_obsolete(relation.source)})
                if not sources and (artifact.type_key in gross_types or artifact.type in gross_types):
                    continue  # gross coverage already warns about it
                lines = []
                for source in sources:
                    names = [name for relation in index.incoming[artifact_id] if relation.source == source
                             for name in blocks.get(relation.name, [])]
                    lines += self.store.block_lines(source, names or None)
                own_id = re.compile(r"(?<![\w-])" + re.escape(artifact_id) + r"(?![\w-])")
                lines = [line for line in lines if own_id.search(line)]
                for name in self.store.elements(artifact_id, spec):
                    named = re.compile(r"(?<!\w)" + pattern.replace("{name}", re.escape(name)) + r"(?!\w)", re.I)
                    if not any(named.search(line) for line in lines):
                        self.add(WARNING, "element-not-verified", artifact_id, self.first_location(artifact_id),
                                 element=label, name=name, sources=", ".join(sources) or "-")
