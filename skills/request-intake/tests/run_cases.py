"""Cases of request-intake: each builds a small project in a temporary folder and runs the script."""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts/request_map.py"
results = []


def case(name, ok, detail=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + detail))


def project():
    return Path(tempfile.mkdtemp(prefix="requests-"))


def run(root, *args):
    done = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout + done.stderr


def inbox(root, name, files):
    folder = root / "requests" / "inbox" / name
    folder.mkdir(parents=True, exist_ok=True)
    for file_name, content in files.items():
        data = content if isinstance(content, bytes) else content.encode("utf-8")
        (folder / file_name).write_bytes(data)
    return folder


def record(root, request_id):
    paths = sorted((root / "requests").glob(f"{request_id}-*/{request_id}.md"))
    return paths[0] if paths else None


def set_status(root, request_id, status, outcome=None):
    path = record(root, request_id)
    text = re.sub(r"^status: .*$", f"status: {status}", path.read_text(encoding="utf-8"), count=1, flags=re.M)
    if outcome is not None:
        text = re.sub(r"(## (?:Outcome|Resultado)\n\n).*?\n", lambda m: m.group(1) + outcome + "\n", text, count=1, flags=re.S)
    path.write_text(text, encoding="utf-8")


PDF = b"%PDF-1.4 fake pdf"

# C01 new from the inbox
root = project()
source = inbox(root, "billing-change", {"mail.eml": "From: client", "spec.pdf": PDF, "notes.md": "Notes"})
code, out = run(root, "new", "Billing change", "--from", str(source), "--requester", "Client X", "--received", "2026-12-14")
rec = record(root, "REQ-001")
text = rec.read_text(encoding="utf-8") if rec else ""
case("C01 new assigns REQ-001, moves the inbox files to originals/ with their hash and empties the inbox",
     code == 0 and rec is not None and rec.parent.name == "REQ-001-billing-change"
     and (rec.parent / "originals/billing-change/spec.pdf").is_file() and not source.exists()
     and re.search(r"\| originals/billing-change/spec.pdf \| [0-9a-f]{64} \| requests/inbox/billing-change/spec.pdf \|", text)
     and "status: received" in text and "requester: Client X" in text, out + text)

# C02 the next id, and a source outside the inbox is copied
outside = root / "elsewhere.xlsx"
outside.write_bytes(b"xlsx")
code, out = run(root, "new", "Second", "--from", str(outside))
case("C02 the next request is REQ-002 and a file outside the inbox is copied, not moved",
     code == 0 and record(root, "REQ-002") is not None and outside.is_file()
     and (record(root, "REQ-002").parent / "originals/elsewhere.xlsx").is_file(), out)

# C03 check reports the trigger: inbox entries and received requests
inbox(root, "new-one", {"a.txt": "x"})
code, out = run(root, "check")
case("C03 check warns about what is in the inbox and about the received requests, and exits 0",
     code == 0 and "inbox/new-one" in out and "REQ-001: received" in out and "REQ-002: received" in out, out)

# C04 list
code, out = run(root, "list")
case("C04 list shows the inbox, the requests with their status and the pending count",
     code == 0 and "- new-one" in out and "REQ-001 · Billing change (received)" in out
     and "1 in the inbox, 2 received to analyze." in out, out)

# C05 Spanish
root_es = project()
src = inbox(root_es, "pedido", {"acta.docx": b"docx"})
code, out = run(root_es, "--lang", "es", "new", "Cambio de facturación", "--from", str(src))
text_es = record(root_es, "REQ-001").read_text(encoding="utf-8")
code2, out2 = run(root_es, "check")
case("C05 a request in Spanish has the Spanish headings and later runs detect the language",
     "## Pedido" in text_es and "## Originales" in text_es and "## Registro" in text_es and "| Archivo | SHA-256 | Recibido de |" in text_es
     and "recibido y todavía sin analizar" in out2, text_es + out2)

# C06 an original that is not plain text needs a transcription once analysis starts
set_status(root, "REQ-001", "in-analysis")
code, out = run(root, "check")
case("C06 in analysis, the PDF and the mail need a transcription and the Markdown note does not",
     "originals/billing-change/spec.pdf is not plain text" in out and "originals/billing-change/mail.eml is not plain text" in out
     and "notes.md is not plain text" not in out, out)

# C07 transcription creates the file with the hash; interpreted needs a review
code, out = run(root, "transcription", "REQ-001", "originals/billing-change/spec.pdf", "--method", "pdftotext 4.04", "--fidelity", "exact")
code2, out2 = run(root, "transcription", "REQ-001", "originals/billing-change/mail.eml", "--method", "agent reading", "--fidelity", "interpreted")
tr = rec.parent / "originals/billing-change/spec.pdf.md"
tr_text = tr.read_text(encoding="utf-8") if tr.is_file() else ""
code3, out3 = run(root, "check")
case("C07 transcription writes the header with the hash of the original; check asks to review the interpreted one",
     code == 0 and code2 == 0 and re.search(r"source-sha256: [0-9a-f]{64}", tr_text) and "fidelity: exact" in tr_text
     and "spec.pdf is not plain text" not in out3 and "mail.eml.md is interpreted and nobody reviewed it" in out3, tr_text + out3)

mail_tr = rec.parent / "originals/billing-change/mail.eml.md"
mail_tr.write_text(mail_tr.read_text(encoding="utf-8").replace("reviewed-by: ", "reviewed-by: Ana"), encoding="utf-8")
code, out = run(root, "check")
case("C08 a reviewed interpreted transcription is no longer reported", "mail.eml.md is interpreted" not in out, out)

# C09 a transcription of another version of the original is stale; --refresh updates it
tr.write_text(re.sub(r"source-sha256: \w+", "source-sha256: " + "0" * 64, tr_text), encoding="utf-8")
code, out = run(root, "check")
code2, out2 = run(root, "transcription", "REQ-001", "originals/billing-change/spec.pdf", "--method", "pdftotext 4.04", "--fidelity", "exact", "--refresh")
code3, out3 = run(root, "check")
case("C09 a stale transcription is reported and --refresh brings its hash up to date, keeping the body",
     "spec.pdf.md was made from another version" in out and code2 == 0 and "was made from another version" not in out3
     and "# Transcription of spec.pdf" in tr.read_text(encoding="utf-8"), out + out3)

# C10 originals are not edited
(rec.parent / "originals/billing-change/notes.md").write_text("Edited", encoding="utf-8")
code, out = run(root, "check")
case("C10 an edited original is an error and check exits 1",
     code == 1 and "notes.md changed since it was received" in out, out)
(rec.parent / "originals/billing-change/notes.md").write_text("Notes", encoding="utf-8")

# C11 analyzed: outcome required, unread reported
xlsx_rec = record(root, "REQ-002")
run(root, "transcription", "REQ-002", "originals/elsewhere.xlsx", "--method", "none", "--fidelity", "unread")
set_status(root, "REQ-002", "analyzed")
code, out = run(root, "check")
case("C11 an analyzed request without outcome and with an unread original is reported",
     "REQ-002: is analyzed and its Outcome names nothing" in out and "REQ-002: originals/elsewhere.xlsx was not read" in out, out)
set_status(root, "REQ-002", "analyzed", outcome="- RF-014 · Bill by delivery note")
code, out = run(root, "check")
case("C12 an outcome that names artifacts clears the warning", "Outcome names nothing" not in out, out)

# C13 unlisted files and companions of a transcription
(rec.parent / "originals/billing-change/extra.txt").write_text("x", encoding="utf-8")
(xlsx_rec.parent / "originals/elsewhere.xlsx.Sheet1.csv").write_text("a,b", encoding="utf-8")
code, out = run(root, "check")
case("C13 a file not listed in Originals is reported; a companion of a transcription (sheet CSV) is not",
     "extra.txt is in originals/ and not listed" in out and "Sheet1.csv" not in out, out)

# C14 duplicate id (two branches assigned the same number)
dup = root / "requests" / "REQ-001-other-branch"
dup.mkdir()
(dup / "REQ-001.md").write_text("---\nid: REQ-001\ntitle: Other\nstatus: received\n---\n\n## Originals\n\n| File | SHA-256 | Received from |\n|---|---|---|\n\n## Log\n", encoding="utf-8")
code, out = run(root, "check")
case("C14 the same id in two folders is an error", code == 1 and "REQ-001: duplicate id" in out, out)
shutil.rmtree(dup)

# C15 a missing source creates nothing
code, out = run(root, "new", "Ghost", "--from", str(root / "nope.pdf"))
case("C15 a source that does not exist creates no request", code == 2 and record(root, "REQ-003") is None, out)

# C16 two sessions at the same time get different ids
root_c = project()
procs = [subprocess.Popen([sys.executable, str(SCRIPT), "--root", str(root_c), "new", f"Parallel {n}"],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT) for n in range(4)]
for proc in procs:
    proc.wait()
ids = sorted(path.name[:7] for path in (root_c / "requests").glob("REQ-*"))
case("C16 four requests created at the same time get four different ids", ids == ["REQ-001", "REQ-002", "REQ-003", "REQ-004"], str(ids))

# C17 bad status and fidelity
set_status(root, "REQ-001", "pending")
mail_tr.write_text(mail_tr.read_text(encoding="utf-8").replace("fidelity: interpreted", "fidelity: approximate"), encoding="utf-8")
code, out = run(root, "check")
case("C17 an unknown status and an unknown fidelity are errors",
     code == 1 and "unknown status 'pending'" in out and "fidelity 'approximate'" in out, out)

# C18 add a file that arrives later
root_a = project()
run(root_a, "new", "Late files", "--from", str(inbox(root_a, "first", {"a.pdf": PDF})))
late = root_a / "late.pdf"
late.write_bytes(b"%PDF late")
code, out = run(root_a, "add", "REQ-001", "--from", str(late))
text_a = record(root_a, "REQ-001").read_text(encoding="utf-8")
code2, out2 = run(root_a, "check")
case("C18 add places a late file, appends its row to Originals and a Log entry, and check finds it listed",
     code == 0 and re.search(r"\| originals/late.pdf \| [0-9a-f]{64} \| late.pdf \|", text_a) is not None
     and re.search(r"^- \d{4}-\d{2}-\d{2}: 1 files added: originals/late.pdf\.$", text_a, re.M) is not None
     and "not listed" not in out2 and code2 == 0, text_a + out2)

# C19 a zip is extracted next to itself and each file follows its own format
import zipfile
root_z = project()
zsrc = root_z / "requests" / "inbox"
zsrc.mkdir(parents=True)
with zipfile.ZipFile(zsrc / "bundle.zip", "w") as bundle:
    bundle.writestr("docs/spec.pdf", PDF)
    bundle.writestr("readme.txt", "plain")
    bundle.writestr("../evil.txt", "outside")
code, out = run(root_z, "new", "Zipped", "--from", str(zsrc / "bundle.zip"))
rz = record(root_z, "REQ-001")
tz = rz.read_text(encoding="utf-8")
set_status(root_z, "REQ-001", "in-analysis")
code2, out2 = run(root_z, "check")
case("C19 a zip is kept and extracted in ZIP.contents/, each file gets its row, a path that leaves the folder is skipped",
     code == 0 and "| originals/bundle.zip |" in tz
     and re.search(r"\| originals/bundle.zip.contents/docs/spec.pdf \| [0-9a-f]{64} \| extracted from originals/bundle.zip \|", tz) is not None
     and "originals/bundle.zip.contents/readme.txt" in tz and "evil" not in tz
     and not (rz.parent / "evil.txt").exists() and not (rz.parent / "originals" / "evil.txt").exists()
     and "bundle.zip is not plain text" not in out2 and "contents/docs/spec.pdf is not plain text" in out2
     and "not listed" not in out2, tz + out2)

# C20 a local original registered by reference is not copied; its transcription goes in originals/
root_r = project()
big = root_r / "outside-recording.mp4"
big.write_bytes(b"video" * 100)
code, out = run(root_r, "new", "Meeting", "--ref", str(big))
rr = record(root_r, "REQ-001")
tr_ = rr.read_text(encoding="utf-8")
set_status(root_r, "REQ-001", "in-analysis")
code2, out2 = run(root_r, "check")
code3, out3 = run(root_r, "transcription", "REQ-001", str(big), "--method", "whisper", "--fidelity", "exact")
code4, out4 = run(root_r, "check")
big.write_bytes(b"other video")
code5, out5 = run(root_r, "check")
case("C20 --ref keeps the location and hash without copying; check asks for its transcription in originals/ and reports a change",
     code == 0 and re.search(r"\| .*outside-recording.mp4 \| [0-9a-f]{64} \| reference \|", tr_) is not None
     and not list((rr.parent).rglob("*.mp4"))
     and "originals/outside-recording.mp4.md" in out2 and code3 == 0
     and (rr.parent / "originals/outside-recording.mp4.md").is_file()
     and "no transcription" not in out4 and "not listed" not in out4
     and "changed since it was received; review its transcription" in out5, tr_ + out2 + out3 + out4 + out5)

# C21 a reference that cannot be read here (a URL) has no hash and is not reported as changed
code, out = run(root_r, "add", "REQ-001", "--ref", "https://wiki.example.org/pages/Billing?version=3")
tr_ = rr.read_text(encoding="utf-8")
code2, out2 = run(root_r, "transcription", "REQ-001", "https://wiki.example.org/pages/Billing?version=3", "--method", "copy of the page", "--fidelity", "exact")
code3, out3 = run(root_r, "check")
case("C21 a URL reference has an empty hash, its transcription is named after its last segment and it is not reported as changed",
     code == 0 and "| https://wiki.example.org/pages/Billing?version=3 |  | reference |" in tr_
     and (rr.parent / "originals/Billing.md").is_file() and "Billing?version=3 changed" not in out3
     and "wiki.example.org/pages/Billing?version=3 has no transcription" not in out3, tr_ + out2 + out3)

# C22 the size limit comes from the configuration
root_s = project()
(root_s / "requests").mkdir()
(root_s / "requests" / "request-map.json").write_text('{"max-size-mb": 0.001}', encoding="utf-8")
heavy = inbox(root_s, "heavy", {"plan.txt": "x" * 5000})
run(root_s, "new", "Heavy", "--from", str(heavy))
code, out = run(root_s, "check")
case("C22 an original bigger than max-size-mb is reported with the suggestion of --ref or Git LFS",
     "plan.txt has 0.0 MB, more than 0.001 MB" in out and "--ref" in out, out)

# C23 init prepares the inbox and the README for the person, in the project's language; new does it too
root_i = project()
code, out = run(root_i, "--lang", "es", "init")
readme_i = (root_i / "requests" / "README.md").read_text(encoding="utf-8") if (root_i / "requests" / "README.md").is_file() else ""
code2, out2 = run(root_i, "check")
case("C23 init creates requests/inbox/ and a README in the language of the project that check does not report",
     code == 0 and (root_i / "requests" / "inbox").is_dir() and readme_i.startswith("# Pedidos")
     and "## Entregar un pedido" in readme_i and code2 == 0 and "README" not in out2 and ".gitkeep" not in out2, readme_i + out2)
case("C24 new leaves the README too when the folder did not exist",
     (root / "requests" / "README.md").is_file() and (root / "requests" / "README.md").read_text(encoding="utf-8").startswith("# Requests"))

# C25 a request without files (a conversation, a call)
root_n = project()
code, out = run(root_n, "new", "Phone call")
tn = record(root_n, "REQ-001").read_text(encoding="utf-8") if record(root_n, "REQ-001") else ""
case("C25 new without --from nor --ref registers the request with an empty Originals table",
     code == 0 and "|---|---|---|\n\n## Outcome" in tn and "Received with 0 files." in tn, out + tn)

# C26 two originals with the same name do not overwrite each other
root_d = project()
(root_d / "requests" / "inbox").mkdir(parents=True)
(root_d / "requests" / "inbox" / "a.pdf").write_bytes(b"%PDF one")
(root_d / "sub").mkdir()
(root_d / "sub" / "a.pdf").write_bytes(b"%PDF two")
code, out = run(root_d, "new", "Twins", "--from", str(root_d / "requests" / "inbox" / "a.pdf"), str(root_d / "sub" / "a.pdf"))
td = record(root_d, "REQ-001").read_text(encoding="utf-8") if record(root_d, "REQ-001") else ""
rows_d = re.findall(r"^\| (originals/a(?:-2)?\.pdf) \| ([0-9a-f]{64}) \|", td, re.M)
case("C26 a second original with a taken name gets the suffix -2 and its own row and hash",
     code == 0 and sorted(row[0] for row in rows_d) == ["originals/a-2.pdf", "originals/a.pdf"]
     and len({row[1] for row in rows_d}) == 2, out + td)

# C27 add refuses an unknown request, an empty call and a missing source
before = record(root_a, "REQ-001").read_text(encoding="utf-8")
code1, out1 = run(root_a, "add", "REQ-009", "--from", str(late))
code2, out2 = run(root_a, "add", "REQ-001")
code3, out3 = run(root_a, "add", "REQ-001", "--from", str(root_a / "nope.pdf"))
case("C27 add exits 2 for an unknown request, without --from nor --ref, and for a missing source, changing nothing",
     (code1, code2, code3) == (2, 2, 2) and "REQ-009 does not exist." in out1 and "Give --from or --ref." in out2
     and "nope.pdf does not exist" in out3 and record(root_a, "REQ-001").read_text(encoding="utf-8") == before,
     out1 + out2 + out3)

# C28 a zip inside a zip is extracted too
import io
root_zz = project()
(root_zz / "requests" / "inbox").mkdir(parents=True)
inner = io.BytesIO()
with zipfile.ZipFile(inner, "w") as bundle:
    bundle.writestr("data.pdf", PDF)
with zipfile.ZipFile(root_zz / "requests" / "inbox" / "outer.zip", "w") as bundle:
    bundle.writestr("inner.zip", inner.getvalue())
code, out = run(root_zz, "new", "Nested", "--from", str(root_zz / "requests" / "inbox" / "outer.zip"))
tzz = record(root_zz, "REQ-001").read_text(encoding="utf-8")
case("C28 a zip inside a zip is extracted and its files get their rows",
     re.search(r"\| originals/outer.zip.contents/inner.zip.contents/data.pdf \| [0-9a-f]{64} \|", tzz) is not None, out + tzz)

# C29 transcription refuses what it must not write
code1, out1 = run(root, "transcription", "REQ-001", "originals/billing-change/spec.pdf", "--method", "x", "--fidelity", "exact")
code2, out2 = run(root, "transcription", "REQ-001", "originals/billing-change/notes.md", "--method", "x", "--fidelity", "exact")
code3, out3 = run(root, "transcription", "REQ-001", "originals/other.pdf", "--method", "x", "--fidelity", "exact")
code4, out4 = run(root, "transcription", "REQ-009", "originals/billing-change/spec.pdf", "--method", "x", "--fidelity", "exact")
case("C29 transcription keeps an existing one, skips plain text and refuses an unknown file or request",
     (code1, code2, code3, code4) == (2, 0, 2, 2) and "already exists" in out1 and "is plain text" in out2
     and not (rec.parent / "originals/billing-change/notes.md.md").exists()
     and "is not an original of REQ-001" in out3 and "REQ-009 does not exist." in out4, out1 + out2 + out3 + out4)

# C30 list and check of a project with nothing yet
code, out = run(root_i, "list")
code2, out2 = run(root_i, "check")
case("C30 list of an empty project says None. in both sections and 0 pending; check says 0 and exits 0",
     code == 0 and out.count("Ninguno.") == 2 and ".gitkeep" not in out and "0 en la bandeja, 0 recibidos para analizar." in out
     and code2 == 0 and "0 pedidos, 0 errores, 0 avisos." in out2, out + out2)

# C31 a received request does not ask for transcriptions yet
root_w = project()
run(root_w, "new", "Waiting", "--from", str(inbox(root_w, "w", {"spec.pdf": PDF})))
code, out = run(root_w, "check")
case("C31 before the analysis starts, check does not ask for transcriptions",
     code == 0 and "REQ-001: received" in out and "not plain text" not in out, out)

# C32 broken records
root_b = project()
base = root_b / "requests"
(base / "REQ-005-empty").mkdir(parents=True)
(base / "REQ-006-no-header").mkdir()
(base / "REQ-006-no-header" / "REQ-006.md").write_text("# No header\n", encoding="utf-8")
def broken(folder, header_id, body):
    (base / folder).mkdir()
    (base / folder / f"{folder[:7]}.md").write_text(f"---\nid: {header_id}\ntitle: T\nstatus: in-analysis\n---\n\n{body}", encoding="utf-8")
table = "## Originals\n\n| File | SHA-256 | Received from |\n|---|---|---|\n"
broken("REQ-007-bad", "REQ-7", table + "\n## Outcome\n\n- x\n\n## Log\n")
broken("REQ-008-moved", "REQ-009", table + "\n## Outcome\n\n- x\n\n## Log\n")
broken("REQ-010-no-originals", "REQ-010", "## Outcome\n\n- x\n\n## Log\n")
broken("REQ-011-gone", "REQ-011", table + "| originals/gone.pdf | " + "0" * 64 + " | x |\n\n## Outcome\n\n- x\n\n## Log\n")
code, out = run(root_b, "check")
case("C32 a folder without record, a record without header, a bad id, a folder of another id, no Originals and a missing original are errors",
     code == 1 and "REQ-005-empty: has no REQ-NNN.md record" in out and "REQ-006-no-header: the record has no header with an id" in out
     and "REQ-7: the id does not follow the REQ-NNN format" in out and "REQ-009: its folder REQ-008-moved does not start with its id" in out
     and "REQ-010: has no Originals section" in out and "REQ-011: originals/gone.pdf is listed and does not exist" in out, out)

# C33 errors come before warnings
root_o = project()
run(root_o, "new", "Order", "--from", str(inbox(root_o, "o", {"notes.md": "Notes"})))
inbox(root_o, "later", {"b.txt": "x"})
(record(root_o, "REQ-001").parent / "originals/o/notes.md").write_text("Edited", encoding="utf-8")
code, out = run(root_o, "check")
labels = [line.split(":")[0] for line in out.splitlines() if line.startswith(("ERROR", "WARNING"))]
case("C33 check prints the errors before the warnings",
     code == 1 and labels == ["ERROR", "WARNING", "WARNING"] and "1 errors, 2 warnings" in out, out)

passed = sum(results)
print(f"{passed}/{len(results)} cases passed")
sys.exit(0 if passed == len(results) else 1)
