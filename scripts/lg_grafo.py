#!/usr/bin/env python3
"""Grafo de citas y remisiones sobre `normative_impact.py` (línea Legalize LG19).

Qué añade sobre `normative_impact.py`
-------------------------------------
`normative_impact.py` construye el registro normativo y un grafo artículo→regla/test/ADR, y deja
las citas que no puede atribuir en `graph.unresolved` con su motivo. Este script **no**
reimplementa ese registro: lo consume (`build_snapshot`) y añade cuatro cosas que el prototipo
dejaba fuera:

1. **Resolución de citas ambiguas con la norma explícita y el contexto del documento.** Cuando
   `resolve_citation` responde `fuente_ambigua` o `sin_fuente`, aquí se buscan tres evidencias
   nuevas y solo se resuelve si **coinciden en una única norma**:

   | Modo | Evidencia | Se lee de |
   | :--- | :--- | :--- |
   | `apartado_en_el_texto` | el apartado citado (`art. 20.6`) solo existe en una de las normas candidatas | cuerpo del precepto en `sources/` |
   | `precepto_transcrito` | el documento transcribe el precepto citado (`## Artículo N. Título`) y su título casa con el de una sola fuente | fichero de `src/` o ADR |
   | `norma_en_la_seccion` | la norma que la sección **introduce antes** de la cita (alias o ruta `sources/…`) | encabezados y líneas previas del propio fichero |

   Si dos modos deciden normas distintas, la cita queda **sin resolver** con motivo
   `evidencia_en_conflicto`: un desacuerdo es un dato, no un empate que se rompa a dedo.

2. **Apartados.** El apartado de la cita (`art. 24.1.a`, `DA 61.1`) se conserva en el nodo
   (`NORMA#art-24.1.a`), se verifica contra los marcadores del texto transcrito (`1\\.`, `a)`) y
   participa en el impacto: un cambio en `art-24.2` afecta a quien cita `art-24` y a quien cita
   `art-24.2`, pero no a quien cita `art-24.1`.

3. **Remisiones recursivas con ciclos y procedencia.** De los textos fijados se extraen las
   remisiones entre preceptos («el apartado 2 de este artículo», «el artículo 68.4 de esta Ley»,
   «los artículos anteriores»), con el marcador que las sostiene; la clausura de impacto recorre
   esas remisiones **con conjunto de visitados** (un ciclo no cuelga el recorrido) y cada salto
   conserva su procedencia: la cadena de preceptos y los marcadores que la justifican.

4. **Impacto transitivo en scopes, tests y ADR.** Un precepto cambiado impacta a quien lo cita
   (regla, test, ADR), a quien cita a un precepto que remite a él y a los scopes que **usan** el
   scope impactado (`Modulo.Scope` mencionado en otro módulo), con su test. Todo con profundidad
   y cadena de procedencia.

Qué **no** hace: no edita `sources/` ni `src/`, no modela Derecho y no convierte una duda en un
vínculo. Lo que no se puede sostener con evidencia se emite como no resuelto, con su motivo.

Contrato de eventos (común a los `scripts/lg_<nombre>.py`)
----------------------------------------------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"grafo"` (nombre del módulo sin el prefijo `lg_`) |
| `boe_id` | identificador BOE de la fuente citada, o `null` |
| `article` | precepto con apartado si lo hay (`LIRPF_35_2006#art-24.1`), o `null` |
| `tax_year` | ejercicio de la fuente (int) o `null` |
| `source_commit` | commit fijado de la fuente en el `MANIFEST`, o `null` |
| `evidence` | lista de cadenas `fichero:línea …` con el hecho que sostiene el vínculo |
| `review_required` | `true` cuando el vínculo lo sostiene una inferencia (no una prueba) |
| `payload` | objeto; `payload.tipo` dice qué es: `cita`, `remision`, `no_resuelto`, `ciclo` o `impacto` |

`run` acepta además eventos de entrada que declaran un cambio (`payload.cambio`: `alta`,
`modificacion`, `baja`; se sigue leyendo el `payload.change` anterior y las dos claves que se
contradicen rechazan el evento): con ellos calcula el impacto transitivo y añade sus eventos. La
clave del precepto (`art-24`) se identifica con su norma —`payload.source_id`/`entry_id`, el `boe_id`
del evento o el único precepto del corpus que la lleva— y el evento de impacto sale con el `boe_id`,
el `tax_year` y el `source_commit` reales de esa fuente. Un cambio que no se puede identificar no se
impacta ni se descarta: se emite como `no_resuelto` con el motivo (`precepto_no_indexado`,
`precepto_ambiguo`, `boe_ambiguo`, `sin_precepto`).

CLI (JSON por defecto)
----------------------
```bash
python3 scripts/lg_grafo.py resolver                 # citas, remisiones y no resueltos
python3 scripts/lg_grafo.py resolver --summary       # lo mismo, en texto
python3 scripts/lg_grafo.py impacto --cambio LIRPF_35_2006#art-24 --summary
python3 scripts/lg_grafo.py impacto --events cambios.json     # eventos de entrada
python3 scripts/lg_grafo.py medir                    # antes y después sobre el corpus
```

Estado derivado: la extracción se cachea en `_target/lg_grafo/` (ya excluido por `.gitignore`).
Documentación de uso: `docs/lg_grafo.md`; tests: `tests/normative/test_lg_grafo.py`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import normative_impact as ni  # noqa: E402  (hermano del script, no un paquete)

SCHEMA = "quod.lg.grafo/1"
EVENT_KIND = "grafo"
ROOT = Path(__file__).resolve().parents[1]
CACHE_DIRNAME = Path("_target") / "lg_grafo"
DEFAULT_MAX_DEPTH = 4

#: Modos con los que este script resuelve una cita que el prototipo no atribuía, de más a menos
#: fuerte. El orden decide qué modo se cita como responsable cuando dos coinciden.
MODO_POR_FUERZA = ("apartado_en_el_texto", "precepto_transcrito", "norma_en_la_seccion")

#: Clase de cambio de un precepto. `cambio` es la clave canónica de la línea; `change` es el nombre
#: anterior, que se sigue leyendo para no romper un evento ya emitido. Las dos valen lo mismo o el
#: evento se rechaza: una contradicción no se resuelve eligiendo una de las dos.
CAMBIO_KEY = "cambio"
CAMBIO_ANTERIOR_KEY = "change"
CAMBIOS = ("alta", "modificacion", "baja")

#: Por qué un cambio declarado no llega a impactar en nada. Se informa, no se descarta en silencio.
MOTIVOS_DE_CAMBIO = {
    "sin_clase_de_cambio": "el evento no declara alta, modificacion ni baja",
    "sin_precepto": "el evento no trae la clave del precepto en `article`",
    "precepto_no_indexado": "ninguna fuente del corpus indexa ese precepto",
    "precepto_ambiguo": "varias fuentes indexan ese precepto y el evento no dice de cuál es",
    "boe_ambiguo": "varias fuentes con ese BOE ID indexan el precepto",
}


class GrafoError(ValueError):
    """Evento de entrada que no cumple el contrato de la línea y no se puede interpretar."""

# ------------------------------------------------------------------ apartados

#: Marcadores de apartado del texto consolidado: `1\.` / `1.` / `1.º` / `1.ª` y la letra `a)`.
#: Se exige que empiecen la línea: una mención «en el apartado 6» dentro de un párrafo no es el
#: marcador del apartado, es una remisión, y no acredita que ese apartado exista.
APARTADO_NUM_RE = re.compile(r"(?m)^[ \t>]*(?P<n>\d{1,2})(?:\\)?\.(?:[ºª])?[ \t]")
APARTADO_LETRA_RE = re.compile(r"(?m)^[ \t>]*(?P<n>[a-z])\d?\)[ \t]")

APARTADO_INDETERMINADO = "indeterminado"
APARTADO_EXISTE = "existe"
APARTADO_NO_EXISTE = "no_existe"


def apartado_de(pin: str | None) -> str | None:
    """Primer segmento del `pin` de una cita: es el apartado. `24.1.a` → `1`, `101.11` → `11`."""
    segments = [segment for segment in (pin or "").strip(".").split(".") if segment]
    return segments[0] if segments else None


def apartado_en_texto(body: str | None, apartado: str | None) -> str:
    """¿El texto transcrito lleva el marcador de ese apartado? Sin texto, no se puede saber."""
    if body is None or not apartado:
        return APARTADO_INDETERMINADO
    if apartado.isdigit():
        for match in APARTADO_NUM_RE.finditer(body):
            if match.group("n") == apartado:
                return APARTADO_EXISTE
        return APARTADO_NO_EXISTE
    if len(apartado) == 1 and apartado.isalpha():
        for match in APARTADO_LETRA_RE.finditer(body):
            if match.group("n") == apartado.lower():
                return APARTADO_EXISTE
        return APARTADO_NO_EXISTE
    return APARTADO_INDETERMINADO


def id_de_precepto(source_id: str, key: str, apartado: str | None = None) -> str:
    """`LIRPF_35_2006`, `art-24`, `1` → `LIRPF_35_2006#art-24.1`."""
    return f"{source_id}#{key}" + (f".{apartado}" if apartado else "")


def clave_de_articulo(article_id: str) -> tuple[str, str, str]:
    """`NORMA#art-24.1` → (`NORMA`, `art-24`, `1`). Sin `#`, la clave queda vacía."""
    if "#" not in article_id:
        return article_id, "", ""
    source_id, rest = article_id.split("#", 1)
    key, _, apartado = rest.partition(".")
    return source_id, key, apartado


def se_solapan(uno: str, otro: str) -> bool:
    """Dos identificadores de precepto se solapan si uno es el otro o un apartado suyo.

    Un cambio en `art-24` afecta a quien cita `art-24`, `art-24.1` y `art-24.1.a`; un cambio en
    `art-24.2` no afecta a quien cita `art-24.1`, pero sí a quien cita `art-24`, porque esa cita
    cubre el artículo entero.
    """
    if uno == otro:
        return True
    corto, largo = (uno, otro) if len(uno) <= len(otro) else (otro, uno)
    return largo.startswith(corto + ".")


# ------------------------------------------------------------------ secciones

HEADING_LINE = re.compile(r"^(?P<hashes>#{1,6})\s+(?P<text>\S.*)$")


@dataclass(frozen=True)
class Seccion:
    """Sección de un documento: el encabezado que la abre y el rango de líneas que cubre."""

    relpath: str
    line: int
    level: int
    title: str
    start: int  # primera línea del cuerpo (sin el encabezado)
    end: int  # última línea de la sección, incluida


#: Un documento de `src/` transcribe el precepto con el encabezado del BOE, pero con dos
#: almohadillas (`## Artículo 20. Base liquidable.`), que el patrón del prototipo (3 a 6) no admite.
DOC_PRECEPT_RE = re.compile(
    r"^(?P<hashes>#{1,6})\s+(?P<label>Art[ií]culo|Disposici[oó]n)\s+(?P<rest>.+?)\s*$", re.IGNORECASE
)


def secciones_de(path: Path, relpath: str) -> list[Seccion]:
    """Secciones de un documento de `src/` o de `docs/ADR/`, por encabezados Markdown.

    La sección de una línea es la del último encabezado anterior, y termina en el siguiente
    encabezado de nivel igual o superior. Un documento sin encabezados tiene una sola sección
    implícita (línea 0), para que el contexto nunca sea «el fichero entero» por accidente.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    headings: list[tuple[int, int, str]] = []
    for number, line in enumerate(lines, start=1):
        match = HEADING_LINE.match(line)
        if match:
            headings.append((number, len(match.group("hashes")), match.group("text").strip()))
    if not headings:
        return [Seccion(relpath=relpath, line=0, level=0, title="", start=1, end=len(lines) or 1)]
    sections: list[Seccion] = []
    for position, (number, level, title) in enumerate(headings):
        end = len(lines)
        for later_number, later_level, _ in headings[position + 1:]:
            if later_level <= level:
                end = later_number - 1
                break
        sections.append(
            Seccion(relpath=relpath, line=number, level=level, title=title, start=number + 1, end=max(end, number))
        )
    return sections


def seccion_de(secciones: Sequence[Seccion], line: int) -> Seccion | None:
    """Sección que contiene `line`, o la última que empieza antes (una cita en el prólogo)."""
    chosen: Seccion | None = None
    for section in secciones:
        if section.line <= line:
            chosen = section
        else:
            break
    return chosen


# --------------------------------------------------------------------- corpus


@dataclass
class Corpus:
    """Registro de `normative_impact` más los índices que este script necesita.

    Es el estado derivado de una pasada: fuentes fijadas con sus preceptos, `use_for` de las
    instantáneas, alias, índice de `src/` y ADR, y un par de memorias (cuerpos de precepto,
    encabezados y secciones de documento) que se llenan a demanda.
    """

    root: Path
    snapshot: dict[str, Any]
    sources: dict[str, Any]
    use_for_index: dict[str, Any]
    alias_index: tuple[re.Pattern[str], dict[str, str]]
    files: dict[str, Any]
    path_to_id: dict[str, str]
    scope_by_ccaa: dict[str, str]
    incremental: dict[str, Any] = field(default_factory=dict)
    _bodies: dict[tuple[str, str], str | None] = field(default_factory=dict, repr=False)
    _lines: dict[str, list[str]] = field(default_factory=dict, repr=False)
    _headings: dict[str, dict[str, list[tuple[int, str]]]] = field(default_factory=dict, repr=False)
    _sections: dict[str, list[Seccion]] = field(default_factory=dict, repr=False)
    _precept_titles: dict[str, dict[str, list[str]]] = field(default_factory=dict, repr=False)
    _section_norms: dict[tuple[str, int], tuple[list[str], Any]] = field(default_factory=dict, repr=False)
    _precept_keys: dict[str, frozenset[str]] = field(default_factory=dict, repr=False)
    _test_context: dict[str, tuple[list[str], str | None]] = field(default_factory=dict, repr=False)
    _norms_by_line: dict[str, dict[int, tuple[list[str], Any]]] = field(default_factory=dict, repr=False)

    # -- fuentes

    def source(self, source_id: str | None) -> dict[str, Any] | None:
        return self.sources.get(source_id) if source_id else None

    def _source_lines(self, source_id: str) -> list[str] | None:
        source = self.sources.get(source_id)
        if source is None:
            return None
        key = source["local_path"]
        if key not in self._lines:
            self._lines[key] = (self.root / source["local_path"]).read_text(encoding="utf-8").splitlines()
        return self._lines[key]

    def precepto(self, source_id: str, key: str) -> dict[str, Any] | None:
        source = self.sources.get(source_id)
        if source is None:
            return None
        for precept in source.get("preceptos", []):
            if precept["key"] == key:
                return precept
        return None

    def cuerpo(self, source_id: str | None, key: str) -> str | None:
        """Texto transcrito del precepto (encabezado incluido), o `None` si la fuente no lo trae."""
        if not source_id or not key:
            return None
        if (source_id, key) in self._bodies:
            return self._bodies[(source_id, key)]
        body: str | None = None
        precept = self.precepto(source_id, key)
        lines = self._source_lines(source_id)
        if precept is not None and lines:
            body = "\n".join(lines[precept["line"] - 1: precept["end_line"]])
        self._bodies[(source_id, key)] = body
        return body

    def titulos_de_precepto(self, source_id: str) -> dict[str, list[str]]:
        """Clave de precepto → títulos normalizados (`art-24` → `parentesco`)."""
        if source_id not in self._precept_titles:
            source = self.sources.get(source_id) or {}
            index: dict[str, list[str]] = {}
            for precept in source.get("preceptos", []):
                title = ni.normalise_label(precept.get("title", ""))
                if title:
                    index.setdefault(precept["key"], []).append(title)
            self._precept_titles[source_id] = index
        return self._precept_titles[source_id]

    def has_precept(self, source_id: str | None, key: str | None) -> bool:
        """¿La fuente tiene ese precepto? Se memoriza: el prototipo reconstruye el conjunto por cita."""
        if not source_id or not key:
            return False
        cached = self._precept_keys.get(source_id)
        if cached is None:
            source = self.sources.get(source_id) or {}
            if source.get("estructura") == "sin_encabezados":
                cached = frozenset()
            else:
                cached = frozenset(precept["key"] for precept in source.get("preceptos", []))
            self._precept_keys[source_id] = cached
        return key in cached

    def menciones_de_norma(self, text: str) -> list[str]:
        """Normas nombradas explícitamente en un texto, por alias o por título (sin repetir).

        Se apoya en el mismo índice de alias que el prototipo, sin pre-filtros propios: un
        pre-filtro que se dejara fuera «Ley de Sociedades de Capital» convertiría una cita de otra
        norma en una cita de la ley que se transcribe, que es justo el error que hay que evitar.
        """
        ids: list[str] = []
        for _, source_id in ni._alias_hits(text, self.alias_index):
            if source_id not in ids:
                ids.append(source_id)
        return ids

    def contexto_de_test(self, relpath: str, index: Any) -> tuple[list[str], str | None]:
        """Fuentes heredadas de los módulos que el test usa y norma de su ámbito territorial."""
        cached = self._test_context.get(relpath)
        if cached is None:
            cached = (
                ni.test_modules_sources(index, self.files, self.path_to_id),
                ni.test_scope_source(index, self.files, self.scope_by_ccaa),
            )
            self._test_context[relpath] = cached
        return cached

    # -- documentos

    def lineas_de(self, relpath: str) -> list[str]:
        if relpath not in self._lines:
            self._lines[relpath] = (self.root / relpath).read_text(encoding="utf-8").splitlines()
        return self._lines[relpath]

    def secciones(self, relpath: str) -> list[Seccion]:
        if relpath not in self._sections:
            self._sections[relpath] = secciones_de(self.root / relpath, relpath)
        return self._sections[relpath]

    def texto_de_seccion(self, relpath: str, line: int) -> tuple[str, Seccion | None]:
        section = seccion_de(self.secciones(relpath), line)
        if section is None:
            return "", None
        lines = self.lineas_de(relpath)
        return "\n".join(lines[max(section.line - 1, 0): section.end]), section

    def encabezados_de_precepto(self, relpath: str) -> dict[str, list[tuple[int, str]]]:
        """Encabezado `## Artículo N. Título` que el propio documento transcribe, por clave."""
        if relpath not in self._headings:
            index: dict[str, list[tuple[int, str]]] = {}
            for number, line in enumerate(self.lineas_de(relpath), start=1):
                match = DOC_PRECEPT_RE.match(line)
                if not match:
                    continue
                parsed = ni.parse_precept_heading(match.group("label"), match.group("rest"))
                if parsed is not None:
                    index.setdefault(parsed["key"], []).append(
                        (number, ni.normalise_label(parsed.get("title", "")))
                    )
            self._headings[relpath] = index
        return self._headings[relpath]


def load_corpus(root: Path, *, cache: bool = True, cache_dir: Path | None = None) -> Corpus:
    """Construye el corpus con el registro de `normative_impact` (cacheado por SHA-256).

    El registro es lo único que se cachea: `_target/lg_grafo/cache.json` guarda la extracción de
    cada fuente y el índice de cada fichero, así que un segundo `run` no vuelve a leer el corpus.
    """
    root = Path(root)
    registry = ni.Registry(cache_dir if cache_dir is not None else root / CACHE_DIRNAME)
    snapshot = ni.build_snapshot(root, "lg19", registry)
    incremental = snapshot.get("incremental", {})
    if cache and (incremental.get("fuentes_extraidas") or incremental.get("ficheros_analizados")):
        registry.save_cache()
    sources = snapshot.get("sources", {})
    # `index_repo_files` poda la caché a los ficheros que existen hoy: lo que queda es el índice.
    files = {
        relpath: ni.FileIndex.from_dict(payload["index"])
        for relpath, payload in registry.cache.get("files", {}).items()
    }
    manifest = ni.read_json(root / ni.MANIFEST_REL)
    alias_index = ni.build_alias_index(sources)
    return Corpus(
        root=root,
        snapshot=snapshot,
        sources=sources,
        use_for_index=ni.build_use_for_index(manifest, alias_index),
        alias_index=alias_index,
        files=files,
        path_to_id={source["local_path"]: source["id"] for source in sources.values()},
        scope_by_ccaa={
            source["ccaa"]: source["id"]
            for source in sources.values()
            if source.get("ccaa") and not source.get("snapshot_of")
        },
        incremental=incremental,
    )

# ------------------------------------------------------------------ resolución


@dataclass
class CitaResuelta:
    """Resultado de intentar atribuir una cita: fuente + modo, o el motivo de no hacerlo."""

    source_id: str | None
    key: str | None
    apartado: str | None
    modo: str
    confianza: str
    review_required: bool
    evidencia: list[str] = field(default_factory=list)
    motivo: str | None = None
    detalle: str = ""
    apartado_estado: str = APARTADO_INDETERMINADO

    @property
    def article_id(self) -> str | None:
        if self.source_id is None or self.key is None:
            return None
        return id_de_precepto(self.source_id, self.key, self.apartado)


def _pares_candidatos(corpus: Corpus, index: Any, key: str | None) -> list[tuple[str, str]]:
    """Fuentes del propio fichero que contienen el precepto, ya resueltas por `use_for`.

    Mismas condiciones que el paso 3 de `normative_impact.resolve_citation`: así el conjunto de
    candidatos de aquí es exactamente el que el prototipo considera ambiguo.
    """
    pairs: list[tuple[str, str]] = []
    for source_id in ni.module_sources(index, corpus.path_to_id):
        if not ni._declared_for(source_id, key, corpus.sources, corpus.use_for_index):
            continue
        target = ni._effective_target(source_id, key, corpus.use_for_index)
        if corpus.has_precept(target, key) and target not in {pair[1] for pair in pairs}:
            pairs.append((source_id, target))
    return pairs


def _normas_de_la_seccion(corpus: Corpus, relpath: str, line: int) -> tuple[list[str], Seccion | None]:
    """Normas que la sección **introduce antes** de la cita, con la sección que las introduce.

    Solo cuentan las menciones explícitas (alias de norma o ruta `sources/…`) que aparecen entre
    la cabecera de la sección y la línea de la cita, que es como se escribe un documento: la norma
    se presenta y después se citan sus preceptos. Una norma nombrada *después* no se usa: en un
    apartado que habla del art. 20 de una ley y menciona otra de pasada, la mención posterior no
    dice de quién es la cita, y atribuirla sería inventarla.
    """
    by_line = corpus._norms_by_line.get(relpath)
    if by_line is None:
        # Una pasada por fichero: las menciones se acumulan línea a línea y se reinician en cada
        # cabecera de sección, así que no se vuelve a escanear el prefijo por cada cita.
        lines = corpus.lineas_de(relpath)
        by_line = {}
        for section in corpus.secciones(relpath):
            accumulated: list[str] = []
            for number in range(section.line, section.end + 1):
                text = lines[number - 1] if 0 < number <= len(lines) else ""
                for source_id in corpus.menciones_de_norma(text):
                    if source_id not in accumulated:
                        accumulated.append(source_id)
                for match in ni.SOURCE_PATH_RE.finditer(text):
                    source_id = corpus.path_to_id.get(match.group(0))
                    if source_id and source_id not in accumulated:
                        accumulated.append(source_id)
                by_line[number] = (list(accumulated), section)
        corpus._norms_by_line[relpath] = by_line
    return by_line.get(line, ([], None))


def _resolver_por_modos(
    corpus: Corpus,
    relpath: str,
    citation: dict[str, Any],
    key: str,
    apartado: str | None,
    candidatos: list[tuple[str, str]],
) -> CitaResuelta | None:
    """Aplica los tres modos nuevos y solo decide si todos los que opinan coinciden.

    Devuelve `None` cuando ningún modo decide, y una cita con motivo `evidencia_en_conflicto`
    cuando deciden normas distintas: un desacuerdo no se desempata a dedo.
    """
    candidato_ids = [pair[0] for pair in candidatos]
    objetivos = {pair[0]: pair[1] for pair in candidatos}
    decisiones: dict[str, str] = {}
    evidencia: dict[str, list[str]] = {}

    # 1. Norma explícita en la sección del documento.
    normas, section = _normas_de_la_seccion(corpus, relpath, citation["line"])
    if normas:
        encajan = [source_id for source_id in normas if source_id in candidato_ids]
        if len(encajan) == 1:
            decisiones["norma_en_la_seccion"] = encajan[0]
            evidencia["norma_en_la_seccion"] = [
                f"{relpath}:{section.line if section else 0} sección «{section.title if section else ''}» "
                f"nombra {encajan[0]}"
            ]

    # 2. El documento transcribe el precepto citado y su título casa con una sola fuente.
    headings = corpus.encabezados_de_precepto(relpath).get(key, [])
    titles = {title for _, title in headings if title}
    if titles:
        casan = [
            source_id
            for source_id in candidato_ids
            if titles & set(corpus.titulos_de_precepto(source_id).get(key, []))
        ]
        if len(casan) == 1:
            decisiones["precepto_transcrito"] = casan[0]
            evidencia["precepto_transcrito"] = [
                f"{relpath}:{min(line for line, _ in headings)} transcribe «{sorted(titles)[0]}» de {casan[0]}"
            ]

    # 3. El apartado citado solo existe en una de las normas candidatas.
    if apartado:
        estados = {
            source_id: apartado_en_texto(corpus.cuerpo(objetivos[source_id], key), apartado)
            for source_id in candidato_ids
        }
        con_apartado = [source_id for source_id, state in estados.items() if state == APARTADO_EXISTE]
        sin_dato = [source_id for source_id, state in estados.items() if state == APARTADO_INDETERMINADO]
        if len(con_apartado) == 1 and not sin_dato:
            decisiones["apartado_en_el_texto"] = con_apartado[0]
            precepto = corpus.precepto(objetivos[con_apartado[0]], key) or {}
            evidencia["apartado_en_el_texto"] = [
                f"{objetivos[con_apartado[0]]}:{precepto.get('line')} lleva el marcador del apartado "
                f"{apartado} y ninguna otra candidata lo tiene"
            ]

    if not decisiones:
        return None
    normas_decididas = set(decisiones.values())
    if len(normas_decididas) > 1:
        return CitaResuelta(
            source_id=None,
            key=key,
            apartado=apartado,
            modo="conflicto",
            confianza="conflicto",
            review_required=True,
            evidencia=[f"{relpath}:{citation['line']} cita «{citation['raw']}»"]
            + [item for kind in MODO_POR_FUERZA for item in evidencia.get(kind, [])],
            motivo="evidencia_en_conflicto",
            detalle="; ".join(f"{kind}→{source_id}" for kind, source_id in sorted(decisiones.items())),
        )
    source_id = next(iter(normas_decididas))
    modo = next(kind for kind in MODO_POR_FUERZA if decisiones.get(kind) == source_id)
    acuerdo = sorted(kind for kind, chosen in decisiones.items() if chosen == source_id)
    return CitaResuelta(
        source_id=source_id,
        key=key,
        apartado=apartado,
        modo=modo,
        confianza=modo,
        review_required=True,
        evidencia=[f"{relpath}:{citation['line']} cita «{citation['raw']}» sin norma en el párrafo"]
        + [item for kind in MODO_POR_FUERZA for item in evidencia.get(kind, [])]
        + ([f"modos de acuerdo: {', '.join(acuerdo)}"] if len(acuerdo) > 1 else []),
    )


_PIN_CACHE: dict[tuple[str, int, str | None], tuple[str | None, str]] = {}


def _cita_con_pin(citation: dict[str, Any]) -> tuple[str | None, str]:
    """Recupera el `pin` de la cita releyendo su fragmento: el índice solo guarda la clave.

    El índice de `normative_impact` conserva `raw`, la ventana de contexto y la posición dentro de
    ella, pero no el `pin`. Se vuelve a analizar el fragmento que empieza en esa posición y se
    toma la cita con la misma clave; si no se puede, se analiza `raw`.
    """
    window = citation.get("window") or ""
    position = citation.get("pos") or 0
    cache_key = (window, position, citation.get("key"))
    cached = _PIN_CACHE.get(cache_key)
    if cached is not None:
        return cached
    fragment = window[position:] if 0 <= position < len(window) else (citation.get("raw") or "")
    parsed = ni.parse_citations(fragment, citation.get("line") or 0)
    if not parsed:
        parsed = ni.parse_citations(citation.get("raw") or "", citation.get("line") or 0)
    if not parsed:
        _PIN_CACHE[cache_key] = (citation.get("key"), "")
        return _PIN_CACHE[cache_key]
    for candidate in parsed:
        if candidate.key == citation.get("key"):
            _PIN_CACHE[cache_key] = (candidate.key, candidate.pin or "")
            return _PIN_CACHE[cache_key]
    _PIN_CACHE[cache_key] = (parsed[0].key, parsed[0].pin or "")
    return _PIN_CACHE[cache_key]


def _es_ccaa(relpath: str) -> bool:
    parts = relpath.split("/")
    return len(parts) >= 4 and parts[0] == "src" and parts[1] == "ccaa" and parts[2] == "2026"


def _linea_de(corpus: Corpus, source_id: str, key: str) -> int:
    precept = corpus.precepto(source_id, key) or {}
    return int(precept.get("line") or 0)


def resolver_cita(
    corpus: Corpus,
    index: Any,
    relpath: str,
    citation: dict[str, Any],
    *,
    hit_cache: dict[str, Any],
) -> CitaResuelta:
    """Atribuye una cita: primero el prototipo, y solo si falla, los modos de este script."""
    key, pin = _cita_con_pin(citation)
    apartado = apartado_de(pin)
    if key is None:
        return CitaResuelta(
            source_id=None,
            key=None,
            apartado=None,
            modo="",
            confianza="",
            review_required=True,
            motivo="ordinal_no_interpretable",
        )

    inherited: list[str] = []
    module_scope = corpus.scope_by_ccaa.get(relpath.split("/")[3]) if _es_ccaa(relpath) else None
    if index.kind == "test":
        inherited, scope_of_test = corpus.contexto_de_test(relpath, index)
        module_scope = module_scope or scope_of_test
    base = ni.resolve_citation(
        citation,
        path_to_id=corpus.path_to_id,
        sources=corpus.sources,
        use_for_index=corpus.use_for_index,
        alias_index=corpus.alias_index,
        candidates=ni.module_sources(index, corpus.path_to_id),
        module_scope=module_scope,
        inherited=inherited,
        hit_cache=hit_cache,
    )

    if base.get("fuente"):
        source_id = base["fuente"]
        estado = apartado_en_texto(corpus.cuerpo(source_id, key), apartado)
        evidencia = [f"{relpath}:{citation['line']} cita «{citation['raw']}» ({base.get('modo', '')})"]
        if apartado and estado == APARTADO_NO_EXISTE:
            evidencia.append(
                f"{source_id}#{key}:{_linea_de(corpus, source_id, key)} no lleva el marcador del apartado {apartado}"
            )
        elif apartado and estado == APARTADO_EXISTE:
            evidencia.append(
                f"{source_id}#{key}:{_linea_de(corpus, source_id, key)} lleva el marcador del apartado {apartado}"
            )
        return CitaResuelta(
            source_id=source_id,
            key=key,
            apartado=apartado,
            modo=base.get("modo", ""),
            confianza=base.get("confianza", ""),
            review_required=bool(apartado and estado == APARTADO_NO_EXISTE),
            evidencia=evidencia,
            apartado_estado=estado,
        )

    motivo = base.get("motivo", "sin_fuente")
    if motivo in ("fuente_ambigua", "sin_fuente"):
        candidatos = _pares_candidatos(corpus, index, key)
        if not candidatos:
            # El fichero no menciona ninguna fuente junto a la cita, pero la sección puede haber
            # presentado la norma antes. Si es una sola y tiene el precepto, esa es la evidencia y
            # no hace falta nada más: se resuelve por ella y se dice que hace falta revisión.
            normas, section = _normas_de_la_seccion(corpus, relpath, citation["line"])
            con_precepto = [source_id for source_id in normas if corpus.has_precept(source_id, key)]
            if len(con_precepto) == 1:
                source_id = con_precepto[0]
                return CitaResuelta(
                    source_id=source_id,
                    key=key,
                    apartado=apartado,
                    modo="norma_en_la_seccion",
                    confianza="norma_en_la_seccion",
                    review_required=True,
                    evidencia=[
                        f"{relpath}:{citation['line']} cita «{citation['raw']}» sin norma en el párrafo",
                        f"{relpath}:{section.line if section else 0} sección "
                        f"«{section.title if section else ''}» presenta {source_id}, que tiene {key}",
                    ],
                    apartado_estado=apartado_en_texto(corpus.cuerpo(source_id, key), apartado),
                )
            candidatos = [(source_id, source_id) for source_id in con_precepto]
        if len(candidatos) > 1 or (candidatos and motivo == "sin_fuente"):
            nuevo = _resolver_por_modos(corpus, relpath, citation, key, apartado, candidatos)
            if nuevo is not None:
                if nuevo.motivo is None:
                    nuevo.apartado_estado = apartado_en_texto(corpus.cuerpo(nuevo.source_id, key), apartado)
                return nuevo

    estado = APARTADO_INDETERMINADO
    for source_id in [item for item in str(base.get("detalle") or "").split(", ") if item]:
        estado = apartado_en_texto(corpus.cuerpo(source_id, key), apartado)
        if estado != APARTADO_INDETERMINADO:
            break
    if motivo == "precepto_no_indexado" and estado == APARTADO_NO_EXISTE:
        motivo = "apartado_no_indexado"
    return CitaResuelta(
        source_id=None,
        key=key,
        apartado=apartado,
        modo="",
        confianza="",
        review_required=True,
        evidencia=[f"{relpath}:{citation['line']} cita «{citation['raw']}»"],
        motivo=motivo,
        detalle=base.get("detalle", ""),
        apartado_estado=estado,
    )

# ----------------------------------------------------------------- remisiones

#: Marcador de que la remisión se refiere al mismo texto que la contiene («este artículo», «esta
#: Ley», «la presente norma», «del citado artículo»). Sin él, una referencia numérica suelta no se
#: atribuye: podría ser de la ley que se cita dentro, no de la que se está transcribiendo.
SAME_NORM_RE = re.compile(
    r"\b(?:este|esta|el\s+presente|la\s+presente|el\s+mismo|la\s+misma|dich[oa]s?|el\s+citado|la\s+citada|"
    r"los\s+citados|las\s+citadas|el\s+referido|la\s+referida|el\s+precitado|la\s+precitada)\s+"
    r"(?:art[ií]culos?|apartados?|n[uú]meros?|ley|norma|texto|disposici[oó]n(?:es)?|"
    r"reglamento|secci[oó]n|cap[ií]tulo|t[ií]tulo)\b"
    r"|\bde\s+(?:esta|la\s+presente)\s+(?:ley|norma)\b"
    r"|\ben\s+(?:esta|la\s+presente)\s+(?:ley|norma|disposici[oó]n)\b"
    r"|\bde\s+este\s+texto\b",
    re.IGNORECASE,
)
SAME_ARTICLE_RE = re.compile(
    r"\b(?:este|el\s+presente|el\s+mismo|dich[oa]|el\s+citado|el\s+referido|el\s+precitado)\s+art[ií]culo\b"
    r"|\bdel\s+(?:mismo|citado|referido|precitado)\s+art[ií]culo\b"
    r"|\bde\s+este\s+art[ií]culo\b",
    re.IGNORECASE,
)
APARTADO_REF_RE = re.compile(
    r"\bapartados?\s+(?P<nums>\d{1,2}(?:\s*(?:,|y|a|al)\s*\d{1,2})*)", re.IGNORECASE
)
RELATIVE_ARTICLE_RE = re.compile(
    r"\b(?:el|los|la|las)\s+art[ií]culos?\s+(?P<rel>anterior(?:es)?|siguiente(?:s)?|precedente(?:s)?)",
    re.IGNORECASE,
)
APARTADOS_ANTERIORES_RE = re.compile(r"\bapartados?\s+(?:anterior(?:es)?|precedente(?:s)?)\b", re.IGNORECASE)
#: Un artículo seguido del nombre de una norma con número: `el artículo 3 de la Ley 8/1998`. Es la
#: forma en que el texto dice que el precepto es *de otra* norma, y sirve para no atribuirlo a la
#: ley que se transcribe cuando esa otra norma no está fijada en `sources/`. La mera mención de
#: otra ley en la oración no basta: se exige que el precepto vaya con ella.
ARTICLE_OF_NORM_RE = re.compile(
    r"art[ií]culos?\s+\d+[^.;]{0,25}?\bde\s+(?:la|el)\s+"
    r"(?:Ley|Real\s+Decreto(?:\s+Legislativo)?|Decreto(?:\s+Legislativo|\s+Foral)?|"
    r"Norma\s+Foral|Orden)\b[^.;]{0,40}?\d+/\d{4}",
    re.IGNORECASE,
)
#: Pre-filtro por oración: sin un ancla de precepto no hay remisión que buscar (y el análisis de
#: alias es caro como para lanzarlo sobre cada oración del BOE).
REMISION_HINT_RE = re.compile(r"art[ií]culo|apartados?|disposici[oó]n", re.IGNORECASE)


@dataclass
class Remision:
    """Remisión de un precepto a otro, con el marcador literal que la sostiene."""

    origen: str  # `NORMA#art-24`
    destino: str | None  # `NORMA#art-30.2`, o `None` si no se puede atribuir
    tipo: str  # `articulo`, `apartado`, `relativa`, `apartados_anteriores`
    marcador: str
    linea: int
    motivo: str = ""
    detalle: str = ""
    #: `marcador_explicito` cuando la oración dice de qué norma es («esta Ley», un alias) y
    #: `ley_propia` cuando no nombra ninguna: dentro del texto de una ley, una referencia a un
    #: artículo sin norma es de esa ley. Es una convención declarada, no una deducción.
    confianza: str = "marcador_explicito"

    def as_dict(self) -> dict[str, Any]:
        return {
            "origen": self.origen,
            "destino": self.destino,
            "tipo": self.tipo,
            "marcador": self.marcador,
            "linea": self.linea,
            "motivo": self.motivo,
            "detalle": self.detalle,
            "confianza": self.confianza,
        }


def _sentencias(line: str) -> Iterable[str]:
    """Trozos de una línea que acaban en punto, coma o punto y coma: unidad de la remisión.

    El BOE escribe cada apartado en un párrafo, pero dentro del párrafo la remisión vive en una
    oración; partir por oración evita atribuir a una remisión el marcador de otra frase.
    """
    parts = re.split(r"(?<=[.;:])\s+(?=[A-ZÁÉÍÓÚÑ«\"(])", line)
    return [part for part in parts if part.strip()]


def _precepto_anterior(corpus: Corpus, source_id: str, key: str, salto: int) -> str | None:
    """Precepto `salto` posiciones antes (`-1`) o después (`+1`) en el índice de la misma norma.

    Solo se mueve dentro del mismo tipo de precepto (artículo con artículo), que es lo que el
    texto dice con «el artículo anterior»: el índice del BOE no mezcla artículos con disposiciones.
    """
    preceptos = (corpus.sources.get(source_id) or {}).get("preceptos", [])
    keys = [precept["key"] for precept in preceptos]
    if key not in keys:
        return None
    target = keys.index(key) + salto
    if not (0 <= target < len(preceptos)):
        return None
    candidate = preceptos[target]["key"]
    if candidate.split("-")[0] != key.split("-")[0]:
        return None
    return candidate


def extraer_remisiones(corpus: Corpus, source_id: str, key: str) -> list[Remision]:
    """Remisiones de un precepto transcrito a otros preceptos, con su marcador literal.

    Reglas (nada se atribuye por parecido; la norma sale de un marcador o de la convención
    declarada `ley_propia`):

    - `el artículo 68.4 de esta Ley` → artículo + apartado, misma norma por el marcador;
    - `los artículos 51 y 53` con alias de otra norma en la oración → esa norma;
    - `el artículo 30` sin norma nombrada → la ley que se está transcribiendo (`ley_propia`): una
      referencia a un artículo dentro del texto de una ley es de esa ley, y así se etiqueta;
    - `el apartado 2 de este artículo` → el mismo precepto con apartado;
    - `el artículo anterior` / `siguiente` → precepto anterior/siguiente del índice;
    - `los apartados anteriores de este artículo` → el mismo precepto (no genera arista).
    """
    body = corpus.cuerpo(source_id, key)
    if not body:
        return []
    precept = corpus.precepto(source_id, key) or {}
    first_line = int(precept.get("line") or 1)
    remisiones: list[Remision] = []
    origen = id_de_precepto(source_id, key)

    for offset, line in enumerate(body.splitlines()):
        if offset == 0:
            continue  # el encabezado no remite a nada
        line_number = first_line + offset
        for sentence in _sentencias(line):
            if not REMISION_HINT_RE.search(sentence):
                continue  # sin ancla de precepto no hay remisión que extraer
            misma_norma = bool(SAME_NORM_RE.search(sentence))
            mismo_articulo = bool(SAME_ARTICLE_RE.search(sentence))
            articulo_de_otra_norma = bool(ARTICLE_OF_NORM_RE.search(sentence))
            apartados = APARTADO_REF_RE.search(sentence)
            normas = corpus.menciones_de_norma(sentence)
            articulos = [cite for cite in ni.parse_citations(sentence, line_number) if cite.kind == "art"]

            for relative in RELATIVE_ARTICLE_RE.finditer(sentence):
                salto = -1 if relative.group("rel").lower().startswith("anter") else 1
                target = _precepto_anterior(corpus, source_id, key, salto)
                remisiones.append(
                    Remision(
                        origen=origen,
                        destino=id_de_precepto(source_id, target) if target else None,
                        tipo="relativa",
                        marcador=relative.group(0),
                        linea=line_number,
                        motivo="" if target else "remision_no_indexada",
                        detalle="" if target else "no hay precepto anterior o siguiente del mismo tipo",
                    )
                )

            if APARTADOS_ANTERIORES_RE.search(sentence) and (mismo_articulo or misma_norma):
                remisiones.append(
                    Remision(
                        origen=origen,
                        destino=origen,
                        tipo="apartados_anteriores",
                        marcador="apartados anteriores",
                        linea=line_number,
                    )
                )

            for article in articulos:
                if article.key is None:
                    continue
                con_precepto = [
                    source for source in normas if corpus.has_precept(source, article.key)
                ]
                if len(con_precepto) == 1:
                    target_source, motivo, detalle, confianza = (
                        con_precepto[0], "", "", "marcador_explicito"
                    )
                elif len(con_precepto) > 1:
                    target_source, motivo, detalle, confianza = (
                        None,
                        "remision_sin_norma",
                        "el alias de la oración apunta a varias normas que tienen el precepto",
                        "",
                    )
                elif normas:
                    target_source, motivo, detalle, confianza = (
                        None,
                        "remision_no_indexada",
                        f"{article.key} no está en {', '.join(normas)}",
                        "",
                    )
                elif articulo_de_otra_norma and not (misma_norma or mismo_articulo):
                    target_source, motivo, detalle, confianza = (
                        None,
                        "remision_no_indexada",
                        "el precepto va con una norma que no está fijada y no dice que sea la propia",
                        "",
                    )
                else:
                    # Sin norma nombrada, la referencia es de la ley que se transcribe; el
                    # marcador solo distingue si además lo dice.
                    target_source, motivo, detalle = source_id, "", ""
                    confianza = "marcador_explicito" if (misma_norma or mismo_articulo) else "ley_propia"
                pin = apartado_de(article.pin)
                if target_source and not corpus.has_precept(target_source, article.key):
                    target_source, motivo, detalle = (
                        None,
                        "remision_no_indexada",
                        f"{article.key} no está en {target_source}",
                    )
                remisiones.append(
                    Remision(
                        origen=origen,
                        destino=id_de_precepto(target_source, article.key, pin) if target_source else None,
                        tipo="articulo",
                        marcador=article.raw[:120],
                        linea=line_number,
                        motivo=motivo,
                        detalle=detalle,
                        confianza=confianza,
                    )
                )

            # `el apartado 2 de este artículo`: el apartado es del artículo que se transcribe,
            # aunque la oración cite además otro artículo.
            if apartados and mismo_articulo:
                nums = re.findall(r"\d{1,2}", apartados.group("nums"))
                remisiones.append(
                    Remision(
                        origen=origen,
                        destino=id_de_precepto(source_id, key, nums[0] if len(nums) == 1 else None),
                        tipo="apartado",
                        marcador=apartados.group(0),
                        linea=line_number,
                    )
                )

            # `el apartado 1 del artículo 30`: el apartado pertenece al artículo citado.
            if apartados and not mismo_articulo and len(articulos) == 1 and not apartado_de(articulos[0].pin):
                nums = re.findall(r"\d{1,2}", apartados.group("nums"))
                last = remisiones[-1] if remisiones else None
                if (
                    len(nums) == 1
                    and last is not None
                    and last.origen == origen
                    and last.tipo == "articulo"
                    and last.destino
                    and not last.motivo
                ):
                    source_of_last, rest = last.destino.split("#", 1)
                    last.destino = f"{source_of_last}#{rest}.{nums[0]}"
    return remisiones

# ---------------------------------------------------------------------- grafo


@dataclass
class Grafo:
    """Aristas y no resueltos de una pasada, ya resueltos por este script."""

    corpus: Corpus
    aristas: list[dict[str, Any]] = field(default_factory=list)
    no_resueltos: list[dict[str, Any]] = field(default_factory=list)
    remisiones: list[dict[str, Any]] = field(default_factory=list)
    ciclos: list[dict[str, Any]] = field(default_factory=list)
    conteo: dict[str, int] = field(default_factory=dict)


def _arista(aristas: dict[tuple[str, str, str], dict[str, Any]], **kwargs: Any) -> None:
    """Añade una arista o incrementa su cuenta, acumulando la evidencia de cada ocurrencia."""
    key = (kwargs["from"], kwargs["to"], kwargs["kind"])
    existing = aristas.get(key)
    if existing is not None:
        existing["cuenta"] += 1
        for item in kwargs.get("evidencia", []):
            if item not in existing["evidencia"]:
                existing["evidencia"].append(item)
        return
    aristas[key] = {
        "from": kwargs["from"],
        "to": kwargs["to"],
        "kind": kwargs["kind"],
        "modo": kwargs.get("modo", ""),
        "confianza": kwargs.get("confianza", ""),
        "review_required": bool(kwargs.get("review_required", False)),
        "apartado": kwargs.get("apartado"),
        "apartado_estado": kwargs.get("apartado_estado", APARTADO_INDETERMINADO),
        "evidencia": list(kwargs.get("evidencia", [])),
        "cuenta": 1,
    }


def construir_grafo(corpus: Corpus) -> Grafo:
    """Grafo de citas + remisiones + usos de scope, con los no resueltos explícitos."""
    aristas: dict[tuple[str, str, str], dict[str, Any]] = {}
    no_resueltos: list[dict[str, Any]] = []
    remisiones_todas: list[dict[str, Any]] = []
    hit_cache: dict[str, Any] = {}
    modulos = {other.module for other in corpus.files.values() if other.kind == "module" and other.module}

    for relpath, index in sorted(corpus.files.items()):
        origen = (
            f"adr:{index.adr_number}" if index.adr_number else f"adr:{relpath}"
        ) if index.kind == "adr" else None

        for citation in index.citations:
            resolved = resolver_cita(corpus, index, relpath, citation, hit_cache=hit_cache)
            if resolved.article_id is None:
                no_resueltos.append(
                    {
                        "origen": relpath,
                        "linea": citation["line"],
                        "cita": citation["raw"],
                        "key": resolved.key,
                        "apartado": resolved.apartado,
                        "motivo": resolved.motivo or "sin_fuente",
                        "detalle": resolved.detalle,
                        "evidencia": resolved.evidencia,
                    }
                )
                continue
            if index.kind == "adr":
                _arista(
                    aristas,
                    **{
                        "from": origen or f"adr:{relpath}",
                        "to": resolved.article_id,
                        "kind": "documenta",
                        "modo": resolved.modo,
                        "confianza": resolved.confianza,
                        "review_required": resolved.review_required,
                        "apartado": resolved.apartado,
                        "apartado_estado": resolved.apartado_estado,
                        "evidencia": resolved.evidencia,
                    },
                )
                continue
            scope = citation.get("scope")
            field_name = citation.get("field")
            if index.kind == "test":
                target = f"test:{relpath}"
            elif index.module and scope and field_name:
                target = f"rule:{index.module}.{field_name}"
            elif index.module and scope:
                target = f"rule:{index.module}.{scope}"
            elif index.module:
                target = f"module:{index.module}"
            else:
                target = f"module:{relpath}"
            _arista(
                aristas,
                **{
                    "from": resolved.article_id,
                    "to": target,
                    "kind": "cita",
                    "modo": resolved.modo,
                    "confianza": resolved.confianza,
                    "review_required": resolved.review_required,
                    "apartado": resolved.apartado,
                    "apartado_estado": resolved.apartado_estado,
                    "evidencia": resolved.evidencia,
                },
            )

        # `cubre`: el test ejercita un scope declarado por un módulo.
        if index.kind == "test":
            for ref in index.scope_refs:
                if ref["module"] in modulos:
                    _arista(
                        aristas,
                        **{
                            "from": f"test:{relpath}",
                            "to": f"rule:{ref['module']}.{ref['scope']}",
                            "kind": "cubre",
                            "modo": "scope_mencionado",
                            "confianza": "mencion_explicita",
                            "evidencia": [f"{relpath}:{ref['line']} ejercita {ref['module']}.{ref['scope']}"],
                        },
                    )

        # `usa`: un módulo menciona un scope de otro módulo. Es lo que hace transitivo el impacto
        # en scopes: un cambio en `Modulo.Base` alcanza a quien lo usa y a los tests de ese módulo.
        if index.kind == "module" and index.module:
            for ref in index.scope_refs:
                if ref["module"] == index.module and ref["scope"] in index.scopes:
                    continue
                for scope in index.scopes:
                    _arista(
                        aristas,
                        **{
                            "from": f"rule:{index.module}.{scope}",
                            "to": f"rule:{ref['module']}.{ref['scope']}",
                            "kind": "usa",
                            "modo": "scope_mencionado",
                            "confianza": "mencion_explicita",
                            "evidencia": [f"{relpath}:{ref['line']} menciona {ref['module']}.{ref['scope']}"],
                        },
                    )

    # Remisiones: se extraen de las fuentes fijadas, no de `src/`.
    for source_id, source in sorted(corpus.sources.items()):
        for precept in source.get("preceptos", []):
            for remision in extraer_remisiones(corpus, source_id, precept["key"]):
                remisiones_todas.append(remision.as_dict())
                if remision.destino is None:
                    no_resueltos.append(
                        {
                            "origen": source["local_path"],
                            "linea": remision.linea,
                            "cita": remision.marcador,
                            "key": precept["key"],
                            "apartado": None,
                            "motivo": remision.motivo or "remision_sin_norma",
                            "detalle": remision.detalle,
                            "evidencia": [f"remisión en {remision.origen}"],
                        }
                    )
                    continue
                if remision.destino == remision.origen:
                    continue  # auto-referencia: no es arista ni ciclo, se cuenta aparte
                _arista(
                    aristas,
                    **{
                        "from": remision.origen,
                        "to": remision.destino,
                        "kind": "remite",
                        "modo": remision.tipo,
                        "confianza": remision.confianza,
                        "evidencia": [
                            f"{source['local_path']}:{remision.linea} «{remision.marcador}» → {remision.destino}"
                        ],
                    },
                )

    aristas_ordenadas = sorted(aristas.values(), key=lambda item: (item["kind"], item["from"], item["to"]))
    unicos: dict[tuple[Any, ...], dict[str, Any]] = {}
    for entry in no_resueltos:
        unicos.setdefault(
            (entry["origen"], entry["linea"], entry["cita"], entry["motivo"], entry["detalle"]), entry
        )
    no_resueltos_ordenados = sorted(
        unicos.values(), key=lambda item: (item["motivo"], item["origen"], item["linea"])
    )
    conteo: dict[str, int] = _contar(aristas_ordenadas, "kind")
    conteo["no_resueltos"] = len(no_resueltos_ordenados)
    conteo["remisiones"] = len(
        [item for item in remisiones_todas if item["destino"] and item["destino"] != item["origen"]]
    )
    conteo["auto_referencias"] = len(
        [item for item in remisiones_todas if item["destino"] and item["destino"] == item["origen"]]
    )
    return Grafo(
        corpus=corpus,
        aristas=aristas_ordenadas,
        no_resueltos=no_resueltos_ordenados,
        remisiones=sorted(
            [item for item in remisiones_todas if item["destino"]],
            key=lambda item: (item["origen"], item["linea"]),
        ),
        ciclos=ciclos_de_remision(aristas_ordenadas),
        conteo=conteo,
    )


def ciclos_de_remision(aristas: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Ciclos del grafo de remisiones, por DFS con colores y canonizados para no repetirlos.

    Un ciclo en el texto legal es normal («el apartado 2 del artículo 30» y el artículo 30
    remitiendo al 68.4): se informa con su camino y no se sigue recorriendo, para que la clausura
    de impacto termine.
    """
    def precepto(node: str) -> str:
        """Nodo de ciclo sin apartado: la remisión al art. 68.4 es una remisión al art. 68.

        El apartado afina la cita, pero un ciclo es entre preceptos: si no se normaliza, el ciclo
        `art-30 → art-68.4 → art-30` no se cierra porque el nodo de destino y el de origen no
        coinciden.
        """
        source_id, key, _ = clave_de_articulo(node)
        return f"{source_id}#{key}"

    adjacency: dict[str, list[str]] = {}
    for edge in aristas:
        if edge["kind"] != "remite":
            continue
        origen, destino = precepto(edge["from"]), precepto(edge["to"])
        if origen == destino:
            continue  # la remisión se queda dentro del propio precepto: no hay ciclo que dar
        adjacency.setdefault(origen, []).append(destino)
    for targets in adjacency.values():
        targets.sort()

    WHITE, GREY, BLACK = 0, 1, 2
    color: dict[str, int] = {}
    stack: list[str] = []
    found: dict[tuple[str, ...], dict[str, Any]] = {}

    def canonical(path: Sequence[str]) -> tuple[str, ...]:
        body = list(path[:-1]) if len(path) > 1 and path[0] == path[-1] else list(path)
        if not body:
            return ()
        return min(tuple(body[i:] + body[:i]) for i in range(len(body)))

    def visit(node: str) -> None:
        color[node] = GREY
        stack.append(node)
        for target in adjacency.get(node, []):
            state = color.get(target, WHITE)
            if state == WHITE:
                visit(target)
            elif state == GREY and target in stack:
                path = stack[stack.index(target):] + [target]
                key = canonical(path)
                if key and key not in found:
                    found[key] = {"camino": list(key) + [key[0]], "longitud": len(key)}
        stack.pop()
        color[node] = BLACK

    for node in sorted(adjacency):
        if color.get(node, WHITE) == WHITE:
            visit(node)
    return [found[key] for key in sorted(found)]


# -------------------------------------------------------------------- impacto


@dataclass
class Impacto:
    """Un precepto impactado, con la cadena de procedencia que lo sostiene."""

    article: str
    profundidad: int
    procedencia: list[str]
    marcadores: list[str]


def _clausura_remisiones(
    grafo: Grafo, iniciales: Sequence[str], *, max_depth: int
) -> tuple[dict[str, Impacto], list[dict[str, Any]]]:
    """Preceptos que remiten (transitivamente) a los iniciales: `{article: Impacto}`.

    Recorre el grafo de remisiones al revés con conjunto de visitados: el primer camino que llega
    a un precepto es el que se conserva (BFS, así que es el más corto) y un ciclo se detecta porque
    el destino ya está visitado, no porque el recorrido se repita.
    """
    # Índice por precepto (sin apartado): una remisión al artículo entero tiene que alcanzar a un
    # cambio en cualquiera de sus apartados, y al revés. El solapamiento se filtra después.
    reverse: dict[str, list[dict[str, Any]]] = {}
    for edge in grafo.aristas:
        if edge["kind"] == "remite":
            source_id, key, _ = clave_de_articulo(edge["to"])
            reverse.setdefault(f"{source_id}#{key}", []).append(edge)

    impactados: dict[str, Impacto] = {}
    ciclos: list[dict[str, Any]] = []
    queue: list[Impacto] = []
    for article in iniciales:
        impactados[article] = Impacto(article=article, profundidad=0, procedencia=[article], marcadores=[])
        queue.append(impactados[article])

    while queue:
        current = queue.pop(0)
        if current.profundidad >= max_depth:
            continue
        source_id, key, _ = clave_de_articulo(current.article)
        alcanzan = [
            edge
            for edge in reverse.get(f"{source_id}#{key}", [])
            if se_solapan(edge["to"], current.article)
        ]
        for edge in sorted(alcanzan, key=lambda item: item["from"]):
            origin = edge["from"]
            if origin in impactados:
                if origin in current.procedencia:
                    ciclos.append(
                        {"desde": current.article, "hacia": origin, "camino": current.procedencia + [origin]}
                    )
                continue
            impactados[origin] = Impacto(
                article=origin,
                profundidad=current.profundidad + 1,
                procedencia=[origin] + current.procedencia,
                marcadores=[(edge["evidencia"][0] if edge["evidencia"] else "")] + current.marcadores,
            )
            queue.append(impactados[origin])
    return impactados, ciclos


def _scope_de_nodo(node: str, scopes: dict[str, set[str]]) -> list[str]:
    """Scopes que hay que mirar para un nodo citado: la regla, su scope o todos los del módulo.

    Una cita puede caer en un campo (`rule:Mod.Base.importe`), en el scope entero
    (`rule:Mod.Base`) o en el módulo (`module:Mod`, cuando la cita está fuera de todo scope). En
    los tres casos el impacto tiene que llegar al test que ejercita ese scope.
    """
    if node.startswith("rule:"):
        partes = node[len("rule:"):].split(".")
        if len(partes) < 2:
            return []
        scope = ".".join(partes[:2])
        return [f"rule:{scope}"] if scope in scopes.get(partes[0], set()) else []
    if node.startswith("module:"):
        return sorted(f"rule:{scope}" for scope in scopes.get(node[len("module:"):], set()))
    return []


def _tipo_de_nodo(node: str) -> str:
    for prefix, name in (
        ("rule:", "regla"),
        ("module:", "modulo"),
        ("test:", "test"),
        ("adr:", "adr"),
    ):
        if node.startswith(prefix):
            return name
    return "otro"


def calcular_impacto(
    grafo: Grafo, cambios: Sequence[str], *, max_depth: int = DEFAULT_MAX_DEPTH, max_nodos: int = 400
) -> list[dict[str, Any]]:
    """Impacto transitivo de los preceptos cambiados en scopes, tests y ADR.

    Se encadena: precepto cambiado → preceptos que remiten a él (con ciclos cortados) → citas de
    cada precepto (reglas, tests, ADR) → scopes que **usan** el scope citado → tests de esos
    scopes. Cada fila lleva su procedencia, su profundidad y si necesita revisión.
    """
    iniciales = [article for article in cambios if article]
    impactados, ciclos_grafo = _clausura_remisiones(grafo, iniciales, max_depth=max_depth)
    citado_por: dict[str, list[dict[str, Any]]] = {}
    for edge in grafo.aristas:
        if edge["kind"] == "cita":
            citado_por.setdefault(edge["from"], []).append(edge)
        elif edge["kind"] == "documenta":
            citado_por.setdefault(edge["to"], []).append(edge)

    # Índice módulo → scopes que aparecen en el grafo: resuelve `module:Mod` (cita fuera de todo
    # scope) hasta los scopes que declara, y de ahí a sus tests.
    scopes_por_modulo: dict[str, set[str]] = {}
    for edge in grafo.aristas:
        for side in ("from", "to"):
            node = edge[side]
            if edge["kind"] not in ("cita", "usa", "cubre") or not node.startswith("rule:"):
                continue
            modulo, _, scope = node[len("rule:"):].partition(".")
            if scope:
                # Se guarda el scope completo: es la clave con la que hablan `cubre` y `usa`.
                scopes_por_modulo.setdefault(modulo, set()).add(f"{modulo}.{scope}")

    usos: dict[str, list[dict[str, Any]]] = {}
    cubre: dict[str, list[str]] = {}
    for edge in grafo.aristas:
        if edge["kind"] == "usa":
            usos.setdefault(edge["to"], []).append(edge)
        elif edge["kind"] == "cubre":
            cubre.setdefault(edge["to"], []).append(edge["from"])

    filas: list[dict[str, Any]] = []
    vistos: set[tuple[str, str]] = set()
    for article in sorted(impactados, key=lambda item: (impactados[item].profundidad, item)):
        if len(filas) >= max_nodos:
            break
        impacto = impactados[article]
        # Un cambio con apartado alcanza también a quien cita el artículo entero (y al revés).
        candidatos = list(citado_por.get(article, []))
        for other in sorted(citado_por):
            if other != article and se_solapan(other, article):
                candidatos.extend(citado_por[other])
        for edge in candidatos:
            documenta = edge["kind"] == "documenta"
            node = edge["from"] if documenta else edge["to"]
            if (article, node) in vistos:
                continue
            vistos.add((article, node))
            filas.append(
                {
                    "articulo": article,
                    "nodo": node,
                    "tipo_nodo": _tipo_de_nodo(node),
                    "kind": edge["kind"],
                    "profundidad": impacto.profundidad,
                    "procedencia": list(impacto.procedencia),
                    "marcadores": list(impacto.marcadores),
                    "evidencia": list(edge["evidencia"]),
                    "review_required": impacto.profundidad > 0 or edge["review_required"],
                    "via": edge["to"] if documenta else edge["from"],
                }
            )
            scopes_of_node = _scope_de_nodo(node, scopes_por_modulo)
            for scope_node in scopes_of_node:
                for test in cubre.get(scope_node, []):
                    if (article, test) in vistos:
                        continue
                    vistos.add((article, test))
                    filas.append(
                        {
                            "articulo": article,
                            "nodo": test,
                            "tipo_nodo": "test",
                            "kind": "cubre",
                            "profundidad": impacto.profundidad + 1,
                            "procedencia": list(impacto.procedencia) + [test],
                            "marcadores": list(impacto.marcadores),
                            "evidencia": [f"{test} ejercita {scope_node}"],
                            "review_required": impacto.profundidad > 0,
                            "via": node,
                        }
                    )
            for uso in [item for scope_node in scopes_of_node for item in usos.get(scope_node, [])]:
                if (article, uso["from"]) in vistos:
                    continue
                vistos.add((article, uso["from"]))
                filas.append(
                    {
                        "articulo": article,
                        "nodo": uso["from"],
                        "tipo_nodo": "scope",
                        "kind": "usa",
                        "profundidad": impacto.profundidad + 1,
                        "procedencia": list(impacto.procedencia) + [node, uso["from"]],
                        "marcadores": list(impacto.marcadores),
                        "evidencia": list(uso["evidencia"]),
                        "review_required": True,
                        "via": node,
                    }
                )
                for test in cubre.get(uso["from"], []):
                    if (article, test) in vistos:
                        continue
                    vistos.add((article, test))
                    filas.append(
                        {
                            "articulo": article,
                            "nodo": test,
                            "tipo_nodo": "test",
                            "kind": "cubre",
                            "profundidad": impacto.profundidad + 2,
                            "procedencia": list(impacto.procedencia) + [node, uso["from"], test],
                            "marcadores": list(impacto.marcadores),
                            "evidencia": [f"{test} ejercita {uso['from']}"],
                            "review_required": True,
                            "via": uso["from"],
                        }
                    )
    if ciclos_grafo:
        for row in filas:
            row["ciclos"] = ciclos_grafo
    return filas


# -------------------------------------------------------------------- eventos


def _evento(
    payload: dict[str, Any],
    *,
    source: dict[str, Any] | None,
    article: str | None,
    evidencia: Sequence[str],
    review_required: bool,
) -> dict[str, Any]:
    """Evento con el contrato común: `null` en todo dato que falte, nunca una cadena vacía."""
    source = source or {}
    tax_year = source.get("tax_year")
    if isinstance(tax_year, str) and tax_year.strip().isdigit():
        # El `MANIFEST` puede declarar el ejercicio como texto; se lee como número, no se inventa.
        tax_year = int(tax_year.strip())
    return {
        "kind": EVENT_KIND,
        "boe_id": source.get("boe_id"),
        "article": article,
        "tax_year": int(tax_year) if isinstance(tax_year, int) else None,
        "source_commit": source.get("commit"),
        "evidence": [str(item) for item in evidencia],
        "review_required": bool(review_required),
        "payload": payload,
    }


def eventos_de_citas(grafo: Grafo) -> list[dict[str, Any]]:
    """Un evento por arista de cita, `documenta` o uso de scope, con su evidencia acumulada."""
    eventos: list[dict[str, Any]] = []
    for edge in grafo.aristas:
        if edge["kind"] == "remite":
            continue
        article = edge["from"] if edge["kind"] != "documenta" else edge["to"]
        source_id, key, apartado = clave_de_articulo(article)
        eventos.append(
            _evento(
                {
                    "tipo": "cita",
                    "grafo": SCHEMA,
                    "origen": edge["from"],
                    "destino": edge["to"],
                    "kind_arista": edge["kind"],
                    "modo": edge["modo"],
                    "confianza": edge["confianza"],
                    "ocurrencias": edge["cuenta"],
                    "clave": key,
                    "apartado": apartado or None,
                    "apartado_estado": edge["apartado_estado"],
                },
                source=grafo.corpus.source(source_id),
                article=article,
                evidencia=edge["evidencia"],
                review_required=edge["review_required"],
            )
        )
    return eventos


def eventos_de_remisiones(grafo: Grafo) -> list[dict[str, Any]]:
    """Un evento por remisión entre preceptos, con su marcador literal y su destino."""
    eventos: list[dict[str, Any]] = []
    for edge in grafo.aristas:
        if edge["kind"] != "remite":
            continue
        source_id, key, apartado = clave_de_articulo(edge["to"])
        eventos.append(
            _evento(
                {
                    "tipo": "remision",
                    "grafo": SCHEMA,
                    "origen": edge["from"],
                    "destino": edge["to"],
                    "tipo_remision": edge["modo"],
                    "confianza": edge["confianza"],
                    "clave": key,
                    "apartado": apartado or None,
                },
                source=grafo.corpus.source(source_id),
                article=edge["to"],
                evidencia=edge["evidencia"],
                review_required=False,
            )
        )
    return eventos


def eventos_no_resueltos(grafo: Grafo) -> list[dict[str, Any]]:
    """Un evento por cita o remisión no resuelta, con su motivo: nunca se omite ni se adivina."""
    eventos: list[dict[str, Any]] = []
    for entry in grafo.no_resueltos:
        eventos.append(
            _evento(
                {
                    "tipo": "no_resuelto",
                    "grafo": SCHEMA,
                    "origen": entry["origen"],
                    "linea": entry["linea"],
                    "cita": entry["cita"],
                    "motivo": entry["motivo"],
                    "detalle": entry["detalle"] or None,
                    "clave": entry.get("key"),
                    "apartado": entry.get("apartado"),
                },
                source=None,
                article=None,
                evidencia=entry.get("evidencia", []),
                review_required=True,
            )
        )
    return eventos


def eventos_de_ciclos(grafo: Grafo) -> list[dict[str, Any]]:
    """Un evento por ciclo entre preceptos: el camino que cierra el bucle, para que se vea."""
    eventos: list[dict[str, Any]] = []
    for ciclo in grafo.ciclos:
        source_id, _, _ = clave_de_articulo(ciclo["camino"][0])
        eventos.append(
            _evento(
                {
                    "tipo": "ciclo",
                    "grafo": SCHEMA,
                    "camino": ciclo["camino"],
                    "longitud": ciclo["longitud"],
                },
                source=grafo.corpus.source(source_id),
                article=ciclo["camino"][0],
                evidencia=[f"ciclo de remisiones: {' → '.join(ciclo['camino'])}"],
                review_required=False,
            )
        )
    return eventos


def cambio_de_payload(payload: Any, *, origen: str = "payload") -> str | None:
    """Clase de cambio del payload: `cambio` canónico, con lectura del `change` anterior.

    Devuelve `alta`, `modificacion` o `baja`, o `None` si el payload no declara clase de cambio. Un
    valor fuera de esas tres clases o dos claves que se contradicen levantan `GrafoError`: el
    evento se rechaza y se dice por qué, en vez de impactar la mitad de lo que dice.
    """
    if not isinstance(payload, dict):
        raise GrafoError(f"{origen}: el payload no es un objeto")
    canonico = payload.get(CAMBIO_KEY)
    anterior = payload.get(CAMBIO_ANTERIOR_KEY)
    for clave, valor in ((CAMBIO_KEY, canonico), (CAMBIO_ANTERIOR_KEY, anterior)):
        if valor is not None and valor not in CAMBIOS:
            raise GrafoError(
                f"{origen}: {clave}={valor!r} no es una clase de cambio ({'/'.join(CAMBIOS)})"
            )
    if canonico is not None and anterior is not None and canonico != anterior:
        raise GrafoError(
            f"{origen}: {CAMBIO_KEY}={canonico!r} y {CAMBIO_ANTERIOR_KEY}={anterior!r} se "
            "contradicen; el evento se rechaza y no se elige una de las dos"
        )
    return canonico if canonico is not None else anterior


@dataclass(frozen=True)
class CambioIdentificado:
    """Cambio de un precepto ya identificado en el corpus, con el rastro de cómo se supo."""

    nodo: str
    source_id: str
    key: str
    cambio: str
    identidad: str


def _payload_de(event: dict[str, Any]) -> dict[str, Any]:
    """Payload del evento si es un objeto; si no, un objeto vacío (no declara nada)."""
    payload = event.get("payload")
    return payload if isinstance(payload, dict) else {}


def _fuentes_con_precepto(corpus: Corpus, key: str) -> list[str]:
    """Fuentes del corpus que indexan el precepto `key` (`art-24`), en orden estable."""
    return sorted(
        source_id for source_id in corpus.sources if corpus.precepto(source_id, key) is not None
    )


def _es_principal(corpus: Corpus, source_id: str) -> bool:
    """La fuente es la principal de su BOE ID: no es una instantánea ni una versión histórica."""
    source = corpus.source(source_id) or {}
    return not source.get("snapshot_of") and not source.get("historical_of")


def _principal_unica(corpus: Corpus, candidatas: Sequence[str]) -> str | None:
    """La única principal entre las candidatas; una instantánea no desplaza a su ley."""
    principales = [source_id for source_id in candidatas if _es_principal(corpus, source_id)]
    return principales[0] if len(principales) == 1 else None


def identificar_cambio(corpus: Corpus, event: Any) -> tuple[CambioIdentificado | None, str | None]:
    """Precepto real de un evento de cambio, con su norma, o el motivo de no poder identificarlo.

    El evento de otro módulo trae la clave del precepto (`art-24`) y, cuando la sabe, la fuente de
    la que sale (`payload.source_id` o `payload.entry_id`), el BOE ID y el ejercicio. La norma se
    resuelve, por este orden, con lo que el evento declara y con el único precepto del corpus que
    lleva esa clave; una instantánea (`snapshot_of`, `historical_of`) nunca desplaza a su ley, así
    que si solo una de las candidatas es la principal, es la que se usa. Lo que sigue ambiguo o
    queda fuera del corpus no se adivina: se devuelve el motivo.
    """
    if not isinstance(event, dict):
        return None, "sin_precepto"
    payload = _payload_de(event)
    cambio = cambio_de_payload(payload, origen="evento de cambio")
    if cambio is None:
        return None, "sin_clase_de_cambio"
    article = event.get("article")
    if not isinstance(article, str) or not article.strip():
        return None, "sin_precepto"
    article = article.strip()

    if "#" in article:
        source_id, key, _ = clave_de_articulo(article)
        if corpus.source(source_id) is None or corpus.precepto(source_id, key) is None:
            return None, "precepto_no_indexado"
        identidad = "cualificado"
    else:
        key = article
        source_id = ""
        identidad = ""
        for campo in ("source_id", "entry_id"):
            declarada = payload.get(campo)
            if (
                isinstance(declarada, str)
                and corpus.source(declarada) is not None
                and corpus.precepto(declarada, key) is not None
            ):
                source_id, identidad = declarada, f"payload.{campo}"
                break
        if not source_id:
            boe_id = event.get("boe_id")
            mismas = (
                [
                    candidate
                    for candidate in _fuentes_con_precepto(corpus, key)
                    if (corpus.source(candidate) or {}).get("boe_id") == boe_id
                ]
                if isinstance(boe_id, str)
                else []
            )
            if len(mismas) == 1:
                source_id, identidad = mismas[0], "boe_id"
            elif len(mismas) > 1:
                principal = _principal_unica(corpus, mismas)
                if principal is None:
                    return None, "boe_ambiguo"
                source_id, identidad = principal, "boe_id"
        if not source_id:
            unicas = _fuentes_con_precepto(corpus, key)
            if len(unicas) == 1:
                source_id, identidad = unicas[0], "precepto_unico"
            elif len(unicas) > 1:
                principal = _principal_unica(corpus, unicas)
                if principal is None:
                    return None, "precepto_ambiguo"
                source_id, identidad = principal, "precepto_unico"
            else:
                return None, "precepto_no_indexado"
        article = id_de_precepto(source_id, key)

    nodo = article
    fuente = corpus.source(source_id) or {}
    boe_evento = event.get("boe_id")
    if isinstance(boe_evento, str) and fuente.get("boe_id") and boe_evento != fuente["boe_id"]:
        # El evento dice un BOE y la fuente que declara tiene otro: no se impacta media verdad.
        raise GrafoError(
            f"el evento declara BOE {boe_evento} y el precepto {nodo} es de "
            f"{fuente['boe_id']}: se contradicen"
        )
    return (
        CambioIdentificado(
            nodo=nodo,
            source_id=source_id,
            key=key,
            cambio=cambio,
            identidad=identidad,
        ),
        None,
    )


def evento_de_cambio_sin_precepto(event: dict[str, Any], motivo: str) -> dict[str, Any]:
    """Evento que deja constancia de un cambio cuya norma no se puede identificar en el corpus."""
    cambio = cambio_de_payload(_payload_de(event), origen="evento de cambio") or "sin clase"
    article = event.get("article")
    detalle = (
        f"el evento declara {cambio} de {article!r} (BOE {event.get('boe_id') or 'sin BOE'}, "
        f"ejercicio {event.get('tax_year') or 'sin ejercicio'}) y no se impacta: "
        f"{MOTIVOS_DE_CAMBIO.get(motivo, motivo)}"
    )
    return _evento(
        {
            "tipo": "no_resuelto",
            "grafo": SCHEMA,
            "origen": "events",
            "linea": None,
            "cita": article,
            "motivo": motivo,
            "detalle": detalle,
            "clave": None,
            "apartado": None,
        },
        source={
            "boe_id": event.get("boe_id"),
            "tax_year": event.get("tax_year"),
            "commit": event.get("source_commit"),
        },
        article=None,
        evidencia=[detalle],
        review_required=True,
    )


def eventos_de_impacto(grafo: Grafo, cambios: Sequence[str], *, max_depth: int) -> list[dict[str, Any]]:
    """Eventos de impacto transitivo: precepto, scope, test y ADR alcanzados por cada cambio."""
    eventos: list[dict[str, Any]] = []
    for fila in calcular_impacto(grafo, cambios, max_depth=max_depth):
        source_id, _, _ = clave_de_articulo(fila["articulo"])
        eventos.append(
            _evento(
                {
                    "tipo": "impacto",
                    "grafo": SCHEMA,
                    "nodo": fila["nodo"],
                    "tipo_nodo": fila["tipo_nodo"],
                    "kind_arista": fila["kind"],
                    "via": fila["via"],
                    "profundidad": fila["profundidad"],
                    "procedencia": fila["procedencia"],
                    "marcadores": fila["marcadores"],
                },
                source=grafo.corpus.source(source_id),
                article=fila["articulo"],
                evidencia=fila["evidencia"],
                review_required=fila["review_required"],
            )
        )
    return eventos


def _es_cambio(event: Any) -> bool:
    """Evento de entrada que pide impacto: declara una clase de cambio conocida."""
    if not isinstance(event, dict):
        return False
    return cambio_de_payload(_payload_de(event), origen="evento de cambio") is not None


def _cambios_de_los_eventos(
    corpus: Corpus, events: Iterable[Any]
) -> tuple[list[CambioIdentificado], list[tuple[dict[str, Any], str]]]:
    """Separa los cambios que se pueden impactar de los que no, sin perder los segundos."""
    identificados: dict[str, CambioIdentificado] = {}
    sin_identificar: list[tuple[dict[str, Any], str]] = []
    for event in events:
        if not _es_cambio(event):
            continue
        identificado, motivo = identificar_cambio(corpus, event)
        if identificado is None:
            sin_identificar.append((event, motivo or "sin_precepto"))
        else:
            identificados.setdefault(identificado.nodo, identificado)
    return list(identificados.values()), sin_identificar


def run(
    root: Path,
    events: list[dict[str, Any]],
    *,
    max_depth: int = DEFAULT_MAX_DEPTH,
    cache: bool = True,
    cache_dir: Path | None = None,
) -> list[dict[str, Any]]:
    """Grafo de citas/remisiones del repo en `root`, más el impacto de los eventos de entrada.

    Offline y determinista: no hay red, no hay reloj y el orden de los eventos es estable. De los
    `events` de entrada solo se usa el precepto (`article`, con o sin la norma delante) y la clase
    de cambio (`payload.cambio`, con lectura del `payload.change` anterior), para que el módulo
    pueda encadenarse con otros sin acoplarse a su payload. Un cambio cuya norma no se puede
    identificar en el corpus no se impacta, pero tampoco desaparece: sale como `no_resuelto` con su
    motivo.
    """
    corpus = load_corpus(Path(root), cache=cache, cache_dir=cache_dir)
    grafo = construir_grafo(corpus)
    salida = (
        eventos_de_citas(grafo)
        + eventos_de_remisiones(grafo)
        + eventos_no_resueltos(grafo)
        + eventos_de_ciclos(grafo)
    )
    identificados, sin_identificar = _cambios_de_los_eventos(corpus, events)
    if identificados:
        salida += eventos_de_impacto(
            grafo, [item.nodo for item in identificados], max_depth=max_depth
        )
    salida += [evento_de_cambio_sin_precepto(event, motivo) for event, motivo in sin_identificar]
    return salida

# ------------------------------------------------------------------ medición


def medir(root: Path, *, cache: bool = True) -> dict[str, Any]:
    """Antes y después sobre el mismo corpus: qué resolvía el prototipo y qué resuelve esto.

    «Antes» son los no resueltos y las aristas que declara `normative_impact`; «después», los de
    este script. La diferencia se desglosa por modo nuevo y por motivo, para que la mejora no sea
    un número sin procedencia.
    """
    corpus = load_corpus(Path(root), cache=cache)
    grafo = construir_grafo(corpus)
    base_edges = corpus.snapshot.get("graph", {}).get("edges", [])
    base_unresolved = corpus.snapshot.get("graph", {}).get("unresolved", [])
    nuevas = [edge for edge in grafo.aristas if edge["modo"] in MODO_POR_FUERZA]
    citas = [edge for edge in grafo.aristas if edge["kind"] in ("cita", "documenta")]
    con_apartado = [edge for edge in citas if edge["apartado"]]

    # Las aristas se agregan por (origen, destino): `len(aristas)` no es comparable entre las dos
    # pasadas porque el apartado parte el destino en dos. El número comparable es la ocurrencia.
    antes = {
        "aristas": len(base_edges),
        "aristas_por_tipo": _contar(base_edges, "kind"),
        "ocurrencias_de_cita": _ocurrencias(base_edges),
        "no_resueltos": len(base_unresolved),
        "no_resueltos_por_motivo": _contar(base_unresolved, "motivo"),
    }
    despues = {
        "aristas": len(grafo.aristas),
        "aristas_por_tipo": dict(sorted(grafo.conteo.items())),
        "ocurrencias_de_cita": _ocurrencias(grafo.aristas),
        "no_resueltos": len(grafo.no_resueltos),
        "no_resueltos_por_motivo": _contar(grafo.no_resueltos, "motivo"),
        "resueltos_por_modo_nuevo": _contar(nuevas, "modo"),
        "resueltos_con_revision": len([edge for edge in grafo.aristas if edge["review_required"]]),
        "apartados": {
            # Las tres cifras suman `citados`: son los apartados que el texto confirma, los que no
            # aparecen en él y los que no se pueden comprobar (precepto sin cuerpo indexado).
            "citados": len(con_apartado),
            "verificados": len([edge for edge in con_apartado if edge["apartado_estado"] == APARTADO_EXISTE]),
            "no_en_el_texto": len(
                [edge for edge in con_apartado if edge["apartado_estado"] == APARTADO_NO_EXISTE]
            ),
            "sin_marcador": len(
                [edge for edge in con_apartado if edge["apartado_estado"] == APARTADO_INDETERMINADO]
            ),
        },
        "remisiones": len([edge for edge in grafo.aristas if edge["kind"] == "remite"]),
        "usa": len([edge for edge in grafo.aristas if edge["kind"] == "usa"]),
        "ciclos": len(grafo.ciclos),
        "auto_referencias": grafo.conteo.get("auto_referencias", 0),
    }
    return {
        "schema": SCHEMA,
        "antes": antes,
        "despues": despues,
        "diferencia": {
            "no_resueltos": antes["no_resueltos"] - despues["no_resueltos"],
            "aristas": despues["aristas"] - antes["aristas"],
            "ocurrencias_de_cita": despues["ocurrencias_de_cita"] - antes["ocurrencias_de_cita"],
        },
        "ejemplos_resueltos": sorted(
            [
                {
                    "origen": edge["from"] if edge["kind"] != "documenta" else edge["to"],
                    "nodo": edge["to"] if edge["kind"] != "documenta" else edge["from"],
                    "modo": edge["modo"],
                    "evidencia": edge["evidencia"][:2],
                }
                for edge in nuevas
            ],
            key=lambda item: (item["modo"], item["origen"]),
        )[:20],
        "ciclos": grafo.ciclos[:10],
        "incremental": corpus.incremental,
    }


def _ocurrencias(edges: Sequence[dict[str, Any]], kinds: Sequence[str] = ("cita", "documenta")) -> int:
    """Citas contadas una a una: `normative_impact` agrega por (origen, destino) y guarda `count`."""
    total = 0
    for edge in edges:
        if edge["kind"] not in kinds:
            continue
        total += int(edge.get("count") or edge.get("cuenta") or 1)
    return total


def _contar(items: Sequence[dict[str, Any]], field_name: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for item in items:
        value = item.get(field_name) or "desconocido"
        counts[str(value)] = counts.get(str(value), 0) + 1
    return dict(sorted(counts.items()))


# ----------------------------------------------------------------------- CLI


def _resumen_resolver(grafo: Grafo) -> dict[str, Any]:
    return {
        "aristas": len(grafo.aristas),
        "por_tipo": dict(sorted(grafo.conteo.items())),
        "no_resueltos": len(grafo.no_resueltos),
        "no_resueltos_por_motivo": _contar(grafo.no_resueltos, "motivo"),
        "resueltos_por_modo_nuevo": _contar(
            [edge for edge in grafo.aristas if edge["modo"] in MODO_POR_FUERZA], "modo"
        ),
        "ciclos": grafo.ciclos,
        "ficheros": len(grafo.corpus.files),
        "fuentes": len(grafo.corpus.sources),
    }


def _texto_resumen(grafo: Grafo) -> str:
    resumen = _resumen_resolver(grafo)
    lines = [
        f"grafo: {resumen['aristas']} aristas en {resumen['ficheros']} ficheros y "
        f"{resumen['fuentes']} fuentes",
        f"  por tipo: {resumen['por_tipo']}",
        f"  no resueltos: {resumen['no_resueltos']} {resumen['no_resueltos_por_motivo']}",
        f"  resueltos por modo nuevo: {resumen['resueltos_por_modo_nuevo'] or '—'}",
        f"  ciclos de remisión: {len(grafo.ciclos)}",
    ]
    for ciclo in grafo.ciclos[:5]:
        lines.append(f"    {' → '.join(ciclo['camino'])}")
    return "\n".join(lines)


def cmd_resolver(args: argparse.Namespace) -> int:
    grafo = construir_grafo(load_corpus(Path(args.root).resolve(), cache=not args.no_cache))
    if args.summary:
        print(_texto_resumen(grafo))
        return 0
    payload = {
        "schema": SCHEMA,
        "resumen": _resumen_resolver(grafo),
        "eventos": eventos_de_citas(grafo)
        + eventos_de_remisiones(grafo)
        + eventos_no_resueltos(grafo)
        + eventos_de_ciclos(grafo),
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def _cargar_cambios(args: argparse.Namespace) -> list[dict[str, Any]]:
    cambios: list[dict[str, Any]] = []
    if args.events:
        raw = json.loads(Path(args.events).read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            raw = raw.get("eventos", [])
        cambios.extend(event for event in raw if isinstance(event, dict))
    for article in args.cambio or []:
        cambios.append(
            {
                "kind": EVENT_KIND,
                "boe_id": None,
                "article": article,
                "tax_year": None,
                "source_commit": None,
                "evidence": ["cambio declarado en la línea de órdenes"],
                "review_required": False,
                "payload": {"cambio": "modificacion"},
            }
        )
    return cambios


def cmd_impacto(args: argparse.Namespace) -> int:
    corpus = load_corpus(Path(args.root).resolve(), cache=not args.no_cache)
    grafo = construir_grafo(corpus)
    identificados, sin_identificar = _cambios_de_los_eventos(corpus, _cargar_cambios(args))
    for event, motivo in sin_identificar:
        print(
            f"lg_grafo: no se impacta el cambio de {event.get('article')!r} "
            f"(BOE {event.get('boe_id') or 'sin BOE'}, ejercicio {event.get('tax_year') or 'sin ejercicio'}): "
            f"{MOTIVOS_DE_CAMBIO.get(motivo, motivo)}",
            file=sys.stderr,
        )
    articulos = [item.nodo for item in identificados]
    if not articulos:
        print(
            "lg_grafo: sin cambios que impactar; usa --cambio NORMA#art-N o --events fichero.json",
            file=sys.stderr,
        )
        return 2
    filas = calcular_impacto(grafo, articulos, max_depth=args.max_depth)
    if args.summary:
        print(f"impacto de {', '.join(articulos)}: {len(filas)} nodos")
        for fila in filas[:40]:
            marca = "revisar" if fila["review_required"] else "directo"
            print(
                f"  [{fila['tipo_nodo']}] {fila['nodo']} ← {fila['articulo']} "
                f"(profundidad {fila['profundidad']}, {marca})"
            )
            if fila["procedencia"][1:]:
                print(f"      vía {' → '.join(fila['procedencia'])}")
        return 0
    print(
        json.dumps(
            {
                "schema": SCHEMA,
                "cambios": articulos,
                "identificacion": [
                    {"nodo": item.nodo, "por": item.identidad, "cambio": item.cambio}
                    for item in identificados
                ],
                "sin_identificar": [
                    {"article": event.get("article"), "motivo": motivo}
                    for event, motivo in sin_identificar
                ],
                "resumen": {
                    "nodos_impactados": len(filas),
                    "por_tipo": _contar(filas, "tipo_nodo"),
                    "max_profundidad": max((fila["profundidad"] for fila in filas), default=0),
                    "con_revision": len([fila for fila in filas if fila["review_required"]]),
                },
                "impacto": filas,
                "eventos": eventos_de_impacto(grafo, articulos, max_depth=args.max_depth),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


def cmd_medir(args: argparse.Namespace) -> int:
    report = medir(Path(args.root).resolve(), cache=not args.no_cache)
    if args.summary:
        antes, despues = report["antes"], report["despues"]
        print(
            f"antes:   {antes['no_resueltos']} no resueltos de "
            f"{antes['ocurrencias_de_cita']} ocurrencias de cita"
        )
        print(f"         {antes['no_resueltos_por_motivo']}")
        print(
            f"después: {despues['no_resueltos']} no resueltos de "
            f"{despues['ocurrencias_de_cita']} ocurrencias de cita"
        )
        print(f"         {despues['no_resueltos_por_motivo']}")
        print(f"  resueltos por modo nuevo: {despues['resueltos_por_modo_nuevo'] or '—'}")
        print(f"  apartados: {despues['apartados']}")
        print(
            f"  remisiones {despues['remisiones']}, ciclos {despues['ciclos']}, "
            f"usa {despues['usa']}, con revisión {despues['resueltos_con_revision']}"
        )
        print(f"  diferencia de no resueltos: {report['diferencia']['no_resueltos']}")
        return 0
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_grafo.py",
        description=(
            "Grafo de citas y remisiones sobre normative_impact.py: resuelve lo que tiene evidencia "
            "y deja lo dudoso sin resolver, con motivo."
        ),
    )
    parser.add_argument("--root", default=str(ROOT), help="raíz del repo (por defecto, la de este script)")
    parser.add_argument("--no-cache", action="store_true", help="no lee ni escribe la caché de _target")
    sub = parser.add_subparsers(dest="command", required=True)

    resolver = sub.add_parser("resolver", help="grafo de citas, remisiones y no resueltos (JSON)")
    resolver.add_argument("--summary", action="store_true", help="resumen en texto en vez de JSON")
    resolver.set_defaults(func=cmd_resolver)

    impacto = sub.add_parser("impacto", help="impacto transitivo de uno o varios preceptos")
    impacto.add_argument("--cambio", action="append", default=None, help="NORMA#art-N (repetible)")
    impacto.add_argument("--events", default=None, help="JSON con eventos de entrada")
    impacto.add_argument("--max-depth", type=int, default=DEFAULT_MAX_DEPTH)
    impacto.add_argument("--summary", action="store_true")
    impacto.set_defaults(func=cmd_impacto)

    medir_cmd = sub.add_parser("medir", help="antes y después sobre el corpus actual")
    medir_cmd.add_argument("--summary", action="store_true")
    medir_cmd.set_defaults(func=cmd_medir)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except GrafoError as exc:
        # Un evento que se contradice no se impacta a medias: se dice y se sale con error.
        print(f"lg_grafo: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
