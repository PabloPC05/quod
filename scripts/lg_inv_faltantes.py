#!/usr/bin/env python3
"""Unidades faltantes por ejercicio: el cruce de inventario, clasificación y scopes (INV19).

Qué hace
--------
Este módulo no lee leyes ni módulos: **cruza lo que dicen los otros tres módulos de la línea**
(`inventario`, `clasifica` y `scopes`) y devuelve el **backlog de unidades faltantes** de cada
ejercicio, priorizado y con evidencia. Para cada unidad del universo de una norma fijada (un
artículo `art-24`, una disposición `da-61`, y dentro de cada uno de ellos un apartado `3` y una
letra `a`) decide una sola cosa: si está cubierta por un `scope` implementado, si el repo la
excluye con motivo, o si **falta**.

Tres módulos, tres respuestas distintas y ninguna inventada
----------------------------------------------------------
| Entrada (`kind`) | Qué aporta | Qué **no** se le pide |
| :--- | :--- | :--- |
| `inv_inventario` | el **universo**: una unidad por evento, con su estado, su `cuenta` y sus `gaps` | no se deduce de aquí que algo esté formalizado: su estado se contrasta con `scopes` |
| `inv_clasifica` | las **etiquetas** de cada unidad (cálculo, definición, condición, excepción, trámite, remisión, revisión) | no se saca prioridad de una intuición: cada punto de la prioridad tiene su motivo |
| `inv_scopes` | la **implementación**: qué unidad tiene un `scope` con cuerpo, con `fichero:línea` | no se da por cubierto lo que solo se cita |

Se aceptan también los alias cortos `inventario`, `clasifica` y `scopes`.

El cruce es explícito en las dos direcciones:

1. Una unidad es **cubierta** si `scopes` la declara implementada (con su evidencia) **o** si
   `inventario` la da por `formalizado`. Si los dos no coinciden, la unidad se emite igualmente
   como cubierta por el lado que la cubre y el evento sube `review_required` con el motivo
   `desacuerdo_inventario_scopes`: un cruce que elige en silencio no es un cruce.
2. Una **promesa** no es una cobertura: un vínculo de `scopes` con el cuerpo sin declarar, sin
   reglas o inexistente deja la unidad como faltante (`scope_sin_cuerpo`) y la promesa se lista
   aparte.
3. Una **exclusión justificada** del inventario saca la unidad del denominador **solo si trae
   evidencia** y **nunca** tapa una cobertura: si el `scope` la implementa, la unidad está cubierta
   y la exclusión queda como nota del evento.
4. Las unidades que el inventario publica con `cuenta: false` (contenedores y redacciones
   sustituidas) **no cuentan** en el denominador: se listan en `no_cuentan` con su motivo.

Si un módulo de la línea no llega en `events`, el evento lo dice (`payload.fuentes`) y el cruce
degrada en vez de rellenar el hueco: sin inventario no hay universo y no se emite nada (no se
adivina el denominador); sin `scopes` la cobertura es solo la del inventario; sin `clasifica` no
hay ejes y la prioridad pierde esos puntos.

Unidades y `unit_path`
----------------------
La unidad es el par `(article, unit_path)`:

| `unit_path` | Unidad |
| :--- | :--- |
| `[]` | el precepto entero (`art-24`) |
| `["3"]` | el apartado 3 |
| `["3", "a"]` | la letra a) del apartado 3 |

Se normaliza desde `["3","a"]`, `"3.a"`, `"3.a)"`, `"3/a"` o un objeto `{"apartado": "3",
"letra": "a"}`. Un identificador que no se puede leer **no se interpreta**: la unidad va a
`no_interpretadas` del resumen y al evento de su precepto, y cuenta como duda, nunca como
cubierta.

Que una unidad no se emita no es un olvido: cada unidad del universo cae en **una** de las tres
categorías del denominador (cubierta, excluida, faltante) y el resumen las cuadra.

Prioridad (alta, media, baja)
-----------------------------
Determinista y con motivos; nunca aleatoria ni dependiente del orden de entrada. Se suman
componentes y el resultado se etiqueta con dos umbrales:

| Componente | Puntos |
| :--- | ---: |
| unidad `declarado_sin_formalizar` (se declaró, no se hizo) | +38 |
| unidad `cita_sin_formalizar` (solo aparece citada) | +32 |
| unidad `sin_citar` (nadie la ha mirado) | +25 |
| unidad sin estado en el inventario | +15 |
| eje más fuerte: `excepcion` 18, `transitoria` 14, `remision` 12, `procedimiento` 10, `definicion` 8, `ambiguedad` 6 | completo |
| segundo eje más fuerte | la mitad |
| tercer eje | la cuarta parte |
| cada unidad dependiente (máximo 3) | +5 |
| precepto sin ninguna unidad cubierta | +8 |
| precepto sin apartados declarados (unidad entera) | +8 |
| `scopes` no reclama la unidad (`unidad_sin_scope`) | +10 |
| el precepto está cubierto en bloque, pero no esta unidad | −10 |
| letra o subdivisión (profundidad ≥ 2) | −5 |

Los ejes llevan **peso decreciente** y no se suman enteros: casi todo párrafo del BOE remite a
otro y casi todos tienen una fórmula abierta, así que sumarlos convertiría en `alta` el corpus
entero y la prioridad dejaría de discriminar. Cada aporte queda en `priority_reasons`.

`alta` con 60 puntos o más, `media` con 35 o más, `baja` por debajo. En el corpus real de hoy
salen ~15 % `alta` (lo que ya toca el modelo y tiene complejidad), ~82 % `media` y el resto
`baja`. Las ambigüedades **no crean faltantes**: suben `review_required` y dejan su motivo, porque
decidir si una fórmula «en su caso» es modelable no es de este módulo.

Orden por dependencias
----------------------
`depends_on` usa la clave del registro (`NORMA#art-N`), que es la que acepta la cola de la línea.
Sale de las remisiones que declara `clasifica`: si el apartado 3 del art. 24 remite al art. 85 y
los dos faltan, el faltante del 24 depende del 85 y el 85 se ordena antes (`payload.order`).
Una remisión que no tiene faltante en esta tanda, o que no se puede atribuir a una norma fijada,
queda en `payload.remisiones` con su motivo: no se borra. Un ciclo de remisiones se rompe por
clave y sus miembros suben `review_required` con el motivo `ciclo_de_remisiones`.

Denominador por ejercicio
-------------------------
Cada evento lleva `payload.denominador.ejercicio` con la foto completa de su norma y ejercicio
(`unidades`, `cubiertas`, `excluidas`, `faltantes`, `denominador = unidades - excluidas` y
`ratio_cobertura`), y `payload.denominador.articulo` con la misma cuenta a nivel de precepto. El
resumen (`summary`/`denominador` en la CLI) lista la foto por `(source_id, tax_year)`. El
ejercicio es siempre el que declara `sources/MANIFEST.json`: una unidad no se fecha a ojo.

Contrato común de la línea Legalize
-----------------------------------
```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]
```
`run` es **puro y offline**: no escribe, no descarga y no ejecuta Catala; dos ejecuciones con la
misma entrada devuelven lo mismo byte a byte. Devuelve eventos con `kind` (`"inv_faltantes"`),
`boe_id`, `article`, `tax_year`, `source_commit`, `evidence`, `review_required` y `payload`. Los
datos que faltan van a `null`, y `evidence` nunca queda vacía: si no hay línea, la evidencia es el
fichero fijado y el evento lo marca para revisión.

CLI
---
```bash
python3 scripts/lg_inv_faltantes.py run         --root . --events inv19.json --pretty
python3 scripts/lg_inv_faltantes.py faltantes   --root . --events inv19.json
python3 scripts/lg_inv_faltantes.py denominador --root . --events inv19.json --pretty
python3 scripts/lg_inv_faltantes.py run --root . --events inv19.json --fail-on-alta
```

Códigos de salida: `0` correcto; `1` con `--fail-on-alta` si hay faltantes de prioridad alta, con
`--fail-on-review` si algún evento pide revisión, o con `--strict` si falta alguno de los tres
módulos de la línea; `2` error de uso o fichero de eventos ilegible.

Límites conocidos
-----------------
- **No mira el texto legal ni el código de `src/`**: si `inventario`, `clasifica` o `scopes` no
  llegan, no los sustituye. La cobertura que no está declarada no se supone.
- Un `scope` que cubre el precepto en bloque **no** cubre sus apartados: la unidad sigue siendo
  faltante, con menos prioridad y con `cobertura.articulo_cubierto: true`, porque el apartado no
  tiene cobertura propia.
- La prioridad es una regla de desempate editorial, no una medida de riesgo jurídico: sus motivos
  están en el evento para que el Planner pueda discutirlos.
- Solo se ordenan dependencias entre preceptos de la misma tanda; una remisión a un precepto ya
  cubierto no ordena nada y se queda como nota.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

SCHEMA = "quod.inv.faltantes/1"
EVENT_SCHEMA = "quod.inv.faltantes.unidad/1"
EVENT_KIND = "inv_faltantes"
MANIFEST_REL = Path("sources") / "MANIFEST.json"

# Los tres módulos de la línea que este módulo consume, con los nombres que se aceptan en `kind`.
KIND_INVENTARIO = ("inventario", "inventarios", "inv_inventario")
KIND_CLASIFICA = ("clasifica", "clasificacion", "inv_clasifica")
KIND_SCOPES = ("scopes", "scope", "cobertura", "inv_scopes")

# Estados de un precepto o de una unidad en el inventario.
ESTADO_FORMALIZADO = "formalizado"
ESTADO_PARCIAL = "formalizado_parcial"
ESTADO_DECLARADO = "declarado_sin_formalizar"
ESTADO_CITADO = "cita_sin_formalizar"
ESTADO_EXCLUIDO = "exclusion_justificada"
ESTADO_SIN_CITAR = "sin_citar"
ESTADO_PLANIFICADO = "planificado"
ESTADO_SIN_ESTADO = "sin_estado"

# Los estados que, en el inventario, ya son una cubierta.
ESTADOS_CUBIERTOS = (ESTADO_FORMALIZADO,)

# Destino de cada unidad del universo en el cruce.
DESTINO_CUBIERTA = "cubierta"
DESTINO_EXCLUIDA = "excluida"
DESTINO_FALTANTE = "faltante"

# Ejes de clasificación (mismos nombres que el resto de la línea).
GAP_EXCEPCION = "excepcion"
GAP_TRANSITORIA = "transitoria"
GAP_REMISION = "remision"
GAP_PROCEDIMIENTO = "procedimiento"
GAP_DEFINICION = "definicion"
GAP_AMBIGUEDAD = "ambiguedad"
GAP_EXCLUSION = "exclusion_justificada"

# Ejes de cobertura que publica el inventario de INV19 (`lg_backlog._EJE_POR_ESTADO`) y el estado
# del inventario de LG19 al que equivalen. El eje manda cuando viene; el estado es el respaldo.
EJE_A_ESTADO = {
    "completa": ESTADO_FORMALIZADO,
    "parcial": ESTADO_PARCIAL,
    "cita": ESTADO_CITADO,
    "exclusion": ESTADO_EXCLUIDO,
    "planificado": ESTADO_PLANIFICADO,
    "sin_evidencia": ESTADO_SIN_CITAR,
}

# Etiquetas de unidad de `lg_inv_clasifica` que tienen eje en el resto de la línea. `calculo` y
# `condicion` no discriminan (todo precepto computable las lleva) y no mueven la prioridad.
ETIQUETA_A_GAP = {
    "excepcion": GAP_EXCEPCION,
    "definicion": GAP_DEFINICION,
    "tramite": GAP_PROCEDIMIENTO,
    "remision": GAP_REMISION,
    "revision": GAP_AMBIGUEDAD,
}

# Estado del cuerpo de un `scope` en `lg_inv_scopes`: solo con reglas es una implementación; las
# demás son promesas, y una promesa no cubre una unidad.
CUERPO_IMPLEMENTADO = "implementado"

# Tipos de evento de los módulos consumidos (`payload.tipo`) y clases de sus huérfanos.
TIPO_HUERFANO = "huerfano"
TIPO_AMBIGUO = "ambiguo"
TIPO_ABSTENCION = "abstencion"
CLASE_UNIDAD_SIN_SCOPE = "unidad_sin_scope"

GAP_ORDER = (
    GAP_EXCEPCION,
    GAP_TRANSITORIA,
    GAP_REMISION,
    GAP_PROCEDIMIENTO,
    GAP_DEFINICION,
    GAP_AMBIGUEDAD,
    GAP_EXCLUSION,
)

# Puntos por eje y por estado (la tabla que documenta el módulo).
PUNTOS_ESTADO = {
    ESTADO_DECLARADO: 38,
    ESTADO_CITADO: 32,
    ESTADO_SIN_CITAR: 25,
    ESTADO_SIN_ESTADO: 15,
}

PUNTOS_GAP = {
    GAP_EXCEPCION: 18,
    GAP_TRANSITORIA: 14,
    GAP_REMISION: 12,
    GAP_PROCEDIMIENTO: 10,
    GAP_DEFINICION: 8,
    GAP_AMBIGUEDAD: 6,
}

PUNTOS_POR_DEPENDIENTE = 5
MAX_DEPENDIENTES_CONTADOS = 3
#: Peso de los ejes según su fuerza: manda el más fuerte, los dos siguientes puntúan menos.
PESO_EJES = (1.0, 0.5, 0.25)
PUNTOS_PRECEPTO_SIN_COBERTURA = 8
PUNTOS_PRECEPTO_ENTERO = 8
PUNTOS_SIN_SCOPE = 10
PENALIZACION_BLOQUE = 10
PENALIZACION_PROFUNDIDAD = 5

UMBRAL_ALTA = 60
UMBRAL_MEDIA = 35

PRIORIDAD_ALTA = "alta"
PRIORIDAD_MEDIA = "media"
PRIORIDAD_BAJA = "baja"

# Motivos de revisión.
MOTIVO_DESACUERDO = "desacuerdo_inventario_scopes"
MOTIVO_AMBIGUEDAD = "ambiguedad_declarada"
MOTIVO_CICLO = "ciclo_de_remisiones"
MOTIVO_SIN_EVIDENCIA = "sin_evidencia_de_linea"
MOTIVO_COMMIT = "commit_no_fijado"
MOTIVO_UNIDAD_ILEGIBLE = "unidad_no_interpretable"
MOTIVO_EXCLUSION_SIN_EVIDENCIA = "exclusion_sin_evidencia"
MOTIVO_SCOPE_SIN_CUERPO = "scope_sin_cuerpo"

KIND_RE = re.compile(r"^[a-z][a-z0-9_]*$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}(?:[0-9a-f]{24})?$")
ARTICLE_RE = re.compile(r"^(art|da|dt|dd|df)-([a-z0-9]+(?:-[a-z]+)?)$")
ARTICLE_BODY_RE = re.compile(r"^(?:\d{1,3}[a-z]{0,3}(?:-(?:bis|ter|quater))?|unica)$")
UNIT_SPLIT_RE = re.compile(r"[.\-/(),;:]+")
UNIT_PART_RE = re.compile(r"^(?:[0-9]{1,3}[a-z]{0,3}|[a-z]|[ivx]{1,4})$")

ARTICLE_KINDS = {
    "art": "art",
    "articulo": "art",
    "articulos": "art",
    "da": "da",
    "dt": "dt",
    "dd": "dd",
    "df": "df",
    "disposicion adicional": "da",
    "disposicion transitoria": "dt",
    "disposicion derogatoria": "dd",
    "disposicion final": "df",
}

ARTICLE_KIND_ORDER = {"art": 0, "da": 1, "dt": 2, "dd": 3, "df": 4}

GAP_ALIASES = {
    "excepcion": GAP_EXCEPCION,
    "excepciones": GAP_EXCEPCION,
    "exception": GAP_EXCEPCION,
    "salvedad": GAP_EXCEPCION,
    "salvo": GAP_EXCEPCION,
    "transitoria": GAP_TRANSITORIA,
    "transitorio": GAP_TRANSITORIA,
    "transicion": GAP_TRANSITORIA,
    "transitoriedad": GAP_TRANSITORIA,
    "remision": GAP_REMISION,
    "remisiones": GAP_REMISION,
    "referencia": GAP_REMISION,
    "cross_reference": GAP_REMISION,
    "remite": GAP_REMISION,
    "procedimiento": GAP_PROCEDIMIENTO,
    "procedimientos": GAP_PROCEDIMIENTO,
    "tramite": GAP_PROCEDIMIENTO,
    "tramitacion": GAP_PROCEDIMIENTO,
    "definicion": GAP_DEFINICION,
    "definiciones": GAP_DEFINICION,
    "definition": GAP_DEFINICION,
    "ambiguedad": GAP_AMBIGUEDAD,
    "ambiguedades": GAP_AMBIGUEDAD,
    "ambiguity": GAP_AMBIGUEDAD,
    "exclusion_justificada": GAP_EXCLUSION,
    "exclusion": GAP_EXCLUSION,
    "excluido": GAP_EXCLUSION,
    "no_computacional": GAP_EXCLUSION,
}

ESTADO_ALIASES = {
    "formalizado": ESTADO_FORMALIZADO,
    "formalizada": ESTADO_FORMALIZADO,
    "cubierta": ESTADO_FORMALIZADO,
    "cubierto": ESTADO_FORMALIZADO,
    "implementado": ESTADO_FORMALIZADO,
    "implementada": ESTADO_FORMALIZADO,
    "formalizado_parcial": ESTADO_PARCIAL,
    "parcial": ESTADO_PARCIAL,
    "declarado_sin_formalizar": ESTADO_DECLARADO,
    "declarado": ESTADO_DECLARADO,
    "declarada": ESTADO_DECLARADO,
    "cita_sin_formalizar": ESTADO_CITADO,
    "citado": ESTADO_CITADO,
    "citada": ESTADO_CITADO,
    "exclusion_justificada": ESTADO_EXCLUIDO,
    "excluida": ESTADO_EXCLUIDO,
    "excluido": ESTADO_EXCLUIDO,
    "sin_citar": ESTADO_SIN_CITAR,
    "sin_evidencia": ESTADO_SIN_CITAR,
    "ausente": ESTADO_SIN_CITAR,
    "planificado": ESTADO_PLANIFICADO,
    "sin_estado": ESTADO_SIN_ESTADO,
}


# --------------------------------------------------------------------------------------
# Utilidades de normalización
# --------------------------------------------------------------------------------------


def strip_accents(text: str) -> str:
    """Quita los acentos sin cambiar el orden de los términos."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def slug(text: str) -> str:
    """Término canónico: sin acentos, minúsculas y guiones bajos."""
    plain = strip_accents(text).strip().lower()
    plain = re.sub(r"[^a-z0-9]+", "_", plain)
    return plain.strip("_")


def normalise_kind(raw: Any) -> str:
    """Nombre del módulo emisor sin el prefijo `lg_` (`lg_inv_scopes` → `inv_scopes`)."""
    if not isinstance(raw, str):
        return ""
    text = raw.strip().lower()
    if text.startswith("lg_"):
        text = text[3:]
    return text if KIND_RE.fullmatch(text) else ""


def normalise_article(raw: Any) -> str:
    """`24`, `art. 24`, `art-24`, `DA 61.ª` → clave del registro (`art-24`, `da-61`).

    Un ordinal en palabras no se interpreta: se devuelve cadena vacía y la unidad se cuenta como
    no interpretable, en vez de arriesgar un número mal leído.
    """
    if not isinstance(raw, str):
        return ""
    text = raw.strip().lower().replace("ª", "").replace("º", "")
    text = strip_accents(text)
    text = re.sub(r"\s+", " ", text).strip(" .:")
    if not text:
        return ""
    direct = ARTICLE_RE.fullmatch(text)
    if direct:
        return f"{direct.group(1)}-{direct.group(2)}"
    match = re.match(
        r"^(art(?:iculo)?s?|da|dt|dd|df|disposicion\s+(?:adicional|transitoria|derogatoria|final))"
        r"\.?\s*(.*)$",
        text,
    )
    if match:
        kind = ARTICLE_KINDS.get(re.sub(r"\s+", " ", match.group(1)).rstrip("s"))
        body = match.group(2).strip(" .")
    else:
        kind = "art"
        body = text
    if not kind or not body:
        return ""
    body = re.sub(r"\s+", "-", body.strip(" ."))
    body = body.replace("º", "").replace("ª", "").strip(" .")
    if not body or not ARTICLE_BODY_RE.match(body):
        return ""
    return f"{kind}-{body}"


def normalise_unit_path(raw: Any) -> tuple[str, ...] | None:
    """Ruta de apartado/letra de una unidad: `()` es el precepto entero, `None` no se entiende.

    Acepta `["3", "a"]`, `"3.a"`, `"3.a)"`, `"3/a"` y el objeto `{"apartado": "3", "letra": "a"}`.
    Un elemento que no es un apartado ni una letra no se interpreta: devuelve `None` y el llamador
    lo cuenta como duda (`unidad_no_interpretable`), nunca como cubierta.
    """
    if raw is None:
        return None
    if isinstance(raw, Mapping):
        apartado = raw.get("apartado", raw.get("num", raw.get("parrafo")))
        letra = raw.get("letra", raw.get("subapartado", raw.get("letter")))
        parts: list[str] = []
        for item in (apartado, letra):
            if item is None or (isinstance(item, str) and not item.strip()):
                continue
            parts.append(item if isinstance(item, str) else str(item))
        return normalise_unit_path(parts)
    if isinstance(raw, str):
        text = strip_accents(raw).strip().lower()
        if not text or text in ("articulo", "art", "-", "todo", "entero"):
            return ()
        raw = [part for part in UNIT_SPLIT_RE.split(text) if part]
    if not isinstance(raw, (list, tuple)):
        return None
    parts = []
    for item in raw:
        if item is None:
            continue
        text = strip_accents(item if isinstance(item, str) else str(item))
        text = text.strip().lower().strip(" .),;:ºª")
        if not text:
            continue
        if not UNIT_PART_RE.match(text):
            return None
        parts.append(text)
    return tuple(parts)


def _es_ruta_simple(raw: Any) -> bool:
    """Si `raw` es **una** ruta de unidad (`["3", "a"]`) y no una lista de rutas."""
    if not isinstance(raw, (list, tuple)) or not raw:
        return False
    return all(not isinstance(item, (list, tuple, Mapping)) for item in raw)


def unit_path_label(article: str, unit_path: Sequence[str]) -> str:
    """Etiqueta legible de una unidad: `art. 24.3.a)`, `art. 24`."""
    kind, _, number = article.partition("-")
    prefix = {"art": "art.", "da": "DA", "dt": "DT", "dd": "DD", "df": "DF"}.get(kind, kind)
    label = f"{prefix} {number}"
    if not unit_path:
        return label
    label += "." + unit_path[0]
    if len(unit_path) > 1:
        label += "." + unit_path[1] + ")"
    return label


def article_sort_key(article: str) -> tuple[int, int, str]:
    """Orden estable de preceptos: artículos, disposiciones y dentro, número."""
    kind, _, number = article.partition("-")
    order = ARTICLE_KIND_ORDER.get(kind, 9)
    if number.isdigit():
        return (order, int(number), "")
    return (order, 0, number)


def unit_sort_key(unit_path: Sequence[str]) -> tuple[int, tuple[tuple[int, str], ...]]:
    """Orden estable de unidades: primero el precepto, después apartados y letras."""
    return (
        len(unit_path),
        tuple((int(part) if part.isdigit() else 0, part) for part in unit_path),
    )


def dep_key(source_id: str, article: str) -> str:
    """Clave de dependencia del registro: `LIRPF_35_2006#art-24`."""
    return f"{source_id}#{article}"


def unit_id(source_id: str, article: str, unit_path: Sequence[str]) -> str:
    """Id estable de la unidad: `INV19-LIRPF_35_2006-art-24-3-a`."""
    suffix = "-".join(unit_path) if unit_path else "todo"
    return f"INV19-{source_id}-{article}-{suffix}"


def _sorted_union(*items: Iterable[Any]) -> list[str]:
    """Unión ordenada de evidencias, sin repetir y sin cadenas vacías."""
    seen: dict[str, None] = {}
    for item in items:
        values = item if isinstance(item, (list, tuple, set)) else [item]
        for value in values:
            if isinstance(value, str) and value.strip():
                seen.setdefault(value.strip(), None)
    return sorted(seen)


def _as_list(raw: Any) -> list[Any]:
    if raw is None:
        return []
    if isinstance(raw, (list, tuple)):
        return list(raw)
    return [raw]


def _first(mapping: Mapping[str, Any], keys: Sequence[str]) -> Any:
    """Primer valor no nulo de `keys`, en el orden declarado. Nunca elige al azar."""
    if not isinstance(mapping, Mapping):
        return None
    for key in keys:
        if key in mapping and mapping[key] is not None:
            return mapping[key]
    return None


# --------------------------------------------------------------------------------------
# Manifest: la norma fijada de cada evento
# --------------------------------------------------------------------------------------


@dataclass
class Fuente:
    """Una entrada de `sources/MANIFEST.json`."""

    source_id: str
    boe_id: str
    tax_year: int | None
    commit: str
    local_path: str
    snapshot_of: str | None = None
    use_for: tuple[str, ...] = ()

    @property
    def es_instantanea(self) -> bool:
        return bool(self.snapshot_of)


def read_manifest(root: Path) -> dict[str, Any] | None:
    """`sources/MANIFEST.json`, o `None` si no existe o no es JSON."""
    path = root / MANIFEST_REL
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def manifest_sources(manifest: Mapping[str, Any] | None) -> dict[str, Fuente]:
    """Fuentes del `MANIFEST` indexadas por `id`."""
    sources: dict[str, Fuente] = {}
    if not manifest:
        return sources
    for raw in _as_list(manifest.get("norms")):
        if not isinstance(raw, Mapping):
            continue
        source_id = raw.get("id")
        boe_id = raw.get("boe_id")
        if not isinstance(source_id, str) or not source_id.strip():
            continue
        if not isinstance(boe_id, str) or not boe_id.strip():
            continue
        commit_raw = raw.get("commit")
        commit = commit_raw.strip().lower() if isinstance(commit_raw, str) else ""
        local_path = raw.get("local_path")
        snapshot_of = raw.get("snapshot_of")
        tax_year = raw.get("tax_year")
        sources[source_id.strip()] = Fuente(
            source_id=source_id.strip(),
            boe_id=boe_id.strip(),
            tax_year=tax_year if isinstance(tax_year, int) and not isinstance(tax_year, bool) else None,
            commit=commit,
            local_path=local_path.strip() if isinstance(local_path, str) else "",
            snapshot_of=snapshot_of.strip()
            if isinstance(snapshot_of, str) and snapshot_of.strip()
            else None,
            use_for=tuple(item for item in _as_list(raw.get("use_for")) if isinstance(item, str)),
        )
    return sources


def resolve_source(
    sources: Mapping[str, Fuente],
    *,
    source_id: str | None,
    boe_id: str | None,
    tax_year: int | None,
) -> Fuente | None:
    """Entrada del `MANIFEST` de un evento: por `source_id` si está, si no por `(boe_id, año)`.

    Una `source_id` que no está en el `MANIFEST` no se rellena con la norma «más parecida»: el
    evento queda sin fuente y no se emite, porque su commit no estaría fijado.
    """
    if source_id:
        return sources.get(source_id)
    candidates = [
        item
        for item in sources.values()
        if item.boe_id == boe_id and (tax_year is None or item.tax_year == tax_year)
    ]
    if not candidates:
        return None
    # La entrada base antes que sus instantáneas: la base es la que fija el ejercicio.
    candidates.sort(key=lambda item: (item.es_instantanea, item.source_id))
    return candidates[0]


# --------------------------------------------------------------------------------------
# Lectura de los tres módulos de la línea
# --------------------------------------------------------------------------------------


@dataclass
class UnidadInventario:
    """Una unidad tal y como la declara el módulo `inventario`.

    `cuenta` es la regla de no doble conteo del propio inventario: el contenedor de un precepto con
    apartados y las redacciones históricas se publican pero **no** cuentan, y no entran en el
    denominador. Un módulo que no declare `cuenta` cuenta: la ausencia del dato no resta.
    """

    unit_path: tuple[str, ...]
    estado: str
    evidencia: list[str] = field(default_factory=list)
    cuenta: bool = True
    motivo_no_cuenta: str | None = None
    gaps: list[str] = field(default_factory=list)
    exclusion: dict[str, Any] | None = None


@dataclass
class PreceptoInventario:
    """Un precepto del inventario, con su estado y sus unidades."""

    source_id: str | None
    boe_id: str | None
    tax_year: int | None
    commit: str | None
    article: str
    estado: str
    evidencia: list[str] = field(default_factory=list)
    exclusion: dict[str, Any] | None = None
    unidades: dict[tuple[str, ...], UnidadInventario] = field(default_factory=dict)
    ilegibles: list[str] = field(default_factory=list)


@dataclass
class Cobertura:
    """Una cobertura declarada por el módulo `scopes`.

    `implementado` separa las dos cosas que `lg_inv_scopes` publica por separado: un `scope` con
    cuerpo (cubre) y un `scope` que solo cita (una promesa, que no cubre).
    """

    unit_path: tuple[str, ...] | None
    scope: str | None
    modulo: str | None
    evidencia: list[str] = field(default_factory=list)
    implementado: bool = True
    cuerpo: str | None = None


@dataclass
class Clasificacion:
    """Los ejes y exclusiones que declara el módulo `clasifica` para una unidad."""

    unit_path: tuple[str, ...] | None
    gaps: list[str] = field(default_factory=list)
    remisiones: list[dict[str, Any]] = field(default_factory=list)
    exclusion: dict[str, Any] | None = None
    evidencia: list[str] = field(default_factory=list)
    etiquetas: list[str] = field(default_factory=list)


def _evidence_of(raw: Mapping[str, Any], *extra: Any) -> list[str]:
    """Evidencias de un evento: `evidence` del sobre y las de sus campos internos."""
    items: list[str] = []
    for value in _as_list(raw.get("evidence") if isinstance(raw, Mapping) else None):
        if isinstance(value, str) and value.strip():
            items.append(value.strip())
    for value in extra:
        for item in _as_list(value):
            if isinstance(item, str) and item.strip():
                items.append(item.strip())
            elif isinstance(item, Mapping):
                items.extend(_evidence_of(item))
    return _sorted_union(items)


def _estado(raw: Any) -> str | None:
    """Estado canónico de un inventario, o `None` si no lo declara o no se entiende."""
    if not isinstance(raw, str) or not raw.strip():
        return None
    return ESTADO_ALIASES.get(slug(raw))


def _gaps_of(raw: Any) -> list[str]:
    """Ejes de clasificación, aceptando cadenas, listas y objetos `{"gap": …}`."""
    found: dict[str, None] = {}
    for item in _as_list(raw):
        if isinstance(item, str):
            gap = GAP_ALIASES.get(slug(item))
            if gap:
                found.setdefault(gap, None)
        elif isinstance(item, Mapping):
            for key in ("gap", "eje", "tipo", "kind", "name", "nombre"):
                value = item.get(key)
                if isinstance(value, str):
                    gap = GAP_ALIASES.get(slug(value))
                    if gap:
                        found.setdefault(gap, None)
                        break
    return [gap for gap in GAP_ORDER if gap in found]


def _exclusion_of(raw: Any, *, evidencia: Sequence[str]) -> dict[str, Any] | None:
    """Exclusión justificada de una unidad o precepto, con su motivo y su evidencia.

    Una exclusión **sin evidencia** no se acepta como exclusión: se devuelve con
    `con_evidencia: False` para que el llamador la cuente como duda y la unidad siga en el
    denominador. Una exclusión nunca tapa una cobertura (eso lo decide el cruce).
    """
    if raw is None or raw is False:
        return None
    motivo: str | None = None
    propias: list[str] = []
    if isinstance(raw, str):
        motivo = raw.strip() or None
    elif isinstance(raw, Mapping):
        for key in ("motivo", "reason", "justificacion", "explicacion", "nota", "texto"):
            value = raw.get(key)
            if isinstance(value, str) and value.strip():
                motivo = value.strip()
                break
        propias = _evidence_of(raw)
        for key in ("evidencia", "evidence", "source", "fuente"):
            for item in _as_list(raw.get(key)):
                if isinstance(item, str) and item.strip():
                    propias.append(item.strip())
    else:
        return None
    evidencia_total = _sorted_union(propias, list(evidencia))
    return {
        "motivo": motivo,
        "evidencia": evidencia_total,
        "con_evidencia": bool(evidencia_total),
    }


def _estado_de_inventario(*fuentes: Mapping[str, Any]) -> str:
    """Estado de una unidad del inventario: el eje manda, después el estado de LG19.

    `lg_inv_inventario` publica el eje (`completa`, `parcial`, `cita`, `exclusion`, `planificado`,
    `sin_evidencia`) en `payload.datos.eje` y el estado de LG19 en
    `payload.datos.estado_inventario`; un módulo que solo declare estado también vale.
    """
    for bloque in fuentes:
        if not isinstance(bloque, Mapping):
            continue
        eje = _first(bloque, ("eje",))
        if isinstance(eje, str):
            estado = EJE_A_ESTADO.get(slug(eje))
            if estado:
                return estado
        estado = _estado(_first(bloque, ("estado", "status", "estado_inventario", "situacion")))
        if estado:
            return estado
    return ESTADO_SIN_ESTADO


def _unidad_de_evento(payload: Mapping[str, Any], evidencia: Sequence[str]) -> UnidadInventario | None:
    """La unidad que declara un evento del inventario: una sola, con `unit_path` en el `payload`."""
    datos = payload.get("datos") if isinstance(payload.get("datos"), Mapping) else {}
    path_raw = _first(payload, ("unit_path", "unidad_id", "ruta"))
    path = normalise_unit_path(path_raw if path_raw is not None else [])
    if path is None:
        return None
    cuenta = payload.get("cuenta")
    motivo_no_cuenta = payload.get("motivo_no_cuenta")
    excluido_por = _as_list(_first(datos, ("excluido_por", "excluded_by")))
    exclusion = _exclusion_of(
        {"motivo": datos.get("estado_inventario"), "evidencia": excluido_por}
        if excluido_por
        else None,
        evidencia=list(evidencia),
    )
    return UnidadInventario(
        unit_path=path,
        estado=_estado_de_inventario(datos, payload),
        evidencia=_evidence_of(payload, datos, excluido_por),
        cuenta=cuenta is not False,
        motivo_no_cuenta=motivo_no_cuenta if isinstance(motivo_no_cuenta, str) else None,
        gaps=_gaps_of(datos.get("gaps")),
        exclusion=exclusion,
    )


def _unidades_of(raw: Any, *, evidencia: Sequence[str]) -> tuple[list[UnidadInventario], list[str]]:
    """Unidades que declara un precepto del inventario, y las que no se entienden."""
    unidades: list[UnidadInventario] = []
    ilegibles: list[str] = []
    for item in _as_list(raw):
        if isinstance(item, Mapping):
            path_raw = _first(
                item, ("unit_path", "ruta", "path", "unit", "unidad", "id", "apartado_letra")
            )
            if path_raw is None and ("apartado" in item or "letra" in item):
                path_raw = item
            if path_raw is None:
                path_raw = []  # sin identificador, la unidad es el precepto entero
            path = normalise_unit_path(path_raw)
            datos = item.get("datos") if isinstance(item.get("datos"), Mapping) else {}
            estado = _estado_de_inventario(datos, item)
            unidad_evidencia = _evidence_of(
                item, item.get("formalized_in"), item.get("excluido_por"), list(evidencia)
            )
            excluido_por = _as_list(_first(datos, ("excluido_por", "excluded_by")))
            cuenta = item.get("cuenta")
            motivo_no_cuenta = item.get("motivo_no_cuenta")
            exclusion = _exclusion_of(
                {"motivo": datos.get("estado_inventario"), "evidencia": excluido_por}
                if excluido_por
                else None,
                evidencia=unidad_evidencia,
            )
        else:
            path = normalise_unit_path(item)
            estado = ESTADO_SIN_ESTADO
            unidad_evidencia = list(evidencia)
            cuenta = None
            motivo_no_cuenta = None
            exclusion = None
        if path is None:
            ilegibles.append(str(item))
            continue
        unidades.append(
            UnidadInventario(
                unit_path=path,
                estado=estado,
                evidencia=unidad_evidencia,
                cuenta=cuenta is not False,
                motivo_no_cuenta=motivo_no_cuenta if isinstance(motivo_no_cuenta, str) else None,
                gaps=_gaps_of(_first(datos, ("gaps",)) if isinstance(item, Mapping) else None),
                exclusion=exclusion,
            )
        )
    return unidades, ilegibles


def _read_inventario(raw: Mapping[str, Any]) -> tuple[PreceptoInventario | None, str | None]:
    """Normaliza un evento del módulo `inventario`.

    Se aceptan las dos formas del contrato: un evento por precepto con la lista de sus `unidades`
    (la que usa el cruce en las pruebas) y un evento por unidad (la que publica
    `lg_inv_inventario`, con `unit_path`, `nivel`, `cuenta` y `datos` en el `payload`).
    """
    payload = raw.get("payload") if isinstance(raw.get("payload"), Mapping) else {}
    datos = payload.get("datos") if isinstance(payload.get("datos"), Mapping) else {}
    precepto_block = payload.get("precepto") if isinstance(payload.get("precepto"), Mapping) else {}
    article = normalise_article(
        _first(raw, ("article",)) or _first(precepto_block, ("id", "article", "articulo"))
    )
    if not article:
        return None, f"articulo_no_interpretable: `{raw.get('article')!r}`"
    unidades_raw = _first(payload, ("unidades", "units", "apartados")) or _first(
        precepto_block, ("unidades", "units", "apartados")
    )
    evidencia = _evidence_of(raw, precepto_block, unidades_raw, datos)
    estado = _estado_de_inventario(datos, payload, precepto_block)
    exclusion_raw = (
        _first(payload, ("exclusion", "exclusion_justificada"))
        or _first(precepto_block, ("exclusion", "exclusion_justificada"))
        or (
            {"motivo": datos.get("estado_inventario"), "evidencia": _as_list(datos.get("excluido_por"))}
            if _as_list(datos.get("excluido_por"))
            else None
        )
    )
    if unidades_raw is None:
        unidad = _unidad_de_evento(payload, evidencia)
        if unidad is None:
            return None, f"{article}: unidad_no_interpretable `{payload.get('unit_path')!r}`"
        unidades, ilegibles = [unidad], []
    else:
        unidades, ilegibles = _unidades_of(unidades_raw, evidencia=evidencia)
    source_id = _first(payload, ("source_id",))
    version = payload.get("version") if isinstance(payload.get("version"), Mapping) else {}
    commit = raw.get("source_commit")
    if not isinstance(commit, str):
        commit = version.get("commit")
    tax_year = raw.get("tax_year")
    if not isinstance(tax_year, int) or isinstance(tax_year, bool):
        tax_year = version.get("tax_year")
    return (
        PreceptoInventario(
            source_id=source_id if isinstance(source_id, str) and source_id.strip() else None,
            boe_id=raw.get("boe_id") if isinstance(raw.get("boe_id"), str) else None,
            tax_year=tax_year if isinstance(tax_year, int) and not isinstance(tax_year, bool) else None,
            commit=commit.strip().lower() if isinstance(commit, str) else None,
            article=article,
            estado=estado,
            evidencia=evidencia,
            exclusion=_exclusion_of(exclusion_raw, evidencia=evidencia),
            unidades={unidad.unit_path: unidad for unidad in unidades},
            ilegibles=ilegibles,
        ),
        None,
    )


def _gaps_de_etiquetas(raw: Any) -> tuple[list[str], list[str]]:
    """Ejes y etiquetas de `lg_inv_clasifica`: `etiquetas` son las suyas, `gaps` el resto de la línea.

    Devuelve `(gaps, etiquetas)`. `calculo` y `condicion` se conservan como etiquetas pero no como
    ejes: no discriminan y no deben mover la prioridad.
    """
    etiquetas = [slug(item) for item in _as_list(raw) if isinstance(item, str) and item.strip()]
    gaps: dict[str, None] = {}
    for etiqueta in etiquetas:
        gap = ETIQUETA_A_GAP.get(etiqueta)
        if gap:
            gaps.setdefault(gap, None)
    return [gap for gap in GAP_ORDER if gap in gaps], etiquetas


def _read_clasificacion(raw: Mapping[str, Any]) -> tuple[Clasificacion | None, str | None]:
    """Normaliza un evento del módulo `clasifica`."""
    payload = raw.get("payload") if isinstance(raw.get("payload"), Mapping) else {}
    tipo = slug(str(payload.get("tipo"))) if isinstance(payload.get("tipo"), str) else ""
    if tipo == TIPO_ABSTENCION:
        # La abstención no clasifica una unidad: se cuenta, no se interpreta como «sin ejes».
        return None, f"abstencion: {payload.get('motivo') or 'sin motivo'}"
    article = normalise_article(
        _first(raw, ("article",)) or _first(payload, ("article", "precepto"))
    )
    if not article:
        return None, f"articulo_no_interpretable: `{raw.get('article')!r}`"
    etiquetas_raw = _first(payload, ("etiquetas", "gaps", "ejes", "clasificacion", "classification"))
    gaps_de_etiquetas, etiquetas = _gaps_de_etiquetas(etiquetas_raw)
    # Se aceptan las etiquetas de `lg_inv_clasifica` (`revision`, `tramite`…) y los ejes del resto
    # de la línea (`ambiguedad`, `procedimiento`…): la unión, sin duplicar, en el orden canónico.
    gaps = _gaps_of(list(gaps_de_etiquetas) + etiquetas)
    unit_raw = _first(payload, ("unit_path", "ruta", "unidad", "apartado"))
    # Sin `unit_path`, la clasificación habla del precepto entero (y se aplica a todas sus
    # unidades); un valor presente que no se entiende sí es una duda y rechaza el evento.
    unit_path = normalise_unit_path(unit_raw if unit_raw is not None else [])
    if unit_path is None:
        return None, f"{article}: unidad_no_interpretable `{unit_raw!r}`"
    remisiones = [
        _normalise_remision(item)
        for item in _as_list(_first(payload, ("remisiones", "remissions", "referencias")))
    ]
    exclusion_raw = _first(payload, ("exclusion", "exclusion_justificada", "exclusiones"))
    return (
        Clasificacion(
            unit_path=unit_path,
            gaps=gaps,
            remisiones=remisiones,
            exclusion=_exclusion_of(exclusion_raw, evidencia=_evidence_of(raw, payload)),
            evidencia=_evidence_of(raw, payload),
            etiquetas=etiquetas,
        ),
        None,
    )


def _normalise_remision(raw: Any) -> dict[str, Any]:
    """Remisión de `clasifica` a otro precepto (y apartado), con lo que falte en `null`."""
    if isinstance(raw, Mapping):
        article_raw = _first(raw, ("article", "articulo", "precepto", "id", "target"))
        unit_raw = _first(raw, ("unit_path", "apartado", "unidad"))
        source_id = _first(raw, ("source_id", "norm_id", "norma", "fuente"))
        boe_id = _first(raw, ("boe_id",))
        unit_path = normalise_unit_path(unit_raw) if unit_raw is not None else ()
    else:
        article_raw = raw
        unit_path = ()
        source_id = None
        boe_id = None
    return {
        "source_id": source_id if isinstance(source_id, str) and source_id.strip() else None,
        "boe_id": boe_id if isinstance(boe_id, str) and boe_id.strip() else None,
        "article": normalise_article(article_raw) or None,
        "unit_path": list(unit_path or ()),
        "literal": article_raw if isinstance(article_raw, str) else None,
    }


def _read_scope(raw: Mapping[str, Any]) -> tuple[str, list[Cobertura], str | None]:
    """Normaliza un evento del módulo `scopes`: su precepto y todas sus coberturas.

    Solo un `vinculo` con el cuerpo `implementado` cubre: los demás tipos del cruce (`huerfano`,
    `ambiguo`, `medicion`, `resumen`) y un vínculo con el cuerpo sin reglas o sin declarar son
    promesas. Una promesa entra como cobertura **no implementada**, con su evidencia, y no cubre.
    """
    payload = raw.get("payload") if isinstance(raw.get("payload"), Mapping) else {}
    tipo = slug(str(payload.get("tipo"))) if isinstance(payload.get("tipo"), str) else ""
    article = normalise_article(
        _first(raw, ("article",)) or _first(payload, ("article", "precepto"))
    )
    if tipo in (TIPO_HUERFANO, TIPO_AMBIGUO) or tipo in ("medicion", "resumen"):
        # No son coberturas: se cuentan aparte y se leen por su `clase` (p. ej. `unidad_sin_scope`).
        return article, [], f"tipo_sin_cobertura: {tipo or 'sin_tipo'}"
    if not article:
        return "", [], f"articulo_no_interpretable: `{raw.get('article')!r}`"
    implementacion = (
        payload.get("implementacion") if isinstance(payload.get("implementacion"), Mapping) else {}
    )
    cuerpo = implementacion.get("cuerpo")
    cuerpo = slug(str(cuerpo)) if isinstance(cuerpo, str) and cuerpo.strip() else None
    implementado = cuerpo is None or cuerpo == CUERPO_IMPLEMENTADO
    path_raw = _first(payload, ("unit_path", "ruta", "unidad", "apartado", "unidades"))
    if path_raw is not None and _es_ruta_simple(path_raw):
        items = [path_raw]  # `["3", "a"]` es **una** unidad, no dos
    elif path_raw is None or path_raw == []:
        items = [[]]
    elif isinstance(path_raw, (list, tuple)):
        items = list(path_raw)  # `[["3"], ["3", "a"]]` son varias unidades
    else:
        items = [path_raw]
    coberturas: list[Cobertura] = []
    for item in items:
        unit_path = normalise_unit_path(item)
        if unit_path is None:
            return article, [], f"{article}: unidad_no_interpretable `{item!r}`"
        coberturas.append(
            Cobertura(
                unit_path=unit_path,
                scope=_first(payload, ("scope", "nombre")),
                modulo=_first(payload, ("module", "modulo", "fichero", "file", "path")),
                evidencia=_evidence_of(raw, payload),
                implementado=implementado,
                cuerpo=cuerpo,
            )
        )
    return article, coberturas, None


def _bucket_key(raw: Mapping[str, Any], article: str) -> tuple[str, str, str]:
    """Clave de agrupación `(source_id, boe_id, article)` de un evento de entrada."""
    payload = raw.get("payload") if isinstance(raw.get("payload"), Mapping) else {}
    source_id = _first(payload, ("source_id",))
    boe_id = raw.get("boe_id")
    return (
        source_id.strip() if isinstance(source_id, str) else "",
        boe_id.strip() if isinstance(boe_id, str) else "",
        article,
    )


def ingest(events: Sequence[Mapping[str, Any]] | None) -> dict[str, Any]:
    """Clasifica los eventos de entrada por módulo, sin inventar los que no llegan.

    Un evento con `kind` de la línea pero ilegible se cuenta en `problemas` y no se usa: el cruce
    no completa a mano lo que el otro módulo no ha sabido decir. Un `kind` que no es de la línea
    se cuenta en `otros` y no se interpreta.
    """
    buckets: dict[str, Any] = {
        "inventario": {"presente": False, "eventos": 0, "preceptos": {}, "problemas": []},
        "clasifica": {
            "presente": False,
            "eventos": 0,
            "clasificaciones": {},
            "problemas": [],
            "abstenciones": 0,
            "tipos": {},
        },
        "scopes": {
            "presente": False,
            "eventos": 0,
            "coberturas": {},
            "problemas": [],
            "tipos": {},
            "sin_scope": set(),
        },
        "otros": {"eventos": 0, "kinds": []},
    }
    kinds_otros: dict[str, int] = {}
    for raw in events or []:
        if not isinstance(raw, Mapping):
            continue
        kind = normalise_kind(raw.get("kind"))
        payload = raw.get("payload") if isinstance(raw.get("payload"), Mapping) else {}
        tipo = slug(str(payload.get("tipo"))) if isinstance(payload.get("tipo"), str) else ""
        if kind in KIND_INVENTARIO:
            bucket = buckets["inventario"]
            bucket["presente"] = True
            bucket["eventos"] += 1
            precepto, problema = _read_inventario(raw)
            if problema or precepto is None:
                bucket["problemas"].append(problema or "evento_sin_precepto")
                continue
            clave = (precepto.source_id or "", precepto.boe_id or "", precepto.article)
            bucket["preceptos"].setdefault(clave, []).append(precepto)
        elif kind in KIND_SCOPES:
            bucket = buckets["scopes"]
            bucket["presente"] = True
            bucket["eventos"] += 1
            bucket["tipos"][tipo or "sin_tipo"] = bucket["tipos"].get(tipo or "sin_tipo", 0) + 1
            clase = slug(str(payload.get("clase"))) if isinstance(payload.get("clase"), str) else ""
            article = normalise_article(
                _first(raw, ("article",)) or _first(payload, ("article", "precepto"))
            )
            if clase == CLASE_UNIDAD_SIN_SCOPE and article:
                # El propio `scopes` declara que ningún scope reclama la unidad: es una pista de
                # prioridad, no una cobertura ni un problema.
                bucket["sin_scope"].add(_bucket_key(raw, article))
                continue
            article, coberturas, problema = _read_scope(raw)
            if problema or not article:
                if problema and not problema.startswith("tipo_sin_cobertura"):
                    bucket["problemas"].append(problema)
                continue
            bucket["coberturas"].setdefault(_bucket_key(raw, article), []).extend(coberturas)
        elif kind in KIND_CLASIFICA:
            bucket = buckets["clasifica"]
            bucket["presente"] = True
            bucket["eventos"] += 1
            bucket["tipos"][tipo or "sin_tipo"] = bucket["tipos"].get(tipo or "sin_tipo", 0) + 1
            if tipo == TIPO_ABSTENCION:
                # Abstención: la fuente o el precepto no se pudo clasificar. Ni unidad ni ejes.
                bucket["abstenciones"] += 1
                continue
            clasificacion, problema = _read_clasificacion(raw)
            if problema or clasificacion is None:
                bucket["problemas"].append(problema or "evento_sin_clasificacion")
                continue
            article = normalise_article(
                _first(raw, ("article",)) or _first(payload, ("article", "precepto"))
            )
            bucket["clasificaciones"].setdefault(_bucket_key(raw, article), []).append(clasificacion)
        else:
            buckets["otros"]["eventos"] += 1
            nombre = kind or "sin_kind"
            kinds_otros[nombre] = kinds_otros.get(nombre, 0) + 1
    buckets["otros"]["kinds"] = [
        {"kind": nombre, "eventos": total} for nombre, total in sorted(kinds_otros.items())
    ]
    return buckets


# --------------------------------------------------------------------------------------
# Cruce: universo, cobertura, exclusión y faltantes
# --------------------------------------------------------------------------------------


@dataclass
class UnidadCruce:
    """Una unidad del universo ya cruzada."""

    fuente: Fuente
    article: str
    unit_path: tuple[str, ...]
    estado: str
    destino: str
    evidencia: list[str] = field(default_factory=list)
    cobertura: list[Cobertura] = field(default_factory=list)
    articulo_cubierto: bool = False
    gaps: list[str] = field(default_factory=list)
    remisiones: list[dict[str, Any]] = field(default_factory=list)
    exclusion: dict[str, Any] | None = None
    motivos: list[str] = field(default_factory=list)
    sin_scope: bool = False

    @property
    def id(self) -> str:
        return unit_id(self.fuente.source_id, self.article, self.unit_path)

    @property
    def key(self) -> str:
        return dep_key(self.fuente.source_id, self.article)


def _estado_efectivo(precepto: PreceptoInventario, unidad: UnidadInventario | None) -> str:
    """Estado de una unidad: el suyo y, si no lo declara, el de su precepto."""
    if unidad is not None and unidad.estado != ESTADO_SIN_ESTADO:
        return unidad.estado
    return precepto.estado


def _precepto_cubierto(coberturas: Sequence[Cobertura]) -> bool:
    """Si alguna cobertura declara el precepto entero (`unit_path == ()`)."""
    return any(item.unit_path == () for item in coberturas)


def build_units(entradas: Mapping[str, Any], sources: Mapping[str, Fuente]) -> dict[str, Any]:
    """Construye el universo cruzado por `(source_id, article)` y sus contadores."""
    inventario = entradas["inventario"]
    scopes = entradas["scopes"]
    clasifica = entradas["clasifica"]
    preceptos: dict[tuple[str, str], list[UnidadCruce]] = {}
    sin_fuente: list[dict[str, Any]] = []
    no_interpretadas: list[dict[str, Any]] = []
    desacuerdos: list[dict[str, Any]] = []
    no_cuentan: list[dict[str, Any]] = []
    promesas: list[dict[str, Any]] = []

    for _clave, bloques in sorted(inventario["preceptos"].items(), key=lambda item: str(item[0])):
        for precepto in bloques:
            fuente = resolve_source(
                sources,
                source_id=precepto.source_id,
                boe_id=precepto.boe_id,
                tax_year=precepto.tax_year,
            )
            if fuente is None:
                sin_fuente.append(
                    {
                        "source_id": precepto.source_id,
                        "boe_id": precepto.boe_id,
                        "tax_year": precepto.tax_year,
                        "article": precepto.article,
                        "motivo": "fuente_no_fijada",
                    }
                )
                continue
            for ilegible in precepto.ilegibles:
                no_interpretadas.append(
                    {
                        "source_id": fuente.source_id,
                        "article": precepto.article,
                        "valor": ilegible,
                        "motivo": MOTIVO_UNIDAD_ILEGIBLE,
                    }
                )
            claves = (
                (fuente.source_id, fuente.boe_id, precepto.article),
                ("", fuente.boe_id, precepto.article),
            )
            coberturas: list[Cobertura] = []
            clasificaciones: list[Clasificacion] = []
            for clave in claves:
                coberturas = coberturas or list(scopes["coberturas"].get(clave) or [])
                clasificaciones = clasificaciones or list(
                    clasifica["clasificaciones"].get(clave) or []
                )
            rutas = sorted(precepto.unidades, key=unit_sort_key) or [()]
            implementadas = [item for item in coberturas if item.implementado]
            cubierto_en_bloque = _precepto_cubierto(implementadas)
            sin_scope = _bucket_key({"payload": {"source_id": fuente.source_id},
                                     "boe_id": fuente.boe_id}, precepto.article) in scopes["sin_scope"]
            unidades: list[UnidadCruce] = []
            for unit_path in rutas:
                unidad_inventario = precepto.unidades.get(unit_path)
                estado = _estado_efectivo(precepto, unidad_inventario)
                if unidad_inventario is not None and not unidad_inventario.cuenta:
                    # Doble conteo: el contenedor de un precepto con apartados y las redacciones
                    # históricas no son unidades del denominador. Se dice, no se descarta en silencio.
                    no_cuentan.append(
                        {
                            "id": unit_id(fuente.source_id, precepto.article, unit_path),
                            "source_id": fuente.source_id,
                            "article": precepto.article,
                            "unit_path": list(unit_path),
                            "motivo": unidad_inventario.motivo_no_cuenta or "no_cuenta",
                        }
                    )
                    continue
                propias = [item for item in coberturas if item.unit_path == unit_path]
                cubren = [item for item in propias if item.implementado]
                for promesa in propias:
                    if not promesa.implementado:
                        promesas.append(
                            {
                                "id": unit_id(fuente.source_id, precepto.article, unit_path),
                                "source_id": fuente.source_id,
                                "article": precepto.article,
                                "unit_path": list(unit_path),
                                "scope": promesa.scope,
                                "cuerpo": promesa.cuerpo,
                                "evidence": list(promesa.evidencia),
                            }
                        )
                aplicables = [
                    item
                    for item in clasificaciones
                    if item.unit_path == unit_path or item.unit_path is None or item.unit_path == ()
                ]
                gaps = _gaps_of(
                    [gap for item in aplicables for gap in item.gaps]
                    + (unidad_inventario.gaps if unidad_inventario else [])
                )
                remisiones = [remision for item in aplicables for remision in item.remisiones]
                exclusion = next((item.exclusion for item in aplicables if item.exclusion), None)
                if exclusion is None and unidad_inventario is not None:
                    exclusion = unidad_inventario.exclusion
                if exclusion is None:
                    exclusion = precepto.exclusion
                evidencia = _sorted_union(
                    precepto.evidencia,
                    unidad_inventario.evidencia if unidad_inventario else [],
                    [item.evidencia for item in propias],
                    [item.evidencia for item in aplicables],
                    exclusion["evidencia"] if exclusion else [],
                )
                motivos: list[str] = []
                cubierta_por_scopes = bool(cubren)
                cubierta_por_inventario = estado in ESTADOS_CUBIERTOS
                if cubierta_por_scopes and not cubierta_por_inventario:
                    motivos.append(MOTIVO_DESACUERDO)
                    desacuerdos.append(
                        {
                            "id": unit_id(fuente.source_id, precepto.article, unit_path),
                            "source_id": fuente.source_id,
                            "article": precepto.article,
                            "unit_path": list(unit_path),
                            "motivo": MOTIVO_DESACUERDO,
                            "inventario": estado,
                            "scopes": [
                                {"scope": item.scope, "evidence": list(item.evidencia)}
                                for item in cubren
                            ],
                        }
                    )
                if cubierta_por_scopes or cubierta_por_inventario:
                    destino = DESTINO_CUBIERTA
                elif exclusion and exclusion.get("con_evidencia"):
                    destino = DESTINO_EXCLUIDA
                else:
                    destino = DESTINO_FALTANTE
                    if exclusion and not exclusion.get("con_evidencia"):
                        motivos.append(MOTIVO_EXCLUSION_SIN_EVIDENCIA)
                    if not cubren and not cubierta_por_inventario:
                        if any(not item.implementado for item in propias):
                            motivos.append(MOTIVO_SCOPE_SIN_CUERPO)
                if GAP_AMBIGUEDAD in gaps:
                    motivos.append(MOTIVO_AMBIGUEDAD)
                unidades.append(
                    UnidadCruce(
                        fuente=fuente,
                        article=precepto.article,
                        unit_path=unit_path,
                        estado=estado,
                        destino=destino,
                        evidencia=evidencia,
                        cobertura=cubren,
                        articulo_cubierto=cubierto_en_bloque and unit_path != (),
                        gaps=gaps,
                        remisiones=remisiones,
                        exclusion=exclusion,
                        motivos=sorted(set(motivos)),
                        sin_scope=sin_scope and destino == DESTINO_FALTANTE,
                    )
                )
            clave_precepto = (fuente.source_id, precepto.article)
            preceptos.setdefault(clave_precepto, []).extend(unidades)

    return {
        "preceptos": preceptos,
        "sin_fuente": sin_fuente,
        "no_interpretadas": no_interpretadas,
        "desacuerdos": desacuerdos,
        "no_cuentan": no_cuentan,
        "promesas": promesas,
        "abstenciones": int(clasifica["abstenciones"]),
        "tipos": {
            "clasifica": dict(clasifica["tipos"]),
            "scopes": dict(scopes["tipos"]),
        },
        "fuentes": {
            "inventario": "presente" if inventario["presente"] else "ausente",
            "clasifica": "presente" if clasifica["presente"] else "ausente",
            "scopes": "presente" if scopes["presente"] else "ausente",
        },
        "problemas": {
            "inventario": list(inventario["problemas"]),
            "clasifica": list(clasifica["problemas"]),
            "scopes": list(scopes["problemas"]),
        },
        "otros": dict(entradas["otros"]),
    }


def _dedupe_unidades(unidades: Iterable[UnidadCruce]) -> list[UnidadCruce]:
    """Una unidad por `(precepto, unit_path)`; dos eventos del mismo módulo se funden.

    Se funde sin elegir a ojo: gana el destino más informativo (cubierta, después excluida),
    se suman evidencias, ejes y motivos, y las coberturas se unen.
    """
    order = {DESTINO_CUBIERTA: 0, DESTINO_EXCLUIDA: 1, DESTINO_FALTANTE: 2}
    merged: dict[tuple[str, tuple[str, ...]], UnidadCruce] = {}
    for unidad in unidades:
        clave = (unidad.key, unidad.unit_path)
        actual = merged.get(clave)
        if actual is None:
            merged[clave] = unidad
            continue
        actual.destino = (
            unidad.destino
            if order[unidad.destino] < order[actual.destino]
            else actual.destino
        )
        actual.evidencia = _sorted_union(actual.evidencia, unidad.evidencia)
        actual.gaps = _gaps_of(list(actual.gaps) + list(unidad.gaps))
        actual.motivos = sorted(set(actual.motivos) | set(unidad.motivos))
        actual.cobertura = list(actual.cobertura) + [
            item for item in unidad.cobertura if item not in actual.cobertura
        ]
        actual.remisiones = list(actual.remisiones) + list(unidad.remisiones)
        actual.exclusion = actual.exclusion or unidad.exclusion
        actual.articulo_cubierto = actual.articulo_cubierto or unidad.articulo_cubierto
    return [merged[clave] for clave in sorted(merged, key=lambda item: (_clave_sort(item[0]), unit_sort_key(item[1])))]


# --------------------------------------------------------------------------------------
# Prioridad
# --------------------------------------------------------------------------------------


def priority_for(
    unidad: UnidadCruce, *, dependientes: int, precepto_sin_cobertura: bool
) -> tuple[int, str, list[str]]:
    """Puntuación, etiqueta y motivos de una unidad faltante. Determinista y explicable."""
    score = 0
    reasons: list[str] = []
    puntos_estado = PUNTOS_ESTADO.get(unidad.estado, PUNTOS_ESTADO[ESTADO_SIN_ESTADO])
    score += puntos_estado
    reasons.append(f"estado_{unidad.estado}: +{puntos_estado}")
    # Los ejes se suman con peso decreciente: el más fuerte puntúa entero y los dos siguientes, la
    # mitad y la cuarta parte. Sumarlos todos convertiría en «alta» cualquier párrafo del BOE (casi
    # todos remiten y casi todos tienen una fórmula abierta), y la prioridad dejaría de discriminar.
    ejes = sorted(
        ((gap, PUNTOS_GAP[gap]) for gap in unidad.gaps if gap in PUNTOS_GAP),
        key=lambda item: (-item[1], item[0]),
    )
    for posicion, (gap, puntos) in enumerate(ejes[: len(PESO_EJES)]):
        aporte = int(round(puntos * PESO_EJES[posicion]))
        if aporte:
            score += aporte
            reasons.append(f"eje_{gap}: +{aporte}")
    contados = min(dependientes, MAX_DEPENDIENTES_CONTADOS)
    if contados:
        puntos = contados * PUNTOS_POR_DEPENDIENTE
        score += puntos
        reasons.append(f"dependientes_{dependientes}: +{puntos}")
    if precepto_sin_cobertura:
        score += PUNTOS_PRECEPTO_SIN_COBERTURA
        reasons.append(f"precepto_sin_cobertura: +{PUNTOS_PRECEPTO_SIN_COBERTURA}")
    if not unidad.unit_path:
        # Un precepto sin apartados declarados: no hay nada modelado de la unidad entera.
        score += PUNTOS_PRECEPTO_ENTERO
        reasons.append(f"precepto_entero: +{PUNTOS_PRECEPTO_ENTERO}")
    if unidad.sin_scope:
        score += PUNTOS_SIN_SCOPE
        reasons.append(f"scopes_no_reclama_la_unidad: +{PUNTOS_SIN_SCOPE}")
    if unidad.articulo_cubierto:
        score -= PENALIZACION_BLOQUE
        reasons.append(f"precepto_cubierto_en_bloque: -{PENALIZACION_BLOQUE}")
    if len(unidad.unit_path) >= 2:
        score -= PENALIZACION_PROFUNDIDAD
        reasons.append(f"subdivision_profunda: -{PENALIZACION_PROFUNDIDAD}")
    score = max(score, 0)
    if score >= UMBRAL_ALTA:
        priority = PRIORIDAD_ALTA
    elif score >= UMBRAL_MEDIA:
        priority = PRIORIDAD_MEDIA
    else:
        priority = PRIORIDAD_BAJA
    return score, priority, reasons


# --------------------------------------------------------------------------------------
# Dependencias entre faltantes
# --------------------------------------------------------------------------------------


def _resolve_dependencies(
    faltantes: Sequence[UnidadCruce], sources: Mapping[str, Fuente]
) -> tuple[dict[str, list[str]], dict[str, list[dict[str, Any]]], list[dict[str, Any]]]:
    """Rellena dependencias y remisiones entre faltantes.

    Una remisión solo crea dependencia si su precepto destino **también** falta en esta tanda: la
    clave es `NORMA#art-N`, la que acepta la cola de la línea. Lo que no se resuelve queda en la
    lista de remisiones de la unidad con su motivo, y nunca se borra.
    """
    por_precepto: dict[str, list[UnidadCruce]] = {}
    for unidad in faltantes:
        por_precepto.setdefault(unidad.key, []).append(unidad)
    dependencias: dict[str, list[str]] = {}
    remisiones_por_unidad: dict[str, list[dict[str, Any]]] = {}
    no_resueltas: list[dict[str, Any]] = []
    for unidad in faltantes:
        propias: list[dict[str, Any]] = []
        deps: list[str] = []
        for remision in unidad.remisiones:
            destino_article = remision.get("article")
            if not destino_article:
                propias.append({**remision, "target": None, "motivo": "precepto_no_interpretable"})
                no_resueltas.append(
                    {
                        "origen": unidad.id,
                        "literal": remision.get("literal"),
                        "motivo": "precepto_no_interpretable",
                    }
                )
                continue
            destino_fuente = remision.get("source_id") or unidad.fuente.source_id
            if destino_fuente not in sources:
                destino_fuente = unidad.fuente.source_id
            clave = dep_key(destino_fuente, destino_article)
            if clave == unidad.key:
                propias.append({**remision, "target": clave, "motivo": "remision_al_propio_precepto"})
                continue
            if clave in por_precepto:
                deps.append(clave)
                propias.append({**remision, "target": clave, "motivo": None})
            else:
                propias.append({**remision, "target": clave, "motivo": "sin_faltante_en_la_tanda"})
        dependencias[unidad.id] = sorted(set(deps))
        remisiones_por_unidad[unidad.id] = sorted(
            propias, key=lambda item: (str(item.get("target")), str(item.get("motivo")))
        )
    return dependencias, remisiones_por_unidad, no_resueltas


def _layers(
    nodos: Sequence[str], aristas: Mapping[str, Sequence[str]]
) -> tuple[dict[str, int], list[str]]:
    """Niveles topológicos de un grafo de dependencias y los nodos de un ciclo.

    `aristas[n]` son las dependencias de `n` (deben ir antes). Los ciclos se detectan y se
    devuelven aparte para que el llamador los marque: nunca se ordenan fingiendo que no existen.
    """
    niveles: dict[str, int] = {}
    pendientes = {nodo: set(aristas.get(nodo, ())) for nodo in nodos}
    ciclo: list[str] = []
    nivel = 0
    while pendientes:
        listos = sorted(nodo for nodo, deps in pendientes.items() if not deps)
        if not listos:
            ciclo = sorted(pendientes)
            break
        for nodo in listos:
            niveles[nodo] = nivel
            del pendientes[nodo]
        for deps in pendientes.values():
            deps.difference_update(listos)
        nivel += 1
    for nodo in ciclo:
        niveles[nodo] = nivel
    return niveles, ciclo


# --------------------------------------------------------------------------------------
# Denominador
# --------------------------------------------------------------------------------------


def _ratio(cubiertas: int, denominador: int) -> float | None:
    """Cobertura del ejercicio; `None` si el denominador es cero (no se finge un 0 %)."""
    if denominador <= 0:
        return None
    return round(cubiertas / denominador, 4)


def denominator(unidades: Iterable[UnidadCruce]) -> dict[str, Any]:
    """Foto del denominador: unidades, cubiertas, excluidas, faltantes y ratio."""
    total = 0
    cubiertas = 0
    excluidas = 0
    for unidad in unidades:
        total += 1
        if unidad.destino == DESTINO_CUBIERTA:
            cubiertas += 1
        elif unidad.destino == DESTINO_EXCLUIDA:
            excluidas += 1
    denominador = total - excluidas
    return {
        "unidades": total,
        "cubiertas": cubiertas,
        "excluidas": excluidas,
        "faltantes": total - cubiertas - excluidas,
        "denominador": denominador,
        "ratio_cobertura": _ratio(cubiertas, denominador),
    }


def denominator_by_year(unidades: Iterable[UnidadCruce]) -> list[dict[str, Any]]:
    """Denominador por `(source_id, tax_year)`: la foto del ejercicio, no la del fichero."""
    grupos: dict[tuple[str, int | None], list[UnidadCruce]] = {}
    for unidad in unidades:
        grupos.setdefault((unidad.fuente.source_id, unidad.fuente.tax_year), []).append(unidad)
    filas: list[dict[str, Any]] = []
    for clave in sorted(grupos, key=lambda item: (item[0], -1 if item[1] is None else item[1])):
        grupo = grupos[clave]
        fila: dict[str, Any] = {
            "source_id": clave[0],
            "boe_id": grupo[0].fuente.boe_id,
            "tax_year": clave[1],
            "source_commit": grupo[0].fuente.commit or None,
        }
        fila.update(denominator(grupo))
        filas.append(fila)
    return filas


# --------------------------------------------------------------------------------------
# Construcción del backlog y de los eventos
# --------------------------------------------------------------------------------------


def _prioridad_orden(priority: str) -> int:
    return {PRIORIDAD_ALTA: 0, PRIORIDAD_MEDIA: 1, PRIORIDAD_BAJA: 2}.get(priority, 3)


def _clave_sort(clave: str) -> tuple[str, tuple[int, int, str]]:
    source_id, _, article = clave.partition("#")
    return (source_id, article_sort_key(article))


def _file_evidence(unidad: UnidadCruce) -> list[str]:
    """Evidencia de último recurso: el fichero fijado, sin numerar una línea que no se leyó."""
    if unidad.fuente.local_path:
        return [unidad.fuente.local_path]
    return [MANIFEST_REL.as_posix()]


def _exclusion_payload(exclusion: Mapping[str, Any] | None) -> dict[str, Any] | None:
    if not exclusion:
        return None
    return {
        "motivo": exclusion.get("motivo"),
        "evidencia": list(exclusion.get("evidencia") or []),
        "con_evidencia": bool(exclusion.get("con_evidencia")),
    }


def _copy_denominador(fila: Mapping[str, Any] | None) -> dict[str, Any] | None:
    return dict(fila) if fila else None


def build(root: Path, events: Sequence[Mapping[str, Any]] | None = None) -> dict[str, Any]:
    """Cruce completo: unidades, faltantes, denominador, eventos y contadores.

    Es la función que usan `run` y la CLI. No escribe nada en `root` ni en ningún otro sitio.
    """
    root = Path(root)
    manifest = read_manifest(root)
    sources = manifest_sources(manifest)
    entradas = ingest(events)
    cruce = build_units(entradas, sources)

    preceptos: dict[tuple[str, str], list[UnidadCruce]] = {
        clave: _dedupe_unidades(unidades) for clave, unidades in cruce["preceptos"].items()
    }
    todas: list[UnidadCruce] = [unidad for clave in sorted(preceptos, key=str) for unidad in preceptos[clave]]
    faltantes = [unidad for unidad in todas if unidad.destino == DESTINO_FALTANTE]

    dependencias, remisiones, no_resueltas = _resolve_dependencies(faltantes, sources)
    dependientes: dict[str, int] = {}
    ids_por_clave: dict[str, list[str]] = {}
    for unidad in faltantes:
        ids_por_clave.setdefault(unidad.key, []).append(unidad.id)
    for unidad in faltantes:
        for clave in dependencias.get(unidad.id, ()):
            dependientes[clave] = dependientes.get(clave, 0) + 1

    sin_cobertura: dict[str, bool] = {}
    denominador_precepto: dict[str, dict[str, Any]] = {}
    for clave, unidades in preceptos.items():
        llave = dep_key(clave[0], clave[1])
        sin_cobertura[llave] = not any(
            unidad.destino == DESTINO_CUBIERTA or unidad.articulo_cubierto for unidad in unidades
        )
        denominador_precepto[llave] = denominator(unidades)

    nodos = sorted(ids_por_clave, key=_clave_sort)
    aristas: dict[str, set[str]] = {
        clave: {
            dep
            for unidad_id in ids_por_clave.get(clave, [])
            for dep in dependencias.get(unidad_id, ())
            if dep != clave
        }
        for clave in nodos
    }
    niveles, ciclo = _layers(nodos, aristas)

    denominador_ejercicio = {
        (fila["source_id"], fila["tax_year"]): fila for fila in denominator_by_year(todas)
    }

    plan: list[dict[str, Any]] = []
    for unidad in faltantes:
        score, priority, reasons = priority_for(
            unidad,
            dependientes=dependientes.get(unidad.key, 0),
            precepto_sin_cobertura=sin_cobertura.get(unidad.key, False),
        )
        motivos = list(unidad.motivos)
        if unidad.key in ciclo:
            motivos.append(MOTIVO_CICLO)
        if not unidad.evidencia:
            motivos.append(MOTIVO_SIN_EVIDENCIA)
        if unidad.fuente.commit and not COMMIT_RE.fullmatch(unidad.fuente.commit):
            # El commit se copia del `MANIFEST` tal cual: uno que no es una huella fijada no se
            # corrige aquí, pero la unidad pide revisión en vez de colarse en la cola.
            motivos.append(MOTIVO_COMMIT)
        plan.append(
            {
                "unidad": unidad,
                "deps": dependencias.get(unidad.id, []),
                "score": score,
                "priority": priority,
                "reasons": reasons,
                "motivos": sorted(set(motivos)),
                "nivel": niveles.get(unidad.key, 0),
                "dependientes": sorted(
                    clave for clave, deps in aristas.items() if unidad.key in deps
                ),
            }
        )
    plan.sort(
        key=lambda item: (
            item["nivel"],
            _prioridad_orden(item["priority"]),
            -item["score"],
            article_sort_key(item["unidad"].article),
            unit_sort_key(item["unidad"].unit_path),
            item["unidad"].id,
        )
    )

    eventos: list[dict[str, Any]] = []
    for position, item in enumerate(plan, start=1):
        unidad = item["unidad"]
        clave_ejercicio = (unidad.fuente.source_id, unidad.fuente.tax_year)
        eventos.append(
            {
                "kind": EVENT_KIND,
                "boe_id": unidad.fuente.boe_id or None,
                "article": unidad.article,
                "tax_year": unidad.fuente.tax_year,
                "source_commit": unidad.fuente.commit or None,
                "evidence": list(unidad.evidencia) or _file_evidence(unidad),
                "review_required": bool(item["motivos"]),
                "payload": {
                    "schema": EVENT_SCHEMA,
                    "tipo": "faltante",
                    "id": unidad.id,
                    "source_id": unidad.fuente.source_id,
                    "local_path": unidad.fuente.local_path or None,
                    "article": unidad.article,
                    "unit_path": list(unidad.unit_path),
                    "unit_label": unit_path_label(unidad.article, unidad.unit_path),
                    "estado": unidad.estado,
                    "destino": unidad.destino,
                    "priority": item["priority"],
                    "priority_score": item["score"],
                    "priority_reasons": item["reasons"],
                    "order": position,
                    "depends_on": list(item["deps"]),
                    "dependents": list(item["dependientes"]),
                    "remisiones": list(remisiones.get(unidad.id, [])),
                    "gaps": list(unidad.gaps),
                    "cobertura": {
                        "articulo_cubierto": unidad.articulo_cubierto,
                        "sin_scope": unidad.sin_scope,
                        "scopes": [
                            {
                                "scope": cobertura.scope,
                                "module": cobertura.modulo,
                                "unit_path": list(cobertura.unit_path or []),
                                "evidence": list(cobertura.evidencia),
                            }
                            for cobertura in unidad.cobertura
                        ],
                    },
                    "exclusion": _exclusion_payload(unidad.exclusion),
                    "denominador": {
                        "ejercicio": _copy_denominador(denominador_ejercicio.get(clave_ejercicio)),
                        "articulo": _copy_denominador(denominador_precepto.get(unidad.key)),
                    },
                    "motivos_revision": list(item["motivos"]),
                    "fuentes": dict(cruce["fuentes"]),
                },
            }
        )

    resumen: dict[str, Any] = {
        "schema": SCHEMA,
        "kind": EVENT_KIND,
        "fuentes": dict(cruce["fuentes"]),
        "problemas": cruce["problemas"],
        "otros": cruce["otros"],
        "sin_fuente": cruce["sin_fuente"],
        "no_interpretadas": cruce["no_interpretadas"],
        "desacuerdos": cruce["desacuerdos"],
        "no_cuentan": cruce["no_cuentan"],
        "promesas": cruce["promesas"],
        "abstenciones": cruce["abstenciones"],
        "modulos": cruce["tipos"],
        "sin_scope": sorted(
            f"{unidad.fuente.source_id}#{unidad.article}"
            for unidad in todas
            if unidad.sin_scope
        ),
        "remisiones_no_resueltas": no_resueltas,
        "contadores": {
            "unidades": len(todas),
            "cubiertas": sum(1 for unidad in todas if unidad.destino == DESTINO_CUBIERTA),
            "excluidas": sum(1 for unidad in todas if unidad.destino == DESTINO_EXCLUIDA),
            "faltantes": len(faltantes),
            "alta": sum(1 for item in plan if item["priority"] == PRIORIDAD_ALTA),
            "media": sum(1 for item in plan if item["priority"] == PRIORIDAD_MEDIA),
            "baja": sum(1 for item in plan if item["priority"] == PRIORIDAD_BAJA),
            "ciclos": len(ciclo),
        },
        "denominador": denominator_by_year(todas),
        "faltantes": [
            {
                "id": item["unidad"].id,
                "source_id": item["unidad"].fuente.source_id,
                "article": item["unidad"].article,
                "unit_path": list(item["unidad"].unit_path),
                "priority": item["priority"],
                "priority_score": item["score"],
                "order": position,
                "depends_on": list(item["deps"]),
                "review_required": bool(item["motivos"]),
            }
            for position, item in enumerate(plan, start=1)
        ],
        "events": eventos,
    }
    return resumen


# --------------------------------------------------------------------------------------
# API pública
# --------------------------------------------------------------------------------------


def run(root: Path, events: list[dict] | None = None) -> list[dict]:
    """Eventos `inv_faltantes` de una tanda. Puro, offline y sin escribir nada.

    Cada evento es una unidad faltante del universo de su norma y ejercicio. Sin `inventario` no
    hay universo y la lista viene vacía: el cruce no se inventa el denominador.
    """
    return build(Path(root), events or [])["events"]


def faltantes(root: Path, events: list[dict] | None = None) -> list[dict]:
    """Backlog de faltantes sin envolver en eventos (orden, prioridad y dependencias)."""
    return build(Path(root), events or [])["faltantes"]


def summary(root: Path, events: list[dict] | None = None) -> dict[str, Any]:
    """Cruce completo: denominador por ejercicio, contadores, problemas y eventos."""
    return build(Path(root), events or [])


def denominador(root: Path, events: list[dict] | None = None) -> list[dict]:
    """Denominador por `(source_id, tax_year)`, con cubiertas, excluidas y ratio."""
    return build(Path(root), events or [])["denominador"]


# --------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------


def _load_events(path: str | None) -> list[dict]:
    if not path:
        return []
    if path == "-":
        try:
            data = json.load(sys.stdin)
        except ValueError as error:
            raise SystemExit(_usage_error(f"eventos ilegibles en stdin: {error}"))
    else:
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise SystemExit(_usage_error(f"eventos ilegibles en {path}: {error}"))
    if isinstance(data, dict):
        data = data.get("events") or data.get("eventos") or []
    if not isinstance(data, list):
        raise SystemExit(_usage_error("el fichero de eventos debe ser una lista JSON"))
    return [item for item in data if isinstance(item, dict)]


def _usage_error(message: str) -> int:
    print(message, file=sys.stderr)
    return 2


def _dump(data: Any, pretty: bool) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2 if pretty else None, sort_keys=False))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_inv_faltantes.py",
        description="Unidades faltantes por ejercicio: cruce de inventario, clasificación y scopes (INV19).",
    )
    parser.add_argument(
        "command",
        nargs="?",
        default="run",
        choices=("run", "faltantes", "denominador", "summary"),
        help="run: eventos (por defecto); faltantes: backlog; denominador: foto por ejercicio; summary: todo",
    )
    parser.add_argument("--root", default=".", help="raíz del repo (por defecto, el directorio actual)")
    parser.add_argument(
        "--events",
        default=None,
        help="JSON con eventos de inventario, clasifica y scopes ('-' para stdin)",
    )
    parser.add_argument("--pretty", action="store_true", help="JSON con indentación")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="sale con 1 si falta alguno de los tres módulos de la línea",
    )
    parser.add_argument(
        "--fail-on-alta",
        action="store_true",
        help="sale con 1 si hay faltantes de prioridad alta",
    )
    parser.add_argument(
        "--fail-on-review",
        action="store_true",
        help="sale con 1 si algún evento devuelto tiene review_required",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    if not root.is_dir():
        return _usage_error(f"raíz inexistente: {root}")
    try:
        events = _load_events(args.events)
    except SystemExit as error:
        return int(error.code) if isinstance(error.code, int) else 2
    data = build(root, events)
    if args.command == "faltantes":
        output: Any = data["faltantes"]
    elif args.command == "denominador":
        output = data["denominador"]
    elif args.command == "summary":
        output = {key: value for key, value in data.items() if key != "events"}
        output["eventos"] = len(data["events"])
    else:
        output = data["events"]
    _dump(output, args.pretty)
    ausentes = sorted(name for name, state in data["fuentes"].items() if state == "ausente")
    if args.strict and ausentes:
        print(
            f"faltan módulos de la línea: {', '.join(ausentes)} "
            "(el cruce degrada, no se inventa)",
            file=sys.stderr,
        )
        return 1
    if args.command == "run":
        if args.fail_on_review and any(event["review_required"] for event in data["events"]):
            return 1
        if args.fail_on_alta and data["contadores"]["alta"]:
            return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
