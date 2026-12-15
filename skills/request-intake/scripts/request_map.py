#!/usr/bin/env python3
"""Request map: the requests that start work, with their original files and transcriptions.

A request is what someone asks for, with the files that came with it: a mail, a
document, a spreadsheet, a recording, a mockup. The person leaves the files in
requests/inbox/ or gives their paths to any agent; this script assigns the id,
so nobody numbers by hand. What is in the inbox and every request in status
received are the trigger: check and list report them, so any agent that runs
the script, or reads the project's agent instructions, knows there is work.

Usage, from the project root:
    request_map.py [--lang en|es] new "Title" [--from PATH ...] [--ref LOCATION ...] [--requester TEXT] [--received YYYY-MM-DD]
    request_map.py [--lang en|es] add REQ-NNN [--from PATH ...] [--ref LOCATION ...]
    request_map.py [--lang en|es] init
    request_map.py [--lang en|es] list
    request_map.py [--lang en|es] transcription REQ-NNN originals/FILE|LOCATION --method TEXT --fidelity exact|interpreted|unread [--refresh]
    request_map.py [--lang en|es] check

The rules live here; file_store.py reads and writes the folders. Another support
gets its own store with the same methods.
Requires Python 3.8 or later; only the standard library is used.
"""

import argparse
import datetime
import re
import sys
from pathlib import Path

from file_store import (CONTAINERS, ID_PATTERN, ORIGINALS, REFERENCE, FileStore, parse_front_matter, section, sha256,
                        table_rows)

LANGUAGES = ("en", "es")
DEFAULT_LANGUAGE = "en"
STATUSES = ("received", "in-analysis", "analyzed", "closed", "discarded")
FIDELITIES = ("exact", "interpreted", "unread")
DEFAULT_MAX_SIZE_MB = 25
READABLE = {".md", ".markdown", ".txt", ".csv", ".tsv", ".json", ".yaml", ".yml", ".xml", ".html", ".htm"}
ERROR, WARNING = "error", "warning"

README_FILENAME = "README.md"
README = {
    "en": "# Requests\n\nThis folder holds the requests that start work on the project: what someone asks for, with the files that came with it.\n\n## Bring a request\n\n1. Copy the files into `inbox/`, in any format: mails, documents, spreadsheets, recordings, mockups, compressed files. When the request has several files, put them in one folder with the name you like. Do not number anything.\n2. Or tell any AI agent working on the project that a request arrived and give it the paths. When a file must not be copied (very big, with personal data, or kept in another system), give its location and say so.\n3. Tell the agent who asks for it and what for. The agent registers it as `REQ-NNN`; the next agent that starts a session also finds what is in `inbox/`.\n\n## See what is pending\n\nAsk the agent which requests are pending. Each request is a folder `REQ-NNN-title/` with its record `REQ-NNN.md` and its files in `originals/`. Its status:\n\n| Status | Meaning |\n|---|---|\n| `received` | Registered; Analysis has not started yet. |\n| `in-analysis` | Analysis is reading it, transcribing and drafting. |\n| `analyzed` | Its requirements, questions and tasks are written; they are listed in its Outcome. |\n| `closed` | Everything that came out of it was delivered or discarded. |\n| `discarded` | It is not taken; the reason is in its Log. |\n\n## Review a transcription\n\nA file that is not plain text gets a transcription next to it, `FILE.md`. When its `fidelity` is `interpreted`, the person who knows the topic reviews it against the original and writes their name in `reviewed-by` and the date in `reviewed-on`; requirements cite it only after that.\n\nThe complete guide, with the messages you may see and what to do with each, is in the request-intake skill, `docs/user-guide/`.\n",
    "es": "# Pedidos\n\nEsta carpeta guarda los pedidos con los que empieza el trabajo en el proyecto: lo que alguien pide, con los archivos que lo acompañan.\n\n## Entregar un pedido\n\n1. Copiá los archivos en `inbox/`, en cualquier formato: mails, documentos, planillas, grabaciones, maquetas, comprimidos. Si el pedido tiene varios archivos, ponelos en una carpeta con el nombre que quieras. No numeres nada.\n2. O decile a cualquier agente de IA que trabaje en el proyecto que llegó un pedido y pasale las rutas. Cuando un archivo no debe copiarse (muy grande, con datos personales o guardado en otro sistema), dale su ubicación y decilo.\n3. Decile al agente quién lo pide y para qué. El agente lo registra como `REQ-NNN`; el próximo agente que empiece una sesión también encuentra lo que hay en `inbox/`.\n\n## Ver lo pendiente\n\nPreguntale al agente qué pedidos están pendientes. Cada pedido es una carpeta `REQ-NNN-titulo/` con su registro `REQ-NNN.md` y sus archivos en `originals/`. Su estado:\n\n| Estado | Significado |\n|---|---|\n| `received` | Registrado; Análisis todavía no empezó. |\n| `in-analysis` | Análisis lo está leyendo, transcribiendo y redactando. |\n| `analyzed` | Sus requisitos, cuestiones y tareas están escritos; figuran en su Resultado. |\n| `closed` | Todo lo que salió de él se entregó o se descartó. |\n| `discarded` | No se toma; el motivo está en su Registro. |\n\n## Revisar una transcripción\n\nUn archivo que no es texto plano tiene al lado una transcripción, `ARCHIVO.md`. Cuando su `fidelity` es `interpreted`, la persona que conoce el tema la revisa contra el original y escribe su nombre en `reviewed-by` y la fecha en `reviewed-on`; recién entonces la citan los requisitos.\n\nLa guía completa, con los mensajes que podés ver y qué hacer con cada uno, está en la skill request-intake, `docs/user-guide/`.\n",
}

SECTIONS = {
    "request": {"en": "Request", "es": "Pedido"},
    "originals": {"en": "Originals", "es": "Originales"},
    "outcome": {"en": "Outcome", "es": "Resultado"},
    "log": {"en": "Log", "es": "Registro"},
}

TEXTS = {
    "en": {
        "table.header": "| File | SHA-256 | Received from |",
        "request.placeholder": "What is asked, who asks for it and what for, in the words of whoever asks. Written by Analysis.",
        "outcome.placeholder": "The requirements, questions and tasks that come out of the request, by id.",
        "log.received": "Received with {count} files.",
        "log.added": "{count} files added: {files}.",
        "added": "{count} files added to {id}.",
        "transcription.title": "Transcription of {name}",
        "created": "Created {id}: {path}",
        "moved": "{count} originals registered.",
        "next": "Next: Analysis reads it, transcribes what is not plain text and sets the status to in-analysis.",
        "transcription.created": "Created {path}; write the transcription below the header.",
        "transcription.refreshed": "Updated the hash of {path}; review the transcription against the original.",
        "transcription.exists": "{path} already exists; use --refresh to update its hash.",
        "transcription.readable": "{file} is plain text; it needs no transcription.",
        "unknown.request": "{id} does not exist.",
        "unknown.file": "{file} is not an original of {id}.",
        "missing.source": "{path} does not exist; no request was created.",
        "list.inbox": "Inbox (to register with new)",
        "list.requests": "Requests",
        "list.none": "None.",
        "list.pending": "{inbox} in the inbox, {received} received to analyze.",
        "status.received": "received", "status.in-analysis": "in analysis", "status.analyzed": "analyzed",
        "status.closed": "closed", "status.discarded": "discarded",
        "check.summary": "{requests} requests, {errors} errors, {warnings} warnings.",
        "issue.inbox": "inbox/{name}: arrived and is not registered; register it with new.",
        "issue.no_record": "{folder}: has no REQ-NNN.md record.",
        "issue.no_id": "{folder}: the record has no header with an id.",
        "issue.bad_id": "{id}: the id does not follow the REQ-NNN format.",
        "issue.folder_id": "{id}: its folder {folder} does not start with its id.",
        "issue.duplicate_id": "{id}: duplicate id in {first} and {second}; renumber the newest with new.",
        "issue.bad_status": "{id}: unknown status '{value}'; expected one of {allowed}.",
        "issue.received": "{id}: received and not analyzed yet; Analysis takes it.",
        "issue.no_originals": "{id}: has no Originals section.",
        "issue.missing_original": "{id}: {file} is listed and does not exist.",
        "issue.changed_original": "{id}: {file} changed since it was received; originals are not edited.",
        "issue.unlisted": "{id}: {file} is in originals/ and not listed in Originals.",
        "issue.no_transcription": "{id}: {file} is not plain text and has no transcription ({file}.md).",
        "issue.stale_transcription": "{id}: {file}.md was made from another version of {file}; redo it and run transcription --refresh.",
        "issue.bad_fidelity": "{id}: {file}.md has fidelity '{value}'; expected one of {allowed}.",
        "issue.not_reviewed": "{id}: {file}.md is interpreted and nobody reviewed it (reviewed-by); requirements cite it only after a review.",
        "issue.unread": "{id}: {file} was not read; the person summarizes it or discards it before the request is analyzed.",
        "issue.no_outcome": "{id}: is {status} and its Outcome names nothing.",
        "issue.large": "{id}: {file} has {size} MB, more than {limit} MB; register it by reference (--ref) or keep it with Git LFS.",
        "issue.changed_reference": "{id}: the reference {file} changed since it was received; review its transcription.",
        "issue.no_reference_transcription": "{id}: the reference {file} has no transcription ({path}); write the copy of what was read.",
        "nothing.to.add": "Give --from or --ref.",
        "init.done": "Ready: leave requests in {inbox}; {readme} explains how.",
        "label.error": "ERROR", "label.warning": "WARNING",
    },
    "es": {
        "table.header": "| Archivo | SHA-256 | Recibido de |",
        "request.placeholder": "Qué se pide, quién lo pide y para qué, con las palabras de quien lo pide. Lo escribe Análisis.",
        "outcome.placeholder": "Los requisitos, cuestiones y tareas que salen del pedido, por identificador.",
        "log.received": "Se recibe con {count} archivos.",
        "log.added": "Se agregan {count} archivos: {files}.",
        "added": "{count} archivos agregados a {id}.",
        "transcription.title": "Transcripción de {name}",
        "created": "Creado {id}: {path}",
        "moved": "{count} originales registrados.",
        "next": "Sigue: Análisis lo lee, transcribe lo que no es texto plano y pasa el estado a in-analysis.",
        "transcription.created": "Creado {path}; escribí la transcripción debajo del encabezado.",
        "transcription.refreshed": "Actualizado el hash de {path}; revisá la transcripción contra el original.",
        "transcription.exists": "{path} ya existe; usá --refresh para actualizar su hash.",
        "transcription.readable": "{file} es texto plano; no necesita transcripción.",
        "unknown.request": "{id} no existe.",
        "unknown.file": "{file} no es un original de {id}.",
        "missing.source": "{path} no existe; no se creó ningún pedido.",
        "list.inbox": "Bandeja (para registrar con new)",
        "list.requests": "Pedidos",
        "list.none": "Ninguno.",
        "list.pending": "{inbox} en la bandeja, {received} recibidos para analizar.",
        "status.received": "recibido", "status.in-analysis": "en análisis", "status.analyzed": "analizado",
        "status.closed": "cerrado", "status.discarded": "descartado",
        "check.summary": "{requests} pedidos, {errors} errores, {warnings} avisos.",
        "issue.inbox": "inbox/{name}: llegó y no está registrado; registralo con new.",
        "issue.no_record": "{folder}: no tiene el registro REQ-NNN.md.",
        "issue.no_id": "{folder}: el registro no tiene encabezado con id.",
        "issue.bad_id": "{id}: el id no sigue el formato REQ-NNN.",
        "issue.folder_id": "{id}: su carpeta {folder} no empieza con su id.",
        "issue.duplicate_id": "{id}: id repetido en {first} y {second}; renumerá el más nuevo con new.",
        "issue.bad_status": "{id}: estado desconocido '{value}'; se espera uno de {allowed}.",
        "issue.received": "{id}: recibido y todavía sin analizar; lo toma Análisis.",
        "issue.no_originals": "{id}: no tiene la sección Originales.",
        "issue.missing_original": "{id}: {file} figura y no existe.",
        "issue.changed_original": "{id}: {file} cambió desde que se recibió; los originales no se editan.",
        "issue.unlisted": "{id}: {file} está en originals/ y no figura en Originales.",
        "issue.no_transcription": "{id}: {file} no es texto plano y no tiene transcripción ({file}.md).",
        "issue.stale_transcription": "{id}: {file}.md se hizo sobre otra versión de {file}; rehacela y corré transcription --refresh.",
        "issue.bad_fidelity": "{id}: {file}.md tiene fidelidad '{value}'; se espera una de {allowed}.",
        "issue.not_reviewed": "{id}: {file}.md es interpretada y nadie la revisó (reviewed-by); los requisitos la citan solo después de revisarla.",
        "issue.unread": "{id}: {file} no se leyó; la persona lo resume o lo descarta antes de que el pedido quede analizado.",
        "issue.no_outcome": "{id}: está {status} y su Resultado no nombra nada.",
        "issue.large": "{id}: {file} tiene {size} MB, más de {limit} MB; registralo por referencia (--ref) o guardalo con Git LFS.",
        "issue.changed_reference": "{id}: la referencia {file} cambió desde que se recibió; revisá su transcripción.",
        "issue.no_reference_transcription": "{id}: la referencia {file} no tiene transcripción ({path}); escribí la copia de lo que se leyó.",
        "nothing.to.add": "Indicá --from o --ref.",
        "init.done": "Listo: los pedidos se dejan en {inbox}; {readme} explica cómo.",
        "label.error": "ERROR", "label.warning": "AVISO",
    },
}


class RequestMap:
    def __init__(self, store, language):
        self.store = store
        self.language = language
        self.texts = TEXTS[language]

    def t(self, key, **values):
        return self.texts[key].format(**values)

    def heading(self, key):
        return SECTIONS[key][self.language]

    def headings(self, key):
        return list(SECTIONS[key].values())

    # init

    def ensure_folder(self):
        """Create requests/inbox/ and the README that tells the person how to bring a request."""
        inbox = self.store.inbox
        inbox.mkdir(parents=True, exist_ok=True)
        keep = inbox / ".gitkeep"
        if not keep.exists():
            keep.write_text("", encoding="utf-8")
        readme = self.store.folder / README_FILENAME
        if not readme.exists():
            readme.write_text(README[self.language], encoding="utf-8")
        return inbox, readme

    def init(self):
        inbox, readme = self.ensure_folder()
        print(self.t("init.done", inbox=inbox, readme=readme))
        return 0

    # new

    def render(self, title, requester, received):
        def render_record(request_id, rows):
            lines = ["---", f"id: {request_id}", f"title: {title}", "status: received", f"received: {received}",
                     f"requester: {requester}", "role: Analysis", "---", "", f"# {request_id} · {title}", "",
                     f"## {self.heading('request')}", "", self.t("request.placeholder"), "",
                     f"## {self.heading('originals')}", "", self.t("table.header"), "|---|---|---|"]
            lines += [f"| {path} | {digest} | {origin} |" for path, digest, origin in rows]
            lines += ["", f"## {self.heading('outcome')}", "", self.t("outcome.placeholder"), "",
                      f"## {self.heading('log')}", "", f"- {received}: {self.t('log.received', count=len(rows))}", ""]
            return "\n".join(lines)
        return render_record

    def new(self, title, sources, requester, received, references=()):
        for source in sources:
            if not Path(source).exists():
                print(self.t("missing.source", path=source))
                return 2
        self.ensure_folder()
        request_id, record = self.store.create(title, sources, self.render(title, requester, received), references)
        print(self.t("created", id=request_id, path=record))
        count = len(self.originals(self.find(request_id)))
        print(self.t("moved", count=count))
        print(self.t("next"))
        return 0

    def add(self, request_id, sources, today, references=()):
        request = self.find(request_id)
        if request is None:
            print(self.t("unknown.request", id=request_id))
            return 2
        if not sources and not references:
            print(self.t("nothing.to.add"))
            return 2
        for source in sources:
            if not Path(source).exists():
                print(self.t("missing.source", path=source))
                return 2
        rows = self.store.place(request.folder, sources) + [self.store.reference(location) for location in references]
        text = request.record.read_text(encoding="utf-8")
        new_rows = "".join(f"| {path} | {digest} | {origin} |\n" for path, digest, origin in rows)
        text = self._append_to_section(text, "originals", new_rows, table=True)
        entry = f"- {today}: {self.t('log.added', count=len(rows), files=', '.join(row[0] for row in rows))}\n"
        text = self._append_to_section(text, "log", entry, table=False)
        self.store.write_record(request, text)
        print(self.t("added", count=len(rows), id=request_id))
        return 0

    def _append_to_section(self, text, key, addition, table):
        """Insert addition after the table (or at the end) of the section key."""
        names = "|".join(re.escape(heading) for heading in self.headings(key))
        match = re.search(rf"^##[ \t]+(?:{names})[ \t]*\r?\n(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
        if not match:
            return text.rstrip("\n") + f"\n\n## {self.heading(key)}\n\n" + addition
        body = match.group(1)
        if table:
            lines = body.splitlines(keepends=True)
            last = max((index for index, line in enumerate(lines) if line.lstrip().startswith("|")), default=None)
            if last is not None:
                if not lines[last].endswith("\n"):
                    lines[last] += "\n"
                lines.insert(last + 1, addition)
                body = "".join(lines)
            else:
                body = body.rstrip("\n") + "\n\n" + addition + "\n"
        else:
            body = body.rstrip("\n") + "\n" + addition + ("\n" if match.end() < len(text) else "")
        return text[:match.start(1)] + body + text[match.end(1):]

    # reading

    def find(self, request_id):
        for request in self.store.requests()[0]:
            if request.id == request_id:
                return request
        return None

    def originals(self, request):
        """Rows (file, sha256, origin) of the Originals table, or None when the section is missing."""
        text = section(request.body, self.headings("originals"))
        if text is None:
            return None
        return [(cells[0], cells[1] if len(cells) > 1 else "", cells[2] if len(cells) > 2 else "")
                for cells in table_rows(text) if cells and cells[0]]

    @staticmethod
    def readable(name):
        return Path(name).suffix.lower() in READABLE

    @staticmethod
    def needs_no_transcription(name):
        """Plain text is read as it is; a container is read through its extracted files."""
        suffix = Path(name).suffix.lower()
        return suffix in READABLE or suffix in CONTAINERS

    @staticmethod
    def reference_name(location):
        """File name of the transcription of a reference: the last segment of its location."""
        segment = re.split(r"[\\/]", location.split("?")[0].split("#")[0].rstrip("/\\"))[-1]
        return re.sub(r"[^A-Za-z0-9._-]+", "-", segment).strip("-.") or "reference"

    def transcription_path(self, request, name, origin):
        if origin == REFERENCE:
            return request.folder / ORIGINALS / (self.reference_name(name) + ".md")
        return request.folder / (name + ".md")

    def transcription_of(self, request, name, origin=""):
        path = self.transcription_path(request, name, origin)
        if not path.is_file():
            return None, None
        data, _ = parse_front_matter(path.read_text(encoding="utf-8"))
        return path, data or {}

    # list

    def list(self):
        entries = self.store.inbox_entries()
        requests, _ = self.store.requests()
        print(f"## {self.t('list.inbox')}")
        print("")
        print("\n".join(f"- {entry.name}" for entry in entries) or self.t("list.none"))
        print("")
        print(f"## {self.t('list.requests')}")
        print("")
        if not requests:
            print(self.t("list.none"))
        for status in STATUSES:
            for request in requests:
                if request.status == status:
                    print(f"- {request.id} · {request.title} ({self.t('status.' + status)})")
        received = sum(1 for request in requests if request.status == "received")
        print("")
        print(self.t("list.pending", inbox=len(entries), received=received))
        return 0

    # transcription

    def transcription(self, request_id, name, method, fidelity, refresh, today):
        request = self.find(request_id)
        if request is None:
            print(self.t("unknown.request", id=request_id))
            return 2
        rows = {row[0]: row for row in self.originals(request) or []}
        row = rows.get(name)
        is_reference = row is not None and row[2] == REFERENCE
        if row is None or (not is_reference and not (request.folder / name).is_file()):
            print(self.t("unknown.file", file=name, id=request_id))
            return 2
        if not is_reference and self.needs_no_transcription(name):
            print(self.t("transcription.readable", file=name))
            return 0
        path = self.transcription_path(request, name, row[2])
        if is_reference:
            digest = self.store.readable_reference(name) or row[1]
            source = name
        else:
            digest = sha256(request.folder / name)
            source = Path(name).name
        path.parent.mkdir(parents=True, exist_ok=True)
        header = ["---", f"source: {source}", f"source-sha256: {digest}", f"method: {method}",
                  f"fidelity: {fidelity}", "reviewed-by: ", "reviewed-on: ", f"made-on: {today}", "---", ""]
        if path.exists():
            if not refresh:
                print(self.t("transcription.exists", path=path))
                return 2
            _, body = parse_front_matter(path.read_text(encoding="utf-8"))
            path.write_text("\n".join(header) + body.lstrip("\n"), encoding="utf-8")
            print(self.t("transcription.refreshed", path=path))
            return 0
        path.write_text("\n".join(header) + f"# {self.t('transcription.title', name=Path(source).name or source)}\n\n",
                        encoding="utf-8")
        print(self.t("transcription.created", path=path))
        return 0

    # check

    def check(self):
        issues = []

        def add(level, key, **values):
            issues.append((level, self.t(key, **values)))

        for entry in self.store.inbox_entries():
            add(WARNING, "issue.inbox", name=entry.name)
        requests, broken = self.store.requests()
        for folder in broken:
            add(ERROR, "issue.no_record", folder=folder.name)
        seen = {}
        for request in requests:
            if not request.id:
                add(ERROR, "issue.no_id", folder=request.folder.name)
                continue
            if not ID_PATTERN.match(request.id):
                add(ERROR, "issue.bad_id", id=request.id)
            if not request.folder.name.startswith(request.id):
                add(ERROR, "issue.folder_id", id=request.id, folder=request.folder.name)
            if request.id in seen:
                add(ERROR, "issue.duplicate_id", id=request.id, first=seen[request.id], second=request.folder.name)
            seen.setdefault(request.id, request.folder.name)
            if request.status not in STATUSES:
                add(ERROR, "issue.bad_status", id=request.id, value=request.status, allowed=", ".join(STATUSES))
            self.check_request(request, add)
        errors = sum(1 for level, _ in issues if level == ERROR)
        warnings = len(issues) - errors
        for level, text in sorted(issues, key=lambda issue: issue[0] != ERROR):
            print(f"{self.t('label.' + level)}: {text}")
        print(self.t("check.summary", requests=len(requests), errors=errors, warnings=warnings))
        return 1 if errors else 0

    def check_request(self, request, add):
        rid, status = request.id, request.status
        if status == "received":
            add(WARNING, "issue.received", id=rid)
        rows = self.originals(request)
        if rows is None:
            add(ERROR, "issue.no_originals", id=rid)
            rows = []
        limit = float(self.store.config().get("max-size-mb", DEFAULT_MAX_SIZE_MB))
        analysis_started = status not in ("received", "discarded")
        listed = set()
        for name, digest, origin in rows:
            if origin == REFERENCE:
                self.check_reference(request, name, digest, status, add)
                listed.add(self.transcription_path(request, name, origin).relative_to(request.folder).as_posix())
                continue
            listed.add(name)
            path = request.folder / name
            if not path.is_file():
                add(ERROR, "issue.missing_original", id=rid, file=name)
                continue
            current = sha256(path)
            if digest and digest != current:
                add(ERROR, "issue.changed_original", id=rid, file=name)
            size = path.stat().st_size / (1024 * 1024)
            if size > limit:
                add(WARNING, "issue.large", id=rid, file=name, size=f"{size:.1f}", limit=f"{limit:g}")
            if self.needs_no_transcription(name):
                continue
            transcription, data = self.transcription_of(request, name)
            listed.add(name + ".md")
            if transcription is None:
                if analysis_started:
                    add(WARNING, "issue.no_transcription", id=rid, file=name)
                continue
            self.check_transcription(rid, name, data, current, status, add)
        for name in self.store.files_of(request):
            if name in listed:
                continue
            if any(name.startswith(original + ".") for original in listed if not self.readable(original)):
                continue
            add(WARNING, "issue.unlisted", id=rid, file=name)
        if status in ("analyzed", "closed"):
            outcome = section(request.body, self.headings("outcome")) or ""
            if outcome == "" or outcome in [TEXTS[lang]["outcome.placeholder"] for lang in LANGUAGES]:
                add(WARNING, "issue.no_outcome", id=rid, status=status)

    def check_reference(self, request, location, digest, status, add):
        rid = request.id
        current = self.store.readable_reference(location)
        if current and digest and current != digest:
            add(WARNING, "issue.changed_reference", id=rid, file=location)
        transcription, data = self.transcription_of(request, location, REFERENCE)
        if transcription is None:
            if status not in ("received", "discarded"):
                path = self.transcription_path(request, location, REFERENCE).relative_to(request.folder).as_posix()
                add(WARNING, "issue.no_reference_transcription", id=rid, file=location, path=path)
            return
        self.check_transcription(rid, location, data, current or digest or data.get("source-sha256", ""), status, add)

    def check_transcription(self, rid, name, data, current, status, add):
        fidelity = data.get("fidelity", "")
        if fidelity not in FIDELITIES:
            add(ERROR, "issue.bad_fidelity", id=rid, file=name, value=fidelity, allowed=", ".join(FIDELITIES))
        if current and data.get("source-sha256", "") != current:
            add(WARNING, "issue.stale_transcription", id=rid, file=name)
        if fidelity == "interpreted" and not data.get("reviewed-by") and status not in ("received", "discarded"):
            add(WARNING, "issue.not_reviewed", id=rid, file=name)
        if fidelity == "unread" and status in ("analyzed", "closed"):
            add(WARNING, "issue.unread", id=rid, file=name)

def readme_language(store):
    """Language of requests/README.md, which init writes before there is any request."""
    readme = store.folder / README_FILENAME
    if not readme.is_file():
        return None
    first = readme.read_text(encoding="utf-8").split("\n", 1)[0].strip()
    for language, text in README.items():
        if first == text.split("\n", 1)[0]:
            return language
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description="Requests with their original files and transcriptions.")
    parser.add_argument("--lang", choices=LANGUAGES)
    parser.add_argument("--root", default=".", help="project root (default: current folder)")
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new")
    new.add_argument("title")
    new.add_argument("--from", dest="sources", nargs="+", default=[])
    new.add_argument("--ref", dest="references", nargs="+", default=[])
    new.add_argument("--requester", default="")
    new.add_argument("--received")
    add = commands.add_parser("add")
    add.add_argument("request")
    add.add_argument("--from", dest="sources", nargs="+", default=[])
    add.add_argument("--ref", dest="references", nargs="+", default=[])
    commands.add_parser("init")
    commands.add_parser("list")
    commands.add_parser("check")
    transcription = commands.add_parser("transcription")
    transcription.add_argument("request")
    transcription.add_argument("file")
    transcription.add_argument("--method", required=True)
    transcription.add_argument("--fidelity", choices=FIDELITIES, required=True)
    transcription.add_argument("--refresh", action="store_true")
    args = parser.parse_args(argv)

    store = FileStore(args.root)
    language = args.lang or store.detect_language(SECTIONS["log"]) or readme_language(store) or DEFAULT_LANGUAGE
    requests = RequestMap(store, language)
    today = datetime.date.today().isoformat()
    if args.command == "new":
        return requests.new(args.title, args.sources, args.requester, args.received or today, args.references)
    if args.command == "add":
        return requests.add(args.request, args.sources, today, args.references)
    if args.command == "init":
        return requests.init()
    if args.command == "list":
        return requests.list()
    if args.command == "transcription":
        return requests.transcription(args.request, args.file, args.method, args.fidelity, args.refresh, today)
    return requests.check()


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
