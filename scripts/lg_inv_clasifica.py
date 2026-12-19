#!/usr/bin/env python3
"""Clasificación de cada unidad de una norma fijada por etiquetas múltiples (INV19 6/12).

Qué es una unidad y por qué no basta el precepto
------------------------------------------------
El inventario de `lg_backlog` clasifica un **precepto** (`art-24`, `da-61`) por ejes léxicos: sirve
para saber qué artículo habla de excepciones, pero no dice *qué apartado* lo hace. Un artículo de
la LIRPF mezcla en el mismo precepto un párrafo que define («se considerarán rendimientos íntegros
del trabajo»), una letra que exceptúa («excepto los de locomoción») y una fórmula que calcula
(«2.000 euros anuales»). Este módulo baja un nivel: recorre cada precepto del texto fijado, lo
parte en **unidades** —artículo, apartado, letra y ordinal— y clasifica **cada unidad** con
etiquetas que se suman, no que se excluyen.

| Etiqueta | Qué marca en el texto literal | Ejemplo |
| :--- | :--- | :--- |
| `calculo` | una magnitud que se obtiene, se limita o se cuantifica | «será el resultado de disminuir», «con el límite de 22.000 euros anuales» |
| `definicion` | una calificación o una definición legal | «se considerarán rendimientos íntegros del trabajo», «tendrán la consideración de» |
| `condicion` | un supuesto de hecho que hay que cumplir | «Cuando el adquirente… sea el cónyuge», «siempre que», «tratándose de» |
| `excepcion` | una salvedad a la regla que la precede | «excepto», «salvo», «no obstante», «sin perjuicio de» |
| `tramite` | una actuación ante la Administración | «presentar y suscribir declaración», «solicitud», «plazo», «requerimiento» |
| `remision` | un reenvío a otro precepto o a otra norma | «el artículo 85 de esta Ley», «la disposición adicional primera del texto refundido…» |
| `revision` | una fórmula que el texto deja abierta | «reglamentariamente», «podrán», «en su caso», «que se establezcan» |

Una unidad lleva **todas** las etiquetas que su texto sostiene: `art-96.1` es `tramite` y `calculo`
y `condicion` y `revision` a la vez, porque obliga a declarar, fija límites, los remite a
condiciones y los deja a lo que se establezca reglamentariamente. La clasificación no elige una
etiqueta ganadora porque el Planner necesita las cuatro.

Evidencia y abstención
----------------------
Cada etiqueta viaja con la prueba que la sostiene (`sources/…md:3546 «con el límite de 22.000
euros anuales»`): fichero, línea y el fragmento literal que casó. Sin fragmento no hay etiqueta.

La abstención es la otra mitad del contrato. El módulo **no etiqueta** cuando no puede leer la
unidad, y lo dice con su motivo en vez de dejarla vacía:

| Motivo | Cuándo |
| :--- | :--- |
| `fuente_ausente` | el `local_path` del `MANIFEST` no existe en el repositorio |
| `fuente_sin_indice` | la fuente no trae encabezados `###### Artículo …` (norma foral extraída de PDF) |
| `sin_texto` | la unidad solo tenía notas de consolidación (`> <small>…`), que se excluyen |
| `precepto_no_indexado` | un evento de entrada pide un artículo que la fuente no indexa |
| `unidad_no_existe` | un evento de entrada pide un `unit_path` que el precepto no tiene |

Una unidad con texto y sin ninguna coincidencia **no** es una abstención: es una unidad sin
etiqueta (`payload.sin_etiqueta`), y se distingue para no confundir «no lo he mirado» con «lo he
mirado y no hay nada». `review_required` se enciende con la etiqueta `revision`, con una abstención
y cuando el evento de entrada que pide la unidad ya pedía revisión; nunca porque falte una etiqueta.

Qué reutiliza y qué no
----------------------
Reutiliza `scripts/lg_backlog.py` —el módulo de backlog de LG19— para lo que ya sabe hacer:
`load_manifest`, `index_preceptos` (encabezados y apartados del texto fijado), `extract_refs`
(análisis de citas para `remision`) y `classify_precepto` (los ejes del precepto, que se publican
al lado de la etiqueta de la unidad para poder comparar las dos granularidades). No reimplementa el
inventario ni la atribución de citas, no escribe en `sources/` ni en `src/`, no ejecuta Catala y no
toca colas vivas ni datos privados. Un precepto sin notas del BOE se clasifica sobre su texto
literal; las notas de consolidación (`> <small>…`) se excluyen y se cuentan.

Muestra identificable de IRPF
-----------------------------
`MUESTRA_IRPF` fija doce unidades de la LIRPF con la etiqueta que su literal sostiene, leídas del
texto fijado. `evaluate()` mide la coincidencia exacta del conjunto de etiquetas y la precisión y
cobertura de cada una sobre esa muestra y, aparte, la medición sobre **todas** las unidades de la
LIRPF, incluido el contraste con los ejes del precepto que publica `lg_backlog`. Un desacuerdo se
publica con su texto: no se ajusta la expectativa para que cuadre con el código.

Contrato de eventos (común a los `scripts/lg_<nombre>.py`)
----------------------------------------------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_clasifica"` (nombre del módulo sin el prefijo `lg_`) |
| `boe_id` | identificador BOE de la norma fijada, o `null` |
| `article` | precepto con su identificador completo (`art-24`, `da-61`, `df-unica`) o `null` |
| `tax_year` | ejercicio de la fuente (int) o `null` |
| `source_commit` | commit fijado de la fuente en el `MANIFEST`, o `null` |
| `evidence` | lista de cadenas `fichero:línea «fragmento»` |
| `review_required` | `true` con la etiqueta `revision`, con una abstención o si lo pide la entrada |
| `payload` | objeto con `source_id`, `unit_path` y los datos de la clasificación |

`payload.unit_path` es la ruta de la unidad como lista de cadenas: `[]` para el artículo entero,
`["1"]` para el apartado 1, `["1","d"]` para la letra d) del apartado 1 y `["2","a","1"]` para el
ordinal 1.ª de la letra a) del apartado 2. `payload.tipo` dice qué es cada evento: `unidad` o
`abstencion`.

Si `run` recibe eventos de otros módulos con `article` (y opcionalmente `payload.unit_path`), se
limita a esas unidades y añade la evidencia entrante a la que ya tenía; un evento que pide algo que
la fuente no tiene se responde con una abstención, nunca con una unidad inventada.

CLI (JSON por defecto)
----------------------
```bash
python3 scripts/lg_inv_clasifica.py run                       # una evento por unidad de las fijadas
python3 scripts/lg_inv_clasifica.py run --norma LIRPF_35_2006 --pretty
python3 scripts/lg_inv_clasifica.py unidades --norma LIRPF_35_2006 --solo-etiquetadas
python3 scripts/lg_inv_clasifica.py evalua                    # muestra IRPF + medición global
python3 scripts/lg_inv_clasifica.py evalua --strict           # código 1 si la muestra no cuadra
```

Códigos de salida: `0` correcto; `1` con `--fail-on-review` si algo pide revisión, o con `--strict`
si la muestra IRPF no alcanza el umbral; `2` error de uso. Documentación de uso:
`docs/lg_inv_clasifica.md`; tests: `tests/normative/test_lg_inv_clasifica.py`.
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

import lg_backlog as lb  # noqa: E402  (hermano del script, no un paquete)

SCHEMA = "quod.inv.clasifica/1"
EVENT_KIND = "inv_clasifica"

LABEL_CALCULO = "calculo"
LABEL_DEFINICION = "definicion"
LABEL_CONDICION = "condicion"
LABEL_EXCEPCION = "excepcion"
LABEL_TRAMITE = "tramite"
LABEL_REMISION = "remision"
LABEL_REVISION = "revision"

#: Etiquetas de unidad, en el orden en que se publican. Son acumulativas: una unidad puede llevar
#: las siete.
LABELS: tuple[str, ...] = (
    LABEL_CALCULO,
    LABEL_DEFINICION,
    LABEL_CONDICION,
    LABEL_EXCEPCION,
    LABEL_TRAMITE,
    LABEL_REMISION,
    LABEL_REVISION,
)

LABEL_TITLES = {
    LABEL_CALCULO: "magnitud que se obtiene, se limita o se cuantifica",
    LABEL_DEFINICION: "calificación o definición legal",
    LABEL_CONDICION: "supuesto de hecho que hay que cumplir",
    LABEL_EXCEPCION: "salvedad a la regla que la precede",
    LABEL_TRAMITE: "actuación ante la Administración",
    LABEL_REMISION: "reenvío a otro precepto o a otra norma",
    LABEL_REVISION: "fórmula que el texto deja abierta",
}

#: Etiqueta → eje del precepto que publica `lg_backlog`. Sirve para comparar las dos
#: granularidades: un precepto con un eje activo debería tener al menos una unidad con la etiqueta
#: equivalente, y una unidad con etiqueta debería tener ese eje en su precepto.
GAP_DE_ETIQUETA = {
    LABEL_EXCEPCION: lb.GAP_EXCEPTION,
    LABEL_DEFINICION: lb.GAP_DEFINITION,
    LABEL_TRAMITE: lb.GAP_PROCEDURE,
    LABEL_REMISION: lb.GAP_CROSS_REFERENCE,
    LABEL_REVISION: lb.GAP_AMBIGUITY,
}

#: Etiquetas que no tienen eje en `lg_backlog` porque son propias de esta ronda.
SIN_EJE_EN_BACKLOG = (LABEL_CALCULO, LABEL_CONDICION)

#: Tope de evidencia por etiqueta y por sobre: el evento se lee, no se convierte en el texto legal.
MAX_EVIDENCE_PER_LABEL = 3
MAX_EVIDENCE_ENVELOPE = 8
SNIPPET_MAX = 96

#: Umbral de la muestra IRPF para que `--strict` no dé verde: coincidencia exacta del conjunto de
#: etiquetas sobre las unidades de la muestra.
STRICT_AGREEMENT = 0.9

ABSTENTION_REASONS = (
    "fuente_ausente",
    "fuente_sin_indice",
    "sin_texto",
    "precepto_no_indexado",
    "unidad_no_existe",
)

# --------------------------------------------------------------------------------------
# Texto: minúsculas sin acentos, conservando las posiciones
# --------------------------------------------------------------------------------------

#: Traducción 1:1 de las letras acentuadas del castellano. Se usa `str.translate` y no
#: `unicodedata.normalize` + eliminación de marcas porque quitar la marca acorta la cadena y los
#: desplazamientos dejarían de servir para recortar el fragmento literal.
_PLANO = str.maketrans("áéíóúüñÁÉÍÓÚÜÑ", "aeiouunAEIOUUN")


def plano(text: str) -> str:
    """Minúsculas sin acentos con la **misma longitud**: `«Límite»` → `«limite»`."""
    return text.translate(_PLANO).lower()


# --------------------------------------------------------------------------------------
# Modelo de datos
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Cue:
    """Una expresión regular que sostiene una etiqueta, con su explicación para el informe."""

    label: str
    pattern: re.Pattern[str]
    nota: str


@dataclass
class Unit:
    """Una unidad del texto fijado: artículo, apartado, letra u ordinal."""

    norm_id: str
    boe_id: str | None
    tax_year: int | None
    commit: str | None
    local_path: str
    kind: str  # "art" | "da" | "dt" | "dd" | "df"
    number: str
    precepto_id: str  # "art-24", "da-61"
    title: str
    unit_path: tuple[str, ...]
    lines: tuple[int, ...]  # líneas absolutas del fichero, 1-based
    text: str
    apartados: tuple[str, ...]  # apartados que declara el precepto entero
    gaps: tuple[str, ...] = ()  # ejes del precepto según `lg_backlog`
    notas_excluidas: int = 0

    @property
    def linea(self) -> int | None:
        return self.lines[0] if self.lines else None

    @property
    def nombre(self) -> str:
        """`art-24`, `art-24.1`, `art-24.1.d` o `art-17.2.a.1` para leer el informe."""
        return ".".join([self.precepto_id, *self.unit_path]) if self.unit_path else self.precepto_id


@dataclass
class Hit:
    """Una coincidencia de una etiqueta con la línea y el fragmento que la sostienen."""

    label: str
    line: int
    literal: str
    nota: str

    def evidence(self, path: str) -> str:
        fragmento = self.literal.strip()
        if len(fragmento) > SNIPPET_MAX:
            fragmento = fragmento[: SNIPPET_MAX - 1].rstrip() + "…"
        return f"{path}:{self.line} «{fragmento}»"


@dataclass
class Classification:
    """Resultado de clasificar una unidad: etiquetas, evidencia, abstención y revisión."""

    labels: tuple[str, ...] = ()
    evidence: dict[str, list[Hit]] = field(default_factory=dict)
    ocurrencias: dict[str, int] = field(default_factory=dict)
    abstencion: str | None = None
    detalle: str | None = None
    #: Ejes del precepto según `lg_backlog`, para publicar las dos granularidades juntas.
    gaps_precepto: tuple[str, ...] = ()
    evidencia_entrante: list[str] = field(default_factory=list)
    revision_entrante: bool = False

    @property
    def review_required(self) -> bool:
        return bool(self.abstencion) or self.revision_entrante or LABEL_REVISION in self.labels

    @property
    def sin_etiqueta(self) -> bool:
        return not self.abstencion and not self.labels


@dataclass
class Incoming:
    """Un evento de entrada resumido: qué unidad pide y con qué evidencia llega."""

    kind: str
    boe_id: str | None
    article: str | None
    source_id: str | None = None
    unit_path: tuple[str, ...] = ()
    evidence: list[str] = field(default_factory=list)
    review_required: bool = False


@dataclass
class Corpus:
    """Las unidades de las normas fijadas y las fuentes que no se pueden leer."""

    units: list[Unit] = field(default_factory=list)
    abstenciones: list[dict[str, Any]] = field(default_factory=list)
    normas: list[lb.Norm] = field(default_factory=list)
    omitidas: list[dict[str, Any]] = field(default_factory=list)


# --------------------------------------------------------------------------------------
# Tabla de señales
# --------------------------------------------------------------------------------------

#: Las señales se comparan contra `plano(linea)`, que conserva posiciones. El orden de la tabla no
#: decide nada: todas las etiquetas que casan en una unidad se suman.
CUES: tuple[Cue, ...] = (
    # ---------------------------------------------------------------- calculo
    Cue(
        LABEL_CALCULO,
        re.compile(r"\bsera(?:n)? (?:el|la) resultado de\b"),
        "una magnitud que se obtiene como resultado de una operación",
    ),
    Cue(
        LABEL_CALCULO,
        re.compile(
            r"\bresultado de (?:disminuir|multiplicar|dividir|sumar|restar|aplicar|integrar|minorar)\b"
        ),
        "operación aritmética declarada",
    ),
    Cue(
        LABEL_CALCULO,
        re.compile(
            r"\b(?:disminui|disminuy|multiplic|divid|increment|reduc|minor|prorrate|"
            r"comput|obtendr)\w*\b"
            r"|\badicion(?:ar|a|an|e|en)\b"
        ),
        "verbo de cuantificación",
    ),
    Cue(
        LABEL_CALCULO,
        re.compile(r"\d+(?:[.,]\d+)?\s*(?:%|por ciento|por 100|euros?|€|puntos)\b"),
        "cuantía en euros, porcentaje o puntos",
    ),
    Cue(
        LABEL_CALCULO,
        re.compile(r"\b(?:cociente|porcentaje|coeficiente|escala|tarifa|tipo medio|tipo de gravamen)\b"),
        "mecanismo de cuantificación",
    ),
    Cue(LABEL_CALCULO, re.compile(r"\blimites?\b"), "límite cuantitativo de la magnitud"),
    Cue(
        LABEL_CALCULO,
        re.compile(r"\bno podra(?:n)? ser inferior\b"),
        "suelo cuantitativo de la magnitud",
    ),
    Cue(
        LABEL_CALCULO,
        re.compile(r"\bimporte\b"),
        "importe que se minora, se integra o se satisface",
    ),
    # ------------------------------------------------------------- definicion
    Cue(
        LABEL_DEFINICION,
        re.compile(r"\bse consideran?\b|\bse considerara(?:n)?\b"),
        "calificación legal («se considerará…»)",
    ),
    Cue(
        LABEL_DEFINICION,
        re.compile(r"\btendran? la consideracion de\b|\btienen? la consideracion\b"),
        "calificación legal («tendrá la consideración de…»)",
    ),
    Cue(
        LABEL_DEFINICION,
        re.compile(r"\bse entiende(?:n)? por\b|\bse reputara(?:n)?\b|\bse denominan?\b"),
        "definición legal explícita",
    ),
    Cue(
        LABEL_DEFINICION,
        re.compile(r"\ba los efectos de (?:esta|este|la|el|lo)\b"),
        "definición a efectos de la propia norma",
    ),
    # -------------------------------------------------------------- condicion
    Cue(
        LABEL_CONDICION,
        re.compile(r"\bsi (?:el|la|los|las|un|una|no|se|en|con|durante|bien|bienes)\b"),
        "supuesto condicional («si…»)",
    ),
    Cue(
        LABEL_CONDICION,
        re.compile(
            r"\bcuando (?:el|la|los|las|un|una|se|en|con|proceda|resulte|exista|no|asi)\b"
        ),
        "supuesto condicional («cuando…»)",
    ),
    Cue(
        LABEL_CONDICION,
        re.compile(r"\bsiempre que\b|\ba condicion de\b"),
        "condición expresa",
    ),
    Cue(
        LABEL_CONDICION,
        re.compile(
            r"\bcondiciones\b|\brequisitos?\b|\bsupuestos? de\b"
            r"|\ben (?:las|los) (?:condiciones|requisitos|supuestos|casos|terminos)\b"
        ),
        "condiciones, requisitos o supuestos de aplicación",
    ),
    Cue(
        LABEL_CONDICION,
        re.compile(r"\btratandose de\b|\ben caso de\b|\bsera de aplicacion (?:cuando|si)\b"),
        "supuesto de aplicación",
    ),
    # -------------------------------------------------------------- excepcion
    Cue(
        LABEL_EXCEPCION,
        re.compile(r"\bsalvo\b|\bexcepto\b|\bexcepcion\b|\bcon exclusion\b"),
        "salvedad explícita",
    ),
    Cue(
        LABEL_EXCEPCION,
        re.compile(r"\bno obstante\b|\bsin perjuicio de(?:l)?\b"),
        "salvedad de la regla precedente",
    ),
    Cue(
        LABEL_EXCEPCION,
        re.compile(
            r"\bno seran? de aplicacion\b|\bno se aplicara(?:n)?\b|\bno tendran? que\b"
            r"|\ben ningun caso\b"
        ),
        "exclusión del supuesto general",
    ),
    # ---------------------------------------------------------------- tramite
    Cue(
        LABEL_TRAMITE,
        re.compile(r"\bpresentar?\b|\bpresentacion\b|\bsuscribir?\b"),
        "actuación de presentación ante la Administración",
    ),
    Cue(
        LABEL_TRAMITE,
        re.compile(r"\bsolicitud\b|\bsolicitar?\b|\bsolicitara?\b|\bplazo\b"),
        "solicitud o plazo administrativo",
    ),
    Cue(
        LABEL_TRAMITE,
        re.compile(r"\bnotific\w*|\brequerimiento\b|\brequerir?\b|\bcomunic\w*"),
        "notificación, requerimiento o comunicación",
    ),
    Cue(
        LABEL_TRAMITE,
        re.compile(r"\bdeclarar?\b|\bdeclaracion\b|\bautoliquidacion\b|\bmodelo \d+"),
        "declaración tributaria",
    ),
    Cue(
        LABEL_TRAMITE,
        re.compile(
            r"\binscripcion\b|\binscribir?\b|\bacreditacion\b|\bexpediente\b|\bregistro\b"
            r"|\bjustificante\b"
        ),
        "acreditación formal, registro o expediente",
    ),
    # --------------------------------------------------------------- remision
    Cue(
        LABEL_REMISION,
        re.compile(
            r"\b(?:ley|real decreto|decreto|directiva|reglamento|orden)\b"
            r"(?:\s+(?:legislativo|ley|delegado|foral))?\s*\d+/\d{4}\b"
        ),
        "remisión a otra norma con su número y año",
    ),
    Cue(
        LABEL_REMISION,
        re.compile(r"\btexto refundido de la ley\b"),
        "reenvío a un texto refundido",
    ),
    # --------------------------------------------------------------- revision
    Cue(
        LABEL_REVISION,
        re.compile(r"\breglamentariamente\b|\bnormativa de desarrollo\b"),
        "remisión al desarrollo reglamentario",
    ),
    # «no podrá ser inferior» es un suelo cuantitativo (cálculo), no una fórmula potestativa: la
    # negación delante de `podrá` cambia la etiqueta, y por eso la señal de revisión la excluye.
    Cue(LABEL_REVISION, re.compile(r"(?<!no )\bpodra(?:n)?\b"), "fórmula potestativa"),
    Cue(
        LABEL_REVISION,
        re.compile(r"\ben su caso\b|\bcuando proceda\b|\ba juicio de\b"),
        "fórmula que deja la decisión abierta",
    ),
    Cue(
        LABEL_REVISION,
        re.compile(
            r"\bque se establezcan\b|\bque se determinen\b|\bque se desarroll\w*\b"
            r"|\blos que se establezcan\b"
        ),
        "contenido dejado a lo que se establezca",
    ),
    Cue(
        LABEL_REVISION,
        re.compile(r"\bdiscrecional\b|\bmotivad\w*|\brazonable\b"),
        "apreciación que exige motivación o criterio",
    ),
)

#: Citas a otro precepto: las resuelve `lg_backlog.extract_refs`, que ya conoce las formas del BOE
#: (`arts. 68.1 a 68.9`, `disposición adicional primera`, `DA 61`, `art. 24`).
REMISION_CUE = "cita a otro precepto"

# --------------------------------------------------------------------------------------
# Segmentación del precepto en unidades
# --------------------------------------------------------------------------------------

_APARTADO_RE = re.compile(r"^(?P<n>\d{1,2})\\?\.(?:\s|$)")
_LETRA_RE = re.compile(r"^(?P<l>[a-z])\)(?:\s|$)")
_ORDINAL_RE = re.compile(r"^(?P<n>\d{1,2})\.(?:ª|º|\.)\s")
#: Solo las notas de consolidación del BOE. Un bloque de cita (`> «4. De acuerdo con…»`) es texto
#: legal transcrito y **se clasifica**: no es una nota, es la norma.
_NOTA_PREFIXES = ("> <small", "<small")


def _es_nota(line: str) -> bool:
    """Nota de consolidación del BOE: se excluye del texto y no se clasifica (AGENTS §10)."""
    return line.lstrip().startswith(_NOTA_PREFIXES)


def _es_encabezado(line: str) -> bool:
    return line.lstrip().startswith("#")


def segment_precepto(
    body: Sequence[tuple[int, str]],
) -> tuple[list[tuple[tuple[str, ...], list[int], str]], int]:
    """Parte el cuerpo de un precepto en unidades `(unit_path, líneas, texto)`.

    Devuelve también cuántas líneas de nota se excluyeron. Los apartados (`1\\.`), las letras
    (`a)`) y los ordinales (`1.ª`) abren unidad; lo que sigue sin marcador continúa la unidad
    abierta. Un precepto sin marcadores es **una** unidad con `unit_path` vacío. El texto previo al
    primer marcador, si lo hay, es una unidad con `unit_path` vacío: es el artículo, no un apartado.
    """
    unidades: list[tuple[tuple[str, ...], list[int], str]] = []
    buffer: list[str] = []
    lineas: list[int] = []
    path: tuple[str, ...] = ()
    apartado: str | None = None
    letra: str | None = None
    notas = 0

    def cerrar() -> None:
        nonlocal buffer, lineas
        texto = "\n".join(buffer).strip()
        if texto:
            unidades.append((path, list(lineas), texto))
        buffer = []
        lineas = []

    for numero, line in body:
        if _es_nota(line):
            notas += 1
            continue
        if _es_encabezado(line):
            continue
        apartado_match = _APARTADO_RE.match(line)
        letra_match = _LETRA_RE.match(line)
        ordinal_match = _ORDINAL_RE.match(line)
        if apartado_match:
            cerrar()
            apartado = apartado_match.group("n")
            letra = None
            path = (apartado,)
            buffer.append(line)
            lineas.append(numero)
        elif letra_match:
            cerrar()
            letra = letra_match.group("l")
            path = (apartado, letra) if apartado else (letra,)
            buffer.append(line)
            lineas.append(numero)
        elif ordinal_match:
            cerrar()
            ordinal = ordinal_match.group("n")
            if apartado and letra:
                path = (apartado, letra, ordinal)
            elif letra:
                path = (letra, ordinal)
            elif apartado:
                path = (apartado, ordinal)
            else:
                path = (ordinal,)
            buffer.append(line)
            lineas.append(numero)
        else:
            if not buffer and not line.strip():
                continue
            buffer.append(line)
            lineas.append(numero)
    cerrar()
    return unidades, notas


# --------------------------------------------------------------------------------------
# Clasificación
# --------------------------------------------------------------------------------------


def _line_offsets(lines: Sequence[str]) -> list[int]:
    """Desplazamiento inicial de cada línea dentro del texto unido por `\\n`."""
    offsets: list[int] = []
    total = 0
    for line in lines:
        offsets.append(total)
        total += len(line) + 1
    return offsets


def _line_of_offset(offsets: Sequence[int], position: int) -> int:
    """Índice de la línea que contiene un desplazamiento."""
    found = 0
    for index, start in enumerate(offsets):
        if start <= position:
            found = index
        else:
            break
    return found


def classify_text(
    lines: Sequence[tuple[int, str]], *, precepto_id: str
) -> tuple[dict[str, list[Hit]], dict[str, int]]:
    """Etiquetas que sostiene un texto, con su evidencia y su número de coincidencias.

    Las señales léxicas se aplican línea a línea: cada línea es un párrafo del BOE y la evidencia
    es el fragmento exacto que casó, recortado de la línea **original** con los desplazamientos de
    la versión sin acentos, que mide lo mismo.
    """
    evidencia: dict[str, list[Hit]] = {label: [] for label in LABELS}
    ocurrencias: dict[str, int] = {label: 0 for label in LABELS}

    for numero, line in lines:
        if not line.strip():
            continue
        plano_linea = plano(line)
        for cue in CUES:
            encontrados = cue.pattern.findall(plano_linea)
            if not encontrados:
                continue
            ocurrencias[cue.label] += len(encontrados)
            if len(evidencia[cue.label]) >= MAX_EVIDENCE_PER_LABEL:
                continue
            match = cue.pattern.search(plano_linea)
            if match is None:  # pragma: no cover - cubierto por `findall`
                continue
            if any(hit.line == numero for hit in evidencia[cue.label]):
                continue
            evidencia[cue.label].append(
                Hit(
                    label=cue.label,
                    line=numero,
                    literal=line[match.start() : match.end()],
                    nota=cue.nota,
                )
            )

    # Remisión por cita: `lg_backlog` ya extrae las citas del BOE; aquí solo se descartan las que
    # apuntan al propio precepto, que no son un reenvío a otra unidad.
    textos = [line for _, line in lines]
    texto = "\n".join(textos)
    offsets = _line_offsets(textos)
    for ref in lb.extract_refs(texto).refs:
        if ref.id == precepto_id:
            continue
        ocurrencias[LABEL_REMISION] += 1
        if len(evidencia[LABEL_REMISION]) >= MAX_EVIDENCE_PER_LABEL:
            continue
        index = _line_of_offset(offsets, ref.position)
        numero = lines[index][0] if index < len(lines) else lines[0][0]
        if any(hit.line == numero for hit in evidencia[LABEL_REMISION]):
            continue
        literal = textos[index][max(0, ref.position - offsets[index] - 32) :]
        evidencia[LABEL_REMISION].append(
            Hit(
                label=LABEL_REMISION,
                line=numero,
                literal=literal[:SNIPPET_MAX],
                nota=f"{REMISION_CUE} `{ref.id}`",
            )
        )
    return evidencia, ocurrencias


def classify_unit(unit: Unit) -> Classification:
    """Clasifica una unidad: todas las etiquetas que su texto sostiene, con su evidencia."""
    if not unit.text.strip():
        return Classification(
            abstencion="sin_texto",
            detalle="la unidad solo tenía notas de consolidación o líneas vacías",
            gaps_precepto=unit.gaps,
        )
    lines = list(zip(unit.lines, unit.text.split("\n")))
    evidencia, ocurrencias = classify_text(lines, precepto_id=unit.precepto_id)
    labels = tuple(label for label in LABELS if evidencia.get(label))
    return Classification(
        labels=labels,
        evidence={label: evidencia[label] for label in labels},
        ocurrencias={label: ocurrencias.get(label, 0) for label in labels},
        gaps_precepto=unit.gaps,
    )


def gaps_of(precepto: lb.Precepto) -> tuple[str, ...]:
    """Ejes del precepto según `lg_backlog`, en el orden de su contrato.

    Se leen de `classify_precepto` con las constantes públicas del módulo; `exclusion_justificada`
    no entra porque no la decide el clasificador léxico sino la prosa del repo.
    """
    classification = lb.classify_precepto(precepto)
    return tuple(
        gap for gap in lb.GAP_ORDER if gap != lb.GAP_EXCLUSION and classification.get(gap)
    )


# --------------------------------------------------------------------------------------
# Índice de unidades
# --------------------------------------------------------------------------------------


def load_corpus(root: Path, *, norms: Sequence[str] | None = None) -> Corpus:
    """Lee las fuentes fijadas (rol `base`) y devuelve sus unidades.

    Una fuente que no se puede leer no se salta en silencio: deja una abstención con su motivo. Las
    instantáneas (`snapshot_of`, `historical_of`) no duplican unidades: su redacción es la de la
    entrada base, como en el inventario de `lg_backlog`.
    """
    corpus = Corpus(normas=lb.load_manifest(root))
    wanted = {name.strip() for name in norms or () if name and name.strip()}
    conocidas = {norm.id for norm in corpus.normas}
    for name in sorted(wanted - conocidas):
        corpus.omitidas.append({"norma": name, "motivo": "norma_no_fijada"})

    for norm in corpus.normas:
        if norm.role != "base":
            continue
        if wanted and norm.id not in wanted:
            continue
        entry = {
            "source_id": norm.id,
            "local_path": norm.local_path or "",
            "precepto_id": None,
            "boe_id": norm.boe_id,
            "tax_year": norm.tax_year,
            "commit": norm.commit,
        }
        if not norm.local_path:
            corpus.abstenciones.append(
                {**entry, "motivo": "fuente_ausente", "detalle": "el MANIFEST no declara `local_path`"}
            )
            continue
        path = root / norm.local_path
        if not path.is_file():
            corpus.abstenciones.append(
                {**entry, "motivo": "fuente_ausente", "detalle": f"no existe `{norm.local_path}`"}
            )
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as error:  # pragma: no cover - fichero ilegible en disco
            corpus.abstenciones.append(
                {**entry, "motivo": "fuente_ausente", "detalle": f"no se pudo leer: {error}"}
            )
            continue
        preceptos = lb.index_preceptos(text)
        if not preceptos:
            corpus.abstenciones.append(
                {
                    **entry,
                    "motivo": "fuente_sin_indice",
                    "detalle": "el texto no trae encabezados `###### Artículo …` ni disposiciones",
                }
            )
            continue
        lines = text.splitlines()
        for precepto in preceptos:
            precepto.norm_id = norm.id
            gaps = gaps_of(precepto)
            cuerpo = [
                (precepto.line_start + 1 + offset, line)
                for offset, line in enumerate(lines[precepto.line_start : precepto.line_end])
            ]
            unidades, notas = segment_precepto(cuerpo)
            if not unidades:
                corpus.abstenciones.append(
                    {
                        **entry,
                        "precepto_id": precepto.id,
                        "linea": precepto.line_start,
                        "motivo": "sin_texto",
                        "detalle": "el precepto solo trae notas de consolidación o líneas vacías",
                    }
                )
                continue
            for unit_path, lineas, cuerpo_texto in unidades:
                corpus.units.append(
                    Unit(
                        norm_id=norm.id,
                        boe_id=norm.boe_id,
                        tax_year=norm.tax_year,
                        commit=norm.commit,
                        local_path=norm.local_path,
                        kind=precepto.kind,
                        number=precepto.number,
                        precepto_id=precepto.id,
                        title=precepto.title,
                        unit_path=unit_path,
                        lines=tuple(lineas),
                        text=cuerpo_texto,
                        apartados=precepto.apartados,
                        gaps=gaps,
                        notas_excluidas=notas,
                    )
                )
    return corpus


# --------------------------------------------------------------------------------------
# Eventos
# --------------------------------------------------------------------------------------


def _evidence_of(classification: Classification, unit: Unit) -> list[str]:
    """Evidencia del sobre: la de todas las etiquetas, en el orden de `LABELS`, sin repetir."""
    items: list[str] = []
    for label in LABELS:
        for hit in classification.evidence.get(label, []):
            rendered = hit.evidence(unit.local_path)
            if rendered not in items:
                items.append(rendered)
    items.extend(item for item in classification.evidencia_entrante if item not in items)
    return items[:MAX_EVIDENCE_ENVELOPE]


def unit_event(unit: Unit, classification: Classification) -> dict[str, Any]:
    """Evento de una unidad, con sus etiquetas, su evidencia y los ejes del precepto."""
    evidence = _evidence_of(classification, unit)
    if not evidence:
        primera = unit.text.split("\n")[0].strip()[:SNIPPET_MAX]
        evidence = [f"{unit.local_path}:{unit.linea} «{primera}» (unidad sin etiqueta)"]
    if classification.abstencion:
        payload: dict[str, Any] = {
            "tipo": "abstencion",
            "clasifica": SCHEMA,
            "source_id": unit.norm_id,
            "unit_path": list(unit.unit_path),
            "unidad": unit.nombre,
            "motivo": classification.abstencion,
            "detalle": classification.detalle or "",
            "etiquetas": [],
            "gaps_precepto": list(classification.gaps_precepto),
        }
    else:
        payload = {
            "tipo": "unidad",
            "clasifica": SCHEMA,
            "source_id": unit.norm_id,
            "unit_path": list(unit.unit_path),
            "unidad": unit.nombre,
            "titulo": unit.title,
            "etiquetas": list(classification.labels),
            "orden_etiquetas": list(LABELS),
            "etiquetas_multiples": len(classification.labels) > 1,
            "ocurrencias": dict(classification.ocurrencias),
            "evidencia_por_etiqueta": {
                label: [hit.evidence(unit.local_path) for hit in hits]
                for label, hits in classification.evidence.items()
            },
            "sin_etiqueta": classification.sin_etiqueta,
            "gaps_precepto": list(classification.gaps_precepto),
            "linea": unit.linea,
            "lineas": [unit.lines[0], unit.lines[-1]] if unit.lines else [],
            "apartados": list(unit.apartados),
            "notas_excluidas": unit.notas_excluidas,
        }
        if classification.evidencia_entrante:
            payload["evidencia_entrante"] = list(classification.evidencia_entrante)
    return {
        "kind": EVENT_KIND,
        "boe_id": unit.boe_id,
        "article": unit.precepto_id,
        "tax_year": unit.tax_year,
        "source_commit": unit.commit,
        "evidence": evidence,
        "review_required": classification.review_required,
        "payload": payload,
    }


def abstention_event(entry: dict[str, Any], norm: lb.Norm | None) -> dict[str, Any]:
    """Abstención de una fuente ilegible o de un precepto sin texto, con su motivo.

    La evidencia de una abstención no es un fragmento de la ley: es el fichero y el motivo por el
    que ese texto no se pudo clasificar, para que se vea qué falta en vez de suponerlo.
    """
    detalle = entry.get("detalle") or ""
    precepto_id = entry.get("precepto_id")
    path = (
        (norm.local_path if norm is not None else entry.get("local_path"))
        or "sources/MANIFEST.json"
    )
    payload: dict[str, Any] = {
        "tipo": "abstencion",
        "clasifica": SCHEMA,
        "source_id": entry.get("source_id"),
        "unit_path": [],
        "motivo": entry.get("motivo"),
        "detalle": detalle,
        "etiquetas": [],
    }
    if precepto_id:
        payload["unidad"] = precepto_id
    return {
        "kind": EVENT_KIND,
        "boe_id": norm.boe_id if norm is not None else entry.get("boe_id"),
        "article": precepto_id,
        "tax_year": norm.tax_year if norm is not None else entry.get("tax_year"),
        "source_commit": norm.commit if norm is not None else entry.get("commit"),
        "evidence": [f"{path}:{entry['linea']} «{detalle}»" if entry.get("linea") else f"{path} «{detalle}»"],
        "review_required": True,
        "payload": payload,
    }


def request_abstention_event(
    item: Incoming, source_id: str | None, motivo: str, detalle: str
) -> dict[str, Any]:
    """Abstención ante un evento de entrada que pide algo que la fuente no tiene."""
    return {
        "kind": EVENT_KIND,
        "boe_id": item.boe_id,
        "article": item.article,
        "tax_year": None,
        "source_commit": None,
        "evidence": list(item.evidence) or [f"evento `{item.kind}` sin evidencia legible"],
        "review_required": True,
        "payload": {
            "tipo": "abstencion",
            "clasifica": SCHEMA,
            "source_id": source_id,
            "unit_path": list(item.unit_path),
            "motivo": motivo,
            "detalle": detalle,
            "etiquetas": [],
        },
    }


def _normalise_incoming(events: Iterable[dict]) -> list[Incoming]:
    """Eventos de entrada con lo mínimo para pedir unidades."""
    incoming: list[Incoming] = []
    for event in events or ():
        if not isinstance(event, dict):
            continue
        article = event.get("article")
        payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
        unit_path = payload.get("unit_path")
        path: tuple[str, ...] = ()
        if isinstance(unit_path, list):
            path = tuple(str(item) for item in unit_path if str(item).strip())
        evidence = [
            str(item)
            for item in event.get("evidence") or []
            if isinstance(item, str) and item.strip()
        ]
        declared = payload.get("source_id")
        incoming.append(
            Incoming(
                kind=str(event.get("kind") or ""),
                boe_id=event.get("boe_id") if isinstance(event.get("boe_id"), str) else None,
                article=article.strip() if isinstance(article, str) and article.strip() else None,
                source_id=declared if isinstance(declared, str) and declared else None,
                unit_path=path,
                evidence=evidence,
                review_required=bool(event.get("review_required")),
            )
        )
    return incoming


def _norm_by_boe(boe_id: str | None, norms: Sequence[lb.Norm]) -> lb.Norm | None:
    """Norma base de un `boe_id`; con dos candidatas no se elige a dedo."""
    candidates = [norm for norm in norms if norm.role == "base" and boe_id and norm.boe_id == boe_id]
    return candidates[0] if len(candidates) == 1 else None


def _norm_by_id(norms: Sequence[lb.Norm], norm_id: Any) -> lb.Norm | None:
    for norm in norms:
        if norm.id == norm_id:
            return norm
    return None


def _resolve_source(item: Incoming, corpus: Corpus) -> tuple[lb.Norm | None, str | None]:
    """Norma y `source_id` de un evento de entrada: por `boe_id`, por `source_id` o por la unidad.

    No elige a dedo: si dos normas comparten `boe_id` y no hay `source_id`, se queda sin fuente y el
    evento se responde con una abstención `precepto_no_indexado`.
    """
    norm = _norm_by_boe(item.boe_id, corpus.normas)
    if norm is not None:
        return norm, norm.id
    if item.source_id:
        declared = _norm_by_id(corpus.normas, item.source_id)
        if declared is not None:
            return declared, declared.id
        return None, item.source_id
    if item.boe_id:
        candidates = [unit for unit in corpus.units if unit.boe_id == item.boe_id]
        if candidates:
            return _norm_by_id(corpus.normas, candidates[0].norm_id), candidates[0].norm_id
    return None, None


def _classify_corpus(corpus: Corpus, incoming: Sequence[Incoming]) -> list[dict[str, Any]]:
    """Eventos de las unidades del corpus, o solo de las que piden los eventos de entrada."""
    if not incoming:
        output = [unit_event(unit, classify_unit(unit)) for unit in corpus.units]
        output.extend(
            abstention_event(entry, _norm_by_id(corpus.normas, entry.get("source_id")))
            for entry in corpus.abstenciones
        )
        return output

    by_precepto: dict[tuple[str, str], list[Unit]] = {}
    for unit in corpus.units:
        by_precepto.setdefault((unit.norm_id, unit.precepto_id), []).append(unit)
    # Una abstención se busca por `(fuente, precepto)` y, si no hay una del precepto, por la de la
    # fuente entera: un precepto sin texto no se puede confundir con una fuente sin índice.
    abstenciones: dict[tuple[str | None, str | None], dict[str, Any]] = {}
    for entry in corpus.abstenciones:
        abstenciones[(entry.get("source_id"), entry.get("precepto_id"))] = entry

    output: list[dict[str, Any]] = []
    vistos: set[tuple[str | None, str, tuple[str, ...]]] = set()
    for item in incoming:
        if item.article is None:
            continue
        norm, source_id = _resolve_source(item, corpus)
        key = (source_id, item.article, item.unit_path)
        if key in vistos:
            continue
        vistos.add(key)
        preceptos = by_precepto.get((source_id, item.article)) if source_id else None
        if not preceptos:
            entry = abstenciones.get((source_id, item.article)) or abstenciones.get(
                (source_id, None)
            )
            if entry is not None:
                output.append(abstention_event({**entry, "source_id": source_id}, norm))
            else:
                output.append(
                    request_abstention_event(
                        item,
                        source_id,
                        "precepto_no_indexado",
                        f"`{item.article}` no está en el índice de la fuente",
                    )
                )
            continue
        selected = (
            [unit for unit in preceptos if unit.unit_path == item.unit_path]
            if item.unit_path
            else preceptos
        )
        if not selected:
            output.append(
                request_abstention_event(
                    item,
                    source_id,
                    "unidad_no_existe",
                    f"`{'.'.join(item.unit_path)}` no existe en `{item.article}`",
                )
            )
            continue
        for unit in selected:
            classification = classify_unit(unit)
            classification.evidencia_entrante = list(item.evidence)
            classification.revision_entrante = item.review_required
            output.append(unit_event(unit, classification))
    return output


def run(root: Path, events: list[dict] | None = None) -> list[dict]:
    """Una evento por unidad de las normas fijadas; con eventos de entrada, solo lo que piden.

    Sin eventos se clasifica el corpus entero (es el inventario de etiquetas). Con eventos se
    responde a lo que piden: la unidad si existe, la abstención con su motivo si no.
    """
    corpus = load_corpus(root)
    return _classify_corpus(corpus, _normalise_incoming(events or ()))


# --------------------------------------------------------------------------------------
# Evaluación sobre muestra identificable de IRPF
# --------------------------------------------------------------------------------------

#: Muestra identificable de la LIRPF, leída del texto fijado: artículo, ruta de la unidad, etiqueta
#: que su literal sostiene y el motivo. No se ajusta para cuadrar con el código: si el clasificador
#: discrepa, se mide y se publica el desacuerdo.
MUESTRA_IRPF: tuple[dict[str, Any], ...] = (
    {
        "article": "art-17",
        "unit_path": ("1",),
        "esperado": ("definicion",),
        "nota": "«Se considerarán rendimientos íntegros del trabajo todas las contraprestaciones…»",
    },
    {
        "article": "art-17",
        "unit_path": ("1", "d"),
        "esperado": ("calculo", "excepcion", "revision"),
        "nota": "«Las dietas…, excepto los de locomoción… con los límites que reglamentariamente se establezcan»",
    },
    {
        "article": "art-17",
        "unit_path": ("2", "a", "1"),
        "esperado": ("excepcion", "remision"),
        "nota": "«Las pensiones…, sin perjuicio de lo dispuesto en el artículo 7 de esta Ley»",
    },
    {
        "article": "art-19",
        "unit_path": ("1",),
        "esperado": ("calculo",),
        "nota": "«será el resultado de disminuir el rendimiento íntegro en el importe de los gastos deducibles»",
    },
    {
        "article": "art-19",
        "unit_path": ("2", "f"),
        "esperado": ("calculo", "condicion", "revision"),
        "nota": "«2.000 euros anuales… en las condiciones que reglamentariamente se determinen… se incrementará»",
    },
    {
        "article": "art-24",
        "unit_path": (),
        "esperado": ("calculo", "condicion", "remision"),
        "nota": "«Cuando el adquirente… sea el cónyuge… no podrá ser inferior… el artículo 85»; el "
        "clasificador añade `tramite` por «no hubiera sido notificado al titular», lectura que se "
        "publica como discrepancia y no se ajusta aquí",
    },
    {
        "article": "art-96",
        "unit_path": ("1",),
        "esperado": ("calculo", "condicion", "revision", "tramite"),
        "nota": "«obligados a presentar y suscribir declaración… con los límites y condiciones que reglamentariamente se establezcan»",
    },
    {
        "article": "art-96",
        "unit_path": ("2",),
        "esperado": ("excepcion", "tramite"),
        "nota": "«No obstante, no tendrán que declarar los contribuyentes que obtengan rentas…»",
    },
    {
        "article": "art-96",
        "unit_path": ("2", "a"),
        "esperado": ("calculo",),
        "nota": "«Rendimientos íntegros del trabajo, con el límite de 22.000 euros anuales»",
    },
    {
        "article": "art-96",
        "unit_path": ("3", "a", "1"),
        "esperado": ("calculo", "condicion"),
        "nota": "«Si la suma de las cantidades percibidas… no supera… 1.500 euros anuales»",
    },
    {
        "article": "art-99",
        "unit_path": ("1",),
        "esperado": ("definicion", "revision"),
        "nota": "«tendrán la consideración de deuda tributaria, podrán consistir en»",
    },
    {
        "article": "art-99",
        "unit_path": ("2",),
        "esperado": ("calculo", "condicion", "excepcion", "remision", "revision"),
        "nota": "«a ingresar su importe… en los casos y en la forma que se establezcan… En ningún caso "
        "estarán obligadas… las misiones diplomáticas… el apartado 2 del artículo 24 del texto refundido»",
    },
)


def _unit_key(unit: Unit) -> tuple[str, str, tuple[str, ...]]:
    return (unit.norm_id, unit.precepto_id, unit.unit_path)


def evaluate(
    root: Path, sample: Sequence[dict[str, Any]] | None = None, *, norma: str = "LIRPF_35_2006"
) -> dict[str, Any]:
    """Evalúa la muestra IRPF y mide el corpus entero de esa norma unidad a unidad."""
    entries = list(sample if sample is not None else MUESTRA_IRPF)
    corpus = load_corpus(root, norms=[norma])
    lookup = {_unit_key(unit): unit for unit in corpus.units}
    hits = {label: {"esperadas": 0, "acertadas": 0, "predichas": 0} for label in LABELS}
    evaluated: list[dict[str, Any]] = []
    exactas = 0
    for entry in entries:
        path = tuple(entry.get("unit_path") or ())
        esperado = tuple(entry["esperado"])
        unit = lookup.get((norma, entry["article"], path))
        for label in esperado:
            hits[label]["esperadas"] += 1
        if unit is None:
            evaluated.append(
                {
                    "article": entry["article"],
                    "unit_path": list(path),
                    "esperado": list(esperado),
                    "obtenido": None,
                    "faltan": list(esperado),
                    "sobran": [],
                    "coincide": False,
                    "motivo": "unidad_no_indexada",
                    "nota": entry.get("nota", ""),
                }
            )
            continue
        classification = classify_unit(unit)
        obtenido = classification.labels
        for label in obtenido:
            hits[label]["predichas"] += 1
        for label in esperado:
            if label in obtenido:
                hits[label]["acertadas"] += 1
        coincide = set(obtenido) == set(esperado)
        exactas += 1 if coincide else 0
        evaluated.append(
            {
                "article": entry["article"],
                "unit_path": list(path),
                "esperado": list(esperado),
                "obtenido": list(obtenido),
                "faltan": sorted(set(esperado) - set(obtenido)),
                "sobran": sorted(set(obtenido) - set(esperado)),
                "coincide": coincide,
                "linea": unit.linea,
                "literal": unit.text.split("\n")[0][:SNIPPET_MAX],
                "nota": entry.get("nota", ""),
            }
        )

    metricas = {}
    for label in LABELS:
        esperadas = hits[label]["esperadas"]
        acertadas = hits[label]["acertadas"]
        predichas = hits[label]["predichas"]
        metricas[label] = {
            "esperadas": esperadas,
            "predichas": predichas,
            "acertadas": acertadas,
            "cobertura": round(acertadas / esperadas, 4) if esperadas else None,
            "precision": round(acertadas / predichas, 4) if predichas else None,
        }

    total = len(entries)
    return {
        "schema": SCHEMA,
        "muestra": {
            "identificable": True,
            "norma": norma,
            "unidades": total,
            "coinciden": exactas,
            "acuerdo": round(exactas / total, 4) if total else None,
            "umbral": STRICT_AGREEMENT,
            "etiquetas": metricas,
            "unidades_evaluadas": evaluated,
        },
        "medicion": measure(corpus, norma),
    }


def measure(corpus: Corpus, norma: str = "LIRPF_35_2006") -> dict[str, Any]:
    """Medición de todas las unidades de una norma: reparto por etiqueta y contraste de ejes."""
    units = [unit for unit in corpus.units if unit.norm_id == norma]
    por_etiqueta = {label: 0 for label in LABELS}
    reparto: dict[str, int] = {}
    abstenciones = 0
    revision = 0
    sin_etiqueta = 0
    etiquetadas = 0
    por_granularidad = {"articulo": 0, "apartado": 0, "letra": 0, "ordinal": 0}
    unidades_sin_eje = {label: 0 for label in GAP_DE_ETIQUETA}
    etiquetas_nuevas = {label: 0 for label in SIN_EJE_EN_BACKLOG}
    preceptos: dict[str, dict[str, Any]] = {}

    for unit in units:
        classification = classify_unit(unit)
        estado = preceptos.setdefault(
            unit.precepto_id, {"gaps": set(unit.gaps), "labels": set()}
        )
        estado["labels"].update(classification.labels)
        if classification.abstencion:
            abstenciones += 1
            continue
        if classification.review_required:
            revision += 1
        if classification.sin_etiqueta:
            sin_etiqueta += 1
        else:
            etiquetadas += 1
        reparto[str(len(classification.labels))] = (
            reparto.get(str(len(classification.labels)), 0) + 1
        )
        for label in classification.labels:
            por_etiqueta[label] += 1
        granularidad = (
            "articulo"
            if not unit.unit_path
            else "apartado"
            if len(unit.unit_path) == 1
            else "letra"
            if len(unit.unit_path) == 2
            else "ordinal"
        )
        por_granularidad[granularidad] += 1
        gaps = set(unit.gaps)
        for label, gap in GAP_DE_ETIQUETA.items():
            if label in classification.labels and gap not in gaps:
                unidades_sin_eje[label] += 1
        for label in SIN_EJE_EN_BACKLOG:
            if label in classification.labels:
                etiquetas_nuevas[label] += 1

    ejes_sin_unidad = {label: [] for label in GAP_DE_ETIQUETA}
    preceptos_con_eje = {label: 0 for label in GAP_DE_ETIQUETA}
    for precepto_id, estado in sorted(preceptos.items()):
        for label, gap in GAP_DE_ETIQUETA.items():
            if gap not in estado["gaps"]:
                continue
            preceptos_con_eje[label] += 1
            if label not in estado["labels"]:
                ejes_sin_unidad[label].append(precepto_id)

    return {
        "norma": norma,
        "unidades": len(units),
        "preceptos": len(preceptos),
        "etiquetadas": etiquetadas,
        "sin_etiqueta": sin_etiqueta,
        "abstenciones": abstenciones,
        "revision_required": revision,
        "por_etiqueta": por_etiqueta,
        "etiquetas_por_unidad": dict(sorted(reparto.items())),
        "por_granularidad": por_granularidad,
        "etiquetas_nuevas": etiquetas_nuevas,
        "unidades_sin_eje_del_precepto": unidades_sin_eje,
        "preceptos_con_eje": preceptos_con_eje,
        "ejes_sin_unidad": {
            label: {"preceptos": len(items), "muestra": items[:5]}
            for label, items in ejes_sin_unidad.items()
        },
    }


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
        data = data.get("events") or []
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
        prog="lg_inv_clasifica.py",
        description="Clasificación por unidad con etiquetas múltiples (INV19 6/12).",
    )
    parser.add_argument(
        "command",
        nargs="?",
        default="run",
        choices=("run", "unidades", "evalua"),
        help="run: unidades y abstenciones; unidades: solo unidades; evalua: muestra IRPF",
    )
    parser.add_argument(
        "--root", default=".", help="raíz del repo (por defecto, el directorio actual)"
    )
    parser.add_argument(
        "--norma",
        action="append",
        default=None,
        help="limita a una norma fijada (repetible: --norma LIRPF_35_2006)",
    )
    parser.add_argument(
        "--events", default=None, help="JSON con eventos de otros módulos ('-' para stdin)"
    )
    parser.add_argument("--pretty", action="store_true", help="JSON con indentación")
    parser.add_argument(
        "--solo-etiquetadas",
        action="store_true",
        help="solo unidades con alguna etiqueta (descarta las vacías y las abstenciones)",
    )
    parser.add_argument(
        "--fail-on-review",
        action="store_true",
        help="sale con 1 si algún evento devuelto tiene review_required",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="en `evalua`, sale con 1 si la muestra no alcanza el umbral",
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

    if args.command == "evalua":
        report = evaluate(root)
        _dump(report, args.pretty)
        acuerdo = report["muestra"]["acuerdo"] or 0.0
        if args.strict and acuerdo < report["muestra"]["umbral"]:
            return 1
        return 0

    corpus = load_corpus(root, norms=args.norma)
    if corpus.omitidas:
        # Un `--norma` que no está en el `MANIFEST` no se ignora: se para con su nombre, porque un
        # inventario vacío se leería como «esa norma no tiene unidades» y no es lo mismo.
        return _usage_error(
            "norma no fijada en `sources/MANIFEST.json`: "
            + ", ".join(str(entry["norma"]) for entry in corpus.omitidas)
        )
    output = _classify_corpus(corpus, _normalise_incoming(events))
    if args.command == "unidades":
        output = [event for event in output if event["payload"].get("tipo") == "unidad"]
    if args.solo_etiquetadas:
        output = [
            event
            for event in output
            if event["payload"].get("tipo") == "unidad" and event["payload"].get("etiquetas")
        ]
    _dump(output, args.pretty)
    if args.fail_on_review and any(event["review_required"] for event in output):
        return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
