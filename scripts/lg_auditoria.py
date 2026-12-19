#!/usr/bin/env python3
"""Auditoría de divergencias entre las fuentes fijadas y los módulos Catala (línea LG19).

El auditor no formaliza Derecho ni ejecuta Catala: lee el texto consolidado de ``sources/`` y el
texto de los módulos de ``src/``, extrae **de los dos lados los mismos hechos normativos**
—importes, porcentajes, edades, fechas, límites inclusivos, plazos, excepciones y redondeos— y
publica una divergencia por cada hecho que no casa, con el fichero y la línea de las dos
evidencias. Es la herramienta del rol 3 (``AGENTS.md`` §2) para el diff de un módulo, no una
puerta de CI y no un sustituto de la lectura: el auditor **enseña la evidencia y la deja a la
vista**, no declara validado nada.

Lo que **no** hace, porque otro lo hace mejor y duplicarlo solo produciría ruido:

- **Texto literal.** Que el BOE copiado en un módulo sea idéntico al de ``sources/`` lo comprueba
  ``scripts/check_legal_text.py`` (similitud de párrafos y redacción 2027). Aquí el texto solo se
  usa como fuente de hechos numéricos y de su ubicación.
- **Fronteras del backlog.** ``scripts/check_boundaries.py`` contrasta los umbrales declarados por
  el Planner; este script no lee backlogs, compara con la ley.
- **Compilación.** Nada de ``clerk``: ``run(root, events)`` es offline y determinista.

## Indicicios y errores

Un **error** es una contradicción que el script demuestra con las dos evidencias delante. Solo hay
dos familias, y las dos se atan por el **valor** del hecho, no por una interpretación del texto:

- ``limite_inclusivo_contradicho``: el precepto califica un importe con un cuantificador («no
  supere los 8.000 euros», «superiores a 8.000 euros») y las comparaciones del módulo con ese mismo
  importe no cubren la frontera que el precepto fija. ``< 8.000`` junto a ``> 8.000`` deja el 8.000
  exacto fuera de las dos ramas aunque uno de los operadores «parezca» el correcto.
- ``escala_divergente``: la tabla del artículo y la escala del módulo tienen los mismos tramos y un
  tipo distinto, tramo a tramo.

Un **indicio** es una señal que exige mirada humana: un importe del artículo que no aparece
modelado, un valor del código sin respaldo literal, un porcentaje o una edad que no casan en un
precepto con varios supuestos, una tabla y una escala con distinto número de tramos, un plazo que
no se reconoce, una excepción del BOE sin ``label``/``exception``, un producto encadenado sobre
``money``. Un **info** es contexto (cobertura por apartado, módulo sin fuente fijada) y no pide
revisión.

La diferencia no es cosmética: un error es un defecto del módulo y un indicio es una pregunta.
Los valores que el código escribe pueden ser un agregado calculado, o de otro apartado del mismo
precepto, y un módulo implementa **parte** de un artículo: convertir eso en error obligaría a
inventar una regla que el BOE no sostiene y a acusar en falso. El error se reserva para lo que se
puede probar sin leer la intención del Coder; todo lo demás se publica como indicio con su
evidencia, para que el auditor del rol 3 lo cierre leyendo.

## Fronteras y convenciones que el auditor respeta

- **``ADR 002`` / ``ADR 003`` §1.3.** «Edad superior a N años» y «mayor de N años» se modelan como
  ``completed_age >= N``. Una comparación estricta (``> N``) sobre una edad es un indicio
  (``edad_lectura_estricta``), nunca un error, y «igual o superior a N» con ``> N`` sí es error.
- **``ADR 003`` §3.d.1.** Un solo redondeo: dos productos o divisiones sobre ``money`` en la misma
  definición son un indicio (``redondeo_encadenado``), no un error, porque solo el caso concreto
  con fracción de céntimo decide si el resultado cambia.
- **Notas de consolidación.** Las líneas ``> <small>`` de ``sources/`` (reformas, efectos 2027,
  vigencias exclusivas) **no** son hechos del precepto y no se extraen: una fecha de la nota no es
  una fecha del artículo.
- **1:1 o nada.** Los errores de valor solo se emiten cuando el emparejamiento es único. Con dos
  importes a cada lado el script no sabe cuál es cuál y baja a indicio, porque un error falso
  cuesta más que un indicio que se descarta leyendo.
- **Vigencia.** Para un precepto declarado en el ``use_for`` de una instantánea ``snapshot_of``
  (la redacción pre2027 del mismo ejercicio) se compara contra **esa** instantánea: es el texto
  que rige en el ejercicio. Las instantáneas ``historical_of`` (otro ejercicio) no se usan.

## Contrato

```python
run(root: pathlib.Path, events: list[dict]) -> list[dict]
```

Añade sus eventos a ``events`` y devuelve la misma lista. Cada evento:

| Clave | Contenido |
| :--- | :--- |
| ``kind`` | ``"auditoria"`` (nombre del módulo sin el prefijo ``lg_``). |
| ``boe_id`` | ``BOE-A-…`` de la norma fijada, o ``null`` si el módulo no resuelve a una fuente. |
| ``article`` | ``"58"``, ``"DA 61.ª"`` o ``null`` en los eventos de módulo. |
| ``tax_year`` | Ejercicio de la fuente (``2026``) o ``null``. |
| ``source_commit`` | Commit de ``legalize-es`` fijado en el ``MANIFEST``, o ``null``. |
| ``evidence`` | Lista de ``ruta:línea: fragmento`` de las dos partes del hallazgo. |
| ``review_required`` | ``true`` en errores e indicios; ``false`` en los eventos ``info``. |
| ``payload`` | Objeto con ``clase``, ``severidad``, ``concepto``, ``valores`` y el detalle. Ver ``docs/lg_auditoria.md``. |

Los eventos ``cobertura`` (uno por módulo, con el estado de cada apartado del precepto) y
``resumen`` (recuento por clase y severidad) son los únicos con ``article: null`` y
``review_required: false``.

## Uso

```bash
python3 scripts/lg_auditoria.py                                  # informe de texto, todo el repo
python3 scripts/lg_auditoria.py --json                           # eventos JSON (lista)
python3 scripts/lg_auditoria.py --module src/lirpf/2026/state_gross_tax.catala_en.md
python3 scripts/lg_auditoria.py --severidad error --fail-on error
python3 scripts/lg_auditoria.py --clase importe_divergente --json
```

Códigos de salida: ``0`` sin hallazgos del nivel pedido, ``1`` con hallazgos del nivel pedido,
``2`` error de uso o de lectura.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Callable, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]

KIND = "auditoria"

ERROR = "error"
INDICIO = "indicio"
INFO = "info"
SEVERIDADES = (ERROR, INDICIO, INFO)

# Clases de hallazgo. El prefijo es la familia de hecho normativo del ticket LG19.
CLASES = (
    # importes
    "importe_divergente",
    "importe_no_modelado",
    "importe_sin_respaldo",
    # porcentajes
    "porcentaje_divergente",
    "tasa_no_modelada",
    "tasa_sin_respaldo",
    "escala_divergente",
    "escala_tramos_distintos",
    # edades
    "edad_divergente",
    "edad_no_modelada",
    "edad_lectura_estricta",
    "umbral_edad_contradicho",
    # fechas
    "fecha_divergente",
    "fecha_no_modelada",
    "fecha_sin_respaldo",
    # límites inclusivos
    "limite_inclusivo_contradicho",
    "limite_sin_modelar",
    # plazos
    "plazo_no_modelado",
    # excepciones
    "excepcion_no_modelada",
    "excepcion_sin_respaldo",
    # redondeos
    "redondeo_encadenado",
    # contexto (info)
    "articulo_sin_codigo",
    "cita_sin_fuente",
    "cobertura",
    "resumen",
)

# ---------------------------------------------------------------------------
# Números en castellano
# ---------------------------------------------------------------------------

RE_NUM = r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?"
RE_IMPORTE = re.compile(rf"(?<![\d.,])({RE_NUM})\s*(?:euros?|€)(?![a-záéíóúñ])", re.IGNORECASE)
RE_TASA = re.compile(rf"(?<![\d.,])({RE_NUM})\s*(?:por\s+ciento|por\s+100|%)", re.IGNORECASE)

_MESES = (
    "enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|"
    "diciembre"
)
RE_FECHA_TEXTO = re.compile(rf"\b(\d{{1,2}})\s+de\s+({_MESES})\s+de\s+(\d{{4}})\b", re.IGNORECASE)

RE_UNIDAD_PLAZO = re.compile(
    r"\b(años?|d[ií]as?|meses|semanas?|ejercicios?|per[íi]odos\s+impositivos|horas?)\b",
    re.IGNORECASE,
)
RE_PLAZO_SIGUIENTES = re.compile(rf"(?<![\d.,])({RE_NUM})\s+(siguientes|anteriores|precedentes)\b",
                                 re.IGNORECASE)

RE_EXCEPCION = re.compile(
    r"\b(salvo|excepto|excepci[oó]n|con\s+excepci[oó]n\s+de|a\s+excepci[oó]n\s+de|"
    r"no\s+obstante|sin\s+perjuicio)\b",
    re.IGNORECASE,
)

RE_EDAD_CONTEXTO = re.compile(
    r"\b(edad|edades|mayor|mayores|menor|menores|superior|superiores|inferior|inferiores|"
    r"cumplid[oa]s?|cumpla|cumplidos|desde\s+los|hasta\s+los|antes\s+de\s+los|"
    r"despu[ée]s\s+de\s+los|tenga|tengan|haya\s+cumplido|de\s+edad)\b",
    re.IGNORECASE,
)


def parse_es_number(texto: str) -> Decimal | None:
    """Lee un número en formato castellano (``8.000``, ``1.234,56``, ``9,5``, ``0.1925``)."""
    limpio = texto.strip().replace(" ", "").rstrip("%€")
    if not limpio:
        return None
    negativo = limpio.startswith("-")
    if negativo:
        limpio = limpio[1:]
    if not limpio or not re.fullmatch(r"[\d.,]+", limpio):
        return None
    if "," in limpio:
        entero, _, decimales = limpio.partition(",")
        entero = entero.replace(".", "")
        if not entero.isdigit() or not decimales.isdigit():
            return None
        valor = Decimal(f"{entero}.{decimales}")
    elif "." in limpio:
        partes = limpio.split(".")
        if len(partes[0]) <= 3 and partes[0].isdigit() and all(
            len(p) == 3 and p.isdigit() for p in partes[1:]
        ):
            valor = Decimal("".join(partes))
        else:
            try:
                valor = Decimal(limpio)
            except InvalidOperation:
                return None
    elif limpio.isdigit():
        valor = Decimal(limpio)
    else:
        return None
    return -valor if negativo else valor


def parse_money_literal(texto: str) -> Decimal | None:
    """Lee un literal de ``money`` de Catala, que usa la convención inglesa (``$5,550.00``)."""
    limpio = texto.strip().lstrip("$").replace(" ", "")
    if not limpio or not re.fullmatch(r"[\d.,]+", limpio):
        return None
    if "," in limpio:
        entero, _, decimales = limpio.partition(".")
        entero = entero.replace(",", "")
        if not entero.isdigit() or (decimales and not decimales.isdigit()):
            return None
        return Decimal(f"{entero}.{decimales}") if decimales else Decimal(entero)
    try:
        return Decimal(limpio)
    except InvalidOperation:
        return None


_ES_PALABRAS = {
    "un": 1, "uno": 1, "una": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6,
    "siete": 7, "ocho": 8, "nueve": 9, "diez": 10, "once": 11, "doce": 12, "trece": 13,
    "catorce": 14, "quince": 15, "dieciséis": 16, "dieciseis": 16, "diecisiete": 17,
    "dieciocho": 18, "diecinueve": 19, "veinte": 20, "veintiuno": 21, "veintiún": 21,
    "veintiuna": 21, "veintidós": 22, "veintidos": 22, "veintitrés": 23, "veintitres": 23,
    "veinticuatro": 24, "veinticinco": 25, "veintiséis": 26, "veintiseis": 26,
    "veintisiete": 27, "veintiocho": 28, "veintinueve": 29, "treinta": 30, "cuarenta": 40,
    "cincuenta": 50, "sesenta": 60, "setenta": 70, "ochenta": 80, "noventa": 90, "cien": 100,
    "ciento": 100, "doscientos": 200, "doscientas": 200, "trescientos": 300,
    "trescientas": 300, "cuatrocientos": 400, "cuatrocientas": 400, "quinientos": 500,
    "quinientas": 500, "seiscientos": 600, "seiscientas": 600, "setecientos": 700,
    "setecientas": 700, "ochocientos": 800, "ochocientas": 800, "novecientos": 900,
    "novecientas": 900,
}
RE_PALABRA_NUM = re.compile(
    r"\b(?:"
    + "|".join(sorted(_ES_PALABRAS, key=len, reverse=True))
    + r")(?:\s+(?:y\s+)?(?:"
    + "|".join(sorted(_ES_PALABRAS, key=len, reverse=True))
    + r")){0,3}\b",
    re.IGNORECASE,
)


def palabras_a_entero(texto: str) -> int | None:
    """Suma un número escrito con palabras («veinticinco», «ciento veinte»)."""
    palabras = [p for p in re.split(r"[\s]+", texto.strip().lower()) if p and p != "y"]
    if not palabras:
        return None
    total = 0
    for palabra in palabras:
        valor = _ES_PALABRAS.get(palabra)
        if valor is None:
            return None
        total += valor
    return total or None


def _numero_antes(texto: str) -> tuple[Decimal, int] | None:
    """Último número (cifras o palabras) que termina el fragmento, con su posición de inicio."""
    recorte = texto.rstrip()
    if not recorte:
        return None
    cifra = re.search(rf"(?<![\d.,])({RE_NUM})$", recorte)
    if cifra:
        valor = parse_es_number(cifra.group(1))
        if valor is not None:
            return valor, cifra.start(1)
    for candidato in RE_PALABRA_NUM.finditer(recorte):
        if candidato.end() != len(recorte):
            continue
        entero = palabras_a_entero(candidato.group(0))
        if entero is not None:
            return Decimal(entero), candidato.start()
    return None


# ---------------------------------------------------------------------------
# Cuantificadores → operador exigido
# ---------------------------------------------------------------------------

# (patrón, operador exigido). El orden importa: las formas compuestas («no superior a»,
# «igual o superior a») van antes que las simples («superior a»).
CUANTIFICADORES: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"igual(?:es)?\s+o\s+superior(?:es)?\s+al?\b", re.IGNORECASE), "ge"),
    (re.compile(r"igual(?:es)?\s+o\s+inferior(?:es)?\s+al?\b", re.IGNORECASE), "le"),
    (re.compile(r"no\s+superior(?:es)?\s+al?\b", re.IGNORECASE), "le"),
    (re.compile(r"no\s+inferior(?:es)?\s+al?\b", re.IGNORECASE), "ge"),
    (re.compile(r"sin\s+superar\b", re.IGNORECASE), "le"),
    (re.compile(r"como\s+m[áa]ximo\b|m[áa]ximo\s+de\b", re.IGNORECASE), "le"),
    (re.compile(r"\bhasta\b", re.IGNORECASE), "le"),
    (re.compile(r"\bno\s+(?:exceda|excedan|supere|superen|rebase|rebasen)\b",
                re.IGNORECASE), "le"),
    (re.compile(r"superior(?:es)?\s+al?\b", re.IGNORECASE), "gt"),
    (re.compile(r"mayor(?:es)?\s+de\b|\bmayor(?:es)?\s+que\b", re.IGNORECASE), "gt"),
    (re.compile(r"m[áa]s\s+de\b", re.IGNORECASE), "gt"),
    (re.compile(r"exceda(?:n)?\s+de\b|supere(?:n)?\b", re.IGNORECASE), "gt"),
    (re.compile(r"inferior(?:es)?\s+al?\b", re.IGNORECASE), "lt"),
    (re.compile(r"menor(?:es)?\s+de\b|\bmenor(?:es)?\s+que\b", re.IGNORECASE), "lt"),
    (re.compile(r"menos\s+de\b", re.IGNORECASE), "lt"),
)

# Operadores que puede escribir el código para una frontera. Cada cuantificador admite su lectura
# directa y su lectura negada —`x > 8.000` y `<= 8.000` son la misma frontera vista por los dos
# lados—, y nada más: `< 8.000` junto a `> 8.000` deja el 8.000 exacto fuera de las dos ramas
# aunque uno de los dos operadores «parezca» el correcto.
OPERADORES_ACEPTABLES = {
    "ge": frozenset({">=", "<"}),
    "le": frozenset({"<=", ">"}),
    "gt": frozenset({">", "<="}),
    "lt": frozenset({"<", ">="}),
}
OPERADOR_TEXTO = {"ge": ">=", "le": "<=", "gt": ">", "lt": "<"}
# El mismo criterio para las edades, más la lectura inclusiva que impone el ADR 002.
OPERADORES_EDAD = {
    "gt": frozenset({">=", ">", "<"}),
    "ge": frozenset({">=", "<"}),
    "lt": frozenset({"<", ">="}),
    "le": frozenset({"<=", ">"}),
}


# Ventana máxima (en caracteres) entre el cuantificador y el número al que califica. Un
# cuantificador más lejos pertenece a otro importe de la misma frase: «superiores a 8.000 euros,
# de: 2.400 euros» no dice que 2.400 sea un tope.
VENTANA_CUANTIFICADOR = 26


def cuantificador_antes(texto: str) -> str | None:
    """Cuantificador del precepto pegado a la izquierda del número.

    Se exige que entre el cuantificador y el número no haya otro número: si lo hay, el
    cuantificador califica a ese otro importe y no a este.
    """
    recorte = texto[-VENTANA_CUANTIFICADOR:] if len(texto) > VENTANA_CUANTIFICADOR else texto
    mejor: tuple[int, str] | None = None
    for patron, operador in CUANTIFICADORES:
        for encontrado in patron.finditer(recorte):
            cola = recorte[encontrado.end():]
            if re.search(r"\d", cola):
                continue
            if mejor is None or encontrado.end() > mejor[0]:
                mejor = (encontrado.end(), operador)
    return mejor[1] if mejor else None


# ---------------------------------------------------------------------------
# Fuentes fijadas
# ---------------------------------------------------------------------------

# «Artículo 10 ter» y «Artículo 3 bis» son preceptos distintos del 10 y del 3: la clave lleva el
# ordinal, igual que en la cita («art. 10 ter»). Sin sufijo, el índice del fichero se queda con el
# último que aparece y el auditor compara el módulo contra el artículo equivocado.
ORDINALES = ("bis", "ter", "quater", "quinquies", "sexies", "septies", "octies", "nonies",
             "decies", "undecies", "duodecies")
RE_ORDINAL = "|".join(ORDINALES)
# El número puede llevar un guion («Artículo 110-1» del decreto aragonés) y, además, un ordinal
# («Artículo 10 ter»). Los dos forman parte de la clave del precepto.
RE_ENCABEZADO_ARTICULO = re.compile(
    rf"^#{{2,6}}\s+Art[íi]culo\s+(\d{{1,3}}(?:-\d{{1,2}})?)(?:\s+({RE_ORDINAL})\b)?(.*)$",
    re.IGNORECASE,
)
RE_ENCABEZADO_DISPOSICION = re.compile(
    r"^#{2,6}\s+Disposici[oó]n\s+(adicional|transitoria|final|derogatoria)\s+"
    r"(?:(\d{1,3})|([a-záéíóúñ]+))",
    re.IGNORECASE,
)
RE_APARTADO = re.compile(r"^(\d{1,2})\\?\.\s+\S")

_PREFIJOS_NO_UTILES = ("#", ">", "<", "!", "|")


@dataclass(frozen=True)
class Apartado:
    clave: str
    linea: int
    fin: int
    texto: str
    # Filas de tabla del apartado con la línea en la que están escritas: el texto corrido las
    # descarta (no son prosa) pero la escala de un impuesto se lee justo de ahí, y la evidencia de
    # un tipo de tramo tiene que citar su fila y no el encabezado del artículo.
    filas: tuple[tuple[int, str], ...] = ()
    # Pares ``(desplazamiento, línea)`` de cada trozo de ``texto``: permiten publicar un hecho con
    # la línea en la que está escrito y no con la primera del apartado cuando el párrafo ocupa
    # varias líneas del fichero.
    origen: tuple[tuple[int, int], ...] = ()


@dataclass(frozen=True)
class ArticuloFuente:
    clave: str
    etiqueta: str
    numero: int | None
    norma: str
    fichero: str
    linea: int
    apartados: tuple[Apartado, ...]


@dataclass(frozen=True)
class Hecho:
    """Hecho normativo extraído de ``sources/``."""

    clase: str
    valor: Decimal
    unidad: str
    fichero: str
    linea: int
    texto: str
    apartado: str
    cuantificador: str | None


def _texto_util(lineas: Sequence[tuple[int, str]]) -> list[tuple[int, str]]:
    utiles: list[tuple[int, str]] = []
    for numero, linea in lineas:
        limpia = linea.strip()
        if not limpia:
            continue
        if limpia.startswith(_PREFIJOS_NO_UTILES):
            continue
        utiles.append((numero, clean_inline(linea)))
    return utiles


def clean_inline(linea: str) -> str:
    """Quita el énfasis Markdown que no cambia el texto legal."""
    return linea.replace("**", "").replace("_", "")


RE_NUMERO_PARTIDO = re.compile(r"(\d)\.\s+(\d{3})(?!\d)")
RE_DECIMAL_PARTIDO = re.compile(r"(\d),\s+(\d{2})(?!\d)")


def _unir_lineas(utiles: Sequence[tuple[int, str]]) -> tuple[str, tuple[tuple[int, int], ...]]:
    """Une las líneas de un párrafo sin romper las cifras partidas por el salto de línea.

    Devuelve el texto y el mapa ``(desplazamiento, línea)`` de cada trozo, para que un hecho
    extraído del párrafo se publique con la línea en la que está escrito: la primera línea del
    apartado no es la línea del importe cuando el párrafo ocupa cinco.
    """
    partes: list[str] = []
    origen: list[tuple[int, int]] = []
    desplazamiento = 0
    for numero, texto in utiles:
        if partes:
            desplazamiento += 1
        origen.append((desplazamiento, numero))
        partes.append(texto)
        desplazamiento += len(texto)
    return _coser_cifras(" ".join(partes), origen)


def _coser_cifras(
    texto: str, origen: list[tuple[int, int]]
) -> tuple[str, tuple[tuple[int, int], ...]]:
    """Pega las cifras que el salto de línea partió y arrastra el mapa de líneas con el texto."""
    for patron, reemplazo in ((RE_NUMERO_PARTIDO, r"\1.\2"), (RE_DECIMAL_PARTIDO, r"\1,\2")):
        for encontrado in reversed(list(patron.finditer(texto))):
            nuevo = encontrado.expand(reemplazo)
            sobra = (encontrado.end() - encontrado.start()) - len(nuevo)
            texto = texto[: encontrado.start()] + nuevo + texto[encontrado.end():]
            if sobra:
                origen = [
                    (inicio if inicio <= encontrado.start() else inicio - sobra, linea)
                    for inicio, linea in origen
                ]
    return texto, tuple(origen)


def _linea_en(apartado: Apartado, posicion: int) -> int:
    """Línea del fichero en la que está escrita esa posición del texto del apartado."""
    linea = apartado.linea
    for inicio, numero in apartado.origen:
        if inicio > posicion:
            break
        linea = numero
    return linea


def _fragmento_en_linea(apartado: Apartado, linea: int, maximo: int = 160) -> str:
    """Texto del apartado escrito en esa línea, recortado para la evidencia."""
    trozos = apartado.origen
    for indice, (inicio, numero) in enumerate(trozos):
        if numero != linea:
            continue
        fin = trozos[indice + 1][0] - 1 if indice + 1 < len(trozos) else len(apartado.texto)
        return apartado.texto[inicio:fin].strip()[:maximo]
    return apartado.texto.strip()[:maximo]


def _agrupar_apartados(lineas: Sequence[tuple[int, str]]) -> tuple[Apartado, ...]:
    grupos: list[list[tuple[int, str]]] = []
    claves: list[str] = []
    for numero, linea in lineas:
        encontrado = RE_APARTADO.match(linea)
        if encontrado:
            grupos.append([])
            claves.append(encontrado.group(1))
        elif not grupos:
            grupos.append([])
            claves.append("encabezado")
        grupos[-1].append((numero, linea))
    apartados: list[Apartado] = []
    for clave, grupo in zip(claves, grupos):
        utiles = _texto_util(grupo)
        filas = tuple(
            (numero, clean_inline(texto).strip())
            for numero, texto in grupo
            if texto.strip().startswith("|")
        )
        if not utiles and not filas:
            continue
        texto, origen = _unir_lineas(utiles)
        apartados.append(
            Apartado(
                clave=clave,
                linea=utiles[0][0] if utiles else grupo[0][0],
                fin=utiles[-1][0] if utiles else grupo[-1][0],
                texto=texto,
                filas=filas,
                origen=origen,
            )
        )
    return tuple(apartados)


def indexar_fuente(norma: "NormaFuente", root: Path) -> dict[str, ArticuloFuente]:
    """Índice ``clave → artículo`` de una fuente fijada. Recorre el fichero una sola vez."""
    ruta = root / norma.local_path
    try:
        texto = ruta.read_text(encoding="utf-8")
    except OSError:
        return {}
    lineas = texto.splitlines()
    indice: dict[str, ArticuloFuente] = {}
    actual: tuple[str, str, int, int] | None = None  # clave, etiqueta, número, línea

    def cerrar(fin: int) -> None:
        nonlocal actual
        if actual is None:
            return
        clave, etiqueta, numero, linea = actual
        cuerpo = [(n, lineas[n - 1]) for n in range(linea, fin + 1)]
        apartados = _agrupar_apartados(cuerpo)
        if apartados:
            indice[clave] = ArticuloFuente(
                clave=clave,
                etiqueta=etiqueta,
                numero=numero,
                norma=norma.id,
                fichero=norma.local_path,
                linea=linea,
                apartados=apartados,
            )
        actual = None

    for numero, linea in enumerate(lineas, start=1):
        articulo = RE_ENCABEZADO_ARTICULO.match(linea)
        disposicion = None if articulo else RE_ENCABEZADO_DISPOSICION.match(linea)
        if not articulo and not disposicion:
            continue
        cerrar(numero - 1)
        if articulo:
            numero_articulo = articulo.group(1)
            valor = int(numero_articulo.split("-")[0])
            sufijo = (articulo.group(2) or "").lower()
            clave = f"art-{numero_articulo}" + (f"-{sufijo}" if sufijo else "")
            actual = (clave, linea.strip("# ").strip(), valor, numero)
        else:
            tipo = disposicion.group(1).lower()
            sigla = {"adicional": "DA", "transitoria": "DT", "final": "DF", "derogatoria": "DD"}
            if disposicion.group(2):
                numero_disp = int(disposicion.group(2))
            else:
                numero_disp = palabras_a_entero(disposicion.group(3)) or 0
            actual = (
                f"{sigla[tipo]}-{numero_disp}",
                f"Disposición {tipo} {numero_disp}",
                numero_disp,
                numero,
            )
    cerrar(len(lineas))
    return indice


@dataclass(frozen=True)
class NormaFuente:
    id: str
    boe_id: str | None
    tax_year: int | None
    local_path: str
    commit: str | None
    snapshot_of: str | None = None
    use_for: tuple[str, ...] = ()


@dataclass
class Manifiesto:
    normas: dict[str, NormaFuente]
    # (norma, clave de artículo) → id de la instantánea que rige ese precepto en el ejercicio
    instantaneas: dict[tuple[str, str], str]

    def norma(self, identificador: str) -> NormaFuente | None:
        return self.normas.get(identificador)


RE_USE_FOR = re.compile(
    r"^\s*([A-Za-zÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ .]*?)\s+"
    r"(art\.?|artículo|DA|disposición\s+adicional)\s+(\d{1,3})",
    re.IGNORECASE,
)


def cargar_manifiesto(root: Path) -> Manifiesto:
    ruta = root / "sources" / "MANIFEST.json"
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return Manifiesto(normas={}, instantaneas={})
    normas: dict[str, NormaFuente] = {}
    for entrada in datos.get("norms", []):
        identificador = entrada.get("id")
        if not identificador:
            continue
        normas[identificador] = NormaFuente(
            id=identificador,
            boe_id=entrada.get("boe_id"),
            tax_year=entrada.get("tax_year"),
            local_path=entrada.get("local_path", ""),
            commit=entrada.get("commit"),
            snapshot_of=entrada.get("snapshot_of"),
            use_for=tuple(entrada.get("use_for") or ()),
        )
    instantaneas: dict[tuple[str, str], str] = {}
    for norma in normas.values():
        if not norma.snapshot_of:
            continue
        for declaracion in norma.use_for:
            encontrado = RE_USE_FOR.match(declaracion)
            if not encontrado:
                continue
            base = norma.snapshot_of
            clave = f"art-{int(encontrado.group(3))}"
            instantaneas.setdefault((base, clave), norma.id)
    return Manifiesto(normas=normas, instantaneas=instantaneas)


# ---------------------------------------------------------------------------
# Hechos de la fuente
# ---------------------------------------------------------------------------

_MESES_NUMERO = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7,
    "agosto": 8, "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12,
}


def _fecha_iso(dia: str, mes: str, anio: str) -> str:
    return f"{int(anio):04d}-{_MESES_NUMERO[mes.lower()]:02d}-{int(dia):02d}"


# Ventana máxima (en caracteres) entre una palabra de edad y el número de años al que califica.
VENTANA_EDAD = 24
# Marcadores que convierten «N años» en un plazo y no en una edad.
RE_MARCA_PLAZO = re.compile(
    r"\b(durante|plazo|dentro\s+de|transcurrid|desde\s+hace|los\s+[uú]ltimos|"
    r"en\s+los|por\s+un\s+per[íi]odo|per[íi]odo\s+de|antigüedad|al\s+menos)\b",
    re.IGNORECASE,
)


def _es_edad(texto: str, posicion: int) -> tuple[bool, str | None]:
    """¿El «N años» que empieza en ``posicion`` es una edad? Y con qué cuantificador.

    Una edad exige una palabra de edad **pegada** al número («menores de 3 años», «mayor de 65
    años»): un «años» suelto es un plazo, y confundirlos produce errores falsos. Si en la ventana
    hay un marcador de plazo («durante», «los últimos», «al menos»), gana el plazo.
    """
    antes = texto[max(0, posicion - VENTANA_EDAD): posicion]
    if RE_MARCA_PLAZO.search(antes):
        return False, None
    if re.search(r"\d", antes):
        # Otro número en la ventana: la palabra de edad no califica a este.
        return False, None
    if not RE_EDAD_CONTEXTO.search(antes):
        return False, None
    return True, cuantificador_antes(antes)


def _hechos_apartado(apartado: Apartado, fichero: str) -> list[Hecho]:
    """Hechos normativos de un apartado: importes, tasas, edades, fechas y plazos."""
    hechos: list[Hecho] = []
    texto = apartado.texto

    for encontrado in RE_IMPORTE.finditer(texto):
        valor = parse_es_number(encontrado.group(1))
        if valor is None:
            continue
        inicio = max(0, encontrado.start() - 70)
        hechos.append(
            Hecho(
                clase="importe",
                valor=valor,
                unidad="euros",
                fichero=fichero,
                linea=_linea_en(apartado, encontrado.start()),
                texto=encontrado.group(0),
                apartado=apartado.clave,
                cuantificador=cuantificador_antes(texto[inicio:encontrado.start()]),
            )
        )

    for encontrado in RE_TASA.finditer(texto):
        valor = parse_es_number(encontrado.group(1))
        if valor is None:
            continue
        inicio = max(0, encontrado.start() - 70)
        hechos.append(
            Hecho(
                clase="tasa",
                valor=valor,
                unidad="porcentaje",
                fichero=fichero,
                linea=_linea_en(apartado, encontrado.start()),
                texto=encontrado.group(0),
                apartado=apartado.clave,
                cuantificador=cuantificador_antes(texto[inicio:encontrado.start()]),
            )
        )

    for numero_fila, fila in apartado.filas:
        celdas = [celda.strip() for celda in fila.strip("|").split("|")]
        valores = [
            valor for valor in (parse_es_number(celda) for celda in celdas) if valor is not None
        ]
        if len(valores) < 2:
            continue
        for valor in valores:
            hechos.append(
                Hecho(
                    clase="importe",
                    valor=valor,
                    unidad="euros",
                    fichero=fichero,
                    linea=numero_fila,
                    texto=fila.strip(),
                    apartado=apartado.clave,
                    cuantificador=None,
                )
            )
        if valores[-1] <= 60:
            hechos.append(
                Hecho(
                    clase="tasa",
                    valor=valores[-1],
                    unidad="porcentaje",
                    fichero=fichero,
                    linea=numero_fila,
                    texto=fila.strip(),
                    apartado=apartado.clave,
                    cuantificador=None,
                )
            )

    for encontrado in RE_FECHA_TEXTO.finditer(texto):
        hechos.append(
            Hecho(
                clase="fecha",
                valor=Decimal(_fecha_iso(*encontrado.groups()).replace("-", "")),
                unidad="fecha",
                fichero=fichero,
                linea=_linea_en(apartado, encontrado.start()),
                texto=encontrado.group(0),
                apartado=apartado.clave,
                cuantificador=None,
            )
        )

    for unidad in RE_UNIDAD_PLAZO.finditer(texto):
        antes = _numero_antes(texto[: unidad.start()])
        if antes is None:
            continue
        valor, posicion = antes
        if valor <= 0 or valor > 1000:
            continue
        es_anio = unidad.group(1).lower().startswith("año")
        if es_anio:
            edad, cuantificador = _es_edad(texto, posicion)
            if edad:
                hechos.append(
                    Hecho(
                        clase="edad",
                        valor=valor,
                        unidad="años",
                        fichero=fichero,
                        linea=_linea_en(apartado, posicion),
                        texto=texto[posicion: unidad.end()],
                        apartado=apartado.clave,
                        cuantificador=cuantificador,
                    )
                )
                continue
        hechos.append(
            Hecho(
                clase="plazo",
                valor=valor,
                unidad=unidad.group(1).lower(),
                fichero=fichero,
                linea=_linea_en(apartado, posicion),
                texto=texto[posicion: unidad.end()],
                apartado=apartado.clave,
                cuantificador=None,
            )
        )

    for encontrado in RE_PLAZO_SIGUIENTES.finditer(texto):
        valor = parse_es_number(encontrado.group(1))
        if valor is None or valor <= 0 or valor > 100:
            continue
        if any(h.clase == "plazo" and h.valor == valor for h in hechos):
            continue
        hechos.append(
            Hecho(
                clase="plazo",
                valor=valor,
                unidad=encontrado.group(2).lower(),
                fichero=fichero,
                linea=_linea_en(apartado, encontrado.start()),
                texto=encontrado.group(0),
                apartado=apartado.clave,
                cuantificador=None,
            )
        )

    return hechos


@lru_cache(maxsize=None)
def hechos_de_articulo(articulo: ArticuloFuente) -> tuple[Hecho, ...]:
    """Hechos de todos los apartados de un artículo, extraídos una sola vez."""
    return tuple(
        hecho
        for apartado in articulo.apartados
        for hecho in _hechos_apartado(apartado, articulo.fichero)
    )


# ---------------------------------------------------------------------------
# Hechos del código Catala
# ---------------------------------------------------------------------------

RE_MONEY = re.compile(r"\$(\d{1,3}(?:,\d{3})*(?:\.\d+)?)")
RE_PORCENTAJE = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)\s*%")
RE_TASA_CAMPO = re.compile(r"[A-Za-z_]*rate\s*:\s*(\d+(?:\.\d+)?)\b(?!\s*%)")
RE_COMPARACION = re.compile(
    r"(?P<izq>[A-Za-z_][\w.]*)\s*(?P<op>>=|<=|>|<)\s*(?P<der>\$[\d.,]+|-?\d+(?:\.\d+)?%?)"
    r"|(?P<der2>\$[\d.,]+|-?\d+(?:\.\d+)?%?)\s*(?P<op2>>=|<=|>|<)\s*(?P<izq2>[A-Za-z_][\w.]*)"
)
RE_FECHA_CODIGO = re.compile(r"\|(\d{4}-\d{2}-\d{2})\|")
RE_DEFINICION = re.compile(r"^\s*definition\s+(?P<nombre>[A-Za-z_][\w.]*)\b")
RE_EXCEPCION_CODIGO = re.compile(r"^\s*exception\s+([A-Za-z_][\w.]*)")

RE_VARIABLE_EDAD = re.compile(r"age|edad", re.IGNORECASE)

RE_CITA = re.compile(
    r"\b(?:art[íi]culos?|arts?\.|art\.)\s+([0-9][0-9\s,y e.\-ªº]{0,40})", re.IGNORECASE
)
RE_CITA_DISPOSICION = re.compile(
    r"\b(?:DA|DT|DF|DD)\s+(\d{1,3})[.ªº]*\b|\bdisposici[oó]n\s+(?:adicional|transitoria|final)"
    r"\s+(\d{1,3})[.ªº]*",
    re.IGNORECASE,
)

RE_BLOQUE = re.compile(r"^\s*```(?P<lenguaje>[\w-]*)")
RE_TITULO = re.compile(r"^#\s+\S")


@dataclass(frozen=True)
class HechoCodigo:
    clase: str
    valor: Decimal
    linea: int
    texto: str
    variable: str | None
    operador: str | None
    scope: str | None


@dataclass
class Region:
    articulos: tuple[tuple[str | None, str], ...]
    linea_inicio: int
    linea_fin: int
    hechos: list[HechoCodigo] = field(default_factory=list)
    # Números que el código de la región escribe dentro de un identificador que también nombra una
    # unidad de tiempo (`five_years`, `period_5`). Se calcula una vez por región: un plazo puede
    # llegar así, sin ninguna comparación con la que conciliarlo.
    numeros_con_unidad: frozenset[str] = frozenset()


@dataclass
class Modulo:
    ruta: str
    nombre: str
    area: str
    candidatas: tuple[str, ...]
    regiones: list[Region]
    hechos: list[HechoCodigo]
    # ``(línea, texto, scope)`` de cada ``exception``: el scope decide si la excepción modelada
    # pertenece al precepto aunque la línea esté antes del primer hecho de su región.
    excepciones: list[tuple[int, str, str | None]]
    redondeos: list[tuple[int, str, str]]
    citas: tuple[tuple[str | None, str], ...]
    lineas: tuple[str, ...] = ()
    # Preceptos que el módulo declara como suyos (título y encabezados `Artículo N`), frente a
    # las citas de pasada en la prosa o en un comentario.
    declaradas: tuple[tuple[str | None, str], ...] = ()
    # ``(línea, norma citada, clave, fragmento)`` de cada cita, para que una cita sin fuente
    # fijada se publique con la línea en la que está escrita.
    citas_lineas: tuple[tuple[int, str | None, str, str], ...] = ()


def _norma_por_alias(texto: str, manifiesto: Manifiesto) -> str | None:
    encontradas: set[str] = set()
    for identificador in manifiesto.normas:
        alias = identificador.split("_")[0]
        if len(alias) < 2:
            continue
        if re.search(rf"\b{re.escape(alias)}\b", texto):
            encontradas.add(identificador)
    if len(encontradas) == 1:
        return encontradas.pop()
    return None


def area_de_ruta(ruta: Path) -> str:
    partes = ruta.parts
    if "src" in partes:
        indice = partes.index("src")
        if indice + 1 < len(partes):
            return partes[indice + 1]
    return ""


AREAS: dict[str, tuple[str, ...]] = {
    "core": ("LIRPF_35_2006",),
    "lirpf": ("LIRPF_35_2006", "RIRPF_439_2007"),
    "lis": ("LIS_27_2014",),
    "isd": ("ISD_29_1987",),
    "iva": ("LIVA_37_1992", "RIVA_1624_1992"),
    "lgt": ("LGT_58_2003", "RGR_939_2005", "RGAT_1065_2007"),
    "lgss": ("LGSS_8_2015", "RDL_13_2022_COTIZACION_AUTONOMOS", "LETA_20_2007"),
    "lsc": ("LSC_1_2010",),
    "ip": ("IP_19_1991", "ITSGF_38_2022", "LEY_16_1985_PATRIMONIO_HISTORICO"),
}


def candidatas_de_modulo(ruta: Path, manifiesto: Manifiesto) -> tuple[str, ...]:
    area = area_de_ruta(ruta)
    if area == "ccaa":
        partes = ruta.parts
        if "2026" in partes:
            indice = partes.index("2026")
            if indice + 1 < len(partes):
                comunidad = partes[indice + 1]
                for identificador, norma in manifiesto.normas.items():
                    if f"/ccaa/2026/{comunidad}/" in norma.local_path:
                        return (identificador,)
        return ()
    return AREAS.get(area, ())


RE_ORDINAL_CITA = re.compile(rf"\b({RE_ORDINAL})\b", re.IGNORECASE)


def _citas_de_linea(linea: str) -> list[str]:
    claves: list[str] = []
    for encontrado in RE_CITA.finditer(linea):
        for trozo in re.split(r"[,y]|\be\b", encontrado.group(1)):
            cifra = re.search(r"\d{1,3}(?:-\d{1,2})?", trozo)
            if cifra:
                valor = int(cifra.group(0).split("-")[0])
                if 1 <= valor <= 999:
                    ordinal = RE_ORDINAL_CITA.search(trozo)
                    sufijo = f"-{ordinal.group(1).lower()}" if ordinal else ""
                    claves.append(f"art-{cifra.group(0)}{sufijo}")
    for encontrado in RE_CITA_DISPOSICION.finditer(linea):
        numero = encontrado.group(1) or encontrado.group(2)
        if numero:
            tipo = "DA" if "DA" in encontrado.group(0).upper() else None
            texto = encontrado.group(0).upper()
            if "ADI" in texto:
                tipo = "DA"
            elif "TRA" in texto:
                tipo = "DT"
            elif "FIN" in texto:
                tipo = "DF"
            if tipo:
                claves.append(f"{tipo}-{int(numero)}")
    return claves


def analizar_modulo(ruta: Path, root: Path, manifiesto: Manifiesto) -> Modulo | None:
    try:
        texto = ruta.read_text(encoding="utf-8")
    except OSError:
        return None
    lineas = texto.splitlines()
    nombre = ""
    for linea in lineas:
        encontrado = re.match(r"^>\s*Module\s+(\S+)", linea)
        if encontrado:
            nombre = encontrado.group(1)
            break

    candidatas = candidatas_de_modulo(ruta, manifiesto)
    ruta_relativa = str(ruta.relative_to(root)) if ruta.is_relative_to(root) else str(ruta)

    contexto: list[tuple[str | None, str]] = []
    citas: list[tuple[str | None, str]] = []
    citas_lineas: list[tuple[int, str | None, str, str]] = []
    declaradas: list[tuple[str | None, str]] = []
    regiones: list[Region] = []
    hechos: list[HechoCodigo] = []
    excepciones: list[tuple[int, str, str | None]] = []
    redondeos: list[tuple[int, str, str]] = []
    # ``(scope, primera línea, última línea)`` de cada scope del módulo: el respaldo por
    # identificador se busca en el scope entero, no solo en las líneas que tienen hechos.
    escopos: list[tuple[str, int, int | None]] = []

    bloque: str | None = None
    scope: str | None = None
    region: Region | None = None
    definicion: tuple[int, str, list[tuple[int, str]]] | None = None

    def cerrar_definicion() -> None:
        nonlocal definicion
        if definicion is None:
            return
        linea_inicio, nombre_def, cuerpo = definicion
        texto_def = "\n".join(texto for _, texto in cuerpo)
        operaciones = _operaciones_superiores(texto_def)
        if operaciones >= 2 and "$" in texto_def:
            # La evidencia cita la línea del producto encadenado y no un resumen inventado: una
            # evidencia que no está escrita en el fichero no se puede comprobar.
            linea_operacion = next(
                (linea for linea, texto in cuerpo if _operaciones_superiores(texto) >= 1),
                linea_inicio,
            )
            redondeos.append(
                (
                    linea_operacion,
                    "redondeo_encadenado",
                    f"{nombre_def}: {' '.join(texto_def.split())[:200]}",
                )
            )
        definicion = None

    for numero, linea in enumerate(lineas, start=1):
        fence = RE_BLOQUE.match(linea)
        if fence:
            if bloque is None:
                bloque = fence.group("lenguaje") or "texto"
                if bloque == "catala":
                    definicion = None
                continue
            bloque = None
            cerrar_definicion()
            continue

        if bloque != "catala":
            # Fuera de los bloques de código solo interesan las citas de precepto.
            if linea.lstrip().startswith("#") or not linea.strip():
                claves = _citas_de_linea(linea)
                if claves:
                    norma = _norma_por_alias(linea, manifiesto)
                    contexto = [(norma, clave) for clave in claves]
                    citas.extend(contexto)
                    citas_lineas.extend(
                        (numero, norma, clave, linea.strip()[:160]) for clave in claves
                    )
                if RE_TITULO.match(linea) or RE_ENCABEZADO_ARTICULO.match(
                    linea
                ) or RE_ENCABEZADO_DISPOSICION.match(linea):
                    declaradas.extend(contexto)
            continue

        cuerpo = linea.split("#", 1)[0]
        if not cuerpo.strip():
            continue
        definicion_linea = RE_DEFINICION.match(cuerpo)
        if definicion_linea:
            cerrar_definicion()
            definicion = (numero, definicion_linea.group("nombre"), [(numero, cuerpo.strip())])
        elif re.match(r"^\s*(label|exception|scope|declaration|test)\b", cuerpo):
            cerrar_definicion()
        elif definicion is not None:
            definicion[2].append((numero, cuerpo.strip()))
        alcance = re.match(r"^\s*scope\s+(\w+)", cuerpo)
        if alcance:
            if escopos and escopos[-1][2] is None:
                anterior, desde, _ = escopos[-1]
                escopos[-1] = (anterior, desde, numero - 1)
            scope = alcance.group(1)
            escopos.append((scope, numero, None))
        elif alcance is None and re.match(r"^\s*(declaration|scope)\b", cuerpo):
            scope = scope

        citas_linea = _citas_de_linea(cuerpo)
        if citas_linea:
            norma = _norma_por_alias(cuerpo, manifiesto)
            contexto = [(norma, clave) for clave in citas_linea]
            citas.extend(contexto)
            citas_lineas.extend(
                (numero, norma, clave, cuerpo.strip()[:160]) for clave in citas_linea
            )

        hechos_linea: list[HechoCodigo] = []
        for encontrado in RE_MONEY.finditer(cuerpo):
            valor = parse_money_literal(encontrado.group(1))
            if valor is None:
                continue
            hechos_linea.append(
                HechoCodigo("importe", valor, numero, encontrado.group(0), None, None, scope)
            )
        en_tramo = bool(re.search(r"[A-Za-z_]*rate\s*:", cuerpo))
        for encontrado in RE_PORCENTAJE.finditer(cuerpo):
            valor = parse_es_number(encontrado.group(1))
            if valor is None:
                continue
            hechos_linea.append(
                HechoCodigo(
                    "tasa", valor, numero, encontrado.group(0), "rate" if en_tramo else None, None, scope
                )
            )
        for encontrado in RE_TASA_CAMPO.finditer(cuerpo):
            valor = parse_es_number(encontrado.group(1))
            if valor is None or valor > 1:
                continue
            hechos_linea.append(
                HechoCodigo("tasa", valor * 100, numero, encontrado.group(0), "rate", None, scope)
            )
        for encontrado in RE_COMPARACION.finditer(cuerpo):
            operador = encontrado.group("op") or encontrado.group("op2")
            variable = encontrado.group("izq") or encontrado.group("izq2")
            bruto = encontrado.group("der") or encontrado.group("der2")
            if not operador or not variable or not bruto:
                continue
            valor, es_tasa = _valor_comparado(bruto)
            if valor is None:
                continue
            clase = "tasa" if es_tasa else ("edad" if RE_VARIABLE_EDAD.search(variable) else "umbral")
            hechos_linea.append(
                HechoCodigo(clase, valor, numero, encontrado.group(0), variable, operador, scope)
            )
        for encontrado in RE_FECHA_CODIGO.finditer(cuerpo):
            valor = parse_es_number(encontrado.group(1).replace("-", ""))
            if valor is None:
                continue
            hechos_linea.append(
                HechoCodigo("fecha", valor, numero, encontrado.group(0), None, None, scope)
            )
        if RE_EXCEPCION_CODIGO.match(cuerpo):
            excepciones.append((numero, cuerpo.strip(), scope))

        if not hechos_linea:
            continue

        clave_contexto = tuple(contexto) if contexto else ()
        if region is None or region.articulos != clave_contexto:
            region = Region(articulos=clave_contexto, linea_inicio=numero, linea_fin=numero)
            regiones.append(region)
        region.linea_fin = numero
        region.hechos.extend(hechos_linea)
        hechos.extend(hechos_linea)

    cerrar_definicion()
    escopos = [
        (nombre, desde, hasta if hasta is not None else len(lineas))
        for nombre, desde, hasta in escopos
    ]
    for region in regiones:
        inicio, fin = region.linea_inicio, region.linea_fin
        for _, desde, hasta in escopos:
            if desde <= region.linea_inicio <= hasta:
                # El scope entero y no solo las líneas con hechos: la unión de los dos, porque una
                # región puede cruzar el límite de dos scopes.
                inicio, fin = min(inicio, desde), max(fin, hasta)
                break
        region.numeros_con_unidad = _numeros_con_unidad(lineas, inicio, fin)
    return Modulo(
        lineas=tuple(lineas),
        declaradas=tuple(dict.fromkeys(declaradas)),
        ruta=ruta_relativa,
        nombre=nombre,
        area=area_de_ruta(ruta),
        candidatas=candidatas,
        regiones=regiones,
        hechos=hechos,
        excepciones=excepciones,
        redondeos=redondeos,
        citas=tuple(dict.fromkeys(citas)),
        citas_lineas=tuple(citas_lineas),
    )


def _operaciones_superiores(texto: str) -> int:
    """Cuenta productos y divisiones que no están dentro de un paréntesis.

    Es la diferencia entre dos redondeos y el idioma del proyecto: `$1.00 * ((decimal of a) * 15%)`
    tiene un solo producto de nivel superior (el segundo va dentro de un paréntesis y opera sobre
    `decimal`), mientras que `base * coeficiente * 85%` encadena dos productos sobre `money` y
    redondea dos veces (ADR 003 §3.d.1, defectos D-7 y D-3a).
    """
    profundidad = 0
    operaciones = 0
    for caracter in texto:
        if caracter == "(":
            profundidad += 1
        elif caracter == ")":
            profundidad = max(0, profundidad - 1)
        elif caracter in "*/" and profundidad == 0:
            operaciones += 1
    return operaciones


def _valor_comparado(bruto: str) -> tuple[Decimal | None, bool]:
    if bruto.startswith("$"):
        return parse_money_literal(bruto), False
    if bruto.endswith("%"):
        return parse_es_number(bruto[:-1]), True
    return parse_es_number(bruto), False


# ---------------------------------------------------------------------------
# Conciliación
# ---------------------------------------------------------------------------

_PALABRAS_INGLESAS = {
    1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
    9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen",
    15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen",
    20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy",
    80: "eighty", 90: "ninety", 100: "hundred",
}

_NUMEROS_EN_PALABRAS = frozenset(_PALABRAS_INGLESAS.values())


@dataclass
class Hallazgo:
    clase: str
    severidad: str
    modulo: str
    linea_modulo: int | None
    norma: NormaFuente | None
    article: str | None
    evidencias: list[str]
    payload: dict


def _etiqueta_articulo(articulo: ArticuloFuente) -> str:
    """Valor del campo ``article``: ``"58"`` para artículos, ``"DA 61.ª"`` para disposiciones."""
    if articulo.clave.startswith("art-"):
        return articulo.clave.split("-", 1)[1]
    sigla, numero = articulo.clave.split("-", 1)
    sufijo = "ª" if sigla in {"DA", "DT", "DF", "DD"} else ""
    return f"{sigla} {numero}{sufijo}"


def _evidencia_fuente(hecho: Hecho) -> str:
    return f"{hecho.fichero}:{hecho.linea}: «{hecho.texto.strip()}»"


def _evidencia_fila(articulo: ArticuloFuente, fila: tuple[Decimal, int, str]) -> str:
    """Evidencia de una fila de tabla del artículo: su línea y el texto de la fila."""
    _, linea, texto = fila
    return f"{articulo.fichero}:{linea}: «{texto.strip()[:160]}»"


def _evidencia_codigo(modulo: Modulo, hecho: HechoCodigo) -> str:
    return f"{modulo.ruta}:{hecho.linea}: «{hecho.texto.strip()}»"


def _evidencia_linea(modulo: Modulo, linea: int) -> str:
    """Evidencia de una línea del módulo con el texto que hay escrito en ella."""
    texto = ""
    if 1 <= linea <= len(modulo.lineas):
        texto = modulo.lineas[linea - 1].split("#", 1)[0].strip()
    return f"{modulo.ruta}:{linea}: «{texto[:160]}»"


def _valores(hechos: Iterable[Hecho | HechoCodigo]) -> dict[Decimal, list[int]]:
    agrupados: dict[Decimal, list[int]] = {}
    for hecho in hechos:
        agrupados.setdefault(hecho.valor, []).append(hecho.linea)
    return agrupados


# Un importe de 0 o de 1 euro en el código no es una cuantía del precepto: es el suelo `$0` de
# `Money.max`, el suelo de una resta o el factor `$1.00` que convierte `decimal` en `money`. Solo
# se descartan esos dos, y solo en las comparaciones de valor.
IMPORTES_TRIVIALES = frozenset({Decimal(0), Decimal(1)})


def _importes_significativos(hechos: Iterable[HechoCodigo]) -> dict[Decimal, list[int]]:
    return {
        valor: lineas
        for valor, lineas in _valores(h for h in hechos if h.clase == "importe").items()
        if valor not in IMPORTES_TRIVIALES
    }


def _precepto_de_un_supuesto(articulo: ArticuloFuente, hechos: Sequence[Hecho]) -> bool:
    """¿El artículo regula un solo supuesto cuantificado?

    Los errores de valor exigen que el emparejamiento sea único, y eso solo se puede afirmar en
    un precepto de uno o dos apartados con hechos: en un artículo con ocho deducciones, un importe
    del código y otro del texto pueden ser cosas distintas sin que nadie haya errado.
    """
    apartados = {hecho.apartado for hecho in hechos if hecho.clase != "plazo"}
    return len(apartados) <= 2


def _tasa_equivalente(fuente: Decimal, catala: Decimal) -> bool:
    """El módulo puede escribir el tipo como referencia del 100 % («exceda en un 10 %» → `110%`)."""
    return catala in (fuente, fuente + 100, 100 - fuente)


def _formato(valor: Decimal) -> str:
    if valor == valor.to_integral_value():
        return f"{int(valor)}"
    return f"{valor.normalize():f}"


def resolver_articulos(
    modulo: Modulo,
    manifiesto: Manifiesto,
    indices: dict[str, dict[str, ArticuloFuente]],
) -> tuple[dict[tuple[str, str], ArticuloFuente], list[tuple[str | None, str]]]:
    """Resuelve cada cita del módulo a un artículo de una fuente fijada.

    Orden: la norma que nombra la propia cita, luego la norma principal del área del módulo y
    después el resto de candidatas; en todas, la instantánea ``snapshot_of`` que declare el
    precepto en su ``use_for`` gana sobre el fichero principal del ejercicio.

    Devuelve además las citas que **no** resuelven: una cita sin fuente fijada se publica con la
    línea en la que está escrita, no como un aviso del módulo entero.
    """
    resueltos: dict[tuple[str, str], ArticuloFuente] = {}
    fallidas: list[tuple[str | None, str]] = []
    principales = AREAS.get(modulo.area, ())
    for norma_citada, clave in modulo.citas:
        candidatas: list[str] = []
        if norma_citada:
            candidatas.append(norma_citada)
        for norma in principales:
            if norma not in candidatas:
                candidatas.append(norma)
        for norma in modulo.candidatas:
            if norma not in candidatas:
                candidatas.append(norma)
        variantes = [clave]
        cola = clave.rsplit("-", 1)[-1]
        if cola in set(ORDINALES):
            # La cita lleva ordinal y la fuente puede no llevarlo (o al revés).
            variantes.append(clave.rsplit("-", 1)[0])
        for norma in candidatas:
            vigente = manifiesto.instantaneas.get((norma, clave), norma)
            articulo = next(
                (encontrado for variante in variantes
                 if (encontrado := indices.get(vigente, {}).get(variante)) is not None),
                None,
            )
            if articulo is not None:
                resueltos[(norma, clave)] = articulo
                break
        else:
            fallidas.append((norma_citada, clave))
    return resueltos, fallidas


# Piezas de un identificador que nombran una duración. Un plazo puede llegar como
# `leased_to_non_relatives_for_five_years` sin ninguna comparación, y entonces el respaldo está en
# el nombre; pero `art_23_2_b_4_young_tenant` no respalda un plazo de cuatro años: el número tiene
# que ir con su unidad.
_UNIDADES_IDENTIFICADOR = frozenset(
    {
        "year", "years", "anio", "anios", "ano", "anos", "ejercicio", "ejercicios",
        "month", "months", "mes", "meses", "day", "days", "dia", "dias",
        "week", "weeks", "semana", "semanas", "period", "periods", "periodo", "periodos",
        "hour", "hours", "hora", "horas",
    }
)


def _numeros_con_unidad(lineas: Sequence[str], inicio: int, fin: int) -> frozenset[str]:
    """Números que el código escribe en un identificador que nombra una unidad de tiempo."""
    numeros: set[str] = set()
    for numero in range(inicio, min(fin, len(lineas)) + 1):
        codigo = lineas[numero - 1].split("#", 1)[0]
        for identificador in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", codigo):
            piezas = {trozo.lower() for trozo in identificador.split("_") if trozo}
            if not piezas & _UNIDADES_IDENTIFICADOR:
                continue
            numeros.update(
                pieza for pieza in piezas if pieza.isdigit() or pieza in _NUMEROS_EN_PALABRAS
            )
    return frozenset(numeros)


def _identificadores_con_numero(valor: Decimal, region: Region) -> bool:
    """¿Algún identificador del código de la región nombra ese plazo?

    Se exige que el identificador lleve el número **y** la unidad de tiempo: así un `5%` o el
    número de un artículo citado en el nombre (`art_58_1`) no pasan por respaldo de un plazo de
    cinco años.
    """
    if valor != valor.to_integral_value():
        return False
    entero = int(valor)
    candidatos = {str(entero)}
    palabra = _PALABRAS_INGLESAS.get(entero)
    if palabra:
        candidatos.add(palabra)
    return bool(candidatos & region.numeros_con_unidad)


# Naturalezas del código que pueden respaldar cada hecho del precepto. Un importe conciliado con
# un porcentaje del mismo valor no es un respaldo: es el mismo número diciendo otra cosa.
_CLASES_RESPALDO: dict[str, frozenset[str]] = {
    "importe": frozenset({"importe", "umbral"}),
    "tasa": frozenset({"tasa"}),
    "edad": frozenset({"edad", "umbral"}),
    "fecha": frozenset({"fecha"}),
    "plazo": frozenset({"umbral", "importe", "edad"}),
}


def _plazo_en_codigo(valor: Decimal, regiones: Sequence[Region]) -> bool:
    """¿El código de la región escribe ese plazo?

    Solo cuenta un hecho de naturaleza comparable (un umbral, un importe o una edad) o un
    identificador que lo nombre: un `5%` del mismo precepto no es el plazo de cinco años, y darlo
    por respaldo silencia el hallazgo.
    """
    for region in regiones:
        if any(
            hecho.clase in _CLASES_RESPALDO["plazo"] and hecho.valor == valor
            for hecho in region.hechos
        ):
            return True
        if _identificadores_con_numero(valor, region):
            return True
    return False


def _hecho_conciliado(
    hecho: Hecho,
    hechos_codigo: Sequence[HechoCodigo],
    regiones: Sequence[Region],
) -> bool:
    """¿El código del artículo repite ese hecho del precepto, con su misma naturaleza?

    Un importe solo lo concilia un importe o un umbral, un tipo solo un tipo y una fecha solo una
    fecha: emparejar por valor sin mirar la naturaleza da por modelado un «5 por ciento» que la
    ley escribe como «cinco euros», y la cobertura diría «conciliado» sobre un hueco.
    """
    if hecho.clase == "plazo":
        return _plazo_en_codigo(hecho.valor, regiones)
    clases = _CLASES_RESPALDO.get(hecho.clase, frozenset({hecho.clase}))
    return any(h.clase in clases and h.valor == hecho.valor for h in hechos_codigo)


def auditar_articulo(
    modulo: Modulo,
    articulo: ArticuloFuente,
    regiones: Sequence[Region],
    norma: NormaFuente,
    respaldo: dict[str, object],
) -> tuple[list[Hallazgo], dict]:
    """Concilia un artículo de la fuente con las regiones de código que lo implementan."""
    hallazgos: list[Hallazgo] = []
    hechos_fuente = list(hechos_de_articulo(articulo))
    hechos_codigo = [hecho for region in regiones for hecho in region.hechos]
    etiqueta = _etiqueta_articulo(articulo)

    def add(clase: str, severidad: str, evidencias: list[str], payload: dict, linea: int | None) -> None:
        hallazgos.append(
            Hallazgo(
                clase=clase,
                severidad=severidad,
                modulo=modulo.ruta,
                linea_modulo=linea,
                norma=norma,
                article=etiqueta,
                evidencias=evidencias,
                payload=payload,
            )
        )

    fuente_importes = {
        valor: lineas
        for valor, lineas in _valores(h for h in hechos_fuente if h.clase == "importe").items()
        if valor not in IMPORTES_TRIVIALES
    }
    fuente_tasas = _valores(h for h in hechos_fuente if h.clase == "tasa")
    fuente_edades = _valores(h for h in hechos_fuente if h.clase == "edad")
    fuente_fechas = _valores(h for h in hechos_fuente if h.clase == "fecha")
    fuente_plazos = [h for h in hechos_fuente if h.clase == "plazo"]

    codigo_importes = _importes_significativos(hechos_codigo)
    codigo_tasas = _valores(
        h for h in hechos_codigo if h.clase == "tasa" and h.variable != "rate"
    )
    codigo_edades = _valores(h for h in hechos_codigo if h.clase == "edad")
    codigo_fechas = _valores(h for h in hechos_codigo if h.clase == "fecha")

    # --- importes -----------------------------------------------------------
    de_un_supuesto = _precepto_de_un_supuesto(articulo, hechos_fuente)

    if de_un_supuesto and len(fuente_importes) == 1 and len(codigo_importes) == 1:
        (valor_fuente, _), (valor_codigo, lineas_codigo) = (
            list(fuente_importes.items())[0],
            list(codigo_importes.items())[0],
        )
        if valor_fuente != valor_codigo:
            importe_fuente = next(h for h in hechos_fuente if h.clase == "importe")
            importe_codigo = next(
                h for h in hechos_codigo if h.clase == "importe" and h.valor == valor_codigo
            )
            add(
                "importe_divergente",
                INDICIO,
                [_evidencia_fuente(importe_fuente), _evidencia_codigo(modulo, importe_codigo)],
                {
                    "tipo": "hallazgo",
                    "concepto": "importe",
                    "apartado": importe_fuente.apartado,
                    "valores": {
                        "fuente": _formato(valor_fuente),
                        "catala": _formato(valor_codigo),
                        "unidad": "euros",
                    },
                    "detalle": (
                        "el artículo fija un único importe y el módulo escribe otro distinto: "
                        "o el módulo implementa otro apartado del precepto (falso positivo) o la "
                        "cuantía está mal copiada"
                    ),
                },
                lineas_codigo[0],
            )

    if codigo_importes and len(fuente_importes) <= 3:
        for valor, lineas in fuente_importes.items():
            if valor in codigo_importes:
                continue
            origen = next(h for h in hechos_fuente if h.clase == "importe" and h.valor == valor)
            add(
                "importe_no_modelado",
                INDICIO,
                [_evidencia_fuente(origen)],
                {
                    "tipo": "hallazgo",
                    "concepto": "importe",
                    "apartado": origen.apartado,
                    "valores": {"fuente": _formato(valor), "catala": None, "unidad": "euros"},
                    "detalle": (
                        "el artículo es corto y el módulo ya escribe importes de este precepto, "
                        "así que el que falta no está calculado en otra parte: o se modela o se "
                        "documenta por qué queda fuera"
                    ),
                },
                regiones[0].linea_inicio if regiones else None,
            )

    # --- porcentajes --------------------------------------------------------
    if de_un_supuesto and len(fuente_tasas) == 1 and len(codigo_tasas) == 1:
        (valor_fuente, _), (valor_codigo, lineas_codigo) = (
            list(fuente_tasas.items())[0],
            list(codigo_tasas.items())[0],
        )
        if not _tasa_equivalente(valor_fuente, valor_codigo):
            tasa_fuente = next(h for h in hechos_fuente if h.clase == "tasa")
            tasa_codigo = next(
                h for h in hechos_codigo if h.clase == "tasa" and h.valor == valor_codigo
            )
            add(
                "porcentaje_divergente",
                INDICIO,
                [_evidencia_fuente(tasa_fuente), _evidencia_codigo(modulo, tasa_codigo)],
                {
                    "tipo": "hallazgo",
                    "concepto": "porcentaje",
                    "apartado": tasa_fuente.apartado,
                    "valores": {
                        "fuente": _formato(valor_fuente),
                        "catala": _formato(valor_codigo),
                        "unidad": "porcentaje",
                    },
                    "detalle": (
                        "un único porcentaje a cada lado en un precepto de un solo supuesto y no "
                        "coinciden: hay que comprobar si el módulo implementa otro apartado o si "
                        "el tipo está mal copiado"
                    ),
                },
                lineas_codigo[0],
            )

    if codigo_tasas and len(fuente_tasas) <= 3:
        for valor in fuente_tasas:
            if valor in codigo_tasas:
                continue
            origen = next(h for h in hechos_fuente if h.clase == "tasa" and h.valor == valor)
            add(
                "tasa_no_modelada",
                INDICIO,
                [_evidencia_fuente(origen)],
                {
                    "tipo": "hallazgo",
                    "concepto": "porcentaje",
                    "apartado": origen.apartado,
                    "valores": {"fuente": _formato(valor), "catala": None, "unidad": "porcentaje"},
                    "detalle": "el porcentaje del precepto no aparece en el código del artículo",
                },
                regiones[0].linea_inicio if regiones else None,
            )

    tasas_tramo = [
        h for h in hechos_codigo if h.clase == "tasa" and h.variable == "rate"
    ]

    escalas_en_region = _escalas_en_region(modulo, regiones)
    tasas_tabla, escala_divergente = (
        _comparar_escala(articulo, hechos_fuente, tasas_tramo)
        if escalas_en_region <= 1
        else ([], None)
    )
    if escala_divergente is not None:
        ancho_fuente, ancho_codigo = escala_divergente
        add(
            "escala_tramos_distintos",
            INDICIO,
            [
                _evidencia_fila(articulo, tasas_tabla[0]),
                _evidencia_linea(modulo, tasas_tramo[0].linea),
            ],
            {
                "tipo": "hallazgo",
                "concepto": "porcentaje",
                "apartado": None,
                "valores": {
                    "fuente": _formato(Decimal(ancho_fuente)),
                    "catala": _formato(Decimal(ancho_codigo)),
                    "unidad": "tramos",
                },
                "detalle": (
                    "la tabla del artículo y la escala del módulo no tienen los mismos tramos: "
                    "puede ser una escala partida en dos tablas o un tramo de menos; sin el mismo "
                    "número de filas no se puede comparar tipo a tipo"
                ),
            },
            tasas_tramo[0].linea,
        )
    elif tasas_tabla and tasas_tramo and len(tasas_tabla) == len(tasas_tramo):
        for fila, hecho in zip(tasas_tabla, tasas_tramo):
            valor_fuente = fila[0]
            if valor_fuente == hecho.valor:
                continue
            add(
                "escala_divergente",
                ERROR,
                [_evidencia_fila(articulo, fila), _evidencia_codigo(modulo, hecho)],
                {
                    "tipo": "hallazgo",
                    "concepto": "porcentaje",
                    "apartado": None,
                    "valores": {
                        "fuente": _formato(valor_fuente),
                        "catala": _formato(hecho.valor),
                        "unidad": "porcentaje",
                    },
                    "detalle": "el tipo del tramo no coincide con el de la tabla del BOE, tramo a tramo",
                },
                hecho.linea,
            )

    # --- edades -------------------------------------------------------------
    if de_un_supuesto and len(fuente_edades) == 1 and len(codigo_edades) == 1:
        (valor_fuente, _), (valor_codigo, lineas_codigo) = (
            list(fuente_edades.items())[0],
            list(codigo_edades.items())[0],
        )
        if valor_fuente != valor_codigo:
            edad_fuente = next(h for h in hechos_fuente if h.clase == "edad")
            edad_codigo = next(
                h for h in hechos_codigo if h.clase == "edad" and h.valor == valor_codigo
            )
            add(
                "edad_divergente",
                INDICIO,
                [_evidencia_fuente(edad_fuente), _evidencia_codigo(modulo, edad_codigo)],
                {
                    "tipo": "hallazgo",
                    "concepto": "edad",
                    "apartado": edad_fuente.apartado,
                    "valores": {
                        "fuente": _formato(valor_fuente),
                        "catala": _formato(valor_codigo),
                        "unidad": "años",
                    },
                    "detalle": (
                        "una sola edad a cada lado y no coinciden: puede ser otro supuesto del "
                        "mismo precepto o una edad mal copiada"
                    ),
                },
                lineas_codigo[0],
            )

    if codigo_edades and len(fuente_edades) <= 3:
        for valor in fuente_edades:
            if valor in codigo_edades:
                continue
            origen = next(h for h in hechos_fuente if h.clase == "edad" and h.valor == valor)
            add(
                "edad_no_modelada",
                INDICIO,
                [_evidencia_fuente(origen)],
                {
                    "tipo": "hallazgo",
                    "concepto": "edad",
                    "apartado": origen.apartado,
                    "valores": {"fuente": _formato(valor), "catala": None, "unidad": "años"},
                    "detalle": "la edad del precepto no aparece en el código del artículo",
                },
                regiones[0].linea_inicio if regiones else None,
            )

    for valor, lineas in fuente_edades.items():
        if valor not in codigo_edades:
            continue
        origen = next(h for h in hechos_fuente if h.clase == "edad" and h.valor == valor)
        operadores = {
            h.operador
            for h in hechos_codigo
            if h.clase == "edad" and h.valor == valor and h.operador is not None
        }
        if not operadores or origen.cuantificador is None:
            continue
        # ADR 002 / ADR 003 §1.3: «superior a N años» se modela como `completed_age >= N`; para una
        # edad la lectura inclusiva es conforme, y la estricta es un indicio, no un error.
        compatibles = OPERADORES_EDAD[origen.cuantificador]
        if operadores & compatibles:
            if origen.cuantificador == "gt" and operadores <= {">"}:
                hecho = next(
                    h for h in hechos_codigo if h.clase == "edad" and h.valor == valor and h.operador
                )
                add(
                    "edad_lectura_estricta",
                    INDICIO,
                    [_evidencia_fuente(origen), _evidencia_codigo(modulo, hecho)],
                    {
                        "tipo": "hallazgo",
                        "concepto": "edad",
                        "apartado": origen.apartado,
                        "valores": {
                            "fuente": f"{OPERADOR_TEXTO[origen.cuantificador]} {_formato(valor)}",
                            "catala": f"{hecho.operador} {_formato(valor)}",
                            "unidad": "años",
                        },
                        "detalle": (
                            "«superior a»/«mayor de» N años se modela como `completed_age >= N` "
                            "(ADR 002 y ADR 003 §1.3) para seguir a la AEAT; la lectura estricta "
                            "deja fuera el año exacto y hay que justificarla o corregirla"
                        ),
                    },
                    hecho.linea,
                )
            continue
        hecho = next(h for h in hechos_codigo if h.clase == "edad" and h.valor == valor and h.operador)
        add(
            "umbral_edad_contradicho",
            INDICIO,
            [_evidencia_fuente(origen), _evidencia_codigo(modulo, hecho)],
            {
                "tipo": "hallazgo",
                "concepto": "edad",
                "apartado": origen.apartado,
                "valores": {
                    "fuente": f"{OPERADOR_TEXTO[origen.cuantificador]} {_formato(valor)}",
                    "catala": f"{hecho.operador} {_formato(valor)}",
                    "unidad": "años",
                },
                "detalle": (
                    "el cuantificador del precepto y el operador del código no son la misma "
                    "frontera: la diferencia está en el año exacto. Si otro apartado del mismo "
                    "precepto precisa el cómputo («hasta el mes anterior a aquel en que cumpla "
                    "los N años»), la lectura del módulo puede ser la correcta y esta señal se "
                    "cierra citándola"
                ),
            },
            hecho.linea,
        )

    # --- fechas -------------------------------------------------------------
    # Fecha a fecha, no por intersección: una fecha del código que el artículo no escribe no queda
    # respaldada porque otra del mismo módulo sí lo esté, y la evidencia cita la que falta.
    fechas_sin_respaldo = {
        valor: lineas for valor, lineas in codigo_fechas.items() if valor not in respaldo["fechas"]
    }
    if fechas_sin_respaldo:
        hechos_sin_respaldo = [
            hecho
            for hecho in hechos_codigo
            if hecho.clase == "fecha" and hecho.valor in fechas_sin_respaldo
        ][:5]
        add(
            "fecha_sin_respaldo",
            INDICIO,
            [_evidencia_codigo(modulo, hecho) for hecho in hechos_sin_respaldo],
            {
                "tipo": "hallazgo",
                "concepto": "fecha",
                "apartado": None,
                "valores": {
                    "fuente": sorted(_formato(v) for v in fuente_fechas) or None,
                    "catala": sorted(_formato(v) for v in fechas_sin_respaldo),
                    "unidad": "fecha",
                },
                "detalle": (
                    "el módulo fija fechas que no están en el artículo: si la fuente las fija, se "
                    "copian; si son parámetros del ejercicio, no van literales en el código"
                ),
            },
            hechos_sin_respaldo[0].linea,
        )
    if len(fuente_fechas) == 1 and len(codigo_fechas) == 1:
        (valor_fuente, _), (valor_codigo, lineas_codigo) = (
            list(fuente_fechas.items())[0],
            list(codigo_fechas.items())[0],
        )
        if valor_fuente != valor_codigo:
            fecha_fuente = next(h for h in hechos_fuente if h.clase == "fecha")
            fecha_codigo = next(h for h in hechos_codigo if h.clase == "fecha")
            add(
                "fecha_divergente",
                ERROR,
                [_evidencia_fuente(fecha_fuente), _evidencia_codigo(modulo, fecha_codigo)],
                {
                    "tipo": "hallazgo",
                    "concepto": "fecha",
                    "apartado": fecha_fuente.apartado,
                    "valores": {
                        "fuente": _formato(valor_fuente),
                        "catala": _formato(valor_codigo),
                        "unidad": "fecha",
                    },
                    "detalle": "una sola fecha a cada lado y no coinciden",
                },
                lineas_codigo[0],
            )

    # --- límites inclusivos -------------------------------------------------
    # Si un importe aparece con dos cuantificadores distintos en los preceptos citados (el art. 1
    # de un decreto autonómico lo hace con 40.000 euros: «inferior a» en uno y «no supere» en
    # otro), no se puede decir cuál manda y el operador del código no se juzga.
    cuantificadores_por_importe: dict[Decimal, set[str]] = respaldo["cuantificadores"]  # type: ignore[assignment]
    for hecho in hechos_fuente:
        if hecho.clase != "importe" or hecho.cuantificador is None:
            continue
        valor = hecho.valor
        if valor in IMPORTES_TRIVIALES:
            continue
        if len(cuantificadores_por_importe.get(valor, set())) > 1:
            continue
        operadores = {
            h.operador
            for h in hechos_codigo
            if h.valor == valor and h.operador is not None and h.clase in {"umbral", "importe"}
        }
        if not operadores:
            if valor in codigo_importes:
                # El módulo escribe el importe aunque no compare con él (un tope que se aplica
                # con `Money.min`, por ejemplo): no es un hueco.
                continue
            if len(cuantificadores_por_importe) > 3:
                # Precepto con muchos límites: enumerar los que faltan no aporta nada, y la
                # cobertura por apartado ya dice cuáles están.
                continue
            add(
                "limite_sin_modelar",
                INDICIO,
                [_evidencia_fuente(hecho)],
                {
                    "tipo": "hallazgo",
                    "concepto": "limite",
                    "apartado": hecho.apartado,
                    "valores": {
                        "fuente": f"{OPERADOR_TEXTO[hecho.cuantificador]} {_formato(valor)}",
                        "catala": None,
                        "unidad": "euros",
                    },
                    "detalle": (
                        "el módulo compara con otros límites del mismo precepto y no con este: "
                        "puede estar resuelto en otro módulo o faltar la frontera"
                    ),
                },
                regiones[0].linea_inicio if regiones else None,
            )
            continue
        if operadores <= OPERADORES_ACEPTABLES[hecho.cuantificador]:
            continue
        # La evidencia del lado del código es el operador que contradice al precepto.
        candidato = next(
            h
            for h in hechos_codigo
            if h.valor == valor
            and h.operador is not None
            and h.clase in {"umbral", "importe"}
            and h.operador not in OPERADORES_ACEPTABLES[hecho.cuantificador]
        )
        add(
            "limite_inclusivo_contradicho",
            ERROR,
            [_evidencia_fuente(hecho), _evidencia_codigo(modulo, candidato)],
            {
                "tipo": "hallazgo",
                "concepto": "limite",
                "apartado": hecho.apartado,
                "valores": {
                    "fuente": f"{OPERADOR_TEXTO[hecho.cuantificador]} {_formato(valor)}",
                    "catala": f"{candidato.operador} {_formato(valor)}",
                    "unidad": "euros",
                },
                "detalle": (
                    "el cuantificador del precepto incluye o excluye el importe exacto y el "
                    "operador del código hace lo contrario: la diferencia está en un céntimo"
                ),
            },
            candidato.linea,
        )

    # --- plazos -------------------------------------------------------------
    # Un plazo solo se reclama cuando el apartado que lo fija está modelado en todo lo demás: en
    # un artículo procesal cualquiera, «diez días hábiles» no se modela y decirlo no enseña nada.
    apartados_modelados = {
        apartado.clave
        for apartado in articulo.apartados
        if all(
            hecho.clase == "plazo" or _hecho_conciliado(hecho, hechos_codigo, regiones)
            for hecho in hechos_fuente
            if hecho.apartado == apartado.clave
        )
        and any(
            hecho.clase != "plazo"
            for hecho in hechos_fuente
            if hecho.apartado == apartado.clave
        )
    }
    for hecho in fuente_plazos:
        if hecho.apartado not in apartados_modelados:
            continue
        if _plazo_en_codigo(hecho.valor, regiones):
            continue
        add(
            "plazo_no_modelado",
            INDICIO,
            [_evidencia_fuente(hecho)],
            {
                "tipo": "hallazgo",
                "concepto": "plazo",
                "apartado": hecho.apartado,
                "valores": {
                    "fuente": f"{_formato(hecho.valor)} {hecho.unidad}",
                    "catala": None,
                    "unidad": hecho.unidad,
                },
                "detalle": (
                    "el apartado está modelado salvo el plazo: o se recibe como dato del "
                    "llamador o está sin modelar"
                ),
            },
            regiones[0].linea_inicio if regiones else None,
        )

    # --- excepciones --------------------------------------------------------
    apartados_con_excepcion = [
        apartado
        for apartado in articulo.apartados
        if RE_EXCEPCION.search(apartado.texto)
        and apartado.clave in apartados_modelados
        and any(
            hecho.clase in {"importe", "tasa", "edad"}
            for hecho in hechos_fuente
            if hecho.apartado == apartado.clave
        )
    ]
    # Una `exception` modela el precepto si está en su región de código o si vive en el scope en el
    # que empieza el código del artículo: un módulo puede declarar todas sus etiquetas al principio
    # del scope, antes del primer hecho, y entonces ninguna región la contiene. El scope de otro
    # bloque del mismo módulo no la respalda.
    escopo_del_articulo = next(
        (hecho.scope for region in regiones for hecho in region.hechos if hecho.scope is not None),
        None,
    )
    excepciones_del_articulo = [
        (linea, texto)
        for linea, texto, escopo in modulo.excepciones
        if any(region.linea_inicio <= linea <= region.linea_fin for region in regiones)
        or (escopo is not None and escopo == escopo_del_articulo)
    ]
    if apartados_con_excepcion and not excepciones_del_articulo:
        apartado = apartados_con_excepcion[0]
        encontrado = RE_EXCEPCION.search(apartado.texto)
        linea_excepcion = (
            _linea_en(apartado, encontrado.start()) if encontrado else apartado.linea
        )
        add(
            "excepcion_no_modelada",
            INDICIO,
            [
                f"{articulo.fichero}:{linea_excepcion}: "
                f"«{_fragmento_en_linea(apartado, linea_excepcion)}»"
            ],
            {
                "tipo": "hallazgo",
                "concepto": "excepcion",
                "apartado": apartado.clave,
                "valores": {"fuente": "salvo/excepto/no obstante", "catala": None, "unidad": "texto"},
                "detalle": (
                    "el apartado exceptúa supuestos y el módulo no declara ningún `label`/`exception`: "
                    "AGENTS.md §1.2 prohíbe silenciar la excepción con una condición negativa"
                ),
            },
            regiones[0].linea_inicio if regiones else None,
        )

    # --- redondeos ----------------------------------------------------------
    for linea, clase, detalle in modulo.redondeos:
        region = next(
            (region for region in modulo.regiones if region.linea_inicio <= linea <= region.linea_fin),
            None,
        )
        if region is not None and not any(
            clave == articulo.clave for _, clave in region.articulos
        ):
            continue
        add(
            clase,
            INDICIO,
            [_evidencia_linea(modulo, linea)],
            {
                "tipo": "hallazgo",
                "concepto": "redondeo",
                "apartado": None,
                "valores": {"fuente": None, "catala": detalle, "unidad": "operacion"},
                "detalle": (
                    "ADR 003 §3.d.1: la magnitud compuesta se arrastra en `decimal` y se convierte "
                    "a `money` una sola vez; dos operaciones encadenadas redondean dos veces"
                ),
            },
            linea,
        )

    cobertura = {
        "articulo": etiqueta,
        "norma": norma.id,
        "apartados": _cobertura_apartados(articulo, hechos_fuente, hechos_codigo, regiones),
    }
    return hallazgos, cobertura


def _escalas_en_region(modulo: Modulo, regiones: Sequence[Region]) -> int:
    """Cuántas listas de `ScaleBracket` declara el código de las regiones del artículo.

    Un mismo bloque puede declarar la escala estatal y la autonómica (`state_gross_tax` lo hace con
    los arts. 63 y 65): comparar la tabla del artículo contra las dos escalas a la vez atribuye a un
    precepto los tipos del otro, así que solo se compara cuando hay una sola escala.
    """
    total = 0
    for region in regiones:
        en_escala = False
        for numero in range(region.linea_inicio, region.linea_fin + 1):
            linea = modulo.lineas[numero - 1]
            if re.match(r"^\s*(definition|let)\b", linea):
                en_escala = False
            if "ScaleBracket" in linea:
                if not en_escala:
                    total += 1
                en_escala = True
    return total


def _comparar_escala(
    articulo: ArticuloFuente, hechos_fuente: Sequence[Hecho], tasas_tramo: Sequence[HechoCodigo]
) -> tuple[list[tuple[Decimal, int, str]], tuple[int, int] | None]:
    """Tipos de la tabla del artículo con su fila y desajuste de número de tramos.

    Una tabla del BOE se copia fila a fila en el módulo y el último número de cada fila es el
    tipo del tramo; la comparación solo se intenta cuando hay al menos dos filas con tipo y el
    módulo declara tramos, y el número de filas tiene que casar para poder atar 1:1. Cada tipo
    viaja con la línea de su fila, que es la que cita la evidencia.
    """
    tasas: list[tuple[Decimal, int, str]] = []
    for apartado in articulo.apartados:
        for numero_fila, fila in apartado.filas:
            celdas = [celda.strip() for celda in fila.strip("|").split("|")]
            valores = [
                valor for valor in (parse_es_number(celda) for celda in celdas) if valor is not None
            ]
            if len(valores) < 2:
                continue
            ultimo = valores[-1]
            if ultimo > 60:
                continue
            tasas.append((ultimo, numero_fila, fila))
    if len(tasas) < 2 or not tasas_tramo:
        return [], None
    if len(tasas) != len(tasas_tramo):
        return tasas, (len(tasas), len(tasas_tramo))
    return tasas, None


def _cobertura_apartados(
    articulo: ArticuloFuente,
    hechos_fuente: Sequence[Hecho],
    hechos_codigo: Sequence[HechoCodigo],
    regiones: Sequence[Region],
) -> list[dict]:
    apartados: list[dict] = []
    for apartado in articulo.apartados:
        propios = [hecho for hecho in hechos_fuente if hecho.apartado == apartado.clave]
        if not propios:
            apartados.append(
                {
                    "apartado": apartado.clave,
                    "linea": apartado.linea,
                    "hechos": 0,
                    "conciliados": 0,
                    "estado": "sin_hechos",
                }
            )
            continue
        conciliados = sum(
            1 for hecho in propios if _hecho_conciliado(hecho, hechos_codigo, regiones)
        )
        if conciliados == len(propios):
            estado = "conciliado"
        elif conciliados == 0:
            estado = "sin_respaldo"
        else:
            estado = "parcial"
        apartados.append(
            {
                "apartado": apartado.clave,
                "linea": apartado.linea,
                "hechos": len(propios),
                "conciliados": conciliados,
                "estado": estado,
            }
        )
    return apartados


# ---------------------------------------------------------------------------
# Eventos
# ---------------------------------------------------------------------------

def _evento(hallazgo: Hallazgo) -> dict:
    norma = hallazgo.norma
    # Copia profunda: el evento que se entrega al llamador no comparte ni el objeto `valores` ni
    # la lista `apartados` con el hallazgo interno, así que mutar un evento no puede corromper
    # otro evento ni una auditoría posterior.
    payload = copy.deepcopy(hallazgo.payload)
    payload.setdefault("clase", hallazgo.clase)
    payload.setdefault("severidad", hallazgo.severidad)
    payload.setdefault("modulo", hallazgo.modulo)
    if hallazgo.linea_modulo is not None:
        payload.setdefault("linea_catala", hallazgo.linea_modulo)
    return {
        "kind": KIND,
        "boe_id": norma.boe_id if norma else None,
        "article": hallazgo.article,
        "tax_year": norma.tax_year if norma else None,
        "source_commit": norma.commit if norma else None,
        "evidence": list(hallazgo.evidencias),
        "review_required": hallazgo.severidad in {ERROR, INDICIO},
        "payload": payload,
    }


def _respaldo_fuente(
    articulos: Iterable[ArticuloFuente],
) -> dict[str, object]:
    """Valores que la ley escribe en los preceptos citados por el módulo.

    ``cuantificadores`` mapea cada importe al conjunto de cuantificadores con que los preceptos
    citados lo califican: si el mismo importe aparece como tope en un artículo y como umbral
    mínimo en otro, el auditor no puede saber cuál manda y no juzga el operador.
    """
    respaldo: dict[str, object] = {
        "importes": set(),
        "tasas": set(),
        "fechas": set(),
        "cuantificadores": {},
    }
    for articulo in articulos:
        for hecho in hechos_de_articulo(articulo):
            if hecho.clase == "importe" and hecho.valor not in IMPORTES_TRIVIALES:
                respaldo["importes"].add(hecho.valor)  # type: ignore[union-attr]
                if hecho.cuantificador is not None:
                    respaldo["cuantificadores"].setdefault(hecho.valor, set()).add(  # type: ignore[union-attr]
                        hecho.cuantificador
                    )
            elif hecho.clase == "tasa":
                respaldo["tasas"].add(hecho.valor)  # type: ignore[union-attr]
            elif hecho.clase == "fecha":
                respaldo["fechas"].add(hecho.valor)  # type: ignore[union-attr]
    return respaldo


def auditar(root: Path = ROOT, rutas: Sequence[Path] | None = None) -> list[dict]:
    """Audita el repo (o los módulos indicados) y devuelve los eventos."""
    manifiesto = cargar_manifiesto(root)
    indices: dict[str, dict[str, ArticuloFuente]] = {}

    def indice(norma_id: str) -> dict[str, ArticuloFuente]:
        if norma_id not in indices:
            norma = manifiesto.norma(norma_id)
            indices[norma_id] = indexar_fuente(norma, root) if norma else {}
        return indices[norma_id]

    if rutas is None:
        rutas = sorted(
            ruta
            for ruta in (root / "src").glob("**/*.catala_en.md")
            if "tests" not in ruta.parts
        )

    hallazgos: list[Hallazgo] = []
    coberturas: list[dict] = []
    for ruta in rutas:
        modulo = analizar_modulo(ruta, root, manifiesto)
        if modulo is None:
            continue
        resueltos, fallidas = resolver_articulos(modulo, manifiesto, _IndicesPerezosos(indice))
        if not resueltos:
            claves_fallidas = {clave for _, clave in fallidas}
            if claves_fallidas:
                hallazgos.append(
                    Hallazgo(
                        clase="cita_sin_fuente",
                        severidad=INFO,
                        modulo=modulo.ruta,
                        linea_modulo=None,
                        norma=None,
                        article=None,
                        evidencias=[
                            f"{modulo.ruta}:{linea}: «{fragmento}»"
                            for linea, _, clave, fragmento in modulo.citas_lineas
                            if clave in claves_fallidas
                        ][:5],
                        payload={
                            "tipo": "hallazgo",
                            "concepto": "fuente",
                            "claves_citadas": sorted(claves_fallidas),
                            "valores": {"fuente": None, "catala": None, "unidad": None},
                            "detalle": (
                                "ninguna de las citas del módulo resuelve a una fuente del "
                                "MANIFEST: el auditor no puede contrastar nada"
                            ),
                        },
                    )
                )
            continue

        respaldo = _respaldo_fuente(resueltos.values())
        declaradas = {clave for _, clave in modulo.declaradas}

        # Importes del código que no respalda ningún precepto citado del módulo. Se informa una
        # vez por módulo: repetirlo artículo a artículo multiplica el mismo hallazgo.
        sin_respaldo = {
            valor: lineas
            for valor, lineas in _importes_significativos(modulo.hechos).items()
            if valor not in respaldo["importes"]
        }
        if sin_respaldo:
            evidencias = [
                _evidencia_codigo(modulo, hecho)
                for hecho in modulo.hechos
                if hecho.clase == "importe" and hecho.valor in sin_respaldo
            ][:5]
            hallazgos.append(
                Hallazgo(
                    clase="importe_sin_respaldo",
                    severidad=INDICIO,
                    modulo=modulo.ruta,
                    linea_modulo=min(sin_respaldo.values())[0],
                    norma=manifiesto.norma(next(iter(resueltos))[0]),
                    article=_etiqueta_articulo(next(iter(resueltos.values()))),
                    evidencias=evidencias,
                    payload={
                        "tipo": "hallazgo",
                        "concepto": "importe",
                        "apartado": None,
                        "valores": {
                            "fuente": None,
                            "catala": sorted(_formato(valor) for valor in sin_respaldo),
                            "unidad": "euros",
                        },
                        "detalle": (
                            "estos importes no aparecen literalmente en ningún artículo citado "
                            "del módulo: puede ser un agregado calculado (legítimo) o una cifra "
                            "sin respaldo en el texto fijado"
                        ),
                    },
                )
            )

        # Tipos de tramo sin respaldo en ningún precepto citado (una escala se copia del BOE).
        tasas_tramo = {
            hecho.valor: hecho
            for hecho in modulo.hechos
            if hecho.clase == "tasa" and hecho.variable == "rate" and hecho.valor not in respaldo["tasas"]
        }
        if tasas_tramo:
            hallazgos.append(
                Hallazgo(
                    clase="tasa_sin_respaldo",
                    severidad=INDICIO,
                    modulo=modulo.ruta,
                    linea_modulo=min(hecho.linea for hecho in tasas_tramo.values()),
                    norma=manifiesto.norma(next(iter(resueltos))[0]),
                    article=_etiqueta_articulo(next(iter(resueltos.values()))),
                    evidencias=[
                        _evidencia_codigo(modulo, hecho)
                        for hecho in list(tasas_tramo.values())[:5]
                    ],
                    payload={
                        "tipo": "hallazgo",
                        "concepto": "porcentaje",
                        "apartado": None,
                        "valores": {
                            "fuente": None,
                            "catala": sorted(_formato(valor) for valor in tasas_tramo),
                            "unidad": "porcentaje",
                        },
                        "detalle": (
                            "tipos de tramo de una escala que no aparecen en ninguna tabla ni "
                            "porcentaje de los preceptos citados: pueden venir de una remisión a "
                            "otra ley que el módulo no cita, o estar mal copiados"
                        ),
                    },
                )
            )

        for (norma_id, clave), articulo in resueltos.items():
            regiones = [
                region
                for region in modulo.regiones
                if any(clave_region == clave for _, clave_region in region.articulos)
            ]
            norma = manifiesto.norma(norma_id) or manifiesto.norma(articulo.norma)
            if norma is None:
                continue
            if not regiones:
                if clave not in declaradas:
                    continue
                hechos = list(hechos_de_articulo(articulo))
                if not hechos:
                    continue
                hallazgos.append(
                    Hallazgo(
                        clase="articulo_sin_codigo",
                        severidad=INFO,
                        modulo=modulo.ruta,
                        linea_modulo=None,
                        norma=norma,
                        article=_etiqueta_articulo(articulo),
                        evidencias=[
                            f"{articulo.fichero}:{articulo.linea}: «{articulo.etiqueta}»",
                        ],
                        payload={
                            "tipo": "hallazgo",
                            "concepto": "cobertura",
                            "apartado": None,
                            "valores": {"fuente": len(hechos), "catala": 0, "unidad": "hechos"},
                            "detalle": (
                                "el módulo cita el precepto pero no tiene código que le "
                                "corresponda: o se implementa o la cita se retira"
                            ),
                        },
                    )
                )
                continue
            encontrados, cobertura = auditar_articulo(
                modulo, articulo, regiones, norma, respaldo
            )
            hallazgos.extend(encontrados)
            coberturas.append(cobertura | {"modulo": modulo.ruta})

    hallazgos.sort(key=lambda h: (h.modulo, h.linea_modulo or 0, h.clase, h.article or ""))
    eventos = [_evento(hallazgo) for hallazgo in hallazgos]
    eventos.extend(_eventos_cobertura(coberturas))
    eventos.append(_evento_resumen(eventos))
    return eventos


class _IndicesPerezosos(dict):
    """Índice de artículos que se construye a demanda, una vez por norma."""

    def __init__(self, constructor: Callable[[str], dict[str, ArticuloFuente]]) -> None:
        super().__init__()
        self._constructor = constructor

    def __missing__(self, clave: str) -> dict[str, ArticuloFuente]:
        self[clave] = self._constructor(clave)
        return self[clave]

    def get(self, clave, default=None):  # type: ignore[override]
        if clave not in self:
            self[clave] = self._constructor(clave)
        return dict.__getitem__(self, clave)


def _eventos_cobertura(coberturas: Sequence[dict]) -> list[dict]:
    eventos: list[dict] = []
    por_modulo: dict[str, list[dict]] = {}
    for cobertura in coberturas:
        por_modulo.setdefault(cobertura["modulo"], []).append(cobertura)
    for modulo, articulos in sorted(por_modulo.items()):
        apartados = [apartado for articulo in articulos for apartado in articulo["apartados"]]
        conciliados = sum(apartado["conciliados"] for apartado in apartados)
        hechos = sum(apartado["hechos"] for apartado in apartados)
        eventos.append(
            {
                "kind": KIND,
                "boe_id": None,
                "article": None,
                "tax_year": None,
                "source_commit": None,
                "evidence": [f"{modulo}: {len(articulos)} artículo(s) con código"],
                "review_required": False,
                "payload": {
                    "tipo": "cobertura",
                    "clase": "cobertura",
                    "severidad": INFO,
                    "concepto": "cobertura",
                    "modulo": modulo,
                    "apartados": apartados,
                    "articulos": [
                        {
                            "article": articulo["articulo"],
                            "norma": articulo["norma"],
                            "apartados": len(articulo["apartados"]),
                        }
                        for articulo in articulos
                    ],
                    "valores": {
                        "fuente": hechos,
                        "catala": conciliados,
                        "unidad": "hechos",
                    },
                    "cobertura": round(conciliados / hechos, 4) if hechos else None,
                },
            }
        )
    return eventos


def _evento_resumen(eventos: Sequence[dict]) -> dict:
    por_clase: dict[str, int] = {}
    por_severidad: dict[str, int] = {}
    for evento in eventos:
        payload = evento.get("payload", {})
        clase = payload.get("clase", "desconocida")
        por_clase[clase] = por_clase.get(clase, 0) + 1
        severidad = payload.get("severidad", INFO)
        por_severidad[severidad] = por_severidad.get(severidad, 0) + 1
    return {
        "kind": KIND,
        "boe_id": None,
        "article": None,
        "tax_year": None,
        "source_commit": None,
        "evidence": [],
        "review_required": False,
        "payload": {
            "tipo": "resumen",
            "clase": "resumen",
            "severidad": INFO,
            "concepto": "resumen",
            "por_clase": dict(sorted(por_clase.items())),
            "por_severidad": dict(sorted(por_severidad.items())),
            "valores": {
                "fuente": por_severidad.get(ERROR, 0),
                "catala": por_severidad.get(INDICIO, 0),
                "unidad": "hallazgos",
            },
        },
    }


def run(root: Path, events: list[dict]) -> list[dict]:
    """Contrato común de la línea LG19: audita ``root`` y añade los eventos a ``events``."""
    events.extend(auditar(Path(root)))
    return events


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _formato_texto(eventos: Sequence[dict]) -> str:
    lineas: list[str] = []
    for evento in eventos:
        payload = evento["payload"]
        if payload.get("tipo") == "resumen":
            continue
        if payload.get("tipo") == "cobertura":
            conciliados = payload["valores"]["catala"]
            hechos = payload["valores"]["fuente"]
            lineas.append(
                f"[cobertura] {payload['modulo']}: {conciliados}/{hechos} hechos conciliados"
            )
            continue
        severidad = payload.get("severidad", INFO).upper()
        lineas.append(
            f"[{severidad}] {payload.get('clase')} · artículo {evento['article']} · "
            f"{evento['boe_id'] or 'sin norma'}"
        )
        for evidencia in evento["evidence"]:
            lineas.append(f"    {evidencia}")
        detalle = payload.get("detalle")
        if detalle:
            lineas.append(f"    → {detalle}")
    resumen = next((e for e in eventos if e["payload"].get("tipo") == "resumen"), None)
    if resumen:
        por_severidad = resumen["payload"]["por_severidad"]
        lineas.append("")
        lineas.append(
            "Total: "
            + ", ".join(f"{valor} {clave}" for clave, valor in por_severidad.items())
            + f" ({resumen['payload']['por_clase']})"
        )
    return "\n".join(lineas)


def main(argv: Sequence[str] | None = None) -> int:
    analizador = argparse.ArgumentParser(
        prog="lg_auditoria.py",
        description="Audita divergencias entre sources/ y los módulos Catala de src/.",
    )
    analizador.add_argument("--root", type=Path, default=ROOT, help="raíz del repo a auditar")
    analizador.add_argument(
        "--module",
        action="append",
        default=[],
        metavar="RUTA",
        help="módulo a auditar (repetible, ruta relativa a --root)",
    )
    analizador.add_argument("--article", action="append", default=[], help="limita a ese artículo")
    analizador.add_argument("--clase", action="append", default=[], choices=CLASES, help="clase de hallazgo")
    analizador.add_argument(
        "--severidad",
        action="append",
        default=[],
        choices=SEVERIDADES,
        help="severidad a incluir (repetible)",
    )
    analizador.add_argument("--json", action="store_true", help="salida JSON (lista de eventos)")
    analizador.add_argument("--compact", action="store_true", help="JSON en una sola línea")
    analizador.add_argument(
        "--fail-on",
        choices=("none", ERROR, INDICIO),
        default=ERROR,
        help="código de salida 1 si hay hallazgos de ese nivel o peor (por defecto: error)",
    )
    argumentos = analizador.parse_args(argv)

    root = argumentos.root.resolve()
    if not root.is_dir():
        print(f"error: {root} no es un directorio", file=sys.stderr)
        return 2
    rutas = [root / ruta for ruta in argumentos.module] if argumentos.module else None
    if rutas is not None:
        faltan = [ruta for ruta in rutas if not ruta.is_file()]
        if faltan:
            print(f"error: no existe {faltan[0]}", file=sys.stderr)
            return 2

    eventos = auditar(root, rutas)

    def interesante(evento: dict) -> bool:
        payload = evento["payload"]
        if payload.get("tipo") == "resumen":
            return False
        if argumentos.severidad:
            if payload.get("severidad") not in argumentos.severidad:
                return False
        if argumentos.clase and payload.get("clase") not in argumentos.clase:
            return False
        if argumentos.article:
            pedidos = {numero.lstrip("0") or "0" for numero in argumentos.article}
            if (evento["article"] or "").lstrip("0") not in pedidos:
                return False
        return True

    seleccionados = [evento for evento in eventos if interesante(evento)]
    resumen = next((evento for evento in eventos if evento["payload"].get("tipo") == "resumen"), None)

    if argumentos.json:
        salida = seleccionados + ([resumen] if resumen else [])
        print(
            json.dumps(
                salida, ensure_ascii=False, indent=None if argumentos.compact else 2, sort_keys=False
            )
        )
    else:
        print(_formato_texto(seleccionados + ([resumen] if resumen else [])))

    if argumentos.fail_on == "none":
        return 0
    umbral = {ERROR: {ERROR}, INDICIO: {ERROR, INDICIO}}[argumentos.fail_on]
    if any(evento["payload"].get("severidad") in umbral for evento in seleccionados):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
