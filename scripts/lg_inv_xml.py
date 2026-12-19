#!/usr/bin/env python3
"""INV19 1/12 — adaptador XML BOE → registros con bloque, fechas y trazabilidad (offline).

Qué hace
--------
Convierte el XML de legislación consolidada del BOE (`/api/legislacion-consolidada/id/{id}/texto`,
la forma `<response><data><texto><bloque><version><p>`) en **registros** —una fila por
(bloque, versión, unidad)— y, a partir de ellos, responde a la consulta del contrato LG19:
para `boe_id` + `article` + `tax_year`, qué redacción y qué unidad del precepto regían en el
devengo del ejercicio, con qué fechas y con qué trazabilidad.

Es la **prueba offline** del adaptador, no el adaptador de producción: lee XML ya fijado y casos
sintéticos, escribe solo por la salida estándar y no descarga nada. La auditoría del pipeline que
inspira el formato está en `docs/lg_inv_xml.md`.

El registro, en una línea
-------------------------
```json
{"article": "art-24",
 "bloque":    {"id": "a24", "tipo": "precepto", "titulo": "Artículo 24. …", "caducidad": null},
 "version":   {"id_norma": "BOE-A-2006-20764", "publicacion": "2006-11-29",
               "vigencia": "2007-01-01", "en_vigor_desde": "2007-01-01"},
 "unidad":    {"ruta": ["1"], "parrafos": 1, "huella": "…"}}
```

El bloque que declara el precepto, las fechas de la redacción que lo escribió y la huella de la
unidad concreta. Nada de eso lo da hoy el Markdown de `sources/`, y de ahí sale la comparación.

Qué **no** hace
---------------
- **No instala ni importa `legalize`.** El pipeline auditado (`legalize-pipeline` @ `add9727`) es
  MIT, pero arrastra `lxml`, `requests`, `pyyaml`, `click` y `rich`; este módulo es stdlib pura y
  comparte con él el **formato** (bloques, versiones, fechas), no el código. Ver «Reutilización»
  en `docs/lg_inv_xml.md`.
- **No renderiza Markdown.** El lado Markdown se lee con `normative_impact.extract_source`, que ya
  indexa preceptos y notas en LG19; aquí solo se compara lo que ese índice ya sabe.
- **No deduce vigencia por publicación.** Un `<version>` cuya `fecha_vigencia` cae después del
  devengo **no** se elige aunque su `fecha_publicacion` sea anterior: son las dos lecturas que el
  pipeline auditado documenta como distintas en el 88,6 % de las normas y la razón del módulo.
- **No inventa el `unit_path`.** Si un párrafo no numera su apartado ni su letra, sigue en la
  unidad vigente; no se rellena con `"?"`, `""` ni un ordinal supuesto. Cuando la numeración se
  reinicia o se repite, se emite aviso y el evento pide revisión.
- **No escribe.** `run()` es de solo lectura sobre el árbol que se le pasa; guardar un informe es
  cosa de quien lo llama (`--check` y la CLI salen por la salida estándar).

Contrato de eventos
-------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]` es offline y determinista. Cada evento
—de entrada y de salida— lleva `kind` (`"inv_xml"`), `boe_id`, `article` (identificador completo del
precepto: `art-24`, `da-61`), `tax_year`, `source_commit`, `evidence`, `review_required` y
`payload`. En la entrada el `payload` son las opciones de la consulta; en la salida, el resultado:
`payload.source_id`, `payload.unit_path` (lista de apartados/letras; **vacía si el artículo entero**)
y los datos del adaptador (`fechas`, `bloque`, `unidades`, `seleccion`, `trazabilidad`, `notas`,
`referencias`, `avisos`). Falta de dato → `null`; nunca `""`, `0` ni la fecha de hoy.

Cómo se decide la redacción y la unidad
---------------------------------------
1. **El bloque** se busca por su precepto, que sale del `titulo` del `<bloque>` («Artículo 24. …»)
   con el analizador de encabezados de `normative_impact.parse_precept_heading`; si el título no se
   deja leer, se prueba el `id` del BOE (`a24` → `art-24`) y, si tampoco, el evento pide revisión.
2. **La versión** se elige por `en_vigor_desde` (= `fecha_vigencia`; si el BOE no la declara, la
   `fecha_publicacion`, que es lo que significa su silencio) y nunca posterior al devengo
   (`tax_year-12-31`, o `payload.as_of`). Se informa además la lectura **por publicación** para
   decir si las dos coinciden: cuando no coinciden, el evento pide revisión.
3. **La caducidad** del bloque (> `fecha_caducidad`) se aplica como en el pipeline auditado: si el
   bloque caducó antes del devengo, solo sobreviven las versiones que entraron en vigor con la
   caducidad —la que materializa la derogación—; si no hay ninguna, el precepto está derogado y se
   pide revisión en vez de publicar el último texto vivo como derecho vigente.
4. **La unidad** se deduce del texto de cada `<p>`: `N.` / `N.º` / `N.ª` abre apartado y `a)` / `a')`
   abre letra; sin ninguna de las dos cosas, `[]` es el artículo entero. La clase CSS del párrafo no
   decide la unidad (y esa es una de las conclusiones de la auditoría).

CLI
---
```bash
python3 scripts/lg_inv_xml.py --cases
python3 scripts/lg_inv_xml.py --event '{"kind":"inv_xml","boe_id":"BOE-A-2006-20764",
  "article":"art-24","tax_year":2026,"payload":{}}'
python3 scripts/lg_inv_xml.py --events consultas.json --pretty
python3 scripts/lg_inv_xml.py --events - --check
```

Códigos de salida: `0` correcto, `1` con `--check` cuando algún evento lleva `review_required:
true`, `2` error de uso. Documentación: `docs/lg_inv_xml.md`; tests:
`tests/normative/test_lg_inv_xml.py`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Sequence
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parent))

import normative_impact as ni  # noqa: E402

SCHEMA = "quod.lg.inv_xml/1"
KIND = "inv_xml"
MANIFEST_REL = Path("sources") / "MANIFEST.json"
SOURCES_REL = Path("sources")

MODO_REGISTRO = "registro"
MODO_INVENTARIO = "inventario"
MODO_COMPARAR = "comparar"
MODO_MARKDOWN = "markdown"
MODOS = (MODO_REGISTRO, MODO_INVENTARIO, MODO_COMPARAR, MODO_MARKDOWN)

#: Sentinela del BOE para «vigencia indefinida»: no es una fecha.
CENTINELA_INDEFINIDA = "99999999"
#: Techo del BOE: más allá es un centinela numérico, no una fecha publicada.
ANIO_MAXIMO = 2100
#: Tope de avisos por evento; el informe dice cuántos se recortaron.
MAX_AVISOS = 20

RE_ID_BOE = re.compile(r"\b[A-Z]{2,6}-[A-Za-z]-\d{4}-\d+\b")
RE_COMMIT = re.compile(r"^[0-9a-f]{40}$")
RE_ID_BLOQUE = re.compile(r"^(?P<prefijo>a|da|dt|dd|df)(?P<numero>\d+)$")
#: Clave canónica de un precepto ya normalizado: `art-24`, `art-24-bis`, `da-61`, `df-unico` y
#: también `dd-?`, que es la convención de LG19 para una disposición sin ordinal en el encabezado.
RE_CLAVE_PRECEPTO = re.compile(r"^(?:art|da|dt|dd|df)-(?:\d+(?:-[\w']+)*|unico|\?[\w'-]*)$")
RE_APARTADO = re.compile(r"^(?P<numero>\d{1,3})\s*(?:\.(?!\d)|\.\s*[ºª]|[ºª])\s+(?=\S)")
RE_LETRA = re.compile(r"^(?P<letra>[a-zA-Z])(?P<primas>'*)\)\s+(?=\S)")

#: Clases de párrafo que son el encabezado del propio bloque, no una unidad de él.
CLASES_ENCABEZADO = frozenset({"articulo", "disp_num", "disp_tit", "anexo_num", "apendice_num"})
#: Clases del BOE para notas al pie: la trazabilidad de la reforma dentro del XML.
CLASES_NOTA = frozenset({"nota_pie", "nota_pie_2", "siempreSeVe", "textoCompleto", "publicado"})

#: Siglas con que se cita una disposición: `DA 61` es la adicional sexagésima primera.
PREFIJO_DISPOSICION = {
    "da": "adicional",
    "dt": "transitoria",
    "dd": "derogatoria",
    "df": "final",
}

#: Clave del payload de entrada con la ruta del XML, y prefijo obligatorio de esa ruta.
CLAVE_XML = "xml"


# --------------------------------------------------------------------- fechas


def fecha_boe(valor: Any) -> str | None:
    """`YYYYMMDD` del BOE → `YYYY-MM-DD`; centinela, basura o año imposible → `None`.

    El `99999999` del BOE no es una fecha: es su forma de decir «vigencia indefinida». Convertirlo
    en una fecha inventada sería el defecto contrario al que este módulo audita.
    """
    if not isinstance(valor, str):
        return None
    texto = valor.strip()
    if len(texto) != 8 or not texto.isdigit() or texto == CENTINELA_INDEFINIDA:
        return None
    anio, mes, dia = int(texto[:4]), int(texto[4:6]), int(texto[6:8])
    if not 1 <= anio <= ANIO_MAXIMO or not 1 <= mes <= 12 or not 1 <= dia <= 31:
        return None
    iso = f"{anio:04d}-{mes:02d}-{dia:02d}"
    return iso if ni.parse_iso_date(iso) else None


def devengo_de(tax_year: Any, as_of: Any) -> str | None:
    """Fecha de consulta: el `as_of` si lo hay; si no, el cierre del ejercicio (`tax_year-12-31`)."""
    explicito = ni.parse_iso_date(as_of if isinstance(as_of, str) else None)
    if explicito:
        return explicito
    if isinstance(tax_year, int) and not isinstance(tax_year, bool) and 1900 <= tax_year <= 2100:
        return f"{tax_year:04d}-12-31"
    return None


# ---------------------------------------------------------------- XML: lectura


def _local(etiqueta: Any) -> str:
    """Nombre local de una etiqueta: el BOE no usa espacios de nombres, pero un proxy podría."""
    if not isinstance(etiqueta, str):
        return ""
    return etiqueta.rsplit("}", 1)[-1]


@dataclass
class ParrafoXml:
    """Un `<p>` de una versión, con sus referencias explícitas."""

    clase: str
    texto: str
    referencias: tuple[str, ...] = ()
    caduca: str | None = None


@dataclass
class UnidadXml:
    """Una unidad citables del precepto: el artículo entero (`[]`) o un apartado/letra."""

    ruta: tuple[str, ...]
    parrafos: tuple[ParrafoXml, ...]

    @property
    def textos(self) -> str:
        return "\n".join(parrafo.texto for parrafo in self.parrafos)

    @property
    def huella(self) -> str:
        return ni.sha256_text(self.textos)


@dataclass
class VersionXml:
    """Un `<version>`: la redacción de un bloque introducida por una norma, con sus fechas."""

    id_norma: str | None
    publicacion: str | None
    vigencia: str | None
    parrafos: tuple[ParrafoXml, ...]
    notas: tuple[dict[str, Any], ...]
    otras_unidades: int = 0

    @property
    def en_vigor_desde(self) -> str | None:
        """La fecha que el BOE declara; si calla, la publicación — nunca una fecha supuesta."""
        return self.vigencia or self.publicacion

    def como_dict(self) -> dict[str, Any]:
        return {
            "id_norma": self.id_norma,
            "publicacion": self.publicacion,
            "vigencia": self.vigencia,
            "en_vigor_desde": self.en_vigor_desde,
            "parrafos": len(self.parrafos),
            "notas": len(self.notas),
            "otras_unidades": self.otras_unidades,
        }


@dataclass
class BloqueXml:
    """Un `<bloque>` del BOE (precepto, encabezado o preámbulo) con todas sus versiones."""

    id: str
    tipo: str
    titulo: str
    article: str | None
    caducidad: str | None
    versiones: tuple[VersionXml, ...]

    def como_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "tipo": self.tipo,
            "titulo": self.titulo,
            "article": self.article,
            "caducidad": self.caducidad,
            "versiones": len(self.versiones),
        }


@dataclass
class DocumentoXml:
    """El XML ya leído: metadatos de la norma, bloques y lo que no se pudo leer."""

    boe_id: str | None
    metadatos: dict[str, Any] = field(default_factory=dict)
    bloques: list[BloqueXml] = field(default_factory=list)
    avisos: list[dict[str, Any]] = field(default_factory=list)

    def bloques_de(self, article: str | None) -> list[BloqueXml]:
        if article is None:
            return []
        return [
            bloque
            for bloque in self.bloques
            if bloque.article == article
            or _article_desde_id_de_bloque(bloque.id, bloque.tipo) == article
        ]


def _texto_y_referencias(elemento: ElementTree.Element) -> tuple[str, list[str]]:
    """Texto de un nodo con sus remisiones explícitas, en orden de documento.

    El BOE marca las remisiones con `<a class="refPost" referencia="BOE-A-…">` o, en las
    correcciones antiguas, solo con el identificador dentro del texto del ancla. Las dos formas se
    recogen: es la parte de la trazabilidad que el Markdown renderizado ya no distingue de la prosa.
    """
    partes: list[str] = [elemento.text or ""]
    referencias: list[str] = []
    for hijo in elemento:
        etiqueta = _local(hijo.tag)
        if etiqueta == "br":
            partes.append(" ")
        elif etiqueta == "img":
            partes.append(" ")
        else:
            texto_hijo, refs_hijo = _texto_y_referencias(hijo)
            if etiqueta == "a":
                explicita = (hijo.get("referencia") or "").strip()
                if not explicita:
                    encontrada = RE_ID_BOE.search(texto_hijo)
                    explicita = encontrada.group(0) if encontrada else ""
                if explicita:
                    referencias.append(explicita)
            referencias.extend(refs_hijo)
            partes.append(texto_hijo)
        partes.append(hijo.tail or "")
    return _compactar("".join(partes)), referencias


def _compactar(texto: str) -> str:
    return re.sub(r"\s+", " ", texto).strip()


def _parrafo_de(elemento: ElementTree.Element) -> ParrafoXml:
    texto, referencias = _texto_y_referencias(elemento)
    vistos: list[str] = []
    for referencia in referencias:
        if referencia not in vistos:
            vistos.append(referencia)
    return ParrafoXml(
        clase=(elemento.get("class") or "").strip(),
        texto=texto,
        referencias=tuple(vistos),
        caduca=fecha_boe(elemento.get("caduca")),
    )


def _fecha_de_efectos_de_nota(texto: str) -> str | None:
    """Primera fecha que la nota declara, con el analizador de fechas de LG19 (no uno nuevo)."""
    fechas = ni.find_dates(texto)
    return fechas[0]["fecha"] if fechas else None


def _leer_version(elemento: ElementTree.Element, avisos: list[dict[str, Any]]) -> VersionXml:
    parrafos: list[ParrafoXml] = []
    notas: list[dict[str, Any]] = []
    otras = 0
    for hijo in elemento:
        etiqueta = _local(hijo.tag)
        if etiqueta == "p":
            parrafo = _parrafo_de(hijo)
            if parrafo.texto:
                parrafos.append(parrafo)
        elif etiqueta == "blockquote":
            # La cita es texto ajeno al precepto (la redacción anterior, la nota de la reforma):
            # no abre unidad del artículo y se guarda como nota fechada.
            for interno in hijo.iter():
                if _local(interno.tag) != "p":
                    continue
                parrafo = _parrafo_de(interno)
                if not parrafo.texto:
                    continue
                if parrafo.clase in CLASES_NOTA:
                    notas.append(
                        {
                            "texto": parrafo.texto,
                            "clase": ni.classify_note(parrafo.texto),
                            "fecha": _fecha_de_efectos_de_nota(parrafo.texto),
                            "caduca": parrafo.caduca,
                        }
                    )
                else:
                    notas.append(
                        {
                            "texto": parrafo.texto,
                            "clase": "cita",
                            "fecha": _fecha_de_efectos_de_nota(parrafo.texto),
                            "caduca": parrafo.caduca,
                        }
                    )
        elif etiqueta in {"table", "ol", "ul", "img", "pre"}:
            otras += 1
            avisos.append(
                {
                    "motivo": "elemento_sin_unidad",
                    "detalle": f"<{etiqueta}> en la versión de {elemento.get('id_norma') or '?'}: "
                    "no se le asigna apartado/letra",
                }
            )

    publicacion = fecha_boe(elemento.get("fecha_publicacion"))
    if elemento.get("fecha_publicacion") is not None and publicacion is None:
        avisos.append(
            {
                "motivo": "fecha_de_publicacion_ilegible",
                "detalle": f"fecha_publicacion={elemento.get('fecha_publicacion')!r} en "
                f"{elemento.get('id_norma') or '?'}: la versión se conserva sin fecha",
            }
        )
    elif elemento.get("fecha_publicacion") is None:
        avisos.append(
            {
                "motivo": "version_sin_fecha_de_publicacion",
                "detalle": "el XML no declara fecha_publicacion: la versión se conserva sin fecha "
                "en vez de descartarla en silencio",
            }
        )
    vigencia = fecha_boe(elemento.get("fecha_vigencia"))
    return VersionXml(
        id_norma=(elemento.get("id_norma") or "").strip() or None,
        publicacion=publicacion,
        vigencia=vigencia,
        parrafos=tuple(parrafos),
        notas=tuple(notas),
        otras_unidades=otras,
    )


def _article_desde_id_de_bloque(bloque_id: str, tipo: str | None = None) -> str | None:
    """`a24` → `art-24`, `da61` → `da-61`: el `id` del BOE como respaldo del título.

    Solo se acepta para bloques que el propio BOE marca como precepto: un `a1` de un encabezado
    no es el artículo 1 de nada.
    """
    if tipo and tipo.strip() and tipo.strip() != "precepto":
        return None
    encontrado = RE_ID_BLOQUE.match(bloque_id.strip().lower())
    if not encontrado:
        return None
    prefijo = encontrado.group("prefijo")
    if prefijo == "a":
        return _article_desde_titulo(f"Artículo {encontrado.group('numero')}")
    clase = PREFIJO_DISPOSICION.get(prefijo)
    if clase is None:
        return None
    return _article_desde_titulo(f"Disposición {clase} {encontrado.group('numero')}")


def _article_desde_titulo(titulo: str) -> str | None:
    """El precepto que declara el `titulo` del bloque, con el analizador de LG19."""
    texto = _compactar(titulo)
    if not texto:
        return None
    encontrado = re.match(
        r"^(?P<label>Art[ií]culo|Disposici[oó]n)\s+(?P<rest>.+)$", texto, re.IGNORECASE
    )
    if not encontrado:
        return None
    es_articulo = ni.strip_accents(encontrado.group("label").lower()) == "articulo"
    etiqueta = "Artículo" if es_articulo else "Disposición"
    normalizado = ni.parse_precept_heading(etiqueta, encontrado.group("rest"))
    if normalizado is None:
        return None
    return normalizado["key"]


def _leer_bloque(elemento: ElementTree.Element, avisos: list[dict[str, Any]]) -> BloqueXml:
    titulo = _compactar(elemento.get("titulo") or "")
    tipo = (elemento.get("tipo") or "").strip()
    versiones = tuple(
        _leer_version(hijo, avisos) for hijo in elemento if _local(hijo.tag) == "version"
    )
    article = _article_desde_titulo(titulo)
    if article is None and tipo == "precepto":
        article = _article_desde_id_de_bloque(elemento.get("id") or "", tipo)
    return BloqueXml(
        id=(elemento.get("id") or "").strip(),
        tipo=tipo,
        titulo=titulo,
        article=article,
        caducidad=fecha_boe(elemento.get("fecha_caducidad")),
        versiones=versiones,
    )


def _leer_metadatos(raiz: ElementTree.Element) -> dict[str, Any]:
    """Los metadatos de la norma como los publica el BOE, sin traducir ni inventar."""
    metadatos: dict[str, Any] = {}
    for nodo in raiz.iter():
        if _local(nodo.tag) != "metadatos":
            continue
        for hijo in nodo:
            clave = _local(hijo.tag)
            if not clave:
                continue
            valor = _compactar("".join(hijo.itertext()))
            metadatos[clave] = valor or None
            codigo = hijo.get("codigo")
            if codigo:
                metadatos[f"{clave}_codigo"] = codigo
        break
    for clave in ("fecha_publicacion", "fecha_vigencia", "fecha_disposicion",
                  "fecha_actualizacion", "fecha_derogacion", "fecha_anulacion"):
        if clave in metadatos:
            metadatos[clave] = fecha_boe(metadatos[clave])
    return metadatos


def parse_texto_xml(datos: bytes | str) -> DocumentoXml:
    """Lee el XML consolidado del BOE y devuelve sus bloques, versiones y avisos.

    No lanza por un XML raro: un documento ilegible vuelve con `bloques` vacío y un aviso
    `xml_ilegible`, porque el contrato de eventos prefiere un evento con `review_required` a una
    excepción que tumbe la etapa entera.
    """
    crudo = datos.encode("utf-8") if isinstance(datos, str) else datos
    documento = DocumentoXml(boe_id=None)
    try:
        raiz = ElementTree.fromstring(crudo)
    except ElementTree.ParseError as error:
        documento.avisos.append({"motivo": "xml_ilegible", "detalle": str(error)})
        return documento

    documento.metadatos = _leer_metadatos(raiz)
    documento.boe_id = documento.metadatos.get("identificador") or None

    for nodo in raiz.iter():
        if _local(nodo.tag) != "bloque":
            continue
        documento.bloques.append(_leer_bloque(nodo, documento.avisos))

    if not documento.bloques:
        documento.avisos.append(
            {
                "motivo": "sin_bloques",
                "detalle": "el XML no trae ningún <bloque>: no hay estructura que adaptar",
            }
        )
    return documento


# ------------------------------------------------------- XML: bloques → unidades


def dividir_unidades(version: VersionXml) -> tuple[tuple[UnidadXml, ...], list[dict[str, Any]]]:
    """Parte los párrafos de una versión en unidades citables por apartado y letra.

    La regla es el **texto**, no la clase CSS: `1.` / `1.º` abre apartado y `a)` / `a')` abre letra.
    Un párrafo sin marca sigue en la unidad vigente, y el artículo entero es la unidad `[]`. Si la
    numeración se reinicia o una unidad se vuelve a abrir después de dejarla, se avisa: la partición
    se conserva tal cual y el evento pedirá revisión.
    """
    acumulado: dict[tuple[str, ...], list[ParrafoXml]] = {}
    avisos: list[dict[str, Any]] = []
    actual: tuple[str, ...] = ()
    acumulado[actual] = []
    ultimo_apartado: int | None = None
    cerradas: set[tuple[str, ...]] = set()

    for parrafo in version.parrafos:
        if parrafo.clase in CLASES_ENCABEZADO:
            continue
        salto = _salto_de_unidad(parrafo.texto)
        if salto is not None:
            tipo, valor = salto
            if tipo == "apartado":
                numero = int(valor)
                if ultimo_apartado is not None and numero <= ultimo_apartado:
                    avisos.append(
                        {
                            "motivo": "numeracion_reiniciada",
                            "detalle": f"apartado {numero} tras el {ultimo_apartado} en la versión "
                            f"de {version.id_norma or '?'}",
                        }
                    )
                ultimo_apartado = numero
                ruta = (valor,)
            elif actual and actual[0].isdigit():
                ruta = (actual[0], valor)
            else:
                ruta = (valor,)
            if ruta in cerradas:
                avisos.append(
                    {
                        "motivo": "unidad_reabierta",
                        "detalle": f"la unidad {'.'.join(ruta) or '[]'} se había cerrado y vuelve "
                        f"a abrirse en la versión de {version.id_norma or '?'}",
                    }
                )
            if actual in acumulado and actual != ruta:
                cerradas.add(actual)
            actual = ruta
            acumulado.setdefault(actual, [])
        acumulado[actual].append(parrafo)

    unidades: list[UnidadXml] = []
    for ruta, parrafos in acumulado.items():
        if not parrafos:
            continue
        unidades.append(UnidadXml(ruta=ruta, parrafos=tuple(parrafos)))
    if not unidades:
        avisos.append(
            {
                "motivo": "version_sin_parrafos",
                "detalle": f"la versión de {version.id_norma or '?'} no trae párrafos citables",
            }
        )
    return tuple(unidades), avisos


def _salto_de_unidad(texto: str) -> tuple[str, str] | None:
    """`("apartado", "3")` / `("letra", "a'")` / `None` para el comienzo de un párrafo."""
    apartado = RE_APARTADO.match(texto)
    if apartado:
        return ("apartado", apartado.group("numero"))
    letra = RE_LETRA.match(texto)
    if letra:
        return ("letra", letra.group("letra").lower() + letra.group("primas"))
    return None


def registros(documento: DocumentoXml) -> list[dict[str, Any]]:
    """El adaptador en su forma más cruda: una fila por (bloque, versión, unidad).

    Es lo que el módulo promete en el ticket —«registros con bloque, fechas y trazabilidad»— y lo
    que se puede volcar a disco sin interpretar nada: el bloque que lo declara, las fechas de la
    versión que lo redactó y la huella de la unidad concreta.
    """
    filas: list[dict[str, Any]] = []
    for bloque in documento.bloques:
        for indice, version in enumerate(bloque.versiones):
            unidades, avisos = dividir_unidades(version)
            for unidad in unidades:
                filas.append(
                    {
                        "article": bloque.article,
                        "bloque": {
                            "id": bloque.id,
                            "tipo": bloque.tipo,
                            "titulo": bloque.titulo,
                            "caducidad": bloque.caducidad,
                        },
                        "version": {
                            "indice": indice,
                            **version.como_dict(),
                        },
                        "unidad": {
                            "ruta": list(unidad.ruta),
                            "parrafos": len(unidad.parrafos),
                            "huella": unidad.huella,
                            "referencias": [
                                referencia
                                for parrafo in unidad.parrafos
                                for referencia in parrafo.referencias
                            ],
                        },
                        "avisos": avisos,
                    }
                )
    return filas


# ------------------------------------------------------------------- selección


@dataclass
class Seleccion:
    """Qué versión y qué unidad responden a la consulta, y por qué (o por qué no)."""

    bloque: BloqueXml | None
    version: VersionXml | None
    unidades: tuple[UnidadXml, ...]
    unidad: UnidadXml | None
    avisos: list[dict[str, Any]]
    seleccion: dict[str, Any]

    @property
    def requiere_revision(self) -> bool:
        return any(aviso.get("bloquea") for aviso in self.avisos) or bool(
            self.seleccion.get("review_required")
        )


def _por_criterio(
    versiones: Sequence[VersionXml], devengo: str, criterio: str
) -> VersionXml | None:
    clave = "en_vigor_desde" if criterio == "vigencia" else "publicacion"
    candidatas = [
        version
        for version in versiones
        if getattr(version, clave) is not None and getattr(version, clave) <= devengo
    ]
    if not candidatas:
        return None
    return max(
        candidatas,
        key=lambda version: (
            getattr(version, clave) or "",
            version.publicacion or "",
            version.id_norma or "",
        ),
    )


def _describir(version: VersionXml | None) -> dict[str, Any] | None:
    if version is None:
        return None
    return {
        "id_norma": version.id_norma,
        "publicacion": version.publicacion,
        "vigencia": version.vigencia,
        "en_vigor_desde": version.en_vigor_desde,
    }


def seleccionar(
    documento: DocumentoXml,
    article: str,
    devengo: str | None,
    unit_path: tuple[str, ...] = (),
) -> Seleccion:
    """Elige bloque, versión y unidad para el precepto y el devengo pedidos.

    Un dato que no se puede sostener no se rellena: se devuelve la selección vacía con el motivo y
    el evento se marca `review_required`.
    """
    avisos: list[dict[str, Any]] = []
    bloques = documento.bloques_de(article)
    if not bloques:
        return Seleccion(
            bloque=None,
            version=None,
            unidades=(),
            unidad=None,
            avisos=avisos,
            seleccion={
                "por_vigencia": None,
                "por_publicacion": None,
                "coinciden": None,
                "motivo": (
                    "sin_documento_xml" if not documento.bloques else "articulo_ausente_en_el_xml"
                ),
                "review_required": True,
            },
        )
    bloque = bloques[0]
    if len(bloques) > 1:
        avisos.append(
            {
                "motivo": "bloque_duplicado",
                "detalle": f"{len(bloques)} bloques declaran {article}; se usa {bloque.id!r}",
                "bloquea": True,
            }
        )

    if devengo is None:
        versiones = [version for version in bloque.versiones if version.en_vigor_desde]
        elegida = max(
            versiones,
            key=lambda version: (version.en_vigor_desde or "", version.id_norma or ""),
            default=None,
        )
        avisos.append(
            {
                "motivo": "sin_fecha_de_consulta",
                "detalle": "no hay `tax_year` ni `as_of`: se devuelve la última redacción conocida",
                "bloquea": True,
            }
        )
        seleccion = {
            "por_vigencia": _describir(elegida),
            "por_publicacion": _describir(
                max(
                    [version for version in bloque.versiones if version.publicacion],
                    key=lambda version: (version.publicacion or "", version.id_norma or ""),
                    default=None,
                )
            ),
            "coinciden": None,
            "motivo": "sin_fecha_de_consulta",
            "review_required": True,
        }
        unidades = dividir_unidades(elegida)[0] if elegida else ()
        return Seleccion(
            bloque=bloque,
            version=elegida,
            unidades=unidades,
            unidad=_buscar_unidad(unidades, unit_path),
            avisos=avisos,
            seleccion=seleccion,
        )

    caducada = bloque.caducidad is not None and bloque.caducidad <= devengo
    candidatas = list(bloque.versiones)
    if caducada:
        candidatas = [
            version
            for version in candidatas
            if version.en_vigor_desde is not None and version.en_vigor_desde >= bloque.caducidad
        ]
    por_vigencia = _por_criterio(candidatas, devengo, "vigencia")
    por_publicacion = _por_criterio(candidatas, devengo, "publicacion")

    motivo: str | None = None
    review = False
    if por_vigencia is None and caducada:
        motivo = "bloque_caducado_antes_del_devengo"
        review = True
        avisos.append(
            {
                "motivo": motivo,
                "detalle": f"{bloque.id!r} caducó el {bloque.caducidad} y ninguna versión entra en "
                f"vigor con la derogación: el precepto no regía el {devengo}",
                "bloquea": True,
            }
        )
    elif por_vigencia is None:
        motivo = "solo_redaccion_posterior_al_devengo"
        review = True
        futuras = [v for v in bloque.versiones if v.en_vigor_desde and v.en_vigor_desde > devengo]
        avisos.append(
            {
                "motivo": motivo,
                "detalle": (
                    f"la redacción más antigua de {bloque.id!r} entra en vigor el "
                    f"{min((v.en_vigor_desde or '' for v in futuras), default='?')}, después del "
                    f"devengo {devengo}"
                ),
                "bloquea": True,
            }
        )
    else:
        if por_publicacion is not None and por_vigencia.id_norma != por_publicacion.id_norma:
            motivo = "lectura_por_publicacion_distinta"
            review = True
            avisos.append(
                {
                    "motivo": motivo,
                    "detalle": (
                        "por vigencia manda "
                        f"{por_vigencia.id_norma} (en vigor desde {por_vigencia.en_vigor_desde}); "
                        f"por publicación, {por_publicacion.id_norma} "
                        f"(publicada el {por_publicacion.publicacion}). Se devuelve la de vigencia"
                    ),
                    "bloquea": True,
                }
            )
        elif por_publicacion is None:
            motivo = "redaccion_anterior_sin_fecha_de_publicacion"
            review = True

    unidades: tuple[UnidadXml, ...] = ()
    if por_vigencia is not None:
        unidades, avisos_unidades = dividir_unidades(por_vigencia)
        avisos.extend(avisos_unidades)
    unidad = _buscar_unidad(unidades, unit_path)
    if por_vigencia is not None and unit_path and unidad is None:
        motivo = "unidad_ausente_en_la_version"
        review = True
        avisos.append(
            {
                "motivo": motivo,
                "detalle": f"la versión de {por_vigencia.id_norma or '?'} no trae la unidad "
                f"{'.'.join(unit_path)!r}",
                "bloquea": True,
            }
        )

    seleccion = {
        "por_vigencia": _describir(por_vigencia),
        "por_publicacion": _describir(por_publicacion),
        "coinciden": (
            None
            if por_vigencia is None or por_publicacion is None
            else por_vigencia.id_norma == por_publicacion.id_norma
        ),
        "motivo": motivo,
        "review_required": review
        or any(aviso.get("bloquea") for aviso in avisos)
        or any(
            aviso["motivo"] in {"numeracion_reiniciada", "unidad_reabierta"} for aviso in avisos
        ),
    }
    return Seleccion(
        bloque=bloque,
        version=por_vigencia,
        unidades=unidades,
        unidad=unidad,
        avisos=avisos,
        seleccion=seleccion,
    )


def _buscar_unidad(
    unidades: Iterable[UnidadXml], unit_path: tuple[str, ...]
) -> UnidadXml | None:
    for unidad in unidades:
        if unidad.ruta == unit_path:
            return unidad
    return None


# ------------------------------------------------------------ fuente del corpus


def _manifest(root: Path) -> dict[str, Any]:
    ruta = Path(root) / MANIFEST_REL
    if not ruta.exists():
        return {}
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def _entradas_de(manifest: dict[str, Any], boe_id: str) -> list[dict[str, Any]]:
    normas = manifest.get("norms")
    if not isinstance(normas, list):
        return []
    return [
        entrada
        for entrada in normas
        if isinstance(entrada, dict) and entrada.get("boe_id") == boe_id
    ]


def _elegir_entrada(
    entradas: Sequence[dict[str, Any]], source_id: str | None, sufijo: str
) -> dict[str, Any] | None:
    candidatas = [
        entrada
        for entrada in entradas
        if str(entrada.get("local_path") or "").endswith(sufijo)
    ]
    if source_id:
        con_nombre = [entrada for entrada in candidatas if entrada.get("id") == source_id]
        if con_nombre:
            candidatas = con_nombre
    if not candidatas:
        return None
    return max(
        candidatas,
        key=lambda entrada: (str(entrada.get("source_effective_date") or ""), str(entrada.get("id"))),
    )


def _ruta_relativa(root: Path, relativo: str) -> Path | None:
    """Ruta de `sources/` a partir de su forma relativa, o `None` si se sale del corpus.

    El adaptador solo lee el corpus fijado: una ruta absoluta, un `..` o un fichero fuera de
    `sources/` no se abren —no se lee un dato privado porque un evento lo pida.
    """
    candidata = (Path(root) / relativo).resolve()
    corpus = (Path(root) / SOURCES_REL).resolve()
    if corpus not in candidata.parents and candidata != corpus:
        return None
    if not candidata.is_file():
        return None
    return candidata


def _sha256_de(entrada: dict[str, Any], ruta: Path) -> str:
    fijada = entrada.get("sha256")
    if isinstance(fijada, str) and re.fullmatch(r"[0-9a-f]{64}", fijada):
        return fijada
    return ni.sha256_bytes(ruta.read_bytes())


def _commit_de(entrada: dict[str, Any]) -> str | None:
    commit = entrada.get("commit")
    return commit if isinstance(commit, str) and RE_COMMIT.match(commit) else None


# ------------------------------------------------------------------ Markdown


def _registro_markdown(raiz: Path, entrada: dict[str, Any], article: str | None) -> dict[str, Any]:
    """Lo que el Markdown fijado sabe del precepto: frontmatter, índice y notas de efectos.

    No reimplementa el lector: usa `normative_impact.extract_source`, que es el índice de preceptos
    de LG19. Lo que devuelve es, literalmente, **todo** lo que el corpus puede fechar de un artículo.
    """
    ruta = raiz / str(entrada.get("local_path") or "")
    if not ruta.is_file():
        return {"disponible": False, "motivo": "fichero_ausente", "local_path": None}
    extraccion = ni.extract_source(ruta)
    frontmatter = extraccion.frontmatter
    precepto = None
    if article:
        precepto = next(
            (item for item in extraccion.precepts if item.get("key") == article), None
        )
    notas = [
        nota
        for nota in extraccion.notes
        if article is None or nota.get("precepto") == article
    ]
    return {
        "disponible": True,
        "local_path": str(entrada.get("local_path")),
        "sha256": extraccion.sha256,
        "structure": extraccion.structure,
        "identificador": frontmatter.get("identifier"),
        "publicacion": ni.parse_iso_date(frontmatter.get("publication_date")),
        "disposicion": ni.parse_iso_date(frontmatter.get("enactment_date")),
        "vigencia_de_la_norma": ni.parse_iso_date(frontmatter.get("entry_into_force")),
        "actualizacion": ni.parse_iso_date(frontmatter.get("last_updated")),
        "precepto": None
        if precepto is None
        else {
            "key": precepto.get("key"),
            "linea": precepto.get("line"),
            "lineas": precepto.get("lineas"),
            "huella": precepto.get("sha256"),
            "titulo": precepto.get("title"),
        },
        "preceptos_indizados": len(extraccion.precepts),
        "notas": [
            {"fecha": nota.get("fecha"), "clase": nota.get("clase"), "linea": nota.get("line")}
            for nota in notas
        ],
    }


# ------------------------------------------------------------------ comparación

#: Campos que se comparan entre el XML y el Markdown, con la receta de cada lado.
CAMPOS_COMPARADOS = (
    "identificador",
    "publicacion",
    "disposicion",
    "vigencia_de_la_norma",
    "actualizacion",
    "precepto",
    "fecha_de_la_redaccion",
    "procedimiento_de_la_redaccion",
    "caducidad_del_bloque",
    "inventario_de_unidades",
    "referencias_explicitas",
)


def comparar(
    documento: DocumentoXml,
    seleccion: Seleccion,
    markdown: dict[str, Any],
) -> dict[str, Any]:
    """Cara a cara XML ↔ Markdown para el precepto consultado.

    La regla que hace útil la tabla: un campo que un lado no puede dar **no coincide ni deja de
    coincidir**, queda `null` con `disponible_en` diciendo dónde sí está. Y si las dos recetas no
    son la misma (la huella del precepto es el caso claro), la fila se marca `comparable: false`
    en vez de fingir un desacuerdo.
    """
    metadatos = documento.metadatos
    version = seleccion.version
    bloque = seleccion.bloque
    precepto_md = markdown.get("precepto") if markdown.get("disponible") else None
    unidades = [list(unidad.ruta) for unidad in seleccion.unidades]
    referencias = sorted(
        {
            referencia
            for unidad in seleccion.unidades
            for parrafo in unidad.parrafos
            for referencia in parrafo.referencias
        }
    )

    filas: list[dict[str, Any]] = []

    def fila(campo: str, xml: Any, md: Any, *, comparable: bool = True, nota: str | None = None):
        disponible = []
        if xml is not None:
            disponible.append("xml")
        if md is not None:
            disponible.append("markdown")
        se_puede = comparable and xml is not None and md is not None
        filas.append(
            {
                "campo": campo,
                "xml": xml,
                "markdown": md,
                "disponible_en": disponible,
                "comparable": se_puede,
                "coincide": (xml == md) if se_puede else None,
                "motivo": nota,
            }
        )

    fila("identificador", metadatos.get("identificador"), markdown.get("identificador"))
    fila("publicacion", metadatos.get("fecha_publicacion"), markdown.get("publicacion"))
    fila("disposicion", metadatos.get("fecha_disposicion"), markdown.get("disposicion"))
    fila(
        "vigencia_de_la_norma",
        metadatos.get("fecha_vigencia"),
        markdown.get("vigencia_de_la_norma"),
    )
    fila("actualizacion", metadatos.get("fecha_actualizacion"), markdown.get("actualizacion"))
    fila(
        "precepto",
        None if bloque is None else bloque.article,
        None if precepto_md is None else precepto_md.get("key"),
    )
    fila(
        "fecha_de_la_redaccion",
        None if version is None else version.publicacion,
        None,
        nota="el Markdown fija un fichero por norma y fecha: no fechas por precepto",
    )
    fila(
        "procedimiento_de_la_redaccion",
        None if version is None else version.id_norma,
        None,
        nota="`id_norma` del `<version>`: la norma que redactó el precepto",
    )
    fila(
        "caducidad_del_bloque",
        None if bloque is None else bloque.caducidad,
        None,
        nota="el Markdown no declara derogación por bloque",
    )
    fila(
        "inventario_de_unidades",
        unidades or None,
        None,
        nota="apartados y letras: el Markdown no los indexa como estructura",
    )
    fila(
        "referencias_explicitas",
        referencias or None,
        None,
        nota="el render conserva el enlace, no el `referencia` del BOE",
    )

    comparables = [fila for fila in filas if fila["comparable"]]
    disponibles_xml = [fila["campo"] for fila in filas if "xml" in fila["disponible_en"]]
    disponibles_md = [fila["campo"] for fila in filas if "markdown" in fila["disponible_en"]]
    presentes = {fila["campo"] for fila in filas}
    return {
        "filas": filas,
        "resumen": {
            "campos": len(filas),
            "sin_fila": [campo for campo in CAMPOS_COMPARADOS if campo not in presentes],
            "en_ambos": len([f for f in filas if len(f["disponible_en"]) == 2]),
            "solo_xml": len([f for f in filas if f["disponible_en"] == ["xml"]]),
            "solo_markdown": len([f for f in filas if f["disponible_en"] == ["markdown"]]),
            "comparables": len(comparables),
            "coinciden": len([f for f in comparables if f["coincide"] is True]),
            "divergen": [
                f["campo"] for f in comparables if f["coincide"] is False
            ],
            "xml_da": disponibles_xml,
            "markdown_da": disponibles_md,
        },
    }


# --------------------------------------------------------------------- eventos


def _evento(
    *,
    boe_id: str | None,
    article: str | None,
    tax_year: Any,
    source_commit: str | None,
    evidencia: Sequence[str],
    review_required: bool,
    payload: dict[str, Any],
) -> dict[str, Any]:
    """Evento del contrato LG19: `null` en todo dato que falte, nunca una cadena vacía."""
    return {
        "kind": KIND,
        "boe_id": boe_id,
        "article": article,
        "tax_year": tax_year if isinstance(tax_year, int) and not isinstance(tax_year, bool) else None,
        "source_commit": source_commit,
        "evidence": [str(item) for item in evidencia if str(item)],
        "review_required": bool(review_required),
        "payload": payload,
    }


def _recortar_avisos(avisos: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Avisos sin datos internos (`bloquea` es de la decisión, no del informe) y con tope."""
    limpiados = [
        {clave: valor for clave, valor in aviso.items() if clave != "bloquea"}
        for aviso in avisos
    ]
    if len(limpiados) <= MAX_AVISOS:
        return limpiados
    recorte = limpiados[:MAX_AVISOS]
    recorte.append(
        {"motivo": "avisos_recortados", "detalle": f"… y {len(limpiados) - MAX_AVISOS} más"}
    )
    return recorte


def _ruta_de_unidad(valor: Any) -> tuple[str, ...]:
    """`["1", "a"]`, `"1.a"` o `[]` → tupla de apartados/letras; cualquier otra cosa, `()`."""
    if isinstance(valor, str):
        return tuple(pieza for pieza in valor.split(".") if pieza.strip())
    if isinstance(valor, (list, tuple)):
        return tuple(str(pieza) for pieza in valor if str(pieza).strip())
    return ()


def _normalizar_article(article: Any) -> str | None:
    """`art-24`, `art. 24`, `Artículo 24`, `DA 61` y `a24` → la clave canónica del precepto.

    Lo que no es un precepto (`null`, texto libre, un anexo) devuelve `None`: el evento lo dirá en
    lugar de inventar una clave que después no case con ningún bloque.
    """
    if not isinstance(article, str) or not article.strip():
        return None
    texto = _compactar(article)
    if RE_CLAVE_PRECEPTO.fullmatch(texto):
        return texto
    if RE_ID_BLOQUE.match(texto.lower()):
        return _article_desde_id_de_bloque(texto)

    limpio = ni.strip_accents(texto.lower())
    articulo = re.match(r"^art(?:iculo)?\.?\s+", limpio)
    if articulo:
        return _article_desde_titulo(f"Artículo {texto[articulo.end():].strip()}")
    sigla = re.match(r"^(?P<sigla>da|dt|dd|df)\.?\s+", limpio)
    if sigla and sigla.group("sigla") in PREFIJO_DISPOSICION:
        clase = PREFIJO_DISPOSICION[sigla.group("sigla")]
        resto = texto[sigla.end():].strip()
        return _article_desde_titulo(f"Disposición {clase} {resto}")
    disposicion = re.match(r"^disp(?:osicion)?\.?\s+", limpio)
    if disposicion:
        return _article_desde_titulo(f"Disposición {texto[disposicion.end():].strip()}")
    return None


def _resolver_fuente_xml(
    raiz: Path,
    entradas: Sequence[dict[str, Any]],
    payload: dict[str, Any],
) -> tuple[dict[str, Any], Path | None, dict[str, Any] | None, bool]:
    """XML a leer y si su entrada está en el `MANIFEST` (`fijada`).

    Primero el que pide el evento —solo si está dentro de `sources/`— y, si no, el `.xml` fijado de
    la norma. La entrada sintética de un fichero suelto lleva su ruta para que la evidencia y la
    trazabilidad lo nombren, pero `fijada` sigue diciendo `false`: no está en el corpus.
    """
    pedida = payload.get(CLAVE_XML)
    if isinstance(pedida, str) and pedida.strip():
        relativa = pedida.strip()
        ruta = _ruta_relativa(raiz, relativa)
        if ruta is None:
            return (
                {},
                None,
                {
                    "motivo": "xml_fuera_del_corpus",
                    "detalle": f"{relativa!r} no es un fichero de `sources/` bajo la raíz",
                },
                False,
            )
        fijada = next(
            (entrada for entrada in entradas if entrada.get("local_path") == relativa), None
        )
        return ({**{"local_path": relativa}, **(fijada or {})}, ruta, None, fijada is not None)

    fijada = _elegir_entrada(entradas, payload.get("source_id"), ".xml")
    if fijada is None:
        return ({}, None, None, False)
    ruta = _ruta_relativa(raiz, str(fijada.get("local_path") or ""))
    if ruta is None:
        return (
            fijada,
            None,
            {
                "motivo": "xml_fijado_ausente",
                "detalle": f"el MANIFEST fija {fijada.get('local_path')!r} y no es legible",
            },
            False,
        )
    return (fijada, ruta, None, True)


def _evidencia(
    entrada: dict[str, Any],
    article: str | None,
    sha256: str | None,
) -> list[str]:
    """Evidencias en la gramática de `docs/lg_integracion.md`: fuente, huella, commit y norma."""
    items: list[str] = []
    relativa = entrada.get("local_path")
    if isinstance(relativa, str) and relativa:
        items.append(f"{relativa}#{article}" if article else relativa)
    if sha256:
        items.append(f"sha256:{sha256}")
    commit = _commit_de(entrada)
    if commit:
        items.append(f"commit:{commit}")
    boe_id = entrada.get("boe_id")
    if isinstance(boe_id, str) and boe_id:
        items.append(f"boe:{boe_id}")
    return items


def _payload_base(
    *,
    boe_id: str | None,
    source_id: str | None,
    unit_path: Sequence[str],
    modo: str,
    devengo: str | None,
    payload_entrada: dict[str, Any],
) -> dict[str, Any]:
    return {
        "schema": SCHEMA,
        "modo": modo,
        "boe_id": boe_id,
        "source_id": source_id,
        "unit_path": list(unit_path),
        "devengo": devengo,
        "etiqueta": payload_entrada.get("etiqueta"),
    }


def _datos_de_seleccion(documento: DocumentoXml, seleccion: Seleccion) -> dict[str, Any]:
    """Bloque, fechas, unidades y notas de la redacción elegida, sin maquillar ningún hueco."""
    version = seleccion.version
    bloque = seleccion.bloque
    unidad = seleccion.unidad
    if version is None:
        return {
            "bloque": None if bloque is None else bloque.como_dict(),
            "version": None,
            "fechas": None,
            "unidades": [],
            "unidad": None,
            "referencias": [],
            "notas": [],
        }
    parrafos = (
        version.parrafos
        if unidad is None or not unidad.ruta
        else unidad.parrafos
    )
    huella = ni.sha256_text("\n".join(parrafo.texto for parrafo in parrafos))
    return {
        "bloque": None if bloque is None else bloque.como_dict(),
        "version": version.como_dict(),
        "fechas": {
            "publicacion": version.publicacion,
            "vigencia": version.vigencia,
            "en_vigor_desde": version.en_vigor_desde,
            "caducidad": None if bloque is None else bloque.caducidad,
            "disposicion": documento.metadatos.get("fecha_disposicion"),
            "actualizacion": documento.metadatos.get("fecha_actualizacion"),
        },
        "unidades": [
            {"ruta": list(item.ruta), "parrafos": len(item.parrafos)}
            for item in seleccion.unidades
        ],
        "unidad": {
            "ruta": [] if unidad is None else list(unidad.ruta),
            "parrafos": len(parrafos),
            "huella": huella,
        },
        "referencias": sorted(
            {referencia for parrafo in parrafos for referencia in parrafo.referencias}
        ),
        "notas": [
            {
                "fecha": nota.get("fecha"),
                "clase": nota.get("clase"),
                "texto": nota.get("texto"),
            }
            for nota in version.notas
        ],
    }


def _eventos_de_consulta(raiz: Path, manifest: dict[str, Any], evento: dict[str, Any]) -> list[dict[str, Any]]:
    """Un evento de entrada → uno o varios del contrato (el inventario devuelve uno por unidad)."""
    entrada_payload = evento.get("payload")
    payload_entrada: dict[str, Any] = dict(entrada_payload) if isinstance(entrada_payload, dict) else {}
    modo_pedido = payload_entrada.get("modo")
    modo = modo_pedido if modo_pedido in MODOS else MODO_REGISTRO
    boe_id = evento.get("boe_id") if isinstance(evento.get("boe_id"), str) else None
    tax_year = evento.get("tax_year")
    devengo = devengo_de(tax_year, payload_entrada.get("as_of"))
    article_pedido = evento.get("article")
    unit_path = _ruta_de_unidad(payload_entrada.get("unit_path"))

    base = _payload_base(
        boe_id=boe_id,
        source_id=payload_entrada.get("source_id"),
        unit_path=unit_path,
        modo=modo,
        devengo=devengo,
        payload_entrada=payload_entrada,
    )

    if not boe_id:
        base["avisos"] = [{"motivo": "sin_boe_id", "detalle": "el evento no identifica la norma"}]
        return [
            _evento(
                boe_id=None,
                article=None,
                tax_year=tax_year,
                source_commit=None,
                evidencia=[],
                review_required=True,
                payload=base,
            )
        ]

    entradas = _entradas_de(manifest, boe_id)
    if not entradas:
        base["avisos"] = [
            {
                "motivo": "boe_id_fuera_del_manifest",
                "detalle": f"ninguna entrada de {MANIFEST_REL.as_posix()} publica {boe_id}",
            }
        ]
        return [
            _evento(
                boe_id=boe_id,
                article=_normalizar_article(article_pedido),
                tax_year=tax_year,
                source_commit=None,
                evidencia=[],
                review_required=True,
                payload=base,
            )
        ]

    entrada_xml, ruta_xml, problema_xml, xml_fijado = _resolver_fuente_xml(
        raiz, entradas, payload_entrada
    )
    entrada_md = _elegir_entrada(entradas, payload_entrada.get("source_id"), ".md")
    if base["source_id"] is None:
        elegida = entrada_xml or entrada_md
        base["source_id"] = elegida.get("id") if elegida else None

    documento = DocumentoXml(boe_id=boe_id)
    sha_xml: str | None = None
    if ruta_xml is not None:
        sha_xml = _sha256_de(entrada_xml, ruta_xml)
        documento = parse_texto_xml(ruta_xml.read_bytes())
        if documento.boe_id is None:
            documento.boe_id = boe_id
    elif problema_xml is not None:
        documento.avisos.append(problema_xml)

    article = _normalizar_article(article_pedido)
    filas = registros(documento)
    base["registros"] = len(filas)
    base["bloques"] = len(documento.bloques)
    base["preceptos"] = sorted(
        {bloque.article for bloque in documento.bloques if bloque.article}
    )

    seleccion = seleccionar(documento, article, devengo, unit_path) if article else None

    avisos: list[dict[str, Any]] = list(documento.avisos)
    if modo_pedido is not None and modo_pedido not in MODOS:
        avisos.append(
            {
                "motivo": "modo_desconocido",
                "detalle": f"{modo_pedido!r} no es un modo de los documentados; se usa "
                f"{MODO_REGISTRO!r}",
            }
        )
    if any(aviso.get("motivo") == "xml_ilegible" for aviso in documento.avisos):
        base["motivo"] = "xml_ilegible"
    if ruta_xml is None and problema_xml is None:
        avisos.append(
            {
                "motivo": "sin_fuente_xml_fijada",
                "detalle": (
                    f"{MANIFEST_REL.as_posix()} no fija ningún `.xml` de {boe_id}: el corpus de "
                    "Quod guarda solo el Markdown y no puede fechar redacción por precepto"
                ),
            }
        )
        base["motivo"] = base.get("motivo") or "sin_fuente_xml_fijada"
    if article is None:
        avisos.append(
            {
                "motivo": "articulo_no_indicado",
                "detalle": (
                    "el evento no nombra un precepto: no se supone ninguno; los que declara el XML "
                    "van en `payload.preceptos`"
                ),
            }
        )
        base["motivo"] = base.get("motivo") or "articulo_no_indicado"

    datos = (
        {"bloque": None, "version": None, "fechas": None, "unidades": [], "unidad": None,
         "referencias": [], "notas": []}
        if seleccion is None
        else _datos_de_seleccion(documento, seleccion)
    )
    if seleccion is not None:
        base["seleccion"] = seleccion.seleccion
        avisos.extend(seleccion.avisos)
    else:
        base["seleccion"] = {
            "por_vigencia": None,
            "por_publicacion": None,
            "coinciden": None,
            "motivo": base.get("motivo"),
            "review_required": True,
        }

    base.update(datos)
    entrada_fuente = entrada_xml if ruta_xml is not None else (entrada_md or {})
    # El commit es el de la fuente que responde: si se leyó XML, el suyo (aunque no esté fijado y
    # por tanto sea `null`); el del `.md` solo cuenta cuando el Markdown es la fuente.
    commit = _commit_de(entrada_xml) if ruta_xml is not None else _commit_de(entrada_md or {})
    base["trazabilidad"] = {
        "fuente": "xml" if ruta_xml is not None else None,
        "local_path": entrada_fuente.get("local_path"),
        "legalize_path": entrada_xml.get("legalize_path") if ruta_xml is not None else None,
        "commit": commit,
        "sha256": sha_xml,
        "fijada": xml_fijado,
        "id_norma": None if seleccion is None or seleccion.version is None
        else seleccion.version.id_norma,
        "bloque_id": None if seleccion is None or seleccion.bloque is None
        else seleccion.bloque.id,
    }

    markdown: dict[str, Any] | None = None
    if modo in {MODO_COMPARAR, MODO_MARKDOWN}:
        if entrada_md is None:
            avisos.append(
                {
                    "motivo": "sin_fuente_markdown_fijada",
                    "detalle": f"no hay `.md` fijado de {boe_id} en {MANIFEST_REL.as_posix()}",
                }
            )
        else:
            markdown = _registro_markdown(raiz, entrada_md, article)
            if not markdown.get("disponible"):
                avisos.append(
                    {
                        "motivo": "markdown_ilegible",
                        "detalle": str(markdown.get("motivo") or ""),
                    }
                )
                markdown = None
            elif modo == MODO_COMPARAR and ruta_xml is not None and seleccion is not None:
                base["comparacion"] = comparar(documento, seleccion, markdown)
            elif modo == MODO_MARKDOWN:
                base["markdown"] = markdown

    review = (
        bool(base.get("motivo"))
        or seleccion is None
        or seleccion.requiere_revision
        or any(
            aviso["motivo"]
            in {"xml_ilegible", "sin_bloques", "markdown_ilegible", "modo_desconocido"}
            for aviso in avisos
        )
    )

    if modo == MODO_INVENTARIO and seleccion is not None and seleccion.version is not None:
        eventos_inventario = _eventos_de_inventario(
            base=base,
            seleccion=seleccion,
            boe_id=boe_id,
            article=article,
            tax_year=tax_year,
            evidencia=_evidencia(entrada_fuente, article, sha_xml),
            review=review,
            avisos=avisos,
        )
        if eventos_inventario:
            return eventos_inventario

    base["avisos"] = _recortar_avisos(avisos)
    return [
        _evento(
            boe_id=boe_id,
            article=article,
            tax_year=tax_year,
            source_commit=commit,
            evidencia=_evidencia(entrada_fuente, article, sha_xml),
            review_required=review,
            payload=base,
        )
    ]


def _eventos_de_inventario(
    *,
    base: dict[str, Any],
    seleccion: Seleccion,
    boe_id: str,
    article: str,
    tax_year: Any,
    evidencia: Sequence[str],
    review: bool,
    avisos: Sequence[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Un evento por unidad citable del precepto, más el artículo entero (`[]`)."""
    eventos: list[dict[str, Any]] = []
    for unidad in seleccion.unidades:
        payload = dict(base)
        payload["unit_path"] = list(unidad.ruta)
        payload["unidad"] = {
            "ruta": list(unidad.ruta),
            "parrafos": len(unidad.parrafos),
            "huella": unidad.huella,
        }
        payload["avisos"] = _recortar_avisos(avisos)
        eventos.append(
            _evento(
                boe_id=boe_id,
                article=article,
                tax_year=tax_year,
                source_commit=base["trazabilidad"]["commit"],
                evidencia=evidencia,
                review_required=review,
                payload=payload,
            )
        )
    return eventos


def run(root: Path, events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Adapta el XML fijado de cada evento a registros y devuelve eventos del contrato LG19.

    Offline y determinista: no hay red, no hay reloj y no se escribe nada. La entrada no se muta;
    cada evento de entrada produce uno (o, en `inventario`, uno por unidad citable).
    """
    raiz = Path(root)
    manifest = _manifest(raiz)
    salida: list[dict[str, Any]] = []
    for evento in events:
        if not isinstance(evento, dict):
            continue
        salida.extend(_eventos_de_consulta(raiz, manifest, evento))
    return salida


# ------------------------------------------------------------------- CLI y casos


CASOS_SINTETICOS = (
    {
        "etiqueta": "decreto_de_2026_publicado",
        "detalle": "dos versiones: la de 2015 y la publicada el 2026-11-26 con efectos 2027-01-01",
        "esperado": "el devengo 2026-12-31 usa la de 2015; `coinciden: false` y revisión",
    },
    {
        "etiqueta": "apartado_y_letra",
        "detalle": "un artículo con `1.`, `a)`, `b)` y `2.`",
        "esperado": "`unit_path` `[\"1\"]`, `[\"1\",\"a\"]`, `[\"1\",\"b\"]` y `[\"2\"]`",
    },
    {
        "etiqueta": "bloque_derogado",
        "detalle": "`fecha_caducidad` anterior al devengo y sin versión que la materialice",
        "esperado": "`review_required` y `motivo: bloque_caducado_antes_del_devengo`",
    },
    {
        "etiqueta": "version_sin_fecha",
        "detalle": "un `<version>` sin `fecha_publicacion`",
        "esperado": "la versión se conserva sin fecha, con aviso y revisión",
    },
    {
        "etiqueta": "sin_xml_fijado",
        "detalle": "el `MANIFEST` fija el `.md` (el corpus real de Quod)",
        "esperado": "`motivo: sin_fuente_xml_fijada` y revisión",
    },
)


def _casos() -> dict[str, Any]:
    return {
        "schema": SCHEMA,
        "kind": KIND,
        "casos": list(CASOS_SINTETICOS),
        "contrato": "run(root: pathlib.Path, events: list[dict]) -> list[dict], offline",
    }


def _leer_eventos(texto: str) -> list[dict[str, Any]]:
    payload = json.loads(texto)
    if isinstance(payload, dict):
        for clave in ("events", "eventos"):
            if isinstance(payload.get(clave), list):
                payload = payload[clave]
                break
        else:
            payload = [payload]
    if not isinstance(payload, list):
        raise ValueError("se esperaba una lista de eventos o un documento con `events`")
    return [evento for evento in payload if isinstance(evento, dict)]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_inv_xml.py",
        description="INV19 1/12 — adaptador offline de XML BOE a registros con bloque, fechas y "
        "trazabilidad (kind `inv_xml`).",
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="raíz del repositorio (por defecto, la del script)")
    parser.add_argument("--cases", action="store_true", help="lista los casos sintéticos del módulo")
    parser.add_argument("--event", help="un evento JSON en línea")
    parser.add_argument("--events", help="fichero con eventos JSON, o `-` para la entrada estándar")
    parser.add_argument("--pretty", action="store_true", help="JSON con sangrado")
    parser.add_argument("--check", action="store_true",
                        help="sale 1 si algún evento devuelto lleva `review_required: true`")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cases:
        print(json.dumps(_casos(), ensure_ascii=False, indent=2 if args.pretty else None))
        return 0
    if not args.event and not args.events:
        print("lg_inv_xml.py: hace falta --event, --events o --cases", file=sys.stderr)
        return 2
    try:
        if args.event:
            eventos = _leer_eventos(args.event)
        elif args.events == "-":
            eventos = _leer_eventos(sys.stdin.read())
        else:
            eventos = _leer_eventos(Path(str(args.events)).read_text(encoding="utf-8"))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"lg_inv_xml.py: eventos ilegibles: {error}", file=sys.stderr)
        return 2

    salida = run(args.root, eventos)
    print(json.dumps(salida, ensure_ascii=False, indent=2 if args.pretty else None))
    if args.check and any(evento.get("review_required") for evento in salida):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
