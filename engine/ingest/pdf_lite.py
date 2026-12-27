"""Lector de PDF mínimo (solo biblioteca estándar): texto posicionado, sin render.

Es el respaldo de `normalizer` cuando no hay `pymupdf`, `pdfplumber` ni `pypdf`. Cubre objetos y
flujos `Flate`/`ASCII85`/`ASCIIHex`, flujos de objetos, `ToUnicode`, formularios y rotación. Lo que
no sabe leer (cifrado, filtros exóticos) deja la página sin capa de texto, que se deriva a OCR.
"""

from __future__ import annotations

import base64
import math
import re
import zlib
from dataclasses import dataclass
from typing import Any

MAX_STREAM = 50_000_000
_WS = b" \t\r\n\f\x00"
_DELIM = _WS + b"()<>[]{}/%"


class PdfError(ValueError):
    pass


class Name(str):
    pass


class Op(str):
    pass


@dataclass(frozen=True)
class Ref:
    num: int


@dataclass
class Stream:
    meta: dict
    raw: bytes


@dataclass(frozen=True)
class Span:
    """Fragmento de texto: `x` e `y` desde la esquina superior izquierda, `angle` en grados."""

    x: float
    y: float
    text: str
    angle: float = 0.0
    size: float = 10.0
    width: float | None = None


def _skip(data: bytes, pos: int) -> int:
    while pos < len(data):
        if data[pos] in _WS:
            pos += 1
        elif data[pos] == 0x25:  # comentario
            while pos < len(data) and data[pos] not in b"\r\n":
                pos += 1
        else:
            break
    return pos


def _literal(data: bytes, pos: int) -> tuple[bytes, int]:
    out, depth, pos = bytearray(), 1, pos + 1
    escapes = {110: 10, 114: 13, 116: 9, 98: 8, 102: 12}
    while pos < len(data):
        char = data[pos]
        if char == 0x5C and pos + 1 < len(data):
            nxt = data[pos + 1]
            octal = re.match(rb"[0-7]{1,3}", data[pos + 1:pos + 4])
            if octal:
                out.append(int(octal.group(), 8) & 0xFF)
                pos += 1 + len(octal.group())
                continue
            if nxt not in b"\r\n":
                out.append(escapes.get(nxt, nxt))
            pos += 2
            continue
        if char == 0x28:
            depth += 1
        elif char == 0x29:
            depth -= 1
            if not depth:
                return bytes(out), pos + 1
        out.append(char)
        pos += 1
    return bytes(out), pos


def parse(data: bytes, pos: int = 0, depth: int = 0) -> tuple[Any, int]:
    """Lee un objeto PDF (o un operador de contenido) a partir de `pos`."""
    pos = _skip(data, pos)
    if pos >= len(data):
        return None, pos
    if depth > 60:
        raise PdfError("anidamiento excesivo")
    char = data[pos:pos + 1]
    if data.startswith(b"<<", pos):
        out: dict = {}
        pos += 2
        while True:
            pos = _skip(data, pos)
            if data.startswith(b">>", pos) or pos >= len(data):
                return out, pos + 2
            key, pos = parse(data, pos, depth + 1)
            value, pos = parse(data, pos, depth + 1)
            out[str(key)] = value
    if char == b"<":
        end = data.find(b">", pos)
        digits = re.sub(rb"[^0-9A-Fa-f]", b"", data[pos + 1:end])
        return bytes.fromhex((digits + b"0" * (len(digits) % 2)).decode()), end + 1
    if char == b"(":
        return _literal(data, pos)
    if char == b"[":
        items: list = []
        pos += 1
        while True:
            pos = _skip(data, pos)
            if data.startswith(b"]", pos) or pos >= len(data):
                return items, pos + 1
            item, pos = parse(data, pos, depth + 1)
            items.append(item)
    end = pos + 1
    while end < len(data) and data[end] not in _DELIM:
        end += 1
    if char == b"/":
        raw = data[pos + 1:end].decode("latin-1")
        return Name(re.sub(r"#([0-9A-Fa-f]{2})", lambda m: chr(int(m[1], 16)), raw)), end
    token = data[pos:end].decode("latin-1")
    if re.fullmatch(r"[+-]?\d+", token):
        ref = re.compile(rb"\s+\d+\s+R(?![A-Za-z])").match(data, end)
        if ref and int(token) >= 0:
            return Ref(int(token)), ref.end()
        return int(token), end
    if re.fullmatch(r"[+-]?(\d+\.\d*|\.\d+)", token):
        return float(token), end
    if token in ("true", "false", "null"):
        return {"true": True, "false": False, "null": None}[token], end
    return Op(token), end


def decode_stream(stream: Stream, resolve) -> bytes:
    data = stream.raw
    filters = resolve(stream.meta.get("Filter")) or []
    for name in filters if isinstance(filters, list) else [filters]:
        if name == "FlateDecode":
            engine = zlib.decompressobj()
            data = engine.decompress(data, MAX_STREAM)
            if engine.unconsumed_tail:
                raise PdfError("flujo demasiado grande")
        elif name == "ASCII85Decode":
            data = base64.a85decode(data.strip().removeprefix(b"<~").removesuffix(b"~>"))
        elif name == "ASCIIHexDecode":
            data = bytes.fromhex(re.sub(rb"[^0-9A-Fa-f]", b"", data).decode())
        else:
            raise PdfError(f"filtro no soportado: {name}")
    return data


class Document:
    def __init__(self, data: bytes) -> None:
        if not data.lstrip()[:5] == b"%PDF-":
            raise PdfError("no es un PDF")
        if re.search(rb"/Encrypt\s+\d+\s+\d+\s+R", data):
            raise PdfError("PDF cifrado")
        self.objects: dict[int, Any] = {}
        pattern = re.compile(rb"(?<!\d)(\d+)\s+\d+\s+obj(?![A-Za-z])")
        pos = 0
        while match := pattern.search(data, pos):
            try:
                value, pos = parse(data, match.end())
            except (PdfError, ValueError, RecursionError):
                pos = match.end()
                continue
            after = _skip(data, pos)
            if isinstance(value, dict) and data.startswith(b"stream", after):
                start = after + 6
                start += 2 if data.startswith(b"\r\n", start) else 1
                length = value.get("Length")
                if not (isinstance(length, int) and b"endstream" in data[start + length:start + length + 20]):
                    end = data.find(b"endstream", start)
                    length = max(0, (end if end >= 0 else len(data)) - start)
                    while length and data[start + length - 1] in b"\r\n":
                        length -= 1
                value = Stream(value, data[start:start + length])
                pos = start + length
            self.objects[int(match.group(1))] = value
        self._expand_object_streams()

    def _expand_object_streams(self) -> None:
        for value in list(self.objects.values()):
            if not (isinstance(value, Stream) and value.meta.get("Type") == "ObjStm"):
                continue
            try:
                body = decode_stream(value, self.resolve)
                count, first = self.resolve(value.meta["N"]), self.resolve(value.meta["First"])
                header = [int(t) for t in body[:first].split()]
                for index in range(count):
                    num, offset = header[2 * index], header[2 * index + 1]
                    self.objects.setdefault(num, parse(body, first + offset)[0])
            except (PdfError, ValueError, KeyError, IndexError, zlib.error):
                continue

    def resolve(self, value: Any) -> Any:
        for _ in range(20):
            if not isinstance(value, Ref):
                return value
            value = self.objects.get(value.num)
        return None

    def pages(self) -> list[dict]:
        """Páginas en orden, con `Resources` y `Rotate` heredados."""
        out: list[dict] = []
        seen: set[int] = set()

        def walk(node: Any, inherited: dict) -> None:
            node = self.resolve(node)
            if not isinstance(node, dict) or id(node) in seen:
                return
            seen.add(id(node))
            inherited = {**inherited, **{k: node[k] for k in ("Resources", "Rotate", "MediaBox") if k in node}}
            if node.get("Type") == "Page":
                out.append({**node, **inherited})
            for kid in self.resolve(node.get("Kids")) or []:
                walk(kid, inherited)

        for value in self.objects.values():
            if isinstance(value, dict) and value.get("Type") == "Catalog":
                walk(value.get("Pages"), {})
                break
        if not out:
            out = [v for v in self.objects.values() if isinstance(v, dict) and v.get("Type") == "Page"]
        return out


_GLYPHS = {"Euro": "€", "space": " ", "period": ".", "comma": ",", "hyphen": "-", "minus": "-",
           "percent": "%", "slash": "/", "colon": ":", "parenleft": "(", "parenright": ")",
           **{n: str(i) for i, n in enumerate("zero one two three four five six seven eight nine".split())}}


class Font:
    def __init__(self, doc: Document, meta: dict) -> None:
        self.two_bytes = meta.get("Subtype") == "Type0"
        self.to_unicode: dict[int, str] = {}
        self.widths: dict[int, float] = {}
        self.default_width = 500.0
        cmap = doc.resolve(meta.get("ToUnicode"))
        if isinstance(cmap, Stream):
            self._read_cmap(decode_stream(cmap, doc.resolve))
        encoding = doc.resolve(meta.get("Encoding"))
        if isinstance(encoding, dict) and not self.two_bytes:
            code = 0
            for item in doc.resolve(encoding.get("Differences")) or []:
                if isinstance(item, int):
                    code = item
                    continue
                glyph = _GLYPHS.get(item, item if len(item) == 1 else None)
                if glyph is not None:
                    self.to_unicode.setdefault(code, glyph)
                code += 1
        first = doc.resolve(meta.get("FirstChar")) or 0
        for offset, width in enumerate(doc.resolve(meta.get("Widths")) or []):
            self.widths[first + offset] = float(doc.resolve(width) or 0)
        if self.two_bytes:
            self._read_cid_widths(doc, meta)

    def _read_cid_widths(self, doc: Document, meta: dict) -> None:
        for child in doc.resolve(meta.get("DescendantFonts")) or []:
            child = doc.resolve(child) or {}
            self.default_width = float(doc.resolve(child.get("DW")) or 1000)
            items = list(doc.resolve(child.get("W")) or [])
            while len(items) >= 2:
                first, second = items.pop(0), doc.resolve(items.pop(0))
                if isinstance(second, list):
                    for offset, width in enumerate(second):
                        self.widths[first + offset] = float(width)
                elif items:
                    width = float(items.pop(0))
                    for code in range(first, min(second, first + 65535) + 1):
                        self.widths[code] = width

    def _read_cmap(self, data: bytes) -> None:
        def uni(raw: bytes) -> str:
            return raw.decode("utf-16-be", "replace")

        for block in re.findall(rb"beginbfchar(.*?)endbfchar", data, re.S):
            tokens = re.findall(rb"<([0-9A-Fa-f\s]*)>", block)
            for source, target in zip(tokens[::2], tokens[1::2]):
                self.to_unicode[int(source, 16)] = uni(bytes.fromhex(target.decode()))
        for block in re.findall(rb"beginbfrange(.*?)endbfrange", data, re.S):
            pos = 0
            while True:
                low, pos = parse(block, pos)
                if not isinstance(low, bytes):
                    break
                high, pos = parse(block, pos)
                target, pos = parse(block, pos)
                start, stop = int.from_bytes(low, "big"), int.from_bytes(high, "big")
                for offset, code in enumerate(range(start, min(stop, start + 65535) + 1)):
                    if isinstance(target, list):
                        if offset < len(target):
                            self.to_unicode[code] = uni(target[offset])
                    elif target:
                        base = int.from_bytes(target, "big") + offset
                        self.to_unicode[code] = uni(base.to_bytes(max(2, len(target)), "big"))

    def decode(self, raw: bytes) -> tuple[str, float, int, int]:
        """Texto, anchura (milésimas de em), número de glifos y de espacios."""
        step = 2 if self.two_bytes else 1
        codes = [int.from_bytes(raw[i:i + step], "big") for i in range(0, len(raw), step)]
        chars = []
        for code in codes:
            if code in self.to_unicode:
                chars.append(self.to_unicode[code])
            elif not self.two_bytes:
                chars.append(bytes([code]).decode("cp1252", "replace"))
        width = sum(self.widths.get(c, self.default_width) for c in codes)
        return "".join(chars), width, len(codes), codes.count(32) if step == 1 else 0


def _mul(a: tuple, b: tuple) -> tuple:
    return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5])


_IDENTITY = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


def page_spans(doc: Document, page: dict) -> list[Span]:
    spans: list[Span] = []
    contents = doc.resolve(page.get("Contents"))
    parts = contents if isinstance(contents, list) else [contents]
    streams = [doc.resolve(p) for p in parts]
    body = b"\n".join(decode_stream(s, doc.resolve) for s in streams if isinstance(s, Stream))
    rotate = (doc.resolve(page.get("Rotate")) or 0) % 360
    _run(doc, body, doc.resolve(page.get("Resources")) or {}, _IDENTITY, rotate, spans, 0)
    return spans


def _run(doc: Document, body: bytes, resources: dict, ctm: tuple, rotate: int, spans: list, depth: int) -> None:
    fonts_meta = doc.resolve(resources.get("Font")) or {}
    xobjects = doc.resolve(resources.get("XObject")) or {}
    fonts: dict[str, Font] = {}
    default_font = Font(doc, {})
    state = {"font": default_font, "size": 10.0, "tc": 0.0, "tw": 0.0, "tz": 1.0, "tl": 0.0}
    stack: list = []
    tm = line = _IDENTITY
    operands: list = []
    pos = 0

    def move(x: float, y: float) -> None:
        nonlocal tm, line
        line = tm = _mul((1, 0, 0, 1, x, y), line)

    def show(items: list) -> None:
        nonlocal tm
        for item in items:
            if isinstance(item, (int, float)):
                tm = _mul((1, 0, 0, 1, -item / 1000 * state["size"] * state["tz"], 0), tm)
                continue
            if not isinstance(item, bytes):
                continue
            text, width, glyphs, spaces = state["font"].decode(item)
            advance = (width / 1000 * state["size"] + glyphs * state["tc"] + spaces * state["tw"]) * state["tz"]
            matrix = _mul(tm, ctm)
            scale = math.hypot(matrix[0], matrix[1]) or 1.0
            angle = (math.degrees(math.atan2(matrix[1], matrix[0])) - rotate) % 360
            x, y = matrix[4], matrix[5]
            if rotate == 90:
                x, y = y, -x
            elif rotate == 180:
                x, y = -x, -y
            elif rotate == 270:
                x, y = -y, x
            if text:
                spans.append(Span(x, -y, text, angle, state["size"] * scale, abs(advance) * scale))
            tm = _mul((1, 0, 0, 1, advance, 0), tm)

    while pos < len(body):
        token, pos = parse(body, pos)
        if not isinstance(token, Op):
            operands.append(token)
            continue
        args, operands = operands, []
        try:
            if token == "q":
                stack.append((ctm, dict(state)))
            elif token == "Q" and stack:
                ctm, state = stack.pop()
            elif token == "cm":
                ctm = _mul(tuple(args), ctm)
            elif token == "BT":
                tm = line = _IDENTITY
            elif token == "Tf":
                name = str(args[0])
                if name not in fonts and name in fonts_meta:
                    fonts[name] = Font(doc, doc.resolve(fonts_meta[name]) or {})
                state["font"], state["size"] = fonts.get(name, default_font), float(args[1])
            elif token == "Tm":
                tm = line = tuple(args)
            elif token in ("Td", "TD"):
                if token == "TD":
                    state["tl"] = -args[1]
                move(args[0], args[1])
            elif token == "T*":
                move(0, -state["tl"])
            elif token == "TL":
                state["tl"] = args[0]
            elif token == "Tc":
                state["tc"] = args[0]
            elif token == "Tw":
                state["tw"] = args[0]
            elif token == "Tz":
                state["tz"] = args[0] / 100
            elif token == "Tj":
                show(args[-1:])
            elif token == "TJ":
                show(args[-1])
            elif token in ("'", '"'):
                if token == '"':
                    state["tw"], state["tc"] = args[0], args[1]
                move(0, -state["tl"])
                show(args[-1:])
            elif token == "BI":
                end = re.compile(rb"\sEI(?![A-Za-z])").search(body, pos)
                pos = end.end() if end else len(body)
            elif token == "Do" and depth < 5:
                form = doc.resolve(xobjects.get(str(args[0])))
                if isinstance(form, Stream) and form.meta.get("Subtype") == "Form":
                    matrix = tuple(doc.resolve(form.meta.get("Matrix")) or _IDENTITY)
                    inner = doc.resolve(form.meta.get("Resources")) or resources
                    _run(doc, decode_stream(form, doc.resolve), inner, _mul(matrix, ctm), rotate, spans, depth + 1)
        except (IndexError, TypeError, ValueError):
            continue  # operador mal formado: se ignora, no se inventa texto
