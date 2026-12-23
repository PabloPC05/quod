#!/usr/bin/env python3
"""Comprobaciones mecánicas del texto legal de Quod (AGENTS.md §1).

Reglas que producen ERROR:

1. **Texto literal.** Todo párrafo de prosa de un módulo (``src/**/*.catala_en.md``, sin
   contar los tests) que se parezca mucho a un párrafo de ``sources/`` (similitud difflib
   >= 0.85 en palabras) tiene que ser idéntico byte a byte a algún párrafo fijado. Si no
   lo es, es una copia alterada del BOE: el criterio es que solo el texto legal copiado
   se parece tanto al BOE, así que la prosa del agente no entra en la comparación.
2. **Redacción con efectos 2027.** Una línea que existe en la redacción posterior a 2026
   (fichero principal del ``MANIFEST``) de un precepto declarado en ``use_for`` de una
   instantánea **pre2027** (la que declara ``snapshot_of`` sobre el fichero principal **del
   mismo ejercicio**), y que no existe en la instantánea, no puede aparecer en un módulo: es
   texto con efectos 1 de enero de 2027, no vigente en el ejercicio 2026.

   Una instantánea con ``historical_of`` **no** es una pre2027: fija la redacción de **otro
   ejercicio** (la LIRPF a 31-12-2012 para el art. 68.1, `tax_year: 2012`) y sus diferencias
   con el texto fijado son las reformas de 2013 a 2026, no la reforma de 2027. Marcarlas como
   redacción 2027 convertiría en error cualquier párrafo del art. 68.1 posterior a 2012. Las dos
   claves se excluyen: un ``snapshot_of`` de otro ejercicio no se usa para detectar la reforma y
   se informa como aviso, porque un ``snapshot_of`` siempre es del mismo ejercicio.

Aviso que produce WARNING (no bloquea):

3. Condiciones ``not`` dentro de ``under condition``: AGENTS.md §1.2 prohíbe usarlas para
   silenciar un ``Conflict``, y solo el auditor puede decidir si son literales del BOE.

Cómo se separa el texto legal de la prosa del agente:

- Los bloques de código (```…```), los encabezados Markdown (``#``) y las citas de notas
  (``>`` y ``<small>``, que reproducen las notas de consolidación del BOE) no son texto
  legal del módulo y se descartan.
- Cada fila de tabla se compara por separado: las tablas del BOE van copiadas literales en
  los módulos y también tienen que coincidir, mientras que las tablas de prosa del agente
  se alejan del BOE lo suficiente como para no entrar en el umbral.
- Las líneas envueltas del Markdown se unen en un solo párrafo, para que un párrafo legal
  partido en varias líneas se compare entero contra el párrafo original.
- Un párrafo que solo se diferencia del original por decoración Markdown (``- ``,
  ``* ``, ``1. ``) cuenta como cita literal, no como alteración.

Modo `--file <ruta>` (repetible)
--------------------------------

Indexar los 27 ficheros del ``MANIFEST`` (~12,6 MB de texto, ~66 MB de pico) en cada
iteración es el cuello de botella de un agente que solo ha tocado un módulo. Con
``--file`` se comprueban **solo** los módulos indicados y se indexa **solo** lo que puede
citarse en ellos:

- la norma de su comunidad (por la ruta ``src/ccaa/<año>/<ccaa>/…`` o por el ``ccaa`` y ``tax_year`` del
  ``MANIFEST``),
- ``LIRPF``/``RIRPF`` —las escalas y los arts. 56.2 y 73 a 76 se transcriben de la ley
  estatal en todos los módulos autonómicos— y sus instantáneas ``pre2027``/``historical``,
- cualquier otra norma **citada por ruta** en el propio módulo (``sources/… .md``).

Si el módulo no está bajo ``src/ccaa/<año>/`` ni ``src/lirpf/<año>/``, si no tiene sus normas en el
``MANIFEST`` o si no se reconoce ninguna fuente, se indexa **todo**: el modo rápido nunca
puede dejar de comparar contra un texto fijado por no haberlo sabido clasificar. Sin
``--file`` el comportamiento es exactamente el de siempre.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections import defaultdict
from collections.abc import Sequence
from difflib import SequenceMatcher
from pathlib import Path
from typing import Iterator

ROOT = Path(__file__).resolve().parents[1]

# Similitud mínima (en palabras) para considerar que un párrafo «pretende ser» texto legal.
DEFAULT_SIMILARITY = 0.85
# Por debajo de esta similitud nada es una copia del BOE: se informa solo con --verbose.
NEAR_MISS_SIMILARITY = 0.60
# Longitud mínima (en caracteres) de un párrafo legal candidato.
MIN_PARAGRAPH_CHARS = 60
# Una fila de tabla del BOE es corta, pero también se copia literal.
MIN_TABLE_ROW_CHARS = 20
# Una línea de redacción 2027 tiene que ser lo bastante larga para ser texto legal y no
# un rótulo o una fila de cabecera reutilizada en varios preceptos.
MIN_LEGAL_LINE_CHARS = 40

CODE_FENCE = "```"
# Prefijos que no son prosa: encabezados, citas, html y metadatos Catala.
NON_PROSE_PREFIXES = ("#", ">", "<", "!")
NOTE_MARKERS = ("<small>", "[Ref. BOE-")

TOKEN_RE = re.compile(r"\w+", re.UNICODE)
KEYWORD_RE = re.compile(r"[0-9a-záéíóúüñç]+")
LIST_MARKER_RE = re.compile(r"^(?:[-*+]|\d{1,2}\.)\s+")


def _tokens(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def _keywords(text: str) -> set[str]:
    """Palabras largas del párrafo: índice invertido para descartar candidatos."""
    return {w for w in KEYWORD_RE.findall(text.lower()) if len(w) >= 5}


def _strip_decorations(text: str) -> str:
    """Quita los adornos Markdown que envuelven una cita literal del BOE."""
    stripped = text.strip()
    while True:
        without_marker = LIST_MARKER_RE.sub("", stripped, count=1).strip()
        if without_marker == stripped:
            return stripped
        stripped = without_marker


def module_paths(root: Path) -> list[Path]:
    """Módulos Catala del repo, sin los ficheros de tests (`src/**/tests/`)."""
    return [
        path
        for path in sorted((root / "src").rglob("*.catala_en.md"))
        if "tests" not in path.relative_to(root / "src").parts
    ]


# Rutas de módulos anuales en las capas autonómica y estatal.
CCAA_MODULE_RE = re.compile(r"^src/ccaa/(?P<year>20\d{2})/(?P<ccaa>[a-z0-9_]+)/")
LIRPF_MODULE_RE = re.compile(r"^src/lirpf/(?P<year>20\d{2})/")
# Norma citada por ruta dentro de un módulo (`sources/… .md`).
CITED_SOURCE_RE = re.compile(r"sources/[A-Za-z0-9_./-]+\.md")
# Las dos normas estatales que cita la capa autonómica: las escalas del ahorro, el
# mínimo del art. 56.2 y los arts. 73 a 76 se transcriben de la LIRPF y el desarrollo
# reglamentario de la RIRPF.
BASE_NORM_IDS = frozenset({"LIRPF_35_2006", "RIRPF_439_2007"})


def _is_base_norm(norm_id: str) -> bool:
    """Reconoce los IDs estatales anuales (p. ej. ``LIRPF_35_2006_2025``)."""
    return any(norm_id == base or norm_id.startswith(base + "_") for base in BASE_NORM_IDS)


def _module_year_and_ccaa(rel: str) -> tuple[str | None, str | None]:
    match = CCAA_MODULE_RE.match(rel)
    if match is not None:
        return match.group("year"), match.group("ccaa")
    match = LIRPF_MODULE_RE.match(rel)
    if match is not None:
        return match.group("year"), None
    return None, None


def _year_mismatch_errors(root: Path, modules: Sequence[Path], norms: dict[str, dict]) -> list[str]:
    """Rechaza una cita explícita a una fuente fijada para otro ejercicio."""
    errors: list[str] = []
    by_path = {norm.get("local_path"): norm for norm in norms.values() if norm.get("local_path")}
    for path in modules:
        rel = path.relative_to(root).as_posix()
        year, _ccaa = _module_year_and_ccaa(rel)
        if year is None:
            continue
        cited = set(CITED_SOURCE_RE.findall(path.read_text(encoding="utf-8")))
        for local_path in sorted(cited):
            norm = by_path.get(local_path)
            if norm is None or norm.get("tax_year") is None:
                continue
            # Una instantánea `historical_of` fija a propósito la redacción de otro
            # ejercicio (p. ej. la LIRPF a 31-12-2012 a la que remite la ley autonómica)
            # y su procedencia está declarada en el MANIFEST; no es una cita anual cruzada.
            if norm.get("historical_of"):
                continue
            if str(norm["tax_year"]) != year:
                errors.append(
                    f"Cita de fuente de otro ejercicio en {rel}: {local_path} está fijada para "
                    f"{norm['tax_year']}, pero el módulo es de {year}"
                )
    return errors


def resolve_module_files(root: Path, files: Sequence[str | Path]) -> list[Path]:
    """Rutas absolutas de los `--file`: solo módulos `src/**/*.catala_en.md` existentes.

    Lanza `ValueError` con el motivo si alguna ruta no es un módulo, para que el CLI lo
    informe antes de indexar nada.
    """
    resolved: dict[Path, None] = {}
    src = (root / "src").resolve()
    for raw in files:
        path = Path(raw)
        path = (path if path.is_absolute() else root / path).resolve()
        if not path.is_file():
            raise ValueError(f"{raw}: no existe (se esperaba un módulo .catala_en.md)")
        if path.suffixes[-2:] != [".catala_en", ".md"]:
            raise ValueError(f"{raw}: no es un módulo Catala (*.catala_en.md)")
        if src not in path.parents:
            raise ValueError(f"{raw}: queda fuera de src/, no es un módulo del proyecto")
        if "tests" in path.relative_to(src).parts:
            raise ValueError(f"{raw}: está en un directorio tests/, la comprobación de texto legal no lo revisa")
        resolved[path] = None
    return sorted(resolved)


def reachable_norm_ids(root: Path, modules: Sequence[Path], norms: dict[str, dict]) -> set[str] | None:
    """Normas del `MANIFEST` que puede citar un conjunto de módulos, o `None` (todas).

    El modo `--file` selecciona solo las fuentes del ejercicio de la ruta anual. Si un
    módulo no puede clasificarse o faltan sus fuentes, indexa todo por seguridad.
    """
    if not norms:
        return None
    selected: set[str] = set()
    recognized = False
    for path in modules:
        rel = path.relative_to(root).as_posix()
        year, slug = _module_year_and_ccaa(rel)
        if year is None:
            return None
        annual = {
            nid: norm for nid, norm in norms.items()
            if norm.get("tax_year") is None or str(norm.get("tax_year")) == year
        }
        if not any(str(norm.get("tax_year")) == year for norm in annual.values()):
            return None
        of_ccaa = {
            nid for nid, norm in annual.items()
            if slug is not None and norm.get("ccaa") == slug
        }
        if slug is not None and not of_ccaa:
            return None
        recognized = True
        selected |= of_ccaa
        selected |= {nid for nid in annual if _is_base_norm(nid)}
        cited = set(CITED_SOURCE_RE.findall(path.read_text(encoding="utf-8")))
        selected |= {nid for nid, norm in annual.items() if norm.get("local_path") in cited}
    if not recognized:
        return None
    # Las instantáneas de la misma selección se indexan junto a su norma principal.
    for nid, norm in norms.items():
        if norm.get("snapshot_of") in selected or norm.get("historical_of") in selected:
            selected.add(nid)
    return selected


def iter_paragraphs(text: str) -> Iterator[tuple[int, str]]:
    """Párrafos de prosa Markdown: (línea inicial, texto) fuera de los bloques de código.

    Cada fila de tabla va por separado; las líneas envueltas se unen en un párrafo.
    """
    in_code = False
    buffer: list[str] = []
    start = 0
    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if line.startswith(CODE_FENCE):
            if buffer:
                yield start, " ".join(buffer)
                buffer = []
            in_code = not in_code
            continue
        if in_code:
            continue
        if not line:
            if buffer:
                yield start, " ".join(buffer)
                buffer = []
            continue
        if line.startswith(NON_PROSE_PREFIXES):
            if buffer:
                yield start, " ".join(buffer)
                buffer = []
            continue
        if line.startswith("|"):
            if buffer:
                yield start, " ".join(buffer)
                buffer = []
            yield lineno, line
            continue
        if not buffer:
            start = lineno
        buffer.append(line)
    if buffer:
        yield start, " ".join(buffer)


class SourceIndex:
    """Párrafos de `sources/` indexados por palabra para comparar sin recorrerlos todos.

    El índice se construye una sola vez por ejecución y crece con `sources/`: con las 15 leyes
    autonómicas y las normas auxiliares son ~52.000 párrafos. Para no multiplicar la memoria se
    guardan los párrafos **deduplicados** (el BOE repite miles de líneas entre normas y entre
    artículos), se descartan los que nunca se comparan por longitud (`MIN_TABLE_ROW_CHARS`) y los
    tokens de cada párrafo se calculan **bajo demanda** en `best_match`, con una caché por
    posición: precalcularlos costaba 100 MB de los 172 MB de la comprobación.
    """

    def __init__(self, entries: list[tuple[str, str, int]], files: list[str] | None = None) -> None:
        # entries: (párrafo, ruta relativa del fichero de origen, línea)
        self.entries = entries
        # Rutas de `sources/` que se han indexado (con `--file`, solo las pertinentes).
        self.files = files or []
        self._exact = {text: pos for pos, (text, _o, _l) in enumerate(entries)}
        self._index: dict[str, list[int]] = defaultdict(list)
        self._tokens_cache: dict[int, list[str]] = {}
        for pos, (text, _o, _l) in enumerate(entries):
            for word in _keywords(text):
                self._index[word].append(pos)

    @classmethod
    def from_manifest(cls, root: Path, only: set[str] | None = None) -> "SourceIndex":
        """Índice de `sources/`; con `only`, solo las normas de esos `id`.

        `only=None` indexa el `MANIFEST` entero, que es el comportamiento sin `--file`.
        """
        entries: list[tuple[str, str, int]] = []
        seen: set[str] = set()
        files: list[str] = []
        for norm_id, norm in load_manifest(root).items():
            if only is not None and norm_id not in only:
                continue
            path = root / norm["local_path"]
            if not path.is_file():
                continue
            files.append(norm["local_path"])
            for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
                paragraph = raw.strip()
                # Un párrafo más corto que la fila de tabla mínima nunca llega a compararse
                # (`iter_paragraphs` + el umbral de `check_literal_text`), así que no se indexa.
                if len(paragraph) < MIN_TABLE_ROW_CHARS or paragraph in seen:
                    continue
                seen.add(paragraph)
                entries.append((paragraph, norm["local_path"], lineno))
        return cls(entries, files)

    def origin(self, pos: int) -> tuple[str, int]:
        _text, origin, lineno = self.entries[pos]
        return origin, lineno

    def exact_position(self, paragraph: str) -> int | None:
        return self._exact.get(paragraph)

    def _tokens_at(self, pos: int) -> list[str]:
        cached = self._tokens_cache.get(pos)
        if cached is None:
            cached = _tokens(self.entries[pos][0])
            self._tokens_cache[pos] = cached
        return cached

    def best_match(self, paragraph: str, *, candidates: int = 25) -> tuple[float, int | None]:
        """(similitud en palabras, posición del párrafo de `sources/` más parecido)."""
        hits: dict[int, int] = defaultdict(int)
        for word in _keywords(paragraph):
            for pos in self._index.get(word, ()):
                hits[pos] += 1
        if not hits:
            return 0.0, None
        wanted = _tokens(paragraph)
        best, best_pos = 0.0, None
        for pos, _shared in sorted(hits.items(), key=lambda kv: (-kv[1], kv[0]))[:candidates]:
            ratio = SequenceMatcher(None, wanted, self._tokens_at(pos), autojunk=False).ratio()
            if ratio > best:
                best, best_pos = ratio, pos
        return best, best_pos


def load_manifest(root: Path) -> dict[str, dict]:
    """Entradas del `MANIFEST` indexadas por `id`."""
    manifest = root / "sources" / "MANIFEST.json"
    if not manifest.exists():
        return {}
    data = json.loads(manifest.read_text(encoding="utf-8"))
    return {norm["id"]: norm for norm in data.get("norms", []) if norm.get("id")}


# Claves del MANIFEST que declaran una instantánea. `snapshot_of` es la redacción del *mismo*
# ejercicio anterior a una reforma con efectos 1 de enero del ejercicio siguiente (pre2027);
# `historical_of` es la redacción de *otro* ejercicio (p. ej. la LIRPF a 31-12-2012).
SNAPSHOT_KEYS = ("snapshot_of", "historical_of")


def snapshot_kind(norm: dict) -> str | None:
    """`'snapshot_of'`, `'historical_of'` o None si la norma no es una instantánea."""
    declared = [key for key in SNAPSHOT_KEYS if norm.get(key)]
    if len(declared) > 1:
        return "conflictiva"
    return declared[0] if declared else None


def contemporary_snapshots(
    norms: dict[str, dict], errors: list[str], warnings: list[str]
) -> tuple[list[tuple[dict, dict]], int]:
    """Parejas (instantánea pre2027, versión fijada) y cuántas instantáneas históricas hay.

    Solo las instantáneas `snapshot_of` del mismo ejercicio sirven para detectar la redacción
    con efectos 2027. Una `historical_of` fija otro ejercicio y se aparta del cálculo: sus
    diferencias con el texto vigente son las reformas intermedias, no la de 2027.
    """
    pairs: list[tuple[dict, dict]] = []
    historicas = 0
    for norm in norms.values():
        kind = snapshot_kind(norm)
        if kind is None:
            continue
        if kind == "conflictiva":
            errors.append(
                f"{norm['id']}: declara a la vez 'snapshot_of' y 'historical_of'; una instantánea "
                "es de la redacción del mismo ejercicio (pre2027) o de otro, nunca de las dos cosas"
            )
            continue
        target_id = norm[kind]
        current = norms.get(target_id)
        if current is None:
            errors.append(
                f"{norm['id']}: su instantánea declara '{kind}': {target_id}, que no está en el MANIFEST"
            )
            continue
        if kind == "historical_of":
            historicas += 1
            if norm.get("tax_year") == current.get("tax_year"):
                warnings.append(
                    f"{norm['id']}: 'historical_of' apunta a {target_id}, del mismo ejercicio "
                    f"({norm.get('tax_year')}); una instantánea histórica fija otro ejercicio "
                    "(para la redacción pre2027 del mismo ejercicio se usa 'snapshot_of')"
                )
            continue
        if norm.get("tax_year") != current.get("tax_year"):
            warnings.append(
                f"{norm['id']}: 'snapshot_of' apunta a {target_id}, de otro ejercicio "
                f"({norm.get('tax_year')} frente a {current.get('tax_year')}); no se usa para "
                "detectar la redacción con efectos 2027"
            )
            continue
        pairs.append((norm, current))
    return pairs, historicas



def check_literal_text(
    root: Path,
    errors: list[str],
    *,
    similarity: float = DEFAULT_SIMILARITY,
    verbose: bool = False,
    stats: dict[str, float] | None = None,
    modules: Sequence[Path] | None = None,
    norm_ids: set[str] | None = None,
) -> None:
    """Cada párrafo que se parece a un párrafo de `sources/` tiene que ser idéntico."""
    if not (root / "sources" / "MANIFEST.json").exists():
        errors.append("Falta sources/MANIFEST.json: no hay texto legal fijado contra el que comparar")
        return

    started = time.perf_counter()
    index = SourceIndex.from_manifest(root, norm_ids)
    targets = list(modules) if modules is not None else module_paths(root)
    checked = matched = 0
    near_misses: list[str] = []

    for path in targets:
        rel = path.relative_to(root)
        for lineno, paragraph in iter_paragraphs(path.read_text(encoding="utf-8")):
            if any(marker in paragraph for marker in NOTE_MARKERS):
                continue
            is_row = paragraph.startswith("|")
            if len(paragraph) < (MIN_TABLE_ROW_CHARS if is_row else MIN_PARAGRAPH_CHARS):
                continue
            checked += 1
            exact = index.exact_position(paragraph)
            if exact is not None:
                matched += 1
                continue
            decorated = _strip_decorations(paragraph)
            if index.exact_position(decorated) is not None:
                matched += 1
                continue
            ratio, pos = index.best_match(paragraph)
            if pos is None:
                continue
            origin, origin_line = index.origin(pos)
            if ratio >= similarity:
                errors.append(
                    f"Texto legal alterado en {rel}:{lineno}: no coincide byte a byte con {origin}:{origin_line} "
                    f"(similitud {ratio:.2f}) — «{_snippet(paragraph)}»"
                )
            elif verbose and ratio >= NEAR_MISS_SIMILARITY:
                near_misses.append(
                    f"cerca del umbral ({ratio:.2f}) frente a {origin}:{origin_line} en {rel}:{lineno}: "
                    f"«{_snippet(paragraph)}»"
                )

    if verbose:
        for line in near_misses:
            print(f"INFO - párrafo {line}")
    if stats is not None:
        stats["parrafos"] = checked
        stats["identicos"] = matched
        stats["fuentes_indexadas"] = len(index.files)
        stats["parrafos_fuente"] = len(index.entries)
        stats["modulos_comprobados"] = len(targets)
        stats["segundos_texto_literal"] = time.perf_counter() - started


def check_2027_wording(
    root: Path,
    errors: list[str],
    *,
    warnings: list[str] | None = None,
    stats: dict[str, float] | None = None,
    modules: Sequence[Path] | None = None,
    norm_ids: set[str] | None = None,
) -> None:
    """Ninguna línea exclusiva de la redacción con efectos 2027 puede estar en un módulo."""
    started = time.perf_counter()
    norms = load_manifest(root)
    if not norms:
        return
    reported = warnings if warnings is not None else []

    # Texto de cada módulo con las líneas y los párrafos unidos, para que una línea
    # legal envuelta en varias líneas del Markdown se siga encontrando igual.
    haystacks: list[tuple[str, Path, str]] = []
    for path in modules if modules is not None else module_paths(root):
        text = path.read_text(encoding="utf-8")
        joined = "\n".join(
            [line.strip() for line in text.splitlines() if line.strip()]
            + [paragraph for _lineno, paragraph in iter_paragraphs(text)]
        )
        haystacks.append((text, path.relative_to(root), joined))

    pairs, historicas = contemporary_snapshots(norms, errors, reported)
    if norm_ids is not None:
        # Con `--file` solo se buscan las reformas de las normas que puede citar el módulo.
        pairs = [(norm, current) for norm, current in pairs if norm["id"] in norm_ids]
    revisions = 0
    for norm, current in pairs:
        snapshot_path = root / norm["local_path"]
        current_path = root / current["local_path"]
        if not snapshot_path.is_file() or not current_path.is_file():
            continue
        snapshot_lines = {line.strip() for line in snapshot_path.read_text(encoding="utf-8").splitlines()}
        snapshot_text = snapshot_path.read_text(encoding="utf-8")
        use_for = ", ".join(norm.get("use_for") or []) or "sin preceptos declarados"

        for lineno, raw in enumerate(current_path.read_text(encoding="utf-8").splitlines(), start=1):
            line = raw.strip()
            if len(line) < MIN_LEGAL_LINE_CHARS or line in snapshot_lines:
                continue
            # Si la instantánea contiene la línea dentro de un párrafo más largo, no se
            # puede atribuir la diferencia a la reforma: se descarta para no dar un falso
            # positivo.
            if line in snapshot_text:
                continue
            revisions += 1
            for module_text, rel, haystack in haystacks:
                if line not in haystack:
                    continue
                module_line = _locate(module_text, line)
                errors.append(
                    f"Redacción con efectos 2027 en {rel}:{module_line}: «{_snippet(line)}» solo existe en "
                    f"{current['local_path']}:{lineno} y no en la instantánea {norm['local_path']} "
                    f"(use_for: {use_for})"
                )
                break

    if stats is not None:
        stats["lineas_2027"] = revisions
        stats["instantaneas_pre2027"] = len(pairs)
        stats["instantaneas_historicas"] = historicas
        stats["segundos_redaccion_2027"] = time.perf_counter() - started


def check_negative_conditions(
    root: Path, warnings: list[str], modules: Sequence[Path] | None = None
) -> None:
    """Avisa de cada `not` dentro de `under condition`: decide el auditor, no el script."""
    for path in modules if modules is not None else module_paths(root):
        rel = path.relative_to(root)
        for lineno, condition in _iter_under_conditions(path.read_text(encoding="utf-8")):
            if not re.search(r"\bnot\b", condition):
                continue
            warnings.append(
                f"Condición negativa en {rel}:{lineno}: «{_snippet(condition, 140)}» — "
                "comprobar que es literal del BOE y no un atajo para silenciar un Conflict"
            )


def _iter_under_conditions(text: str) -> Iterator[tuple[int, str]]:
    """Cada `under condition` de los bloques de código, con sus líneas de continuación."""
    lines = text.splitlines()
    in_code = False
    for index, raw in enumerate(lines):
        stripped = raw.strip()
        if stripped.startswith(CODE_FENCE):
            in_code = not in_code
            continue
        if not in_code or not stripped:
            continue
        match = re.match(r"^(\s*).*\bunder condition\b", raw)
        if match is None:
            continue
        indent = len(match.group(1))
        parts = [stripped]
        for following in lines[index + 1 :]:
            continuation = following.strip()
            if not continuation:
                continue
            if len(following) - len(following.lstrip()) <= indent:
                break
            parts.append(continuation)
        yield index + 1, " ".join(parts)


def _locate(text: str, needle: str) -> int:
    for lineno, paragraph in iter_paragraphs(text):
        if needle in paragraph:
            return lineno
    for lineno, line in enumerate(text.splitlines(), start=1):
        if needle in line:
            return lineno
    return 0


def _snippet(text: str, limit: int = 110) -> str:
    return text if len(text) <= limit else text[: limit - 1] + "…"


def run(
    root: Path = ROOT,
    *,
    similarity: float = DEFAULT_SIMILARITY,
    literal_text: bool = True,
    verbose: bool = False,
    stats: dict[str, float] | None = None,
    files: Sequence[str | Path] | None = None,
) -> tuple[list[str], list[str]]:
    """Devuelve (errores, avisos) de las comprobaciones de texto legal.

    `files` es el modo `--file`: comprueba solo esos módulos e indexa solo las normas que
    pueden citar (ver `reachable_norm_ids`). Sin `files`, recorre todos los módulos y el
    `MANIFEST` entero, que es el comportamiento de la comprobación completa.
    """
    errors: list[str] = []
    warnings: list[str] = []
    # `--file` resuelve rutas absolutas, así que la raíz se resuelve siempre para que
    # `Path.relative_to(root)` funcione con cualquier `--root` relativo.
    root = Path(root).resolve()
    modules: list[Path] | None = None
    norm_ids: set[str] | None = None
    if files is not None:
        modules = resolve_module_files(root, files)
        norms = load_manifest(root)
        errors.extend(_year_mismatch_errors(root, modules, norms))
        norm_ids = reachable_norm_ids(root, modules, norms)

    if literal_text:
        check_literal_text(
            root,
            errors,
            similarity=similarity,
            verbose=verbose,
            stats=stats,
            modules=modules,
            norm_ids=norm_ids,
        )
    check_2027_wording(root, errors, warnings=warnings, stats=stats, modules=modules, norm_ids=norm_ids)
    check_negative_conditions(root, warnings, modules=modules)
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    parser.add_argument(
        "--similarity",
        type=float,
        default=DEFAULT_SIMILARITY,
        help=f"similitud mínima para considerar un párrafo texto legal (por defecto {DEFAULT_SIMILARITY})",
    )
    parser.add_argument("--skip-literal-text", action="store_true", help="omite la comparación párrafo a párrafo")
    parser.add_argument("--verbose", action="store_true", help="informa de los párrafos cerca del umbral")
    parser.add_argument(
        "--file",
        action="append",
        default=None,
        metavar="RUTA",
        help=(
            "comprueba solo este módulo y indexa solo las fuentes que puede citar "
            "(repetible: --file a.catala_en.md --file b.catala_en.md)"
        ),
    )
    args = parser.parse_args(argv)

    stats: dict[str, float] = {}
    try:
        errors, warnings = run(
            args.root,
            similarity=args.similarity,
            literal_text=not args.skip_literal_text,
            verbose=args.verbose,
            stats=stats,
            files=args.file,
        )
    except ValueError as error:
        parser.error(str(error))
    for warning in warnings:
        print(f"WARNING - {warning}")
    for error in errors:
        print(f"ERROR - {error}", file=sys.stderr)
    print(
        f"check_legal_text.py {('ERRORES' if errors else 'OK')}: "
        f"{stats.get('parrafos', 0)} párrafos revisados, "
        f"{stats.get('identicos', 0)} idénticos byte a byte al BOE, "
        f"{stats.get('lineas_2027', 0)} líneas exclusivas de la redacción 2027 "
        f"({stats.get('instantaneas_pre2027', 0)} instantáneas pre2027 y "
        f"{stats.get('instantaneas_historicas', 0)} históricas), "
        f"{len(warnings)} avisos "
        f"({stats.get('modulos_comprobados', 0)} módulos y "
        f"{stats.get('fuentes_indexadas', 0)} fuentes indexadas: "
        f"{stats.get('segundos_texto_literal', 0.0):.2f}s + "
        f"{stats.get('segundos_redaccion_2027', 0.0):.2f}s)."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
