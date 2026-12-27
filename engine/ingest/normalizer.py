"""Capa 1: normalizador universal de documentos (determinista y local).

PDF, CSV/TXT, XLSX, XML, JSON e imágenes → `NormalizedDocument`. En PDF usa `pymupdf`,
`pdfplumber` o `pypdf` si están instalados y, si no, `pdf_lite`. Los *backends* solo producen
fragmentos posicionados; el filtrado de texto rotado, la limpieza de glifos y la reconstrucción de
filas son comunes. No conoce ninguna plantilla de entidad.
"""

from __future__ import annotations

import csv
import hashlib
import importlib
import io
import json
import math
import re
import zipfile
import zlib
from dataclasses import dataclass, field, replace
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Callable
from xml.etree import ElementTree

from . import pdf_lite
from .pdf_lite import Span

MAX_BYTES = 50_000_000
_IMAGE_MAGIC = (b"\x89PNG", b"\xff\xd8\xff", b"II*\x00", b"MM\x00*")


@dataclass(frozen=True)
class Page:
    page_num: int
    text: str
    lines: tuple[str, ...]
    has_text_layer: bool = True
    rows: tuple[tuple[str, ...], ...] = ()  # solo ficheros tabulares


@dataclass(frozen=True)
class NormalizedDocument:
    file_sha256: str
    file_name: str
    pages: tuple[Page, ...]
    media_type: str = "text"
    warnings: tuple[str, ...] = ()
    raw_bytes: bytes = field(default=b"", repr=False)


# ---------------------------------------------------------------- PDF


def clean_glyph_noise(text: str) -> str:
    """Quita los restos de marcos dibujados con glifos (`{ }}}}...{{{{`)."""
    text = re.sub(r"[{}][{}.\s]*[{}]", " ", text)
    return re.sub(r"\s{2,}", "  ", re.sub(r"[{}]", "", text)).strip()


def assemble_lines(spans: list[Span]) -> tuple[str, ...]:
    """Descarta texto rotado y reconstruye filas por proximidad vertical."""
    upright = [s for s in spans if s.text.strip() and min(s.angle % 360, 360 - s.angle % 360) < 1.0]
    rows: list[list[Span]] = []
    for span in sorted(upright, key=lambda s: (s.y, s.x)):
        if rows and abs(span.y - rows[-1][0].y) <= max(2.0, 0.45 * min(span.size, rows[-1][0].size)):
            rows[-1].append(span)
        else:
            rows.append([span])
    lines = []
    for row in rows:
        text, end = "", None
        for span in sorted(row, key=lambda s: s.x):
            if end is not None:
                gap = span.x - end
                if gap > span.size * 1.0:
                    text += "  "
                elif gap > span.size * 0.15 and not text.endswith(" "):
                    text += " "
            text += span.text
            end = span.x + (span.width if span.width is not None else 0.5 * span.size * len(span.text))
        text = clean_glyph_noise(text)
        if text:
            lines.append(text)
    return tuple(lines)


def _optional(name: str) -> Any:
    try:
        return importlib.import_module(name)
    except ImportError:
        return None


def _spans_pymupdf(module: Any, data: bytes) -> list[list[Span]]:
    pages = []
    with module.open(stream=data, filetype="pdf") as doc:
        for page in doc:
            spans = []
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", ()):
                    dx, dy = line["dir"]
                    angle = math.degrees(math.atan2(-dy, dx)) % 360
                    for s in line["spans"]:
                        x0, _, x1, _ = s["bbox"]
                        spans.append(Span(x0, s["origin"][1], s["text"], angle, s["size"], x1 - x0))
            pages.append(spans)
    return pages


def _spans_pdfplumber(module: Any, data: bytes) -> list[list[Span]]:
    with module.open(io.BytesIO(data)) as doc:
        return [
            [
                Span(c["x0"], c["bottom"], c["text"],
                     math.degrees(math.atan2(c["matrix"][1], c["matrix"][0])) % 360, c["size"], c["x1"] - c["x0"])
                for c in page.chars
            ]
            for page in doc.pages
        ]


def _spans_pypdf(module: Any, data: bytes) -> list[list[Span]]:
    pages = []
    for page in module.PdfReader(io.BytesIO(data)).pages:
        spans: list[Span] = []

        def visit(text, cm, tm, font, size, spans=spans, rotate=page.rotation):
            matrix = pdf_lite._mul(tuple(tm), tuple(cm))
            angle = (math.degrees(math.atan2(matrix[1], matrix[0])) - rotate) % 360
            if text.strip():
                spans.append(Span(matrix[4], -matrix[5], text.strip("\n"), angle, size or 10.0))

        page.extract_text(visitor_text=visit)
        pages.append(spans)
    return pages


def _spans_lite(data: bytes) -> list[list[Span]]:
    doc = pdf_lite.Document(data)
    pages = []
    for page in doc.pages():
        try:
            pages.append(pdf_lite.page_spans(doc, page))
        except (pdf_lite.PdfError, zlib.error, ValueError, TypeError, KeyError, RecursionError):
            pages.append([])
    return pages


def _pdf(data: bytes) -> tuple[list[Page], list[str]]:
    warnings: list[str] = []
    spans_by_page: list[list[Span]] | None = None
    for name, reader in (("pymupdf", _spans_pymupdf), ("pdfplumber", _spans_pdfplumber), ("pypdf", _spans_pypdf)):
        module = _optional(name)
        if module is None:
            continue
        try:
            spans_by_page = reader(module, data)
            break
        except Exception as exc:  # noqa: BLE001 (se prueba el siguiente lector y se deja constancia)
            warnings.append(f"{name} no pudo leer el PDF: {type(exc).__name__}")
    if spans_by_page is None:
        try:
            spans_by_page = _spans_lite(data)
        except (pdf_lite.PdfError, zlib.error, ValueError, RecursionError) as exc:
            warnings.append(f"PDF ilegible sin OCR: {exc}")
            spans_by_page = []
    pages = []
    for number, spans in enumerate(spans_by_page or [[]], 1):
        lines = assemble_lines(spans)
        has_text = any(c.isalnum() for line in lines for c in line)
        pages.append(Page(number, "\n".join(lines), lines, has_text))
    return pages, warnings


# ---------------------------------------------------------------- tabulares


def _table_page(number: int, rows: list[list[str]]) -> Page:
    kept = tuple(tuple(c.strip() for c in row) for row in rows if any(c.strip() for c in row))
    lines = tuple(" ; ".join(row) for row in kept)
    return Page(number, "\n".join(lines), lines, bool(kept), kept)


def _decode_text(data: bytes) -> str:
    for encoding in ("utf-8-sig", "utf-16") if data[:2] in (b"\xff\xfe", b"\xfe\xff") else ("utf-8-sig",):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            pass
    return data.decode("cp1252", "replace")


def _csv(text: str) -> list[Page]:
    sample = text[:5000]
    delimiter = max((";", "\t", "|", ","), key=lambda d: (sample.count(d) > 0) * (1 if d == "," else 2))
    return [_table_page(1, list(csv.reader(io.StringIO(text), delimiter=delimiter)))]


def _xml_root(data: bytes) -> ElementTree.Element:
    if re.search(rb"<!(DOCTYPE|ENTITY)", data.replace(b"\x00", b"")):
        raise ValueError("XML con DTD o entidades: se rechaza")
    return ElementTree.fromstring(data)


def _xml_table(root: ElementTree.Element) -> list[list[str]]:
    """Cada elemento con hijos hoja (o atributos) es un registro; se emite como cabecera + filas."""
    records: list[dict[str, str]] = []
    for node in root.iter():
        item = {k.rsplit("}", 1)[-1]: v for k, v in node.attrib.items()}
        for child in node:
            if not len(child) and (child.text or "").strip():
                item[child.tag.rsplit("}", 1)[-1]] = child.text.strip()
        if not len(node) and item and (node.text or "").strip():
            item["importe"] = node.text.strip()
        if len(item) > 1:
            item["elemento"] = node.tag.rsplit("}", 1)[-1]
            records.append(item)
    return _records_to_rows(records)


def _records_to_rows(records: list[dict]) -> list[list[str]]:
    rows: list[list[str]] = []
    header: list[str] = []
    for record in records:
        keys = [str(k) for k in record]
        if keys != header:
            header = keys
            rows.append(header)
        rows.append(["" if v is None else str(v) for v in record.values()])
    return rows


def _xlsx(data: bytes) -> list[Page]:
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        if sum(i.file_size for i in archive.infolist()) > MAX_BYTES:
            raise ValueError("XLSX demasiado grande al descomprimir")
        names = archive.namelist()
        shared = []
        if "xl/sharedStrings.xml" in names:
            for item in _xml_root(archive.read("xl/sharedStrings.xml")).iter(f"{ns}si"):
                shared.append("".join(t.text or "" for t in item.iter(f"{ns}t")))
        date_styles: set[int] = set()
        if "xl/styles.xml" in names:
            styles = _xml_root(archive.read("xl/styles.xml"))
            custom = {
                int(f.get("numFmtId")) for f in styles.iter(f"{ns}numFmt")
                if re.search(r"[dy]", re.sub(r'"[^"]*"|\[[^\]]*\]', "", f.get("formatCode", "")), re.I)
            }
            formats = styles.find(f"{ns}cellXfs")
            for index, xf in enumerate(formats if formats is not None else ()):
                number = int(xf.get("numFmtId", 0))
                if 14 <= number <= 17 or number == 22 or number in custom:
                    date_styles.add(index)
        sheets = sorted(
            (n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)),
            key=lambda n: int(re.search(r"\d+", n.rsplit("/", 1)[1]).group()),
        )
        pages = []
        for number, sheet in enumerate(sheets, 1):
            rows = []
            for row in _xml_root(archive.read(sheet)).iter(f"{ns}row"):
                cells: list[str] = []
                for cell in row.findall(f"{ns}c"):
                    letters = re.match(r"[A-Z]*", cell.get("r", "")).group()
                    column = 0
                    for letter in letters:
                        column = column * 26 + ord(letter) - 64
                    cells.extend([""] * (min(column, 1000) - 1 - len(cells)))
                    kind = cell.get("t")
                    value = cell.findtext(f"{ns}v") or ""
                    if kind == "s" and value:
                        value = shared[int(value)]
                    elif kind == "inlineStr":
                        value = "".join(t.text or "" for t in cell.iter(f"{ns}t"))
                    elif value and kind in (None, "n"):
                        if int(cell.get("s", 0)) in date_styles:
                            value = (date(1899, 12, 30) + timedelta(days=int(float(value)))).isoformat()
                        else:
                            value = f"{float(value):.6f}".rstrip("0").rstrip(".")
                            if "." in value:
                                head, tail = value.split(".")
                                # coma decimal: evita leer «12.345» como doce mil
                                # nunca tres decimales: se leerían como separador de miles
                                value = f"{head},{tail.ljust(4 if len(tail) == 3 else 2, '0')}"
                    cells.append(value)
                rows.append(cells)
            pages.append(_table_page(number, rows))
    return pages


# ---------------------------------------------------------------- entrada


def normalize_bytes(data: bytes, file_name: str) -> NormalizedDocument:
    if len(data) > MAX_BYTES:
        raise ValueError(f"{file_name}: fichero de más de {MAX_BYTES} bytes")
    sha = hashlib.sha256(data).hexdigest()
    suffix = Path(file_name).suffix.lower()
    warnings: list[str] = []
    try:
        if data.lstrip()[:5] == b"%PDF-":
            media = "application/pdf"
            pages, warnings = _pdf(data)
        elif data.startswith(_IMAGE_MAGIC):
            media, pages = "image", [Page(1, "", (), False)]
        elif data.startswith(b"PK\x03\x04"):
            media, pages = "xlsx", _xlsx(data)
        elif suffix == ".xml" or data.lstrip()[:5] == b"<?xml":
            media, pages = "xml", [_table_page(1, _xml_table(_xml_root(data)))]
        elif suffix == ".json":
            media = "json"
            payload = json.loads(_decode_text(data), parse_float=str)
            if isinstance(payload, dict):
                payload = next((v for v in payload.values() if isinstance(v, list)), [payload])
            pages = [_table_page(1, _records_to_rows([r for r in payload if isinstance(r, dict)]))]
        elif b"\x00" not in data[:1000] or data[:2] in (b"\xff\xfe", b"\xfe\xff"):
            text = _decode_text(data)
            # La coma decimal de un extracto de texto no es un separador de columnas.
            if suffix == ".txt" and not re.search(r"[;|\t]|(?<!\d),", text.partition("\n")[0]):
                media, pages = "text", [Page(1, text, tuple(text.splitlines()), bool(text.strip()))]
            else:
                media, pages = "csv", _csv(text)
        else:
            media, pages = "unknown", []
            warnings.append("formato no reconocido")
    except (ValueError, KeyError, IndexError, OverflowError, zipfile.BadZipFile,
            ElementTree.ParseError, csv.Error) as exc:
        media, pages = "unknown", []
        warnings.append(f"fichero ilegible: {exc}")
    return NormalizedDocument(sha, file_name, tuple(pages), media, tuple(warnings), data)


def normalize(source: str | Path | tuple[str, bytes] | NormalizedDocument) -> NormalizedDocument:
    if isinstance(source, NormalizedDocument):
        return source
    if isinstance(source, tuple):
        name, data = source
        return normalize_bytes(data, name)
    path = Path(source)
    return normalize_bytes(path.read_bytes(), path.name)


def apply_ocr(document: NormalizedDocument, ocr: Callable[[bytes, int], str]) -> NormalizedDocument:
    """Rellena las páginas sin capa de texto con un OCR **independiente** del extractor.

    Siguen marcadas `has_text_layer=False`; el texto solo sirve para anclar importes.
    """
    pages = []
    for page in document.pages:
        if not page.has_text_layer:
            lines = tuple(line for line in (ocr(document.raw_bytes, page.page_num) or "").splitlines() if line.strip())
            page = replace(page, text="\n".join(lines), lines=lines)
        pages.append(page)
    return replace(document, pages=tuple(pages))
