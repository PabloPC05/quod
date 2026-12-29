"""Servidor MCP local de Quod. Una conexión stdio por proceso y por titular."""

from __future__ import annotations

import json
import os
import re
import secrets
import sys
import tempfile
import unicodedata
from collections import Counter
from dataclasses import dataclass, replace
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
from ingest.amounts import amount_tokens, parse_date
from ingest.coherence import euros
from ingest.confirmation import Individual2025, reported_amounts, supported_2025
from ingest.normalizer import MAX_BYTES
from ingest.pdf_heuristic import _DATE, _ISIN, _fold, _money, _ownership
from ingest.pii import valid_nif
from ingest.profiles_2025 import COLUMNS, check_profiles

VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
REGIONS = {"MADRID": "MD", "MD": "MD", "GALICIA": "GA", "GA": "GA"}
SCOPE = ("IRPF 2025 individual, asalariado residente en Madrid o Galicia. "
         "Salario, cuentas, dividendos, fondos, plan individual, una ganancia de acciones cotizadas, "
         "donativos fuera de Ley 49/2002, alquiler comercial anual sin gastos y un menor solo en Madrid.")
STRING = {"type": "string", "minLength": 1}
_DECLARANTE_FIELDS = {
    "nif": {**STRING, "description": "NIF válido del titular."},
    "apellidos_nombre": STRING,
    "fecha_nacimiento": {**STRING, "format": "date", "description": "YYYY-MM-DD, hasta 2025-12-31."},
    "sexo": {"type": "string", "enum": ["H", "M"]},
    "estado_civil": {"type": "string", "enum": ["1", "2", "3", "4"]},
}
DECLARANTE_SCHEMA = {
    "type": "object", "properties": _DECLARANTE_FIELDS,
    "required": list(_DECLARANTE_FIELDS), "additionalProperties": False,
    "description": (
        'declarante.json exige exactamente cinco campos de texto no vacíos. Revisa nif, apellidos_nombre, '
        'fecha_nacimiento (YYYY-MM-DD), sexo ("H" o "M") y estado_civil (cadena "1", "2", "3" o "4").'
    ),
}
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
         "declarante": {**STRING, "description": "Ruta local. " + DECLARANTE_SCHEMA["description"]},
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
    try:
        fields = _json(data)
        if (not isinstance(fields, dict) or fields.keys() != _DECLARANTE_FIELDS.keys()
                or not all(isinstance(v, str) and v.strip() for v in fields.values())):
            raise ValueError
        day = fields.pop("fecha_nacimiento")
        birth = date.fromisoformat(day)
        identity = modelo.Identificacion(**fields)
        if (day != birth.isoformat() or birth > date(2025, 12, 31) or not valid_nif(identity.nif)
                or identity.sexo not in _DECLARANTE_FIELDS["sexo"]["enum"]
                or identity.estado_civil not in _DECLARANTE_FIELDS["estado_civil"]["enum"]):
            raise ValueError
    except (ValueError, RecursionError):
        raise Rejection("declarante_invalido", DECLARANTE_SCHEMA["description"]) from None
    return identity, Individual2025(region, birth)


_EXCLUDED = {
    "trabajo por cuenta propia": r"(?<!comunidad )autonom[oa]s?|actividades economicas|actividad economica|"
                                 r"trabajo por cuenta propia|reta",
    "inmuebles o alquileres": r"inmuebles?|inmobiliari\w*|alquiler\w*|arrendamiento\w*|hipoteca\w*|catastral",
    "criptoactivos": r"cripto\w*|crypto\w*|bitcoin|btc|ethereum|eth|monedas? virtuales?",
    "no residentes": r"no[ -]residentes?|irnr",
    "otras operaciones": r"traspasos?|renta fija|cupon(?:es)?|bonos?|(?:plan|planes) de pensiones|venta de acciones|etf",
}
_EXCLUDED_PATTERNS = [(reason, re.compile(r"\b(?:" + pattern + r")\b")) for reason, pattern in _EXCLUDED.items()]
_DECLARATION = re.compile(
    r"(?:(?:titular|residencia fiscal|condicion fiscal|perfil)\s*[:=-]?\s*)?"
    r"(?:no[ -]residente|autonom[oa]|rendimientos de actividades economicas)\s*[:.]?(?:\s*si)?"
)
_NEW_SECTION = re.compile(
    r"^(?:\d+[.)-]?\s*)?(?:cuentas?|depositos?|intereses de (?:cuentas?|depositos?)|"
    r"dividendos?|reembolsos? de fondos|rendimientos del trabajo|salario bruto|"
    r"rendimientos del capital mobiliario|abono de intereses en cuenta)\b"
)
_NOTICE = re.compile(
    r"\b(?:aviso legal|nota (?:informativa|legal)|consulte|informacion (?:general|sobre)|normativa|ley|"
    r"fecha (?:de )?emision)\b"
)
_EMPTY = re.compile(r"\bsin (?:datos|operaciones|movimientos)\b")
_INTEGER = re.compile(r"(?:^|[\s;|:€])[-+]?[1-9]\d*(?:\.\d{3})*(?=\s*(?:euros?|eur|€|[;|]|$)|\s+[-+]?\d)")
_TOTAL_LINE = re.compile(r"^\s*(?:(?:sub)?total(?:es)?|suma)\b", re.I)


def _scope_text(text: str, region: str, *, structured: bool) -> set[int]:
    """Devuelve las líneas de plantilla que deben quedar fuera del lector heurístico."""
    folded = _fold(unicodedata.normalize("NFKC", text)).replace("_", " ")
    if structured:
        # El lector estricto valida las cabeceras completas de estos tres perfiles.
        for key in ("pension_contribution_cents", "listed_share_sale_cents", "commercial_rent_cents"):
            folded = folded.replace(COLUMNS[key], "")
    for label in re.findall(r"\b(?:ccaa|comunidad autonoma)(?: de residencia)?[ \t]*(?:[:=-]|de )\s*([a-z]+)", folded):
        if REGIONS.get(label.upper()) != region:
            outside("El territorio del documento no coincide con la comunidad declarada.")
    for year in re.findall(r"\b(?:ejercicio(?: fiscal)?|irpf|ano fiscal)\s*[:;-]?\s*((?:19|20)\d{2})\b(?![.,]\d)", folded):
        if year != "2025":
            outside("El documento indica un ejercicio distinto de 2025.")

    ignored = set()
    section = None
    empty = False
    for i, original in enumerate(folded.split("\n")):
        line = " ".join(original.split())
        reason = next((name for name, pattern in _EXCLUDED_PATTERNS if pattern.search(line)), None)
        if reason and (structured or _DECLARATION.fullmatch(line)):
            outside(f"El documento indica {reason}.")
        if structured:
            continue
        # La cabecera puede ir separada de las filas por columnas, notas o un salto de página.
        if reason:
            section = reason
            empty = False
        elif _NEW_SECTION.match(line) or (empty and re.match(r"intereses\b", line)):
            section = None
        if not section:
            continue
        amounts = _money(line.upper())
        # También hay tablas sin decimales ni símbolo de moneda.
        notice = _NOTICE.search(line)
        integer = _INTEGER.search(line) and not re.search(r"\b(?:ley|articulo|pagina|ejercicio|irpf)\b", line)
        if (any(amounts) or _ISIN.search(line.upper()) or integer or (not notice and _DATE.search(line))
                or re.search(r"\b\d+[.,]\d{3,}\s*(?:btc|eth)\b", line)):
            outside(f"El documento indica {section}.")
        ignored.add(i)
        if amounts:
            empty = True
        if _EMPTY.search(line) or (reason and notice):
            section = None
    return ignored


EXTENSIONS = (".pdf", ".csv", ".xlsx", ".json")
_PROPOSAL_LABELS = {
    "interest_income": r"interes(?:es)?|cuentas?|depositos?",
    "dividend_or_fixed_income": r"dividendos?",
    "employment_income": r"salario|trabajo|retribuciones|nomina",
    "security_disposal": r"reembolsos?",
    "account_balance": r"saldos?",
}


def _literal_quote(text: str, raw_quote: str) -> str | None:
    """Normaliza los blancos al buscar y conserva las filas originales para contar importes."""
    if raw_quote in text:
        return raw_quote
    needle = " ".join(raw_quote.split())
    start = " ".join(text.split()).find(needle)
    if start < 0:
        return None
    # Trasladar los dos extremos de la coincidencia al texto original, sin ampliar la cita.
    end = start + len(needle)
    offset = 0
    first = None
    for word in re.finditer(r"\S+", text):
        limit = offset + len(word[0])
        if offset <= start < limit:
            first = word.start() + start - offset
        if first is not None and end <= limit:
            return text[first:word.end() - (limit - end)]
        offset = limit + 1
    return None


def _proposed_pdf(document, proposals):
    """La IA solo transcribe. La identidad del archivo y las comprobaciones son locales."""
    ownership = _ownership(document)
    records = []
    for data in proposals:
        if (not isinstance(data, dict) or not isinstance(data.get("raw_quote"), str)
                or not data["raw_quote"].strip() or any(key.startswith("section_") for key in data)
                or data.keys() & {"holders_count", "ownership_basis", "account_ref", "quantity"}):
            raise ingest.SchemaError("Propuesta no admitida")
        row = ingest.record_from_dict(data, file_sha256=document.file_sha256,
                                      file_name=document.file_name, extractor_layer="geometric")
        ref = row.provenance
        page = document.pages[ref.page - 1] if ref.page <= len(document.pages) else None
        quote = _literal_quote(page.text, ref.raw_quote) if page and page.has_text_layer else None
        if not quote:
            raise Rejection("propuestas_invalidas", "La cita no figura en la página indicada.")
        row = replace(row, provenance=replace(ref, raw_quote=quote))
        if row.KIND not in _PROPOSAL_LABELS:
            outside("Tipo de propuesta fuera de alcance.")
        # La coherencia de ingesta formula la pregunta cuando contradice la categoría.
        # Una cita sin ninguna referencia al tipo tampoco acredita una clasificación.
        label = re.search(r"\b(?:" + _PROPOSAL_LABELS[row.KIND] + r")\b", _fold(quote))
        if not label and not any(i.code == "classification_mismatch" for i in ingest.check_coherence(row, 2025)):
            outside("La cita debe identificar el tipo de operación.")
        if isinstance(row, ingest.SecurityDisposalRecord):
            if not row.isin or not label or not re.search(r"\bfondos?\b", quote, re.I):
                outside("El justificante debe identificar el reembolso de fondos.")
            row = ingest.FundReimbursementRecord(**vars(row))
        dates = {parse_date(day) for day in _DATE.findall(quote)}
        if (getattr(row, "isin", "") not in quote.upper() or any(
                (day := getattr(row, field, None)) and day not in dates
                for field in ("event_date", "acquisition_date", "disposal_date"))):
            raise Rejection("propuestas_invalidas", "La cita no acredita las fechas o el ISIN.")
        # Cada cifra declarada (también el cero) requiere su propia aparición en la cita.
        printed = Counter(_money(quote))
        proposed = Counter(reported_amounts(row).values())
        if proposed - printed or any(value != 0 for value in printed - proposed):
            outside("La cita contiene importes sin clasificar o distintos de los propuestos.")
        records.append(replace(row, holders_count=ownership.holders, ownership_basis=ownership.basis))
    return ingest.ExtractedDocument(document.file_sha256, document.file_name, tuple(records))


def _pdf_extraction(document, ignored, proposals):
    # La heurística no debe abrir una hipoteca por un pie legal ni extraer una fila de ceros.
    # Se conserva el documento original íntegro para el cortafuegos y la confirmación.
    pages = []
    offset = 0
    for page in document.pages:
        lines = tuple("" if offset + i in ignored else line for i, line in enumerate(page.lines))
        pages.append(replace(page, lines=lines))
        offset += max(1, len(lines))
    if proposals is None:
        extraction = ingest.extract_pdf_heuristic(replace(document, pages=tuple(pages)))
    else:
        if any(not page.has_text_layer for page in pages):
            outside("Todas las páginas deben tener texto verificable.")
        extraction = _proposed_pdf(document, proposals)
    totals = Counter()
    for page in pages:
        # Una cita no puede cubrir dos filas idénticas ni convertir un total en otro ingreso.
        cited = Counter(line for row in extraction.records if row.provenance.page == page.page_num
                        for line in row.provenance.raw_quote.splitlines() if any(_money(line)))
        printed = Counter(line for line in page.lines if any(_money(line)) and not _TOTAL_LINE.match(line))
        if printed - cited or (proposals is not None and cited - printed):
            outside(f"{document.file_name}, página {page.page_num}. Hay un importe sin clasificar o repetido.")
        # Los totales también exigen un cuadre cuando declaran cero. Las secciones vacías
        # fuera de alcance ya se han separado de estas líneas.
        totals.update((document.file_name, value) for line in page.lines
                      if _TOTAL_LINE.match(line) for value in _money(line))
    return extraction, totals


def _ingest(files, region: str, proposals=None):
    documents, extractions = [], []
    pdf_totals = Counter()
    files = list(files)
    if proposals is not None:
        pdfs = {f"documento-{i}.pdf" for i, (ext, _) in enumerate(files, 1) if ext == ".pdf"}
        if (not isinstance(proposals, dict) or not proposals or proposals.keys() - pdfs
                or not all(isinstance(rows, list) and rows for rows in proposals.values())):
            raise Rejection("propuestas_invalidas", "Indica una lista de partidas por alias de PDF de la sesión.")
    else:
        proposals = {}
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
        ignored = _scope_text("\n".join(page.text for page in document.pages), region, structured=ext != ".pdf")
        try:
            if ext == ".pdf":
                extraction, totals = _pdf_extraction(document, ignored, proposals.get(document.file_name))
                pdf_totals.update(totals)
            else:
                extraction = ingest.extract_structured(document, strict=True)
        except ingest.SchemaError:
            outside(f"El documento {index} tiene columnas o filas fuera de las tablas admitidas.")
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
    if pdf_totals - Counter((check.file_name, check.declared_cents) for check in dossier.reconciliations):
        outside("Hay un total sin clasificar en los PDF.")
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


def read_session(root: Path, args: dict, *, proposals=None):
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
    return Session(case, identity, _ingest(sources, region, proposals)), sources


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
