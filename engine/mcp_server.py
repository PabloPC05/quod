"""Servidor MCP local de Quod. Una conexión stdio por proceso y por titular."""

from __future__ import annotations

import json
import os
import re
import secrets
import sys
import tempfile
import unicodedata
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

# Los adaptadores de Quod importan los módulos de engine/ por su nombre corto.
if __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import ingest
import modelo100_export as modelo
import tax_optimizer
import vertical_catala
from ingest.amounts import amount_tokens
from ingest.coherence import euros
from ingest.confirmation import Individual2025, reported_amounts, supported_2025
from ingest.normalizer import MAX_BYTES
from ingest.pii import valid_nif
from ingest.profiles_2025 import COLUMNS, check_profiles

VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
REGIONS = {"MADRID": "MD", "MD": "MD", "GALICIA": "GA", "GA": "GA"}
SCOPE = ("IRPF 2025 individual, asalariado residente en Madrid o Galicia. "
         "Salario, cuentas, dividendos, fondos, plan individual, una ganancia de acciones cotizadas, "
         "donativos fuera de Ley 49/2002, alquiler comercial anual sin gastos y un menor solo en Madrid.")
STRING = {"type": "string", "minLength": 1}
SESSION = {"session_id": STRING}
CONFIRMED = {**SESSION, "confirmation_token": STRING}


def _tool(description, properties, optional=()):
    return {"description": description, "inputSchema": {
        "type": "object", "properties": properties, "additionalProperties": False,
        "required": [key for key in properties if key not in optional],
    }}


TOOLS = {
    "leer_documentos": _tool(
        SCOPE + " Lee justificantes locales y prepara un borrador sin liquidar ni contactar con la AEAT.",
        {"ejercicio": {"type": "integer", "enum": [2025]},
         "ccaa": {"type": "string", "enum": ["Madrid", "Galicia", "MD", "GA"]},
         "perfil": {"type": "string", "enum": ["asalariado"]},
         "residente": {"type": "boolean", "enum": [True]},
         "otras_rentas": {"type": "array", "maxItems": 0, "items": STRING},
         "declarante": {**STRING, "description": "Ruta al JSON local de identificación, según docs/MCP_SERVER.md."},
         "documentos": {"type": "array", "items": STRING, "minItems": 1}},
    ),
    "confirmar_datos": _tool(
        "Resuelve dudas. Usa false para revisar efectos en euros y true solo con aceptación expresa del titular.",
        {**SESSION, "confirmado": {"type": "boolean"},
         "respuestas": {"type": "object", "additionalProperties": STRING}}, ("respuestas",),
    ),
    "calcular_y_optimizar": _tool("Liquida en Catala y compara las palancas documentadas.", CONFIRMED),
    "generar_xml": _tool("Guarda el Modelo 100 validado en un archivo privado local. No presenta nada.", CONFIRMED),
}


class Rejection(Exception):
    def __init__(self, code: str, message: str, **details):
        super().__init__(message)
        self.payload = {"codigo": code, "mensaje": message, **details}


def outside(reason: str):
    raise Rejection("fuera_de_alcance", reason, alcance=SCOPE)


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Clave duplicada")
        result[key] = value
    return result


def _invalid_constant(value):
    raise ValueError("Número no JSON")


def _json(data):
    return json.loads(data, object_pairs_hook=_unique, parse_constant=_invalid_constant)


def _read(root: Path, relative: str, extensions: tuple[str, ...]) -> tuple[str, bytes]:
    path = (root / relative).resolve()
    ext = path.suffix.lower()
    if not path.is_relative_to(root) or ext not in extensions or not path.is_file():
        raise Rejection("archivo_no_admitido", "Comprueba la ruta local, el directorio autorizado y el formato.")
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise Rejection("archivo_demasiado_grande", "El archivo supera el límite de ingesta.")
    return ext, data


def _identity(data: bytes, region: str):
    fields = _json(data)
    if not isinstance(fields, dict) or set(fields) != {
        "nif", "apellidos_nombre", "sexo", "estado_civil", "fecha_nacimiento",
    } or not all(isinstance(v, str) and v.strip() for v in fields.values()):
        raise Rejection("declarante_invalido", "Revisa los cinco campos del JSON de identificación.")
    birth = date.fromisoformat(fields.pop("fecha_nacimiento"))
    identity = modelo.Identificacion(**fields)
    if (birth > date(2025, 12, 31) or not valid_nif(identity.nif)
            or identity.sexo not in ("H", "M") or identity.estado_civil not in ("1", "2", "3", "4")):
        raise Rejection("declarante_invalido", "Revisa la identificación y la fecha de nacimiento.")
    return identity, Individual2025(region, birth)


_EXCLUDED = {
    "trabajo por cuenta propia": r"(?<!comunidad )autonom[oa]s?|actividades economicas|actividad economica|reta",
    "inmuebles o alquileres": r"inmuebles?|inmobiliari\w*|alquiler\w*|arrendamiento\w*|hipoteca\w*|catastral",
    "criptoactivos": r"cripto\w*|crypto\w*|bitcoin|btc|ethereum|eth|monedas? virtuales?",
    "no residentes": r"no residentes?|irnr",
    "otras operaciones": r"traspasos?|renta fija|cupones?|bonos?|(?:plan|planes) de pensiones|venta de acciones|etf",
}


def _scope_text(text: str, region: str, *, structured: bool):
    folded = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower().replace("_", " ")
    if structured:
        # El lector estricto valida las cabeceras completas de estos tres perfiles.
        for key in ("pension_contribution_cents", "listed_share_sale_cents", "commercial_rent_cents"):
            folded = folded.replace(COLUMNS[key], "")
    for reason, pattern in _EXCLUDED.items():
        if re.search(r"\b(?:" + pattern + r")\b", folded):
            outside(f"El documento indica {reason}.")
    for label in re.findall(r"\b(?:ccaa|comunidad autonoma)(?: de residencia)?[ \t]*(?:[:=-]|de )\s*([a-z]+)", folded):
        if REGIONS.get(label.upper()) != region:
            outside("El territorio del documento no coincide con la comunidad declarada.")
    for year in re.findall(r"\b(?:ejercicio(?: fiscal)?|irpf|ano fiscal)\s*[:;-]?\s*((?:19|20)\d{2})\b(?![.,]\d)", folded):
        if year != "2025":
            outside("El documento indica un ejercicio distinto de 2025.")


EXTENSIONS = (".pdf", ".csv", ".xlsx", ".json")


def _ingest(files, region: str):
    documents, extractions = [], []
    for index, (ext, raw) in enumerate(files, 1):
        if ext not in EXTENSIONS:
            outside("Formato de justificante no admitido.")
        if ext == ".json":
            # El normalizador general permite sobres y omite filas no tabulares.
            rows = _json(raw)
            if isinstance(rows, dict):
                rows = [rows]
            if not isinstance(rows, list) or not all(
                isinstance(row, dict) and row and all(type(v) in (str, int, float) for v in row.values())
                for row in rows
            ):
                outside("El JSON fiscal debe contener exclusivamente filas tabulares.")
        document = ingest.normalize((f"documento-{index}{ext}", raw))
        if document.media_type != ({"pdf": "application/pdf"}.get(ext[1:], ext[1:])):
            raise Rejection("formato_invalido", f"El documento {index} no corresponde al formato declarado.")
        for page in document.pages:
            _scope_text(page.text, region, structured=ext != ".pdf")
        try:
            extraction = (ingest.extract_pdf_heuristic(document) if ext == ".pdf"
                          else ingest.extract_structured(document, strict=True))
        except ingest.SchemaError:
            outside(f"El documento {index} tiene columnas o filas fuera de las tablas admitidas.")
        if ext == ".pdf":
            for page in document.pages:
                quotes = [r.provenance.raw_quote for r in extraction.records if r.provenance.page == page.page_num]
                for line in page.lines:
                    if (next(amount_tokens(line), None) and not any(line in quote for quote in quotes)
                            and not re.match(r"^\s*(?:(?:sub)?total(?:es)?|suma)\b", line, re.I)):
                        outside(f"Documento {index}, página {page.page_num}. Hay un importe sin clasificar.")
        if not extraction.records:
            raise Rejection("documento_no_interpretado", f"No hay partidas legibles en el documento {index}.")
        for record in extraction.records:
            if not supported_2025(record):
                outside(f"Documento {index}, página {record.provenance.page}. Partida no admitida ({record.KIND}).")
        documents.append(document)
        extractions.append(extraction)
    try:
        check_profiles([row for doc in extractions for row in doc.records], region)
    except ValueError as exc:
        outside(str(exc))
    dossier = ingest.verify(documents, extractions, tax_year=2025)
    if any(issue.code == "outside_tax_year" for issue in dossier.issues):
        outside("Hay operaciones de otro ejercicio. Solo se admiten adquisiciones históricas de fondos.")
    if any(lot.repurchase_date or lot.released_loss_cents for lot in dossier.lots):
        outside("El expediente incluye recompras o pérdidas diferidas.")
    if not any(isinstance(row, ingest.EmploymentIncomeRecord) for doc in extractions for row in doc.records):
        outside("Falta el certificado de trabajo por cuenta ajena.")
    return dossier


def _item(row, redactor):
    ref = row.provenance
    amounts = reported_amounts(row)
    # Publicar solo fragmentos literales monetarios, nunca texto libre ni identificadores.
    quote = redactor.redact(ref.raw_quote)
    tokens = (quote.split(" ; ") if ref.extractor_layer == "structured_file"
              else [match[1] for match in amount_tokens(quote)])
    values = {abs(v) for v in amounts.values()}
    if row.holders_count > 1:
        values.update(abs(v) * row.holders_count for v in amounts.values())
    snippets = [t for t in tokens if (n := ref.cell_cents(t)) is not None and
                any(abs(abs(n) - v) < row.holders_count for v in values)]
    return {"tipo": "reembolso_fondo" if isinstance(row, ingest.FundReimbursementRecord) else row.KIND,
            "centimos": amounts, "documento": ref.file_name, "pagina": ref.page, "cita": " […] ".join(snippets)}


@dataclass
class Session:
    case: Individual2025
    identity: modelo.Identificacion
    dossier: ingest.VerifiedFiscalDossier
    package: ingest.ConfirmationPackage | None = None
    token: str | None = None

    def summary(self):
        redactor = ingest.Redactor()
        dossier = self.dossier
        return {
            "estado": "bloqueado" if dossier.blocked_by_unknown else "borrador",
            "partidas": [_item(row, redactor) for row in dossier.verified_records],
            "preguntas": [
                {"question_id": q.question_id, "codigo": q.code, "pregunta": redactor.redact(q.question),
                 "opciones": q.options, "partidas": [_item(row, redactor) for row in q.records]}
                for q in ingest.clarification_questions(dossier)
            ],
            "incidencias": [{"codigo": i.code, "documento": i.file_name, "pagina": i.page} for i in dossier.issues],
            "cuadres": [{"categoria": c.category, "documento": c.file_name, "paginas": c.pages,
                         "diferencia_centimos": c.difference_cents} for c in dossier.reconciliations],
        }

    def confirm(self, args):
        self.package = self.token = None
        answers = args.get("respuestas", {})
        if type(args.get("confirmado")) is not bool or not isinstance(answers, dict):
            raise Rejection("confirmacion_requerida", "Usa confirmado=true solo con autorización expresa.")
        try:
            self.dossier = ingest.apply_clarifications(self.dossier, answers)
        except ValueError:
            raise Rejection("respuesta_invalida", "Usa las preguntas y opciones de este borrador.") from None
        try:
            package = ingest.build_confirmation_package(self.dossier, self.case)
        except ingest.ConfirmationRequired:
            raise Rejection("datos_bloqueados", "Resuelve las dudas o aporta justificantes completos antes de "
                            "confirmar. «No lo sé» bloquea el dato.", **self.summary()) from None
        redactor = ingest.Redactor()
        result = {"estado": "vista_previa", "efecto_sobre": "resultado_irpf_2025",
                  "inicial_centimos": package.initial_cents, "resultado_centimos": package.preview_cents,
                  "partidas": [{**_item(item.record, redactor), "efecto_euros": item.effect_euros,
                                "efecto_centimos": item.effect_cents} for item in package.items]}
        if args["confirmado"] is True:
            self.package = package
            self.token = secrets.token_urlsafe(32)
            result.update(estado="confirmado", confirmation_token=self.token)
        return result

    def xml(self):
        if not self.package or not self.token:
            raise Rejection("confirmacion_requerida", "Falta la confirmación expresa.")
        try:
            return modelo.generar_xml_confirmado(self.package, self.identity, confirmed=True)
        except modelo.XmlFueraDeAlcance as exc:
            raise Rejection("xml_fuera_de_alcance", str(exc)) from None

    def deliver(self, name, args, root):
        token = args.get("confirmation_token")
        if (not self.package or not self.token or not isinstance(token, str)
                or not token.isascii() or not secrets.compare_digest(token, self.token)):
            raise Rejection("confirmacion_requerida", "Se requiere un expediente sin bloqueos y su token de "
                            "confirmación expresa (confirmado=true).")
        if name == "generar_xml":
            xml = self.xml()
            with tempfile.NamedTemporaryFile(dir=root, prefix="modelo100-", suffix=".xml", delete=False) as output:
                output.write(xml.encode("utf-8"))
            return {"archivo": Path(output.name).name, "xsd": "Renta2025.xsd", "validado_xsd": True,
                    "presentado": False}
        facts, boxes = ingest.finalize_irpf(self.package, confirmed=True)
        return {"resultado_centimos": boxes["resultado"], "resultado_euros": euros(boxes["resultado"]),
                "casillas_centimos": {k: v for k, v in boxes.items() if k.isdigit() and k != "0585"}
                | {"0587": boxes["0585"]},
                "perdida_fondos_pendiente_centimos": boxes["pending_savings_loss"],
                "palancas": tax_optimizer.compare_individual_2025(facts, boxes),
                "aviso": "Simulaciones ya incluidas, no aditivas y sin validación oficial propia."}


def read_session(root: Path, args: dict):
    if type(args.get("ejercicio")) is not int or args["ejercicio"] != 2025:
        outside("El ejercicio debe ser 2025.")
    region = REGIONS.get(str(args.get("ccaa")).upper())
    if not region:
        outside("Comunidad o territorio no admitido. Se requiere Madrid o Galicia.")
    if args.get("perfil") != "asalariado" or args.get("residente") is not True:
        outside("Se requiere ser asalariado y residente fiscal en España.")
    if args.get("otras_rentas") != []:
        outside("Declara otras_rentas como lista vacía solo si no existen otras rentas.")
    files = args.get("documentos")
    if not isinstance(files, list) or not files or not all(
        isinstance(f, str) and f for f in [args.get("declarante"), *files]
    ):
        raise Rejection("argumentos_invalidos", "Faltan rutas locales de documentos o del declarante.")
    identity, case = _identity(_read(root, args["declarante"], (".json",))[1], region)
    sources = [_read(root, name, EXTENSIONS) for name in files]
    return Session(case, identity, _ingest(sources, region)), sources


class Server:
    def __init__(self, root: Path):
        self.root = root.resolve()
        self.sessions: dict[str, Session] = {}

    def call(self, name, args):
        schema = TOOLS[name]["inputSchema"]
        if not isinstance(args, dict):
            raise Rejection("argumentos_invalidos", "Se requiere un objeto de argumentos.")
        if args.keys() - schema["properties"].keys():
            outside("Se han indicado campos adicionales. Los hechos solo se leen de los justificantes.")
        if name == "leer_documentos":
            session, _ = read_session(self.root, args)
            sid = secrets.token_urlsafe(24)
            self.sessions[sid] = session
            return {"session_id": sid, "ejercicio": 2025, "ccaa": session.case.region, **session.summary()}
        sid = args.get("session_id")
        if not isinstance(sid, str) or sid not in self.sessions:
            raise Rejection("sesion_invalida", "La sesión no existe. Lee y confirma los documentos en este proceso.")
        session = self.sessions[sid]
        if name == "confirmar_datos":
            return session.confirm(args)
        return session.deliver(name, args, self.root)

    def dispatch(self, request):
        if (not isinstance(request, dict) or request.get("jsonrpc") != "2.0"
                or not isinstance(request.get("method"), str)
                or ("id" in request and type(request["id"]) not in (int, str))):
            return _error(None, -32600, "Solicitud JSON-RPC no válida")
        if "id" not in request:
            return None
        rid, method = request["id"], request["method"]
        params = request.get("params", {})
        if not isinstance(params, dict):
            return _error(rid, -32602, "Parámetros no válidos")
        if method == "initialize":
            version = params.get("protocolVersion")
            result = {"protocolVersion": version if version in VERSIONS else VERSIONS[0],
                      "serverInfo": {"name": "quod", "version": "1.0.0"}, "capabilities": {"tools": {}}}
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": [{"name": key, **value} for key, value in TOOLS.items()]}
        elif method == "tools/call":
            name = params.get("name")
            if not isinstance(name, str) or name not in TOOLS:
                return _error(rid, -32602, "Herramienta desconocida")
            try:
                payload = self.call(name, params.get("arguments", {}))
                failed = False
            except Rejection as exc:
                payload, failed = exc.payload, True
            except vertical_catala.BridgeUnavailable:
                payload, failed = {"codigo": "catala_no_disponible", "mensaje": vertical_catala.build_command()}, True
            except (ValueError, OSError):
                payload, failed = {"codigo": "datos_invalidos", "mensaje": "Revisa los archivos, formatos y datos "
                                   "requeridos por el esquema. No se ha entregado la operación."}, True
            result = {"isError": failed, "structuredContent": payload,
                      "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False)}]}
        else:
            return _error(rid, -32601, "Método desconocido")
        return {"jsonrpc": "2.0", "id": rid, "result": result}


def _error(rid, code, message):
    return {"jsonrpc": "2.0", "id": rid, "error": {"code": code, "message": message}}


def main():
    server = Server(Path(os.environ.get("QUOD_MCP_ROOT", ".")))
    for line in sys.stdin.buffer:
        try:
            request = _json(line)
        except (ValueError, RecursionError):
            response = _error(None, -32700, "JSON no válido")
        else:
            try:
                response = server.dispatch(request)
            except Exception:
                # Ni excepciones del lector ni trazas con datos personales salen por stdio.
                rid = request.get("id") if isinstance(request, dict) else None
                response = _error(rid, -32603, "No se pudo completar la operación local")
        if response is not None:
            print(json.dumps(response, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()
