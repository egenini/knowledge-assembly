"""Cases of consumer-registry: each builds a registry and a producer repository in a temporary folder and runs check."""
import subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts/consumer_registry.py"
results = []

OPENAPI = """openapi: 3.1.0
info:
  title: Delivery notes
  version: 1.4.0
  x-artifact-id: API-01
paths:
  /notes/{number}:
    get:
      operationId: getNote
      deprecated: true
      x-deprecated-since: 2026-10-01
      x-retirement-date: 2999-01-31
      x-replaced-by: findNote
      responses:
        '200':
          description: The note.
    put:
      operationId: putNote
      parameters:
        - name: legacyFormat
          in: query
          deprecated: true
      responses:
        '200':
          description: Saved.
  /notes:
    get:
      operationId: findNote
      responses:
        '200':
          description: The notes.
    post:
      operationId: oldPost
      deprecated: true
      x-deprecated-since: 2025-01-01
      x-retirement-date: 2025-06-30
      x-replaced-by: none
      responses:
        '201':
          description: Created.
    delete:
      operationId: bareDeprecated
      deprecated: true
      responses:
        '204':
          description: Deleted.
"""

OPENAPI_JSON = """{
  "openapi": "3.1.0",
  "info": {"title": "Invoices", "version": "2.0.0", "x-artifact-id": "API-02"},
  "paths": {
    "/invoices": {
      "get": {
        "operationId": "listInvoices",
        "deprecated": true,
        "x-deprecated-since": "2026-11-01",
        "x-retirement-date": "2999-12-31",
        "x-replaced-by": "searchInvoices",
        "responses": {"200": {"description": "ok"}}
      },
      "post": {
        "operationId": "searchInvoices",
        "responses": {"200": {"description": "ok"}}
      }
    }
  }
}
"""

WSDL = """<?xml version="1.0" encoding="utf-8"?>
<wsdl:definitions xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" targetNamespace="urn:example:rates:v1">
  <wsdl:documentation>
    Exchange rates.
    x-artifact-id: API-05
  </wsdl:documentation>
  <wsdl:portType name="Rates">
    <wsdl:operation name="GetRate">
      <wsdl:documentation>The rate of a day.</wsdl:documentation>
    </wsdl:operation>
    <wsdl:operation name="GetRateOld">
      <wsdl:documentation>
        The last rate.
        deprecated: true
        x-deprecated-since: 2026-09-01
        x-retirement-date: 2999-06-30
        x-replaced-by: GetRate
      </wsdl:documentation>
    </wsdl:operation>
  </wsdl:portType>
</wsdl:definitions>
"""

ASYNCAPI = """asyncapi: 3.0.0
info:
  title: Delivery events
  version: 1.0.0
  x-artifact-id: API-03
operations:
  noteIssued:
    action: send
    channel:
      $ref: '#/channels/notes'
  noteIssuedV0:
    action: send
    deprecated: true
    x-deprecated-since: 2026-09-01
    x-retirement-date: 2999-03-01
    x-replaced-by: noteIssued
    channel:
      $ref: '#/channels/notes'
"""

PROTO = """syntax = "proto3";
// x-artifact-id: API-04
package stock.v1;

service Stock {
  rpc GetLevel(LevelRequest) returns (LevelReply);
  // x-deprecated-since: 2026-08-01
  // x-retirement-date: 2999-02-01
  // x-replaced-by: GetLevel
  rpc GetLevelOld(LevelRequest) returns (LevelReply) {
    option deprecated = true;
  }
}
"""

SHARED = """---
id: RC-01
title: Price files
producer: CMP-02
resources:
  - name: prices.csv
    kind: file
    location: /exchange/prices.csv
  - name: prices-old.csv
    kind: file
    location: /exchange/prices-old.csv
    deprecated: true
    deprecated-since: 2026-07-01
    retirement-date: 2999-07-01
    replaced-by: prices.csv
---

# RC-01 Price files
"""


def case(name, ok, detail=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + detail))


def registry(requires):
    """A registry with consumer CMP-01 (requires) and producer CMP-02, whose repository holds every interface."""
    base = Path(tempfile.mkdtemp(prefix="consumers-"))
    root, producer = base / "registry", base / "producer"
    (root / "components").mkdir(parents=True)
    (producer / "api").mkdir(parents=True)
    (producer / "shared-resources").mkdir()
    (producer / "api" / "notes.yaml").write_text(OPENAPI, encoding="utf-8")
    (producer / "api" / "invoices.json").write_text(OPENAPI_JSON, encoding="utf-8")
    (producer / "api" / "events.yaml").write_text(ASYNCAPI, encoding="utf-8")
    (producer / "api" / "rates.wsdl").write_text(WSDL, encoding="utf-8-sig")
    (producer / "api" / "stock.proto").write_text(PROTO, encoding="utf-8")
    (producer / "shared-resources" / "RC-01-price-files.md").write_text(SHARED, encoding="utf-8")
    (root / "components" / "CMP-02-producer.md").write_text(
        "---\nid: CMP-02\nname: Producer\nsystem: Sales\nrepository: producer\nrequires: []\n---\n", encoding="utf-8")
    lines = ["---", "id: CMP-01", "name: Consumer", "system: Billing", "repository: consumer", "requires:"]
    for interface, uses in requires:
        lines += ["  - producer: CMP-02", f"    interface: {interface}"]
        if uses is not None:
            lines.append(f"    uses: [{', '.join(uses)}]")
        lines += ["    origin: registered", "    date: 2026-12-13"]
    (root / "components" / "CMP-01-consumer.md").write_text("\n".join(lines + ["---", ""]), encoding="utf-8")
    return root


def check(requires, lang="en"):
    root = registry(requires)
    done = subprocess.run([sys.executable, str(SCRIPT), "--lang", lang, "check", "--repos-root", str(root.parent)],
                          cwd=root, capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout + done.stderr


def warnings(out):
    return [line for line in out.splitlines() if line.startswith(("WARNING", "AVISO"))]


code, out = check([("API-01", ["putNote", "findNote"])])
case("C01 T-013 current operations give no warning", code == 0 and not warnings(out), out)

code, out = check([("API-01", ["getNote"])])
case("C02 T-013 a used obsolete OpenAPI operation warns with since, retirement and replacement",
     code == 0 and "'getNote' of API-01 of CMP-02 is obsolete since 2026-10-01; it can be used until 2999-01-31; "
     "replacement: findNote." in out, out)

code, out = check([("API-01", ["oldPost"])])
case("C03 T-013 a passed retirement date and replaced-by none are told as such",
     "its retirement date 2025-06-30 has passed; it has no replacement." in out, out)

code, out = check([("API-01", ["bareDeprecated"])])
case("C04 T-013 an obsolete operation without data says what is missing",
     "is obsolete without a date; no retirement date; the producer names no replacement." in out, out)

code, out = check([("API-01", ["putNote"])])
case("C05 T-013 deprecated on one operation, or on a parameter, does not mark another operation",
     not warnings(out), out)

code, out = check([("API-02", ["listInvoices", "searchInvoices"])])
w = warnings(out)
case("C06 T-013 an obsolete operation of a JSON OpenAPI warns, and only that one",
     len(w) == 1 and "'listInvoices'" in w[0] and "replacement: searchInvoices" in w[0], out)

code, out = check([("API-03", ["noteIssued", "noteIssuedV0"])])
w = warnings(out)
case("C07 T-013 an obsolete AsyncAPI operation warns, and only that one",
     len(w) == 1 and "'noteIssuedV0'" in w[0] and "until 2999-03-01" in w[0], out)

code, out = check([("API-04", ["GetLevel", "GetLevelOld"])])
w = warnings(out)
case("C08 T-013 an rpc with option deprecated warns with the data of its comments, and only that one",
     len(w) == 1 and "'GetLevelOld'" in w[0] and "since 2026-08-01" in w[0] and "replacement: GetLevel" in w[0], out)

code, out = check([("RC-01", ["prices.csv", "prices-old.csv"])])
w = warnings(out)
case("C09 T-013 an obsolete resource of a SharedResource warns, and only that one",
     len(w) == 1 and "'prices-old.csv'" in w[0] and "replacement: prices.csv" in w[0], out)

code, out = check([("API-01", None)])
case("C10 T-013 an entry that does not list its uses warns about the obsolete parts of the interface",
     "API-01 of CMP-02 has obsolete parts (bareDeprecated, getNote, oldPost)" in out, out)

code, out = check([("API-01", ["getNote"])], lang="es")
case("C11 T-013 the warning in Spanish",
     "'getNote' de API-01 de CMP-02 es obsoleto desde 2026-10-01; puede usarse hasta 2999-01-31; reemplazo: findNote." in out, out)

code, out = check([("API-01", ["getNote", "missingOp"])])
case("C12 T-013 an unknown use is still an error and the warning still appears",
     code == 1 and "'missingOp' is not part of API-01" in out and "'getNote' of API-01" in out, out)

code, out = check([("API-05", ["GetRate", "GetRateOld"])])
w = warnings(out)
case("C13 an obsolete WSDL operation warns with the data of its documentation, and only that one",
     code == 0 and len(w) == 1 and "'GetRateOld'" in w[0] and "since 2026-09-01" in w[0] and "replacement: GetRate" in w[0], out)

code, out = check([("API-05", ["missingOp"])])
case("C14 an unknown operation of a WSDL is an error",
     code == 1 and "'missingOp' is not part of API-05" in out, out)

print(f"{sum(results)} of {len(results)} cases pass")
sys.exit(0 if all(results) else 1)
