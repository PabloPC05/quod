#!/usr/bin/env python3
"""Normaliza a Markdown el texto de una norma foral publicada en PDF (ADR 008).

Las Normas Forales de los Territorios Históricos (BOB, BOG, BOTHA) no están en `legalize-es`, así
que su fuente fijada es el **PDF consolidado oficial** de la Diputación, con su SHA-256. Los
checkers del repo (`check_legal_text.py`) leen párrafos de Markdown, de modo que del PDF se deriva
un `.md` de forma determinista:

1. `pdftotext -layout -enc UTF-8 <pdf> -` (poppler; la versión queda anotada en el MANIFEST);
2. este script, que **solo toca espacios en blanco**:
   - quita los saltos de página (`\\f`) y las líneas que son solo un número de página;
   - une las líneas envueltas de un párrafo con un espacio;
   - vuelve a unir un párrafo partido por un salto de página (el trozo anterior no acaba en
     `.`, `:` o `;` y el siguiente empieza en minúscula);
   - convierte cada fila de tabla (celdas separadas por 3 o más espacios) en `| a | b |`.

Invariante que el script comprueba siempre: la secuencia de palabras del `.md` (sin `|`) es
idéntica a la de la salida de `pdftotext` sin los números de página. Si no lo es, falla y no
escribe nada: el texto legal nunca se altera.

Uso:
    python3 scripts/normalize_foral_pdf.py <layout.txt> <salida.md>
    python3 scripts/normalize_foral_pdf.py --pdf <norma.pdf> <salida.md>   # llama a pdftotext
    python3 scripts/normalize_foral_pdf.py --check --pdf <norma.pdf> <salida.md>
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

PAGE_NUMBER_RE = re.compile(r"^\s*\d{1,4}\s*$")
CELL_SPLIT_RE = re.compile(r"\s{3,}")
END_OF_SENTENCE = (".", ":", ";")


LIST_MARKER_RE = re.compile(
    r"^(?:[-–•]|[a-zñ]{1,2}'?\)|\d{1,3}[ºª]?[.)]|[ivxlc]+\)|[A-Z]\)"
    r"|(?:Uno|Dos|Tres|Cuatro|Cinco|Seis|Siete|Ocho|Nueve|Diez)\.)$"
)


def is_table_row(line: str) -> bool:
    """Fila de tabla: 2+ celdas separadas por 3+ espacios, salvo «marcador de lista + texto»."""
    cells = CELL_SPLIT_RE.split(line.strip())
    if len(cells) < 2:
        return False
    if len(cells) == 2 and LIST_MARKER_RE.match(cells[0]):
        return False
    # Línea justificada (palabras sueltas sin cifras), no una tabla.
    singles = [c for c in cells if " " not in c and not any(ch.isdigit() for ch in c)]
    lower = sum(c[:1].islower() for c in singles)
    return not (len(cells) >= 4 and len(singles) >= len(cells) - 1 and 2 * lower >= len(singles))


def words(text: str) -> list[str]:
    return [w for w in text.replace("|", " ").split() if w]


def raw_words(layout: str) -> list[str]:
    kept = [ln for ln in layout.replace("\f", "\n").splitlines() if not PAGE_NUMBER_RE.match(ln)]
    return words("\n".join(kept))


def column_spans(rows: list[str]) -> list[tuple[int, int]]:
    """Columnas de un bloque de filas: tramos separados por 2+ posiciones en blanco en todas.

    Así una celda vacía (la cuota del primer tramo de una escala) sigue siendo una celda vacía en
    vez de desplazar las demás a la izquierda.
    """
    width = max(len(row) for row in rows)
    padded = [row.ljust(width) for row in rows]
    blank = [all(row[i] == " " for row in padded) for i in range(width)]
    spans: list[tuple[int, int]] = []
    i = 0
    while i < width:
        if blank[i]:
            i += 1
            continue
        start = i
        while i < width:
            if blank[i] and (i + 1 >= width or blank[i + 1]):
                break
            i += 1
        spans.append((start, i))
    return spans


def merge_complementary(rows: list[str], spans: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Une tramos contiguos que ninguna fila ocupa a la vez (cabecera a la izquierda y cifras
    alineadas a la derecha en la misma columna)."""
    width = max(len(row) for row in rows)
    padded = [row.ljust(width) for row in rows]

    def used(row: str, span: tuple[int, int]) -> bool:
        return bool(row[span[0] : span[1]].strip())

    merged: list[tuple[int, int]] = []
    for span in spans:
        if merged and not any(used(r, merged[-1]) and used(r, span) for r in padded):
            merged[-1] = (merged[-1][0], span[1])
        else:
            merged.append(span)
    return merged


def table_rows(rows: list[str]) -> list[str]:
    spans = merge_complementary(rows, column_spans(rows))
    out = []
    for row in rows:
        cells = [row.ljust(spans[-1][1])[a:b].strip() for a, b in spans]
        out.append("| " + " | ".join(cells) + " |")
    return out


def normalize(layout: str) -> str:
    blocks: list[tuple[str, str]] = []  # (tipo, texto) con tipo `p` (párrafo) o `t` (fila)
    buffer: list[str] = []
    table: list[str] = []
    broken_by_page = False

    def flush() -> None:
        nonlocal buffer
        if buffer:
            blocks.append(("p", " ".join(buffer)))
            buffer = []

    def flush_table() -> None:
        nonlocal table
        if table:
            blocks.extend(("t", row) for row in table_rows(table))
            table = []

    for raw in layout.split("\n"):
        if "\f" in raw:
            broken_by_page = True
            raw = raw.replace("\f", "")
        if PAGE_NUMBER_RE.match(raw):
            broken_by_page = True
            continue
        line = raw.strip()
        if is_table_row(raw):
            flush()
            table.append(raw.rstrip())
            broken_by_page = False
            continue
        flush_table()
        if not line:
            flush()
            continue
        if not buffer and broken_by_page and blocks and blocks[-1][0] == "p":
            previous = blocks[-1][1]
            if not previous.endswith(END_OF_SENTENCE) and line[:1].islower():
                buffer = [blocks.pop()[1]]
        broken_by_page = False
        buffer.append(CELL_SPLIT_RE.sub(" ", line))
    flush_table()
    flush()

    out: list[str] = []
    for i, (kind, text) in enumerate(blocks):
        if i and not (kind == "t" and blocks[i - 1][0] == "t"):
            out.append("")
        out.append(text)
    return "\n".join(out) + "\n"


def pdftotext(pdf: Path) -> str:
    result = subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"],
        check=True,
        capture_output=True,
    )
    return result.stdout.decode("utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("source", nargs="?", help="salida de `pdftotext -layout` ya extraída")
    parser.add_argument("output", help="fichero .md de salida")
    parser.add_argument("--pdf", help="PDF oficial: se extrae con pdftotext -layout")
    parser.add_argument("--check", action="store_true", help="no escribe: falla si difiere")
    args = parser.parse_args(argv)

    if args.pdf:
        layout = pdftotext(Path(args.pdf))
    elif args.source:
        layout = Path(args.source).read_text(encoding="utf-8")
    else:
        parser.error("indica <layout.txt> o --pdf <norma.pdf>")

    text = normalize(layout)
    if words(text) != raw_words(layout):
        print("ERROR: la normalización alteraría la secuencia de palabras; no se escribe", file=sys.stderr)
        return 1
    output = Path(args.output)
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != text:
            print(f"ERROR: {output} no coincide con la normalización del PDF", file=sys.stderr)
            return 1
        print(f"OK  {output} coincide con la normalización del PDF")
        return 0
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    print(f"Escrito {output} ({len(text.encode('utf-8'))} bytes, {len(words(text))} palabras)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
