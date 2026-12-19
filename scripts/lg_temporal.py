#!/usr/bin/env python3
"""LG19 — selección de versiones históricas y simulación de reformas (offline).

Qué hace
--------
Dada una norma fijada en `sources/MANIFEST.json`, un precepto y un ejercicio (o una fecha de
consulta), este módulo decide **qué redacción del precepto se aplica** y por qué, separando los
tres conceptos que `docs/NORMATIVE_IMPACT.md` obliga a no mezclar:

| Concepto | De dónde sale | Si no hay dato |
| :--- | :--- | :--- |
| **Publicación** | `publication_date`, `enactment_date` y `official_journal` del frontmatter | `null` |
| **Vigencia desde/hasta** | `source_effective_date` del `MANIFEST` (= `last_updated` del frontmatter) y `entry_into_force`; el `hasta` se deduce **solo** de la siguiente fecha fijada o de una nota fechada | `null` |
| **Efectos por precepto** | la fecha literal de la nota del precepto (`«con efectos desde el 1 de enero de 2027»`, `1-2-2027`) y la norma que la nota cita | `null` y `motivo: nota_sin_fecha_de_efectos` |

Además construye, por precepto, la lista de **fases** (intervalos con su redacción) y la lista de
**lagunas**: los tramos en los que el corpus fijado no permite afirmar qué texto regía. Una
laguna no se rellena por parecido: se emite con `motivo`, `desde`, `hasta` y `review_required`.

Qué no hace
-----------
- **No edita `sources/` ni `src/`** y no escribe nada: `run()` es una función de solo lectura
  sobre el árbol que se le pasa y la CLI escribe el JSON por la salida estándar.
- **No inventa cobertura.** Si no hay instantánea fijada para un tramo, el tramo es una laguna.
  Si el `tax_year` declarado por el `MANIFEST` no casa con su `source_effective_date` (el caso
  documentado en `sources/README.md`: la copia «de 2026» trae en el cuerpo reformas con efectos
  2027-01-01), se emite el aviso `tax_year_no_casa_con_vigencia` en vez de dar la copia por
  vigente en 2026.
- **No lee el texto original publicado.** `sources/` guarda texto consolidado (`source_notice`
  del frontmatter); por eso `as_enacted.disponible` es `false` con su motivo, y pedirlo
  expresamente activa la revisión. No hay transcripción «as enacted» en el repo.

Cómo se elige la redacción
--------------------------
1. **`use_for` del ejercicio** (`cobertura: "use_for_del_ejercicio"`): una instantánea
   (`snapshot_of`/`historical_of`) cuyo `use_for` declara el precepto y cuyo `tax_year` es el
   ejercicio pedido. Es la declaración explícita del `MANIFEST` y gana siempre.
2. **Vigencia declarada** (`cobertura: "vigencia_declarada"`): la redacción fijada con la
   `source_effective_date` más tardía que no sea posterior a la fecha de consulta (el cierre del
   ejercicio o el `as_of` del payload).
3. **Reforma futura** (`rol: "reforma_futura"`): solo hay redacciones fijadas posteriores a la
   fecha de consulta. Se devuelve la más próxima, marcada, y con laguna.
4. Si el precepto aparece como `**(Derogado)**`/`**(Suprimido)**` en la redacción elegida, el rol
   pasa a `derogada`.

El devengo de la consulta (31-12 del ejercicio, o el `as_of`) se contrasta con las fases: si cae
en una laguna, el evento lleva `review_required: true` y la laguna
`devengo_en_periodo_sin_redaccion_fijada`.

Fases: cómo se deduce el `hasta` sin inventar
---------------------------------------------
El `hasta` de una redacción **no** se supone igual a la fecha de la siguiente instantánea. Se
compara el texto del precepto (huella SHA-256 del cuerpo) entre redacciones consecutivas:

- texto idéntico → la fase dura hasta la siguiente instantánea (la redacción es la misma);
- texto distinto y una nota fechada del precepto sitúa el cambio → se parte en la fecha de la nota;
- texto distinto y ninguna nota fechada lo sitúa → **tramo sin redacción** con motivo
  `cambio_de_redaccion_sin_fecha_declarada` (es el caso del art. 24 LIRPF: la nota de la
  Ley 26/2014 no declara fecha de efectos, así que el cambio de 2012 a 2026 no se fecha a ojo).

Retroactividad
--------------
Por cada nota fechada del precepto se compara la fecha de efectos con la fecha que la nota
atribuye a la norma que lo modifica (`«... por el art. 6.3.1 del Real Decreto-ley 29/2026, de 6 de
octubre»`): `retroactiva` si los efectos son anteriores, `diferida` si son posteriores,
`inmediata` si coinciden e `indeterminada` si la nota no da la fecha de la norma. Una
retroactividad declarada por el corpus o por una reforma del payload fuerza revisión. La
comparación es con la fecha escrita, no con una publicación reconstruida.

Simulación de reformas
----------------------
El payload admite `reformas`, cada una con `publicacion` y `efectos_desde` (ISO o `null`). Por
cada una se informa si es aplicable al ejercicio, si era conocida en `knowledge_date`, su clase
temporal (`ordinaria`/`retroactiva`/`diferida`/`sin_fechas`) y la consecuencia
(`aplicable_y_conocida`, `aplicable_sin_conocimiento`, `publicada_para_ejercicio_posterior`,
`sin_fecha_de_efectos`). Una reforma aplicable que la redacción seleccionada no incorpora
(`efectos_desde` posterior a su vigencia) se marca `no_incorporada_en_la_redaccion_seleccionada`.

Contrato de eventos
-------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]` es offline y determinista. Cada evento
de entrada lleva `kind` (`"temporal"`, el nombre del módulo sin `lg_`), `boe_id`, `article`,
`tax_year` (int o `null`), `source_commit`, `evidence`, `review_required` y `payload`; su `payload`
son las opciones de la consulta (`as_of`, `knowledge_date`, `reformas`, `requiere_as_enacted`,
`etiqueta`). Cada evento de salida repite `kind`/`boe_id`/`article`/`tax_year` y rellena
`source_commit` (commit de la redacción elegida o `null`), `evidence` (lista de hechos citables),
`review_required` y `payload` (el resultado). Falta de dato → `null`, nunca un valor supuesto.

CLI
---
```bash
python3 scripts/lg_temporal.py --cases
python3 scripts/lg_temporal.py --event '{"kind":"temporal","boe_id":"BOE-A-2006-20764",
  "article":"art. 24","tax_year":2026,"payload":{"as_of":"2026-12-31"}}'
python3 scripts/lg_temporal.py --events consultas.json --pretty
python3 scripts/lg_temporal.py --events - --check
```

Códigos de salida: `0` correcto, `1` con `--check` cuando algún evento lleva
`review_required: true`, `2` error de uso. Documentación: `docs/lg_temporal.md`; tests:
`tests/normative/test_lg_temporal.py`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import normative_impact as ni  # noqa: E402

SCHEMA = "quod.lg.temporal/1"
KIND = "temporal"
MANIFEST_REL = Path("sources") / "MANIFEST.json"

KIND_LABEL = {"art": "art.", "da": "DA", "dt": "DT", "dd": "DD", "df": "DF"}
DISPOSICION_KIND = {"adicional": "da", "transitoria": "dt", "derogatoria": "dd", "final": "df"}

HEADING_RE = re.compile(r"^(?P<hashes>#{4,6})\s+(?P<label>Art[ií]culos?|Disposici[oó]n)\b(?P<rest>.*)$")
ANY_HEADING_RE = re.compile(r"^#{1,6}\s+\S")
ARTICULO_RE = re.compile(r"^Art[ií]culos?\s+(?P<resto>.*)$", re.IGNORECASE)
DISPOSICION_RE = re.compile(
    r"^Disposici[oó]n\s+(?P<clase>adicional|transitoria|derogatoria|final)\b\.?\s*(?P<resto>.*)$",
    re.IGNORECASE,
)
NUMBER_HEADING_RE = re.compile(
    r"^(?P<a>\d{1,3})(?:-(?P<b>\d{1,2}))?(?:\s*(?P<qual>bis|ter|quater))?\b", re.IGNORECASE
)
COMPOUND_CITE_RE = re.compile(r"\barts?\.?\s*(?P<a>\d{1,3})-(?P<b>\d{1,2})\b", re.IGNORECASE)
DEROGADO_RE = re.compile(r"\((?:Derogado|Suprimido)\)", re.IGNORECASE)

NORM_CITE_RE = re.compile(
    r"\b(?P<tipo>Real Decreto-ley|Real Decreto Legislativo|Real Decreto|Decreto-ley"
    r"|Decreto Legislativo|Decreto|Ley Org[áa]nica|Ley|Orden|Resoluci[óo]n)\s+"
    r"(?P<numero>\d+/\d{4})\b"
)
FECHA_CORTA_RE = re.compile(
    r"\bde\s+(?P<dia>\d{1,2})\s+de\s+(?P<mes>[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)(?:\s+de\s+(?P<anio>\d{4}))?",
    re.IGNORECASE,
)
EFECTOS_RE = re.compile(r"\befectos\s+(?:desde|a|de|el)\s+(?P<resto>.{0,60})", re.IGNORECASE)
SIN_EFECTO_RE = re.compile(r"se deja sin efecto|queda sin efecto|sin efecto la modificaci", re.IGNORECASE)

CAMBIO_CLASES = ("reforma", "vigencia")

_CACHE: dict[tuple[str, str], "Redaccion"] = {}
_MANIFEST_CACHE: dict[str, dict[str, Any]] = {}


def clear_cache() -> None:
    """Vacía la caché de lectura (la usan los tests entre árboles sintéticos)."""
    _CACHE.clear()
    _MANIFEST_CACHE.clear()


# ------------------------------------------------------------------ lectura


def _leer_manifest(root: Path) -> dict[str, Any]:
    key = str(Path(root).resolve())
    cached = _MANIFEST_CACHE.get(key)
    if cached is not None:
        return cached
    path = Path(root) / MANIFEST_REL
    payload: dict[str, Any] = {}
    if path.exists():
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            payload = {}
    _MANIFEST_CACHE[key] = payload
    return payload


def _fecha(valor: Any) -> str | None:
    """Fecha ISO de un valor del payload o del `MANIFEST`; cualquier otra cosa → `None`."""
    return ni.parse_iso_date(valor if isinstance(valor, str) else None)


def _clave_de_precepto(kind: str, numero: int | None, sufijo: str | None, qual: str | None) -> str:
    key = f"{kind}-{numero}" if numero is not None else f"{kind}-unico"
    if sufijo:
        key += f"-{sufijo}"
    if qual:
        key += f"-{qual.lower()}"
    return key


def _etiqueta_de_precepto(
    kind: str, numero: int | None, sufijo: str | None, qual: str | None, pin: str
) -> str:
    if numero is None:
        label = f"{KIND_LABEL[kind]} único"
    else:
        label = f"{KIND_LABEL[kind]} {numero}"
        if sufijo:
            label += f"-{sufijo}"
        if qual:
            label += f" {qual.lower()}"
    if pin:
        label += f".{pin}"
    return label


def _heading_precepto(label: str, rest: str) -> dict[str, Any] | None:
    """Encabezado de precepto → clave canónica, preservando el artículo compuesto (`684-2`).

    El analizador de citas de `normative_impact.py` colapsa `Artículo 684-1` y `Artículo 684-2`
    en `art-684`; aquí se conserva el sufijo para que el precepto catalán no se confunda con su
    vecino, y la colisión se reporta como aviso.
    """
    texto = f"{label}{rest}".strip()
    match_art = ARTICULO_RE.match(texto)
    if match_art:
        kind = "art"
        cuerpo = match_art.group("resto")
    else:
        match_disp = DISPOSICION_RE.match(texto)
        if not match_disp:
            return None
        kind = DISPOSICION_KIND[ni.strip_accents(match_disp.group("clase").lower())]
        cuerpo = match_disp.group("resto")
    cuerpo = cuerpo.lstrip(".ºª ").strip()
    if not cuerpo:
        return None

    numero_match = NUMBER_HEADING_RE.match(cuerpo)
    if numero_match and kind == "art":
        numero = int(numero_match.group("a"))
        sufijo = numero_match.group("b")
        qual = numero_match.group("qual")
        titulo = cuerpo[numero_match.end():].lstrip(". ").strip()
        key = _clave_de_precepto(kind, numero, sufijo, qual)
        return {
            "key": key,
            "kind": kind,
            "number": numero,
            "suffix": sufijo,
            "qualifier": (qual or "").lower(),
            "label": _etiqueta_de_precepto(kind, numero, sufijo, qual, ""),
            "title": titulo,
        }

    palabras = cuerpo.replace(".", " ").split()[:3]
    for corte in range(len(palabras), 0, -1):
        valor = ni.parse_ordinal_words(palabras[:corte])
        if valor is None:
            continue
        titulo = cuerpo
        for palabra in palabras[:corte]:
            indice = titulo.lower().find(palabra.lower())
            if indice >= 0:
                titulo = titulo[indice + len(palabra):]
        titulo = titulo.lstrip(". ").strip()
        if ni.strip_accents(palabras[0]).startswith("unic"):
            return {
                "key": _clave_de_precepto(kind, None, None, None),
                "kind": kind,
                "number": None,
                "suffix": None,
                "qualifier": "",
                "label": _etiqueta_de_precepto(kind, None, None, None, ""),
                "title": titulo,
            }
        return {
            "key": _clave_de_precepto(kind, valor, None, None),
            "kind": kind,
            "number": valor,
            "suffix": None,
            "qualifier": "",
            "label": _etiqueta_de_precepto(kind, valor, None, None, ""),
            "title": titulo,
        }
    return None


def _normalizar_precepto(texto: str | None) -> dict[str, Any] | None:
    """`art. 68.1`, `art. 684-2`, `DA 61.ª`, `LIRPF art. 24` → precepto canónico con su pin."""
    if not isinstance(texto, str) or not texto.strip():
        return None
    compuesto = COMPOUND_CITE_RE.search(texto)
    if compuesto:
        numero = int(compuesto.group("a"))
        sufijo = compuesto.group("b")
        return {
            "key": _clave_de_precepto("art", numero, sufijo, None),
            "kind": "art",
            "number": numero,
            "suffix": sufijo,
            "qualifier": "",
            "pin": "",
            "label": _etiqueta_de_precepto("art", numero, sufijo, None, ""),
        }
    for cita in ni.parse_citations(texto, 0):
        if cita.key is None:
            continue
        pin = re.sub(r"[^0-9]", "", cita.pin or "")
        partes = cita.key.split("-")
        kind = partes[0]
        sufijo = None
        qual = None
        for extra in partes[2:]:
            if extra in {"bis", "ter", "quater"}:
                qual = extra
            else:
                sufijo = extra
        return {
            "key": cita.key,
            "kind": kind,
            "number": cita.number,
            "suffix": sufijo,
            "qualifier": qual or "",
            "pin": pin,
            "label": _etiqueta_de_precepto(kind, cita.number, sufijo, qual, pin),
        }
    return None


def _index_preceptos(lines: Sequence[str]) -> dict[str, dict[str, Any]]:
    """Índice de preceptos del fichero, con huella del cuerpo y marca de derogación."""
    headings = [
        (indice, line) for indice, line in enumerate(lines, start=1) if ANY_HEADING_RE.match(line)
    ]
    preceptos: dict[str, dict[str, Any]] = {}
    for posicion, (linea, line) in enumerate(headings):
        match = HEADING_RE.match(line)
        if not match:
            continue
        info = _heading_precepto(match.group("label"), match.group("rest"))
        if info is None:
            continue
        fin = len(lines)
        if posicion + 1 < len(headings):
            fin = headings[posicion + 1][0] - 1
        cuerpo = "\n".join(lines[linea:fin])
        registro = {
            **info,
            "line": linea,
            "end_line": fin,
            "sha256": ni.sha256_text(cuerpo),
            "derogado": bool(DEROGADO_RE.search(cuerpo)),
            "colisiones": [],
        }
        previo = preceptos.get(info["key"])
        if previo is not None:
            previo["colisiones"].append(linea)
            continue
        preceptos[info["key"]] = registro
    return preceptos


def _fecha_de_efectos(texto: str) -> tuple[str | None, str]:
    """Fecha de efectos que la nota declara **escrita**; si no la declara, `None`."""
    match = EFECTOS_RE.search(texto)
    if match:
        fechas = ni.find_dates(match.group("resto"))
        if fechas:
            return fechas[0]["fecha"], "fecha_de_efectos_de_la_nota"
        return None, "nota_con_efectos_sin_fecha"
    return None, "nota_sin_fecha_de_efectos"


def _norma_citada(texto: str) -> dict[str, Any] | None:
    """Norma que la nota cita, con la fecha que la propia nota le atribuye (si la trae)."""
    match = NORM_CITE_RE.search(texto)
    if not match:
        return None
    numero = match.group("numero")
    cola_numero = numero.split("/")[-1]
    anio_declarado = int(cola_numero) if cola_numero.isdigit() else None
    cola = texto[match.end(): match.end() + 80]
    fecha = None
    fecha_match = FECHA_CORTA_RE.search(cola)
    if fecha_match:
        anio: int | None = None
        if fecha_match.group("anio") is not None:
            anio = int(fecha_match.group("anio"))
        else:
            anio = anio_declarado
        if anio is not None:
            candidatas = ni.find_dates(
                f"{fecha_match.group('dia')} de {fecha_match.group('mes')} de {anio}"
            )
            if candidatas:
                fecha = candidatas[0]["fecha"]
    return {
        "nombre": f"{match.group('tipo')} {numero}",
        "fecha": fecha,
        "evidencia": "fecha_en_la_nota" if fecha else "norma_sin_fecha_en_la_nota",
    }


def _index_notas(
    lines: Sequence[str], preceptos: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    notas: list[dict[str, Any]] = []
    for indice, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped.startswith(ni.NOTE_OPEN):
            continue
        texto = stripped[len(ni.NOTE_OPEN):]
        if texto.endswith(ni.NOTE_CLOSE):
            texto = texto[: -len(ni.NOTE_CLOSE)]
        texto = texto.strip()
        if not texto:
            continue
        fecha, motivo = _fecha_de_efectos(texto)
        precepto = None
        for key, registro in preceptos.items():
            if registro["line"] <= indice <= registro["end_line"]:
                precepto = key
                break
        notas.append(
            {
                "linea": indice,
                "texto": texto,
                "clase": ni.classify_note(texto),
                "fecha": fecha,
                "fecha_motivo": motivo,
                "fechas_citadas": sorted({d["fecha"] for d in ni.find_dates(texto)}),
                "precepto": precepto,
                "norma": _norma_citada(texto),
                "deja_sin_efecto": bool(SIN_EFECTO_RE.search(texto)),
            }
        )
    return notas


@dataclass
class Redaccion:
    """Una entrada del `MANIFEST` con su fichero ya analizado (solo lectura)."""

    root: Path
    entry: dict[str, Any]
    local_path: str
    frontmatter: dict[str, str]
    preceptos: dict[str, dict[str, Any]]
    notas: list[dict[str, Any]]
    digest: str
    bytes: int

    @property
    def source_id(self) -> str:
        return str(self.entry.get("id"))

    @property
    def boe_id(self) -> str | None:
        return self.entry.get("boe_id")

    @property
    def ccaa(self) -> str | None:
        return self.entry.get("ccaa")

    @property
    def title(self) -> str | None:
        return self.entry.get("title") or self.frontmatter.get("title")

    @property
    def tax_year(self) -> int | None:
        valor = self.entry.get("tax_year")
        return valor if isinstance(valor, int) else None

    @property
    def commit(self) -> str | None:
        return self.entry.get("commit")

    @property
    def use_for(self) -> list[str]:
        return [str(item) for item in (self.entry.get("use_for") or [])]

    @property
    def snapshot_of(self) -> str | None:
        return self.entry.get("snapshot_of")

    @property
    def historical_of(self) -> str | None:
        return self.entry.get("historical_of")

    @property
    def reason(self) -> str | None:
        return self.entry.get("reason")

    @property
    def es_instantanea(self) -> bool:
        return bool(self.snapshot_of or self.historical_of)

    @property
    def publication_date(self) -> str | None:
        return _fecha(self.frontmatter.get("publication_date"))

    @property
    def enactment_date(self) -> str | None:
        return _fecha(self.frontmatter.get("enactment_date"))

    @property
    def last_updated(self) -> str | None:
        return _fecha(self.frontmatter.get("last_updated"))

    @property
    def entry_into_force(self) -> str | None:
        return _fecha(self.frontmatter.get("entry_into_force"))

    @property
    def declared_effective(self) -> str | None:
        return _fecha(self.entry.get("source_effective_date"))

    @property
    def efectiva(self) -> str | None:
        return self.declared_effective or self.last_updated

    @property
    def efectiva_evidencia(self) -> str:
        if self.declared_effective:
            return "MANIFEST.source_effective_date"
        return "frontmatter.last_updated" if self.last_updated else "sin_dato"

    @property
    def estructura(self) -> str:
        return "con_encabezados" if self.preceptos else "sin_encabezados"


def _load_redaccion(root: Path, entry: dict[str, Any]) -> Redaccion:
    clave = (str(Path(root).resolve()), str(entry.get("local_path")))
    cacheada = _CACHE.get(clave)
    if cacheada is not None:
        return cacheada
    local_path = str(entry.get("local_path"))
    ruta = Path(root) / local_path
    crudo = ruta.read_bytes() if ruta.exists() else b""
    lines = crudo.decode("utf-8").splitlines() if crudo else []
    frontmatter = ni.parse_frontmatter(lines)
    preceptos = _index_preceptos(lines)
    notas = _index_notas(lines, preceptos)
    redaccion = Redaccion(
        root=Path(root),
        entry=entry,
        local_path=local_path,
        frontmatter=frontmatter,
        preceptos=preceptos,
        notas=notas,
        digest=ni.sha256_bytes(crudo),
        bytes=len(crudo),
    )
    _CACHE[clave] = redaccion
    return redaccion


def _redacciones(root: Path, boe_id: str | None) -> list[Redaccion]:
    if not boe_id:
        return []
    manifest = _leer_manifest(Path(root))
    entradas = [e for e in (manifest.get("norms") or []) if e.get("boe_id") == boe_id]
    redacciones = [_load_redaccion(Path(root), entry) for entry in entradas]
    redacciones.sort(key=lambda r: ((r.efectiva or ""), r.source_id))
    return redacciones


# ------------------------------------------------------------------ ayudas


def _aviso_de_redaccion(redaccion: Redaccion) -> list[dict[str, Any]]:
    avisos: list[dict[str, Any]] = []
    declarada = redaccion.entry.get("sha256")
    if declarada and declarada != redaccion.digest:
        avisos.append(
            {
                "motivo": "huella_divergente",
                "detalle": (
                    f"el MANIFEST declara {str(declarada)[:12]}… y el fichero da "
                    f"{redaccion.digest[:12]}…"
                ),
            }
        )
    if (
        redaccion.declared_effective
        and redaccion.last_updated
        and redaccion.declared_effective != redaccion.last_updated
    ):
        avisos.append(
            {
                "motivo": "vigencia_divergente",
                "detalle": (
                    f"el MANIFEST declara source_effective_date {redaccion.declared_effective} y "
                    f"el frontmatter last_updated {redaccion.last_updated}"
                ),
            }
        )
    if (
        redaccion.tax_year is not None
        and redaccion.efectiva
        and redaccion.efectiva > f"{redaccion.tax_year}-12-31"
    ):
        avisos.append(
            {
                "motivo": "tax_year_no_casa_con_vigencia",
                "detalle": (
                    f"el MANIFEST declara tax_year {redaccion.tax_year} y una vigencia "
                    f"{redaccion.efectiva}: la redacción del fichero no es la del ejercicio "
                    f"declarado (sources/README.md, «Vigencia»)"
                ),
            }
        )
    if redaccion.estructura == "sin_encabezados":
        avisos.append(
            {
                "motivo": "fuente_sin_indice",
                "detalle": "el fichero no trae encabezados de precepto: no se puede atribuir por artículo",
            }
        )
    if not redaccion.frontmatter:
        avisos.append(
            {"motivo": "sin_frontmatter", "detalle": "el fichero no trae frontmatter con fechas"}
        )
    return avisos


def _usefor_spec(redaccion: Redaccion, precepto: dict[str, Any]) -> str | None:
    for spec in redaccion.use_for:
        normalizado = _normalizar_precepto(spec)
        if normalizado and normalizado["key"] == precepto["key"]:
            return spec
    return None


def _precepto_en(redaccion: Redaccion, precepto: dict[str, Any]) -> dict[str, Any] | None:
    return redaccion.preceptos.get(precepto["key"])


APARTADO_LISTA_RE = re.compile(
    r"apartados?\s+(?P<lista>\d+(?:\.\d+)*[a-z)]?(?:\s*(?:,|y|e)\s*\d+(?:\.\d+)*[a-z)]?)*)",
    re.IGNORECASE,
)


def _menciona_apartado(texto: str, pin: str) -> bool:
    """¿La nota afecta al apartado pedido? Sin pin, o sin mención de apartados, afecta a todo.

    `«Se modifican los apartados 1.1 y 4.1 y 2 ...»` afecta al apartado 1; `«... el apartado 7»`
    no. Una nota que no enumera apartados se toma como del artículo completo y sí afecta.
    """
    if not pin:
        return True
    enumerados: list[str] = []
    for match in APARTADO_LISTA_RE.finditer(texto):
        for item in re.findall(r"\d+(?:\.\d+)*[a-z)]?", match.group("lista")):
            enumerados.append(item.split(".")[0].rstrip("abcdefghijklmnopqrstuvwxyz)"))
    if enumerados:
        return pin in enumerados
    return not re.search(r"apartados?\b", texto, re.IGNORECASE)


def _notas_del_precepto(redaccion: Redaccion, precepto: dict[str, Any]) -> list[dict[str, Any]]:
    """Notas del precepto que afectan al apartado pedido (cuando la consulta fija apartado)."""
    pin = str(precepto.get("pin") or "")
    return [
        nota
        for nota in redaccion.notas
        if nota.get("precepto") == precepto["key"] and _menciona_apartado(nota["texto"], pin)
    ]


def _clase_de_retroactividad(fecha_efectos: str | None, norma: dict[str, Any] | None) -> str:
    fecha_norma = norma.get("fecha") if norma else None
    if not fecha_efectos or not fecha_norma:
        return "indeterminada"
    if fecha_efectos < fecha_norma:
        return "retroactiva"
    if fecha_efectos > fecha_norma:
        return "diferida"
    return "inmediata"


CAMBIO_VERBOS_RE = re.compile(
    r"\bse\s+(?:modifica|modifican|a[ñn]ade|a[ñn]aden|anade|anaden|deroga|derogan"
    r"|suprime|suprimen|da nueva redacci[óo]n)\b",
    re.IGNORECASE,
)


def _es_cambio_de_redaccion(nota: dict[str, Any]) -> bool:
    """¿La nota declara una modificación del precepto? Reconoce también las formas plurales.

    `normative_impact.classify_note` solo casa el singular (`se modifica`), así que
    `«Se modifican ... los apartados 1.1 y 4.1 y 2»` sale como `nota`; aquí se reconoce por la
    forma verbal, sin tocar el clasificador compartido.
    """
    if nota.get("clase") in CAMBIO_CLASES:
        return True
    return bool(CAMBIO_VERBOS_RE.search(str(nota.get("texto") or "")))


def _efectos_declarados(redaccion: Redaccion, precepto: dict[str, Any]) -> list[dict[str, Any]]:
    efectos = []
    for nota in _notas_del_precepto(redaccion, precepto):
        efectos.append(
            {
                "fecha": nota["fecha"],
                "clase": nota["clase"],
                "cambio_de_redaccion": _es_cambio_de_redaccion(nota),
                "texto": nota["texto"],
                "linea": nota["linea"],
                "norma": nota["norma"],
                "retroactividad": _clase_de_retroactividad(nota["fecha"], nota["norma"]),
                "fecha_motivo": nota["fecha_motivo"],
                "fechas_citadas": nota["fechas_citadas"],
                "deja_sin_efecto": nota["deja_sin_efecto"],
            }
        )
    efectos.sort(key=lambda item: (item["fecha"] or "9999", item["linea"]))
    return efectos


def _cambios_fechados(redacciones: Sequence[Redaccion], precepto: dict[str, Any]) -> list[str]:
    fechas = set()
    for redaccion in redacciones:
        for nota in _notas_del_precepto(redaccion, precepto):
            if (
                _es_cambio_de_redaccion(nota)
                and nota["fecha"]
                and not nota["deja_sin_efecto"]
            ):
                fechas.add(nota["fecha"])
    return sorted(fechas)


def _retroactividad_afecta_al_ejercicio(
    efectos: Sequence[dict[str, Any]], tax_year: int | None, as_of: str | None
) -> tuple[bool, list[str]]:
    """Una reforma retroactiva solo obliga a revisar si su tramo [efectos, publicación) toca el
    periodo consultado: una reforma retroactiva de 2011 no ensucia la respuesta de 2026."""
    if tax_year is not None:
        inicio, fin = f"{tax_year}-01-01", f"{tax_year}-12-31"
    elif as_of:
        inicio, fin = as_of, as_of
    else:
        inicio, fin = None, None
    afectadas: list[str] = []
    for item in efectos:
        if item.get("retroactividad") != "retroactiva":
            continue
        efectos_desde = item.get("fecha")
        norma = item.get("norma") or {}
        fecha_norma = norma.get("fecha")
        if not efectos_desde or not fecha_norma:
            continue
        if inicio is None or fin is None:
            afectadas.append(f"{efectos_desde}→{fecha_norma}")
            continue
        if fin < efectos_desde or inicio >= fecha_norma:
            continue
        afectadas.append(f"{efectos_desde}→{fecha_norma} ({(norma.get('nombre') or 'norma')})")
    return bool(afectadas), afectadas



def _fases(redacciones: Sequence[Redaccion], precepto: dict[str, Any]) -> dict[str, Any]:
    """Fases del precepto y lagunas, deducidas solo de huellas y fechas escritas."""
    datables = [
        redaccion
        for redaccion in redacciones
        if redaccion.efectiva and _precepto_en(redaccion, precepto) is not None
    ]
    datables.sort(key=lambda r: ((r.efectiva or ""), r.source_id))
    cambios = _cambios_fechados(redacciones, precepto)
    fases: list[dict[str, Any]] = []
    lagunas: list[dict[str, Any]] = []

    def _laguna(desde: str | None, hasta: str | None, motivo: str, detalle: str) -> None:
        lagunas.append(
            {
                "desde": desde,
                "hasta": hasta,
                "motivo": motivo,
                "detalle": detalle,
                "review_required": True,
            }
        )

    if not datables:
        _laguna(
            None,
            None,
            "precepto_no_indexado_en_ninguna_redaccion",
            f"ninguna redacción fijada de la norma contiene el precepto {precepto['label']}",
        )
        return {"fases": fases, "lagunas": lagunas}

    entrada_vigor = datables[0].entry_into_force
    if entrada_vigor and datables[0].efectiva and entrada_vigor < datables[0].efectiva:
        detalle = (
            f"la primera redacción fijada del precepto es {datables[0].source_id} "
            f"({datables[0].efectiva}); antes de esa fecha no hay instantánea en el MANIFEST"
        )
        fases.append(
            {
                "desde": entrada_vigor,
                "hasta": datables[0].efectiva,
                "source_id": None,
                "rol": "sin_redaccion",
                "motivo": "sin_instantanea_fijada_antes_de_la_primera",
                "detalle": detalle,
                "review_required": True,
            }
        )
        _laguna(
            entrada_vigor,
            datables[0].efectiva,
            "sin_instantanea_fijada_antes_de_la_primera",
            detalle,
        )

    for posicion, redaccion in enumerate(datables):
        desde = redaccion.efectiva
        hasta = datables[posicion + 1].efectiva if posicion + 1 < len(datables) else None
        if hasta is None:
            fases.append(
                {
                    "desde": desde,
                    "hasta": None,
                    "source_id": redaccion.source_id,
                    "rol": "vigente",
                    "motivo": "ultima_redaccion_fijada",
                    "detalle": "no hay redacción fijada posterior; el tramo queda abierto",
                    "review_required": False,
                }
            )
            continue
        siguiente = datables[posicion + 1]
        actual = _precepto_en(redaccion, precepto) or {}
        posterior = _precepto_en(siguiente, precepto) or {}
        if actual.get("sha256") == posterior.get("sha256"):
            fases.append(
                {
                    "desde": desde,
                    "hasta": hasta,
                    "source_id": redaccion.source_id,
                    "rol": "vigente",
                    "motivo": "texto_identico_en_la_siguiente_redaccion",
                    "detalle": (
                        f"el cuerpo del precepto tiene la misma huella en {redaccion.source_id} y "
                        f"en {siguiente.source_id}"
                    ),
                    "review_required": False,
                }
            )
            continue
        posteriores = [fecha for fecha in cambios if desde < fecha <= hasta]
        if not posteriores:
            motivo = "cambio_de_redaccion_sin_fecha_declarada"
            detalle = (
                f"el texto de {precepto['label']} difiere entre {redaccion.source_id} ({desde}) y "
                f"{siguiente.source_id} ({hasta}) y ninguna nota fechada sitúa el cambio"
            )
            fases.append(
                {
                    "desde": desde,
                    "hasta": hasta,
                    "source_id": None,
                    "rol": "sin_redaccion",
                    "motivo": motivo,
                    "detalle": detalle,
                    "review_required": True,
                }
            )
            _laguna(desde, hasta, motivo, detalle)
            continue
        if posteriores[0] > desde:
            fases.append(
                {
                    "desde": desde,
                    "hasta": posteriores[0],
                    "source_id": redaccion.source_id,
                    "rol": "vigente",
                    "motivo": "texto_anterior_al_cambio_fechado",
                    "detalle": (
                        f"{redaccion.source_id} es el texto anterior al cambio fechado "
                        f"{posteriores[0]}"
                    ),
                    "review_required": False,
                }
            )
        for indice in range(len(posteriores) - 1):
            motivo = "cambio_de_redaccion_sin_redaccion_fijada"
            detalle = (
                f"entre {posteriores[indice]} y {posteriores[indice + 1]} hay un cambio fechado "
                f"del precepto y ninguna redacción fijada que lo acredite"
            )
            fases.append(
                {
                    "desde": posteriores[indice],
                    "hasta": posteriores[indice + 1],
                    "source_id": None,
                    "rol": "sin_redaccion",
                    "motivo": motivo,
                    "detalle": detalle,
                    "review_required": True,
                }
            )
            _laguna(posteriores[indice], posteriores[indice + 1], motivo, detalle)
        if posteriores[-1] < hasta:
            motivo = "cambio_de_redaccion_sin_redaccion_fijada"
            detalle = (
                f"desde el cambio fechado {posteriores[-1]} hasta {hasta} no hay redacción fijada "
                f"que acredite el texto del precepto"
            )
            fases.append(
                {
                    "desde": posteriores[-1],
                    "hasta": hasta,
                    "source_id": None,
                    "rol": "sin_redaccion",
                    "motivo": motivo,
                    "detalle": detalle,
                    "review_required": True,
                }
            )
            _laguna(posteriores[-1], hasta, motivo, detalle)
    return {"fases": fases, "lagunas": lagunas}


def _unir_lagunas(lagunas: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Une lagunas con el mismo motivo e intervalo (varias fases pueden declarar la misma)."""
    por_clave: dict[tuple[Any, ...], dict[str, Any]] = {}
    orden: list[tuple[Any, ...]] = []
    for laguna in lagunas:
        clave = (laguna.get("motivo"), laguna.get("desde"), laguna.get("hasta"))
        previa = por_clave.get(clave)
        if previa is None:
            por_clave[clave] = dict(laguna)
            orden.append(clave)
            continue
        previa["afecta_al_devengo"] = bool(
            previa.get("afecta_al_devengo") or laguna.get("afecta_al_devengo")
        )
        previa["review_required"] = bool(
            previa.get("review_required") or laguna.get("review_required")
        )
    return [por_clave[clave] for clave in orden]


def _en_intervalo(desde: str | None, hasta: str | None, fecha: str | None) -> bool:
    """¿`fecha` cae en `[desde, hasta)`? Un extremo `None` es abierto por ese lado."""
    if not fecha:
        return False
    if desde and fecha < desde:
        return False
    if hasta and fecha >= hasta:
        return False
    return True


def _fase_en(fases: Sequence[dict[str, Any]], fecha: str | None) -> dict[str, Any] | None:
    if not fecha:
        return None
    for fase in fases:
        if _en_intervalo(fase.get("desde"), fase.get("hasta"), fecha):
            return fase
    return None


def _seleccionar(
    redacciones: Sequence[Redaccion],
    precepto: dict[str, Any],
    tax_year: int | None,
    as_of: str | None,
) -> dict[str, Any]:
    """Redacción aplicable, con su rol, su cobertura y el motivo declarado."""
    referencia = as_of or (f"{tax_year}-12-31" if tax_year is not None else None)
    datables = [
        redaccion
        for redaccion in redacciones
        if redaccion.efectiva and _precepto_en(redaccion, precepto) is not None
    ]
    con_use_for = [r for r in redacciones if _usefor_spec(r, precepto) is not None]

    if tax_year is not None:
        for redaccion in con_use_for:
            if redaccion.tax_year == tax_year:
                registro = _precepto_en(redaccion, precepto) or {}
                return {
                    "redaccion": redaccion,
                    "rol": "derogada" if registro.get("derogado") else "vigente_del_ejercicio",
                    "cobertura": "use_for_del_ejercicio",
                    "motivo": (
                        f"el MANIFEST declara {redaccion.source_id} como redacción vigente del "
                        f"ejercicio {tax_year} para {precepto['label']} (use_for + tax_year)"
                    ),
                }
    elif referencia is not None:
        candidatas = [r for r in con_use_for if r.efectiva and r.efectiva <= referencia]
        if candidatas:
            elegida = max(candidatas, key=lambda r: (r.efectiva or "", r.source_id))
            return {
                "redaccion": elegida,
                "rol": "vigente_del_ejercicio",
                "cobertura": "use_for_del_ejercicio",
                "motivo": (
                    f"{elegida.source_id} declara el precepto en su use_for y su vigencia "
                    f"{elegida.efectiva} no es posterior a {referencia}"
                ),
            }

    if referencia is not None:
        previas = [r for r in datables if r.efectiva and r.efectiva <= referencia]
        if previas:
            elegida = max(previas, key=lambda r: (r.efectiva or "", r.source_id))
            registro = _precepto_en(elegida, precepto) or {}
            return {
                "redaccion": elegida,
                "rol": "derogada" if registro.get("derogado") else "vigente",
                "cobertura": "vigencia_declarada",
                "motivo": (
                    f"{elegida.source_id} es la redacción fijada con vigencia {elegida.efectiva} "
                    f"más tardía que no es posterior a {referencia}"
                ),
            }
        if datables:
            elegida = min(datables, key=lambda r: (r.efectiva or "", r.source_id))
            return {
                "redaccion": elegida,
                "rol": "reforma_futura",
                "cobertura": "sin_redaccion_vigente_fijada",
                "motivo": (
                    f"la primera redacción fijada del precepto entra en vigor el "
                    f"{elegida.efectiva}, después de {referencia}"
                ),
            }

    if datables:
        elegida = max(datables, key=lambda r: (r.efectiva or "", r.source_id))
        return {
            "redaccion": elegida,
            "rol": "vigente",
            "cobertura": "vigencia_declarada",
            "motivo": "sin fecha de consulta: se devuelve la redacción fijada más reciente",
        }
    return {
        "redaccion": None,
        "rol": "sin_redaccion",
        "cobertura": "sin_redaccion_vigente_fijada",
        "motivo": "ninguna redacción fijada contiene el precepto",
    }


def _simular_reformas(
    reformas: Sequence[Any],
    *,
    seleccion: dict[str, Any],
    tax_year: int | None,
    as_of: str | None,
    knowledge_date: str | None,
) -> list[dict[str, Any]]:
    fin_ejercicio = as_of or (f"{tax_year}-12-31" if tax_year is not None else None)
    redaccion = seleccion.get("redaccion")
    efectiva = getattr(redaccion, "efectiva", None)
    simulacion = []
    for indice, item in enumerate(reformas):
        if not isinstance(item, dict):
            simulacion.append(
                {
                    "indice": indice,
                    "consecuencia": "reforma_ilegible",
                    "review_required": True,
                    "detalle": "la reforma del payload no es un objeto",
                }
            )
            continue
        publicacion = _fecha(item.get("publicacion"))
        efectos = _fecha(item.get("efectos_desde"))
        preceptos = [str(p) for p in (item.get("preceptos") or [])]
        if efectos is None:
            clase = "sin_fechas"
        elif publicacion is None:
            clase = "indeterminada"
        elif efectos < publicacion:
            clase = "retroactiva"
        elif efectos > publicacion:
            clase = "diferida"
        else:
            clase = "ordinaria"

        aplicable = None
        if efectos is not None and fin_ejercicio is not None:
            aplicable = efectos <= fin_ejercicio
        conocida = None
        if publicacion is not None and knowledge_date is not None:
            conocida = publicacion <= knowledge_date

        revision = False
        if efectos is None:
            consecuencia = "sin_fecha_de_efectos"
            revision = True
        elif aplicable and conocida is False:
            consecuencia = "aplicable_sin_conocimiento"
            revision = True
        elif aplicable:
            consecuencia = "aplicable_y_conocida" if conocida else "aplicable_sin_fecha_de_conocimiento"
            revision = revision or conocida is None
        elif conocida:
            consecuencia = "publicada_para_ejercicio_posterior"
        else:
            consecuencia = "no_aplicable_ni_conocida"

        incorporada = None
        if efectos is not None and efectiva:
            incorporada = efectos <= efectiva
            if aplicable and not incorporada:
                consecuencia = "no_incorporada_en_la_redaccion_seleccionada"
                revision = True
        if clase == "retroactiva":
            revision = True

        simulacion.append(
            {
                "indice": indice,
                "norma": item.get("norma"),
                "publicacion": publicacion,
                "efectos_desde": efectos,
                "preceptos": preceptos,
                "clase": clase,
                "aplica_al_ejercicio": aplicable,
                "conocida_en_la_fecha_de_conocimiento": conocida,
                "incorporada_en_la_redaccion_seleccionada": incorporada,
                "consecuencia": consecuencia,
                "review_required": revision,
                "detalle": item.get("detalle"),
            }
        )
    return simulacion


def _as_enacted(seleccion: dict[str, Any]) -> dict[str, Any]:
    evidencia = []
    redaccion = seleccion.get("redaccion")
    if redaccion is not None:
        aviso = redaccion.frontmatter.get("source_notice")
        if aviso:
            evidencia.append(f"{redaccion.local_path} › frontmatter.source_notice: «{aviso}»")
        estado = redaccion.frontmatter.get("consolidation_status")
        if estado:
            evidencia.append(f"{redaccion.local_path} › frontmatter.consolidation_status: {estado}")
        pdf = redaccion.frontmatter.get("pdf_url")
        if pdf:
            evidencia.append(
                f"{redaccion.local_path} › frontmatter.pdf_url: {pdf} "
                f"(original del BOE, no fijado en sources/)"
            )
    return {
        "disponible": False,
        "motivo": "solo_texto_consolidado",
        "detalle": (
            "sources/ fija texto consolidado de legalize-es; el texto original publicado "
            "(as enacted) no está transcrito ni fijado en el repo, así que no se devuelve"
        ),
        "redaccion": redaccion.source_id if redaccion is not None else None,
        "evidencia": evidencia,
    }


# ------------------------------------------------------------------ resolución


def resolve(root: Path, peticion: dict[str, Any]) -> dict[str, Any]:
    """Resultado de una consulta: `payload`, `evidence`, `review_required` y `source_commit`."""
    root = Path(root)
    boe_id = peticion.get("boe_id")
    article = peticion.get("article")
    tax_year = peticion.get("tax_year")
    payload_in = peticion.get("payload") or {}
    if not isinstance(payload_in, dict):
        payload_in = {}
    as_of = _fecha(payload_in.get("as_of"))
    knowledge_date = _fecha(payload_in.get("knowledge_date"))
    reformas = payload_in.get("reformas") or []
    requiere_as_enacted = bool(payload_in.get("requiere_as_enacted"))

    evidence: list[str] = []
    lagunas: list[dict[str, Any]] = []
    avisos: list[dict[str, Any]] = []
    motivos_revision: list[str] = []

    if isinstance(tax_year, str) and tax_year.strip().isdigit():
        tax_year = int(tax_year.strip())
    if tax_year is not None and not isinstance(tax_year, int):
        lagunas.append(
            {
                "desde": None,
                "hasta": None,
                "motivo": "tax_year_no_interpretable",
                "detalle": f"tax_year {tax_year!r} no es un entero",
                "afecta_al_devengo": False,
                "review_required": True,
            }
        )
        motivos_revision.append("tax_year_no_interpretable")
        tax_year = None

    precepto = _normalizar_precepto(article if isinstance(article, str) else None)
    if article is not None and precepto is None:
        lagunas.append(
            {
                "desde": None,
                "hasta": None,
                "motivo": "precepto_no_interpretable",
                "detalle": f"«{article}» no se puede leer como cita a un precepto",
                "afecta_al_devengo": False,
                "review_required": True,
            }
        )
        motivos_revision.append("precepto_no_interpretable")

    redacciones = _redacciones(root, boe_id if isinstance(boe_id, str) else None)
    if not redacciones:
        detalle = (
            f"no hay entrada en {MANIFEST_REL.as_posix()} con boe_id {boe_id!r}"
            if boe_id
            else "la consulta no indica boe_id"
        )
        lagunas.append(
            {
                "desde": None,
                "hasta": None,
                "motivo": "norma_no_fijada",
                "detalle": detalle,
                "afecta_al_devengo": False,
                "review_required": True,
            }
        )
        motivos_revision.append("norma_no_fijada")

    for redaccion in redacciones:
        for aviso in _aviso_de_redaccion(redaccion):
            avisos.append({"source_id": redaccion.source_id, **aviso})

    fases: list[dict[str, Any]] = []
    versiones: list[dict[str, Any]] = []
    seleccion: dict[str, Any] = {
        "redaccion": None,
        "rol": "sin_redaccion",
        "cobertura": "sin_redaccion_vigente_fijada",
        "motivo": "sin redacciones fijadas",
    }
    efectos: list[dict[str, Any]] = []
    retroactividad: dict[str, Any] = {
        "clase": "sin_reformas_fechadas",
        "reformas": [],
        "evidencia": [],
        "review_required": False,
        "detalle": "no hay redacción seleccionada",
    }

    if precepto is not None and redacciones:
        calculo = _fases(redacciones, precepto)
        fases = calculo["fases"]
        for laguna in calculo["lagunas"]:
            lagunas.append({**laguna, "afecta_al_devengo": False})
        seleccion = _seleccionar(redacciones, precepto, tax_year, as_of)
        elegida = seleccion.get("redaccion")
        devengo_consulta = as_of or (f"{tax_year}-12-31" if tax_year is not None else None)
        fase_consulta = _fase_en(fases, devengo_consulta)
        if (
            elegida is not None
            and seleccion["cobertura"] == "vigencia_declarada"
            and devengo_consulta is not None
            and (fase_consulta is None or fase_consulta.get("rol") == "sin_redaccion")
        ):
            seleccion = {
                **seleccion,
                "rol": "sin_redaccion",
                "cobertura": "sin_redaccion_vigente_fijada",
                "motivo": (
                    f"no hay redacción fijada para {devengo_consulta}: la candidata más cercana es "
                    f"{elegida.source_id} ({elegida.efectiva})"
                ),
            }

        for redaccion in redacciones:
            registro = _precepto_en(redaccion, precepto)
            spec = _usefor_spec(redaccion, precepto)
            versiones.append(
                {
                    "source_id": redaccion.source_id,
                    "boe_id": redaccion.boe_id,
                    "tax_year": redaccion.tax_year,
                    "commit": redaccion.commit,
                    "local_path": redaccion.local_path,
                    "publicacion": redaccion.publication_date,
                    "vigencia_desde": redaccion.efectiva,
                    "snapshot_of": redaccion.snapshot_of,
                    "historical_of": redaccion.historical_of,
                    "use_for": spec,
                    "precepto": (
                        {
                            "presente": True,
                            "linea": registro["line"],
                            "sha256": registro["sha256"][:16],
                            "derogado": registro["derogado"],
                        }
                        if registro
                        else {"presente": False, "linea": None, "sha256": None, "derogado": False}
                    ),
                    "es_seleccionada": bool(
                        elegida is not None and redaccion.source_id == elegida.source_id
                    ),
                    "avisos": [aviso["motivo"] for aviso in _aviso_de_redaccion(redaccion)],
                }
            )
            if registro and registro.get("colisiones"):
                avisos.append(
                    {
                        "source_id": redaccion.source_id,
                        "motivo": "clave_de_precepto_compartida",
                        "detalle": (
                            f"el encabezado de la línea {registro['line']} comparte clave "
                            f"{precepto['key']} con las líneas {registro['colisiones']}"
                        ),
                    }
                )

        if precepto["key"] not in {k for r in redacciones for k in r.preceptos}:
            detalle = f"ninguna redacción fijada de {boe_id} contiene {precepto['label']}"
            lagunas.append(
                {
                    "desde": None,
                    "hasta": None,
                    "motivo": "precepto_no_indexado_en_ninguna_redaccion",
                    "detalle": detalle,
                    "afecta_al_devengo": True,
                    "review_required": True,
                }
            )
            motivos_revision.append("precepto_no_indexado_en_ninguna_redaccion")

        if elegida is not None:
            registro = _precepto_en(elegida, precepto) or {}
            if registro.get("derogado"):
                motivos_revision.append("precepto_derogado_en_la_redaccion_seleccionada")
                lagunas.append(
                    {
                        "desde": elegida.efectiva,
                        "hasta": None,
                        "motivo": "precepto_derogado",
                        "detalle": (
                            f"{precepto['label']} aparece «(Derogado)»/«(Suprimido)» en "
                            f"{elegida.source_id}"
                        ),
                        "afecta_al_devengo": True,
                        "review_required": True,
                    }
                )

            efectos = _efectos_declarados(elegida, precepto)
            clases = {
                item["retroactividad"] for item in efectos if item["cambio_de_redaccion"]
            }
            if not clases:
                clase_retro = "sin_reformas_fechadas"
            elif "retroactiva" in clases:
                clase_retro = "retroactiva"
            elif clases == {"indeterminada"}:
                clase_retro = "indeterminada"
            elif "indeterminada" in clases:
                clase_retro = "mixta"
            elif clases == {"diferida"}:
                clase_retro = "diferida"
            elif clases == {"inmediata"}:
                clase_retro = "inmediata"
            else:
                clase_retro = "mixta"
            revision_retro, retro_afectadas = _retroactividad_afecta_al_ejercicio(
                efectos, tax_year, as_of
            )
            retroactividad = {
                "clase": clase_retro,
                "reformas": efectos,
                "evidencia": [
                    f"{elegida.local_path}:{item['linea']} › nota «{item['texto'][:160]}»"
                    for item in efectos
                ],
                "review_required": revision_retro,
                "afecta_al_ejercicio": retro_afectadas,
                "detalle": (
                    "la clase compara la fecha de efectos escrita en la nota con la fecha que la "
                    "nota atribuye a la norma que la modifica; solo obliga a revisar si el tramo "
                    "[efectos, norma) toca el periodo consultado"
                ),
            }
            if revision_retro:
                motivos_revision.append("reforma_retroactiva_en_el_periodo_consultado")

            for item in efectos:
                if item["fecha"] is None and item["cambio_de_redaccion"]:
                    avisos.append(
                        {
                            "source_id": elegida.source_id,
                            "motivo": "nota_de_reforma_sin_fecha_de_efectos",
                            "detalle": f"línea {item['linea']}: «{item['texto'][:120]}»",
                        }
                    )

            devengo = as_of or (f"{tax_year}-12-31" if tax_year is not None else None)
            fase = _fase_en(fases, devengo)
            for laguna in lagunas:
                laguna["afecta_al_devengo"] = _en_intervalo(
                    laguna.get("desde"), laguna.get("hasta"), devengo
                )
            if seleccion["cobertura"] != "use_for_del_ejercicio":
                if devengo is not None and (fase is None or fase.get("rol") == "sin_redaccion"):
                    motivo = "devengo_en_periodo_sin_redaccion_fijada"
                    detalle = (
                        f"la fecha de consulta {devengo} cae en un tramo sin redacción fijada del "
                        f"precepto"
                    )
                    lagunas.append(
                        {
                            "desde": fase.get("desde") if fase else None,
                            "hasta": fase.get("hasta") if fase else None,
                            "motivo": motivo,
                            "detalle": detalle,
                            "afecta_al_devengo": True,
                            "review_required": True,
                        }
                    )
                    motivos_revision.append(motivo)
            elif fase is not None and fase.get("rol") == "sin_redaccion":
                lagunas.append(
                    {
                        "desde": fase.get("desde"),
                        "hasta": fase.get("hasta"),
                        "motivo": "periodo_del_ejercicio_sin_redaccion_fijada",
                        "detalle": (
                            f"el use_for declara la redacción del ejercicio, pero {devengo} cae en "
                            f"un tramo sin redacción fijada del precepto"
                        ),
                        "afecta_al_devengo": False,
                        "review_required": False,
                    }
                )

            if seleccion["rol"] == "reforma_futura":
                motivos_revision.append("solo_redaccion_posterior_a_la_fecha_de_consulta")
                lagunas.append(
                    {
                        "desde": None,
                        "hasta": elegida.efectiva,
                        "motivo": "sin_redaccion_vigente_fijada",
                        "detalle": seleccion["motivo"],
                        "afecta_al_devengo": True,
                        "review_required": True,
                    }
                )

            if elegida.declared_effective:
                evidence.append(
                    f"{MANIFEST_REL.as_posix()} › {elegida.source_id} › source_effective_date = "
                    f"{elegida.declared_effective}"
                )
            if elegida.publication_date:
                evidence.append(
                    f"{elegida.local_path} › frontmatter.publication_date = "
                    f"{elegida.publication_date}"
                )
            if elegida.entry_into_force:
                evidence.append(
                    f"{elegida.local_path} › frontmatter.entry_into_force = "
                    f"{elegida.entry_into_force}"
                )
            spec = _usefor_spec(elegida, precepto)
            if spec is not None:
                indice_spec = elegida.use_for.index(spec)
                evidence.append(
                    f"{MANIFEST_REL.as_posix()} › {elegida.source_id} › use_for[{indice_spec}] = "
                    f"«{spec}»"
                )
            else:
                evidence.append(
                    f"{MANIFEST_REL.as_posix()} › {elegida.source_id} › use_for: el precepto no figura"
                )
            if registro:
                titulo = str(registro.get("title") or "").strip()
                evidence.append(
                    f"{elegida.local_path}:{registro['line']} › encabezado «{precepto['label']}"
                    f"{(' ' + titulo) if titulo else ''}»"
                )
            if elegida.commit:
                evidence.append(
                    f"{MANIFEST_REL.as_posix()} › {elegida.source_id} › commit = {elegida.commit}"
                )
            if elegida.reason:
                evidence.append(
                    f"{MANIFEST_REL.as_posix()} › {elegida.source_id} › reason: «{elegida.reason}»"
                )
            for item in efectos:
                if item["fecha"] is not None:
                    evidence.append(
                        f"{elegida.local_path}:{item['linea']} › nota con efectos {item['fecha']}"
                    )
    elif precepto is None and redacciones:
        for redaccion in redacciones:
            evidence.append(
                f"{MANIFEST_REL.as_posix()} › {redaccion.source_id} › tax_year = "
                f"{redaccion.tax_year} (sin precepto que seleccionar)"
            )

    simulacion = _simular_reformas(
        reformas if isinstance(reformas, list) else [],
        seleccion=seleccion,
        tax_year=tax_year,
        as_of=as_of,
        knowledge_date=knowledge_date,
    )
    for item in simulacion:
        if item.get("review_required"):
            motivos_revision.append(f"reforma_{item.get('consecuencia')}")

    as_enacted = _as_enacted(seleccion)
    if requiere_as_enacted:
        motivos_revision.append("as_enacted_no_disponible")

    elegida = seleccion.get("redaccion")
    registro_elegido = _precepto_en(elegida, precepto) if (elegida is not None and precepto) else None
    hasta = None
    if elegida is not None:
        for fase in fases:
            if fase.get("source_id") == elegida.source_id:
                hasta = fase.get("hasta")
                if hasta is not None:
                    break
    payload = {
        "consulta": {
            "boe_id": boe_id,
            "article": article,
            "precepto": precepto,
            "tax_year": tax_year,
            "as_of": as_of,
            "knowledge_date": knowledge_date,
            "ejercicio": (
                {"desde": f"{tax_year}-01-01", "hasta": f"{tax_year}-12-31"}
                if tax_year is not None
                else None
            ),
            "etiqueta": payload_in.get("etiqueta"),
        },
        "norma": (
            {
                "boe_id": boe_id,
                "title": redacciones[0].title,
                "ccaa": redacciones[0].ccaa,
                "entradas": len(redacciones),
                "instantaneas": [r.source_id for r in redacciones if r.es_instantanea],
            }
            if redacciones
            else None
        ),
        "redaccion": (
            {
                "source_id": elegida.source_id,
                "local_path": elegida.local_path,
                "commit": elegida.commit,
                "tax_year_del_manifest": elegida.tax_year,
                "rol": seleccion["rol"],
                "cobertura": seleccion["cobertura"],
                "motivo": seleccion["motivo"],
                "publicacion": {
                    "fecha": elegida.publication_date,
                    "evidencia": (
                        "frontmatter.publication_date" if elegida.publication_date else "sin_dato"
                    ),
                    "journal": elegida.frontmatter.get("official_journal"),
                    "enactment_date": elegida.enactment_date,
                },
                "vigencia": {
                    "desde": elegida.efectiva,
                    "desde_evidencia": elegida.efectiva_evidencia,
                    "hasta": hasta,
                    "entry_into_force": elegida.entry_into_force,
                },
                "precepto_en_el_texto": (
                    {
                        "linea": registro_elegido["line"],
                        "fin": registro_elegido["end_line"],
                        "sha256": registro_elegido["sha256"],
                        "derogado": registro_elegido["derogado"],
                    }
                    if registro_elegido
                    else None
                ),
                "efectos": efectos,
                "motivo_declarado": elegida.reason,
            }
            if elegida is not None and precepto is not None
            else None
        ),
        "versiones": versiones,
        "fases": fases,
        "retroactividad": retroactividad,
        "simulacion": simulacion,
        "as_enacted": as_enacted,
        "lagunas": _unir_lagunas(lagunas),
        "avisos": avisos,
        "revision": {
            "requiere": bool(motivos_revision)
            or any(
                l.get("review_required") and l.get("afecta_al_devengo") for l in lagunas
            ),
            "motivos": sorted(set(motivos_revision)),
        },
    }

    validadas: list[str] = []
    for item in evidence:
        if item and item not in validadas:
            validadas.append(item)

    return {
        "payload": payload,
        "evidence": validadas,
        "review_required": payload["revision"]["requiere"],
        "source_commit": elegida.commit if elegida is not None else None,
    }


def run(root: Path, events: list[dict]) -> list[dict]:
    """Aplica cada consulta sobre `root` y devuelve los eventos resueltos (offline, sin escrituras)."""
    root = Path(root)
    salida: list[dict] = []
    for evento in events or []:
        if not isinstance(evento, dict):
            salida.append(
                {
                    "kind": KIND,
                    "boe_id": None,
                    "article": None,
                    "tax_year": None,
                    "source_commit": None,
                    "evidence": [],
                    "review_required": True,
                    "payload": {
                        "lagunas": [
                            {
                                "desde": None,
                                "hasta": None,
                                "motivo": "evento_ilegible",
                                "detalle": "el evento de entrada no es un objeto",
                                "review_required": True,
                            }
                        ],
                        "revision": {"requiere": True, "motivos": ["evento_ilegible"]},
                    },
                }
            )
            continue
        resuelto = resolve(root, evento)
        payload = resuelto["payload"]
        salida.append(
            {
                "kind": KIND,
                "boe_id": evento.get("boe_id"),
                "article": evento.get("article"),
                "tax_year": payload["consulta"]["tax_year"],
                "source_commit": resuelto["source_commit"],
                "evidence": resuelto["evidence"],
                "review_required": resuelto["review_required"],
                "payload": payload,
            }
        )
    return salida


# ------------------------------------------------------------------ casos


def casos() -> list[dict]:
    """Casos de referencia: IRPF 2012, IRPF 2026/pre2027 y Cataluña (libro sexto, art. 684-2)."""
    return [
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art. 68.1",
            "tax_year": 2012,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {
                "etiqueta": "irpf-2012-vivienda-habitual",
                "as_of": "2012-12-31",
                "knowledge_date": "2012-12-31",
            },
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art. 24",
            "tax_year": 2026,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {"etiqueta": "lirpf-2026-pre2027", "as_of": "2026-12-31"},
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art. 24",
            "tax_year": 2027,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {
                "etiqueta": "lirpf-2027-vigente",
                "reformas": [
                    {
                        "norma": "Real Decreto-ley 29/2026",
                        "publicacion": "2026-10-06",
                        "efectos_desde": "2027-01-01",
                        "preceptos": ["art. 24"],
                    }
                ],
                "knowledge_date": "2026-12-31",
            },
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art. 68.1",
            "tax_year": 2026,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {"etiqueta": "irpf-2026-sin-instantanea-explicita", "as_of": "2026-12-31"},
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2024-6951",
            "article": "art. 684-2",
            "tax_year": 2026,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {"etiqueta": "cataluna-2026-684-2", "as_of": "2026-12-31"},
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2024-6951",
            "article": "art. 684-2",
            "tax_year": 2027,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {"etiqueta": "cataluna-2027-derogado", "as_of": "2027-12-31"},
        },
    ]


def _cargar_eventos(texto: str) -> list[dict]:
    data = json.loads(texto)
    if isinstance(data, dict):
        if isinstance(data.get("events"), list):
            return data["events"]
        if "kind" in data or "boe_id" in data:
            return [data]
        raise ValueError("el JSON no es un evento ni una lista de eventos")
    if isinstance(data, list):
        return data
    raise ValueError("el JSON debe ser un objeto o una lista de objetos")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="LG19: selección de versiones históricas y simulación de reformas (offline)."
    )
    parser.add_argument(
        "--root", default=".", help="raíz del repo (por defecto, el directorio actual)"
    )
    grupo = parser.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--event", help="un evento JSON")
    grupo.add_argument("--events", help="fichero JSON con eventos, o ‘-’ para leer de stdin")
    grupo.add_argument(
        "--cases", action="store_true", help="casos de referencia (IRPF 2012, 2026/pre2027, Cataluña)"
    )
    parser.add_argument("--pretty", action="store_true", help="JSON indentado")
    parser.add_argument("--check", action="store_true", help="sale 1 si algún evento pide revisión")
    args = parser.parse_args(argv)

    if args.cases:
        eventos = casos()
    elif args.event:
        try:
            eventos = [_cargar_eventos(args.event)[0]]
        except (ValueError, json.JSONDecodeError) as exc:
            print(f"lg_temporal: {exc}", file=sys.stderr)
            return 2
    else:
        try:
            if args.events == "-":
                eventos = _cargar_eventos(sys.stdin.read())
            else:
                eventos = _cargar_eventos(Path(args.events).read_text(encoding="utf-8"))
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"lg_temporal: {exc}", file=sys.stderr)
            return 2

    salida = run(Path(args.root), eventos)
    documento = {
        "schema": SCHEMA,
        "kind": KIND,
        "events": salida,
        "summary": {
            "eventos": len(salida),
            "review_required": sum(1 for evento in salida if evento["review_required"]),
            "lagunas": sum(len(evento["payload"].get("lagunas") or []) for evento in salida),
        },
    }
    print(json.dumps(documento, ensure_ascii=False, indent=2 if args.pretty else None))
    if args.check and documento["summary"]["review_required"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
