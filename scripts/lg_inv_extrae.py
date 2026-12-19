#!/usr/bin/env python3
"""Extracción de jerarquía Markdown y de apartados/letras sobre `normative_impact.py` (INV19).

Qué añade sobre `normative_impact.py`
-------------------------------------
`normative_impact.py` indexa los preceptos de cada fuente fijada (encabezado → clave) y guarda la
huella del cuerpo, pero no dice **dónde** está cada apartado ni **cómo** se anida. Este script no
reimplementa ese índice: lo consume (`ni.extract_source`, `ni.describe_source`,
`ni.parse_precept_heading`) y añade tres cosas:

1. **Jerarquía Markdown.** Cada encabezado del fichero (`# LIBRO`, `## TÍTULO`, `### CAPÍTULO`,
   `#### Sección`, `##### Subsección`) se emite con su nivel, su línea y la cadena de encabezados
   que lo contiene, y cada precepto viaja con esa cadena: el texto legal no se interpreta, se ubica.
2. **Apartados y letras con ancla exacta.** Cada marcador del cuerpo del precepto (`1\\.`, `1.`,
   `1.º`, `a)`) se emite con su `unit_path` (la lista de apartado/letra que lo anida), su línea, su
   columna y el desplazamiento de caracteres dentro del fichero.
3. **Texto intacto.** El texto de cada precepto y de cada unidad es el **corte literal** del
   fichero entre dos offsets, con su `sha256`: nada se normaliza, se recorta ni se reescribe. La
   huella del cuerpo de un precepto es la misma que guarda el registro (`preceptos[].sha256`), y
   los tests lo comprueban.

Qué **no** hace: no edita `sources/` ni `src/`, no modela Derecho, no resuelve citas ni remisiones
(eso es `lg_grafo.py`) y no clasifica ni encola nada. Lo que no puede ubicar se emite con su
motivo, no se descarta.

Contrato de eventos (común a los `scripts/lg_<nombre>.py`)
----------------------------------------------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_extrae"` |
| `boe_id` | identificador BOE de la fuente, o `null` |
| `article` | precepto con apartado si lo hay (`CCAA_CATALUNA#art-684-2.5.a`), o `null` |
| `tax_year` | ejercicio de la fuente (int) o `null` |
| `source_commit` | commit fijado de la fuente en `sources/MANIFEST.json`, o `null` |
| `evidence` | lista de cadenas `fichero:línea[:columna] …` con el hecho que sostiene el evento |
| `review_required` | `true` cuando el ancla no basta para dar la extracción por buena |
| `payload` | objeto; `payload.tipo` dice qué es el evento |

`payload.tipo` toma siete valores:

| `tipo` | `payload` | Cuándo |
| :--- | :--- | :--- |
| `fuente` | `source_id`, `path`, `estructura`, `sha256`, `preceptos`, `unidades`, `encabezados`, `avisos` | una fuente fijada analizada |
| `estructura` | `source_id`, `nivel`, `titulo`, `ancestro`, `es_precepto` | un encabezado Markdown del fichero |
| `precepto` | `source_id`, `key`, `label`, `kind`, `number`, `suffix`, `qualifier`, `titulo`, `jerarquia`, `unit_path` (`[]`), `linea`, `linea_fin`, `ancla`, `offset`, `offset_fin`, `texto`, `texto_sha256`, `cuerpo_sha256`, `notas`, `motivos` | un precepto del índice |
| `unidad` | `source_id`, `key`, `nivel` (`apartado`/`letra`/`ordinal`), `marcador`, `unit_path`, `linea`, `columna`, `linea_fin`, `ancla`, `offset`, `offset_fin`, `texto`, `texto_sha256`, `motivos` | un apartado, letra u ordinal del cuerpo |
| `duplicado` | `source_id`, `key`, `lineas`, `motivo` | dos encabezados con la misma clave en la misma fuente |
| `sin_indice` | `source_id`, `path`, `motivo` | la fuente no trae encabezados (extracción de PDF) |
| `no_extraido` | `solicitado`, `motivo`, `detalle` | se pidió un precepto que no se puede extraer |

`run` acepta eventos de entrada con `article` (`NORMA#art-684-2`, `art-24.1` o `art-24`) —y
opcionalmente `payload.source_id`— y limita la extracción a esos preceptos; es la forma de
encadenarlo con `lg_grafo.py` sin acoplarse a su payload. Sin eventos de entrada, extrae el corpus
entero.

CLI (JSON por defecto)
----------------------
```bash
python3 scripts/lg_inv_extrae.py extraer --summary            # recuento del corpus
python3 scripts/lg_inv_extrae.py extraer --articulo CCAA_CATALUNA#art-684-2
python3 scripts/lg_inv_extrae.py extraer --events cambios.json --sin-texto --out eventos.json
```

Documentación de uso: `docs/lg_inv_extrae.md`; tests: `tests/normative/test_lg_inv_extrae.py`.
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

import lg_grafo  # noqa: E402  (hermano del script, no un paquete)
import normative_impact as ni  # noqa: E402

SCHEMA = "quod.lg.inv_extrae/1"
EVENT_KIND = "inv_extrae"
ROOT = Path(__file__).resolve().parents[1]
MANIFEST_REL = Path("sources") / "MANIFEST.json"

#: Encabezado Markdown con su nivel: el texto legal de legalize-es va de `#` (libro) a `######`
#: (precepto). El título se toma tal cual, sin recortar nada más que el espacio del final.
HEADING_RE = re.compile(r"^(?P<hashes>#{1,6})\s+(?P<title>\S.*?)\s*$")

#: Los marcadores los define `lg_grafo.py`: un apartado que este script no vea aquí tampoco lo
#: verificará el grafo, y al revés. Reutilizarlos es lo que mantiene las dos salidas coherentes.
MARCA_NUM = lg_grafo.APARTADO_NUM_RE
MARCA_LETRA = lg_grafo.APARTADO_LETRA_RE

#: Niveles de unidad y su anidamiento: un apartado abre el nivel 0, la letra cuelga de él y el
#: ordinal (`1.º`) cuelga de los dos. Es la forma del texto consolidado; una enumeración con
#: números árabes dentro de una letra se leería como apartado nuevo y sale marcada para revisión.
NIVEL_APARTADO = "apartado"
NIVEL_LETRA = "letra"
NIVEL_ORDINAL = "ordinal"
RANGO_NIVEL = {NIVEL_APARTADO: 0, NIVEL_LETRA: 1, NIVEL_ORDINAL: 2}

#: Separador de la cadena de encabezados que contiene a un precepto.
SEPARADOR_JERARQUIA = " › "

EXIT_OK = 0
EXIT_FALTA = 2


# ------------------------------------------------------------------ anclas


@dataclass(frozen=True)
class Ancla:
    """Posición exacta de un hecho: línea y columna (1-based) y offset de caracteres en el fichero."""

    linea: int
    columna: int
    offset: int


@dataclass(frozen=True)
class Marca:
    """Un marcador de apartado, letra u ordinal, con su ancla y el texto tal y como se escribió."""

    nivel: str
    valor: str
    marcador: str
    ancla: Ancla


@dataclass
class Fuente:
    """Una fuente fijada leída una vez: su ficha del registro, su texto y los offsets de línea."""

    ficha: dict[str, Any]
    path: str
    texto: str
    lineas: list[str] = field(default_factory=list)
    inicios: list[int] = field(default_factory=list)

    @property
    def source_id(self) -> str:
        return self.ficha["id"]


def leer_fuente(path: Path, ficha: dict[str, Any], relpath: str) -> Fuente:
    """Lee el fichero y calcula el offset de cada línea sin tocar un solo carácter.

    Se decodifica una vez y se guardan los offsets de comienzo de línea del **texto original**: el
    corte `texto[offset:offset_fin]` es, por construcción, el texto del fichero.
    """
    texto = path.read_bytes().decode("utf-8")
    lineas: list[str] = []
    inicios: list[int] = []
    cursor = 0
    for cruda in texto.splitlines(keepends=True):
        lineas.append(cruda.rstrip("\n").rstrip("\r"))
        inicios.append(cursor)
        cursor += len(cruda)
    if not lineas:
        lineas, inicios = [""], [0]
    return Fuente(ficha=ficha, path=relpath, texto=texto, lineas=lineas, inicios=inicios)


def indice_de(fuente: Fuente, linea: int) -> int:
    return max(0, min(linea - 1, len(fuente.lineas) - 1))


def inicio_de_linea(fuente: Fuente, linea: int) -> int:
    return fuente.inicios[indice_de(fuente, linea)]


def fin_de_linea(fuente: Fuente, linea: int) -> int:
    """Offset del final de la línea (sin su salto). `linea` es 1-based."""
    posicion = indice_de(fuente, linea)
    return fuente.inicios[posicion] + len(fuente.lineas[posicion])


def linea_de_offset(fuente: Fuente, offset: int, desde: int = 1) -> int:
    """Línea (1-based) en la que cae `offset`, buscando desde `desde`."""
    for linea in range(max(1, desde), len(fuente.lineas) + 1):
        if fin_de_linea(fuente, linea) >= offset:
            return linea
    return len(fuente.lineas)


def corte(fuente: Fuente, primera: int, ultima: int) -> tuple[int, int, int]:
    """Corte literal entre dos líneas (1-based, incluidas), sin líneas en blanco al final.

    Devuelve `(offset, offset_fin, ultima_linea)` de modo que `fuente.texto[offset:offset_fin]` es
    el texto: no se recorta el interior, sólo se descartan las líneas finales vacías, que no son
    texto del precepto ni de la unidad.
    """
    primera = max(1, primera)
    ultima = min(max(primera, ultima), len(fuente.lineas))
    while ultima > primera and not fuente.lineas[ultima - 1].strip():
        ultima -= 1
    return inicio_de_linea(fuente, primera), fin_de_linea(fuente, ultima), ultima


def ancla_de(fuente: Fuente, linea: int, columna: int) -> Ancla:
    posicion = indice_de(fuente, linea)
    return Ancla(linea=linea, columna=columna, offset=fuente.inicios[posicion] + (columna - 1))


# ----------------------------------------------------------------- jerarquía


@dataclass(frozen=True)
class Encabezado:
    """Encabezado Markdown de la fuente, con la cadena de encabezados que lo contiene."""

    linea: int
    nivel: int
    titulo: str
    ancestro: tuple[str, ...]
    es_precepto: bool


def encabezados(fuente: Fuente) -> list[Encabezado]:
    """Todos los encabezados del fichero con su jerarquía, saltando el frontmatter YAML."""
    salida: list[Encabezado] = []
    pila: list[tuple[int, str]] = []
    en_frontmatter = bool(fuente.lineas) and fuente.lineas[0].strip() == "---"
    for numero, linea in enumerate(fuente.lineas, start=1):
        if en_frontmatter:
            if numero > 1 and linea.strip() == "---":
                en_frontmatter = False
            continue
        match = HEADING_RE.match(linea)
        if not match:
            continue
        nivel = len(match.group("hashes"))
        titulo = match.group("title")
        while pila and pila[-1][0] >= nivel:
            pila.pop()
        salida.append(
            Encabezado(
                linea=numero,
                nivel=nivel,
                titulo=titulo,
                ancestro=tuple(encabezado for _, encabezado in pila),
                es_precepto=ni.PRECEPT_HEADING_RE.match(linea) is not None,
            )
        )
        pila.append((nivel, titulo))
    return salida


def jerarquia_de_precepto(lista: Sequence[Encabezado], linea: int) -> tuple[str, ...]:
    """Cadena de encabezados que contiene al precepto que abre en `linea`."""
    for encabezado in lista:
        if encabezado.linea == linea:
            return encabezado.ancestro
    return ()


# ------------------------------------------------------------------ marcas


def marcas(fuente: Fuente, primera: int, ultima: int) -> list[Marca]:
    """Marcadores de apartado, letra y ordinal del cuerpo de un precepto, en orden de lectura."""
    salida: list[Marca] = []
    for numero in range(max(1, primera), min(ultima, len(fuente.lineas)) + 1):
        contenido = fuente.lineas[numero - 1]
        for patron in (MARCA_NUM, MARCA_LETRA):
            match = patron.match(contenido)
            if not match:
                continue
            crudo = contenido[match.start("n"): match.end()].rstrip()
            columna = match.start("n") + 1
            if patron is MARCA_LETRA:
                nivel, valor = NIVEL_LETRA, match.group("n").lower()
            elif "º" in crudo or "ª" in crudo:
                nivel, valor = NIVEL_ORDINAL, match.group("n")
            else:
                nivel, valor = NIVEL_APARTADO, match.group("n")
            salida.append(
                Marca(nivel=nivel, valor=valor, marcador=crudo, ancla=ancla_de(fuente, numero, columna))
            )
    return salida


def componente(marca: Marca) -> str:
    """Cómo se escribe una marca dentro de un `unit_path`: `5`, `a`, `3º`.

    El ordinal pierde el punto (`3.º` → `3º`) para no partir el identificador, que usa el punto
    como separador de niveles, y conserva el indicador para no confundirse con un apartado o una
    enumeración de su misma cifra.
    """
    if marca.nivel == NIVEL_ORDINAL:
        return f"{marca.valor}º"
    return marca.valor


def numerar_unidades(
    marcas_del_precepto: Sequence[Marca],
) -> tuple[list[list[str]], dict[int, str]]:
    """Ruta de cada marca dentro del precepto y qué marcas rompen la serie de su nivel.

    `["5"]`, `["5","a"]`, `["5","a","1º"]`. Tres reglas, y ninguna inventa texto:

    - el **ordinal** (`1.º`) cuelga del apartado y la letra en curso;
    - la **letra** (`a)`) cuelga del apartado vigente, y dentro de cada apartado la serie vuelve a
      empezar en `a`;
    - el **número** continúa la serie de apartados; si no la continúa, es una enumeración anidada en
      el apartado o la letra en curso (el texto consolidado numera así algunos bloques) y se queda
      ahí mientras siga la serie anidada.

    Una serie que no cuadra —un hueco, un reinicio, una letra que se repite— deja su `rotura` para
    que la unidad salga marcada: el ancla es exacta, la lectura del anidamiento es una hipótesis.
    """
    rutas: list[list[str]] = []
    roturas: dict[int, str] = {}
    apartado: list[str] = []
    letra: list[str] = []
    esperado_apartado = 1
    esperado_letra: dict[tuple[str, ...], str] = {}
    esperado_ordinal: dict[tuple[str, ...], int] = {}
    anidado: dict[tuple[str, ...], int] = {}
    for indice, marca in enumerate(marcas_del_precepto):
        if marca.nivel == NIVEL_APARTADO:
            valor = int(marca.valor) if marca.valor.isdigit() else None
            contenedor = tuple(apartado) + tuple(letra)
            siguiente_anidado = anidado.get(contenedor)
            if valor is not None and siguiente_anidado is not None and valor == siguiente_anidado:
                anidado[contenedor] = valor + 1
                ruta = list(contenedor) + [marca.valor]
            elif valor is not None and valor == esperado_apartado:
                apartado, letra = [marca.valor], []
                esperado_apartado = valor + 1
                ruta = list(apartado)
            else:
                ruta = list(contenedor) + [marca.valor]
                if valor is not None:
                    anidado[contenedor] = valor + 1
                if not letra:
                    # Un número que abre un bloque dentro de un apartado, sin letra de por medio:
                    # la serie de apartados no cuadra y no hay dónde colgarlo con seguridad.
                    roturas[indice] = f"esperaba «{esperado_apartado}» y hay «{marca.valor}»"
        elif marca.nivel == NIVEL_LETRA:
            clave = tuple(apartado)
            siguiente = esperado_letra.get(clave, "a")
            if marca.valor != siguiente:
                roturas[indice] = f"esperaba «{siguiente}» y hay «{marca.valor}»"
            esperado_letra[clave] = (
                chr(ord(marca.valor) + 1)
                if len(marca.valor) == 1 and marca.valor.isalpha()
                else marca.valor
            )
            letra = [marca.valor]
            ruta = list(apartado) + letra
        else:
            base = tuple(apartado) + tuple(letra)
            valor = int(marca.valor) if marca.valor.isdigit() else None
            if valor is not None:
                siguiente = esperado_ordinal.get(base, 1)
                if valor != siguiente:
                    roturas[indice] = f"esperaba «{siguiente}» y hay «{valor}»"
                esperado_ordinal[base] = valor + 1
            ruta = list(base) + [componente(marca)]
        rutas.append(ruta)
    return rutas, roturas


def _siguiente_que_cierra(marcas_del_precepto: Sequence[Marca], indice: int) -> int | None:
    """Línea del primer marcador posterior que no anida en esta unidad (o `None` si no hay)."""
    rango = RANGO_NIVEL[marcas_del_precepto[indice].nivel]
    for otro in range(indice + 1, len(marcas_del_precepto)):
        if RANGO_NIVEL[marcas_del_precepto[otro].nivel] <= rango:
            return marcas_del_precepto[otro].ancla.linea
    return None


def cierre_por_nota(fuente: Fuente, desde: int, hasta: int) -> int | None:
    """Línea de la primera nota `<small>` a partir de `desde`, o `None`.

    Una nota de consolidación («Se modifica por…») es una acotación al margen del precepto entero,
    no texto de la última letra del último apartado: la unidad termina antes de la nota.
    """
    for numero in range(max(1, desde), min(hasta, len(fuente.lineas)) + 1):
        if fuente.lineas[numero - 1].strip().startswith(ni.NOTE_OPEN):
            return numero
    return None


def motivos_de_unidad(
    marca: Marca,
    anterior: Marca | None,
    texto: str,
    rotura: str | None,
    identidad_repetida: bool,
) -> list[str]:
    """Por qué una unidad no se da por buena sólo con su ancla."""
    motivos: list[str] = []
    if not texto.strip():
        motivos.append("unidad_sin_texto")
    if anterior is not None and anterior.nivel == marca.nivel and anterior.valor == marca.valor:
        motivos.append("marcador_repetido")
    if rotura:
        motivos.append("numeracion_no_continua")
    if identidad_repetida:
        motivos.append("identidad_repetida")
    return motivos


# ------------------------------------------------------------------- eventos


def _evento(
    ficha: dict[str, Any],
    *,
    article: str | None,
    evidence: Sequence[str],
    review_required: bool,
    payload: dict[str, Any],
) -> dict[str, Any]:
    """Sobre común de la línea: las ocho claves siempre presentes, `null` cuando falta el dato."""
    return {
        "kind": EVENT_KIND,
        "boe_id": ficha.get("boe_id"),
        "article": article,
        "tax_year": ficha.get("tax_year"),
        "source_commit": ficha.get("commit"),
        "evidence": list(evidence),
        "review_required": bool(review_required),
        "payload": payload,
    }


def id_de_articulo(source_id: str, key: str, unit_path: Sequence[str] = ()) -> str:
    """`CCAA_CATALUNA`, `art-684-2`, `["5","a"]` → `CCAA_CATALUNA#art-684-2.5.a`."""
    apartado = ".".join(unit_path)
    return lg_grafo.id_de_precepto(source_id, key, apartado or None)


def cuerpo_registrado(fuente: Fuente, primera: int, ultima: int) -> tuple[int, int]:
    """Corte del cuerpo como lo guarda el registro: desde la línea siguiente al encabezado.

    `normative_impact.extract_source` calcula la huella del precepto con `lines[line:end]`, es decir
    desde la línea que sigue al encabezado hasta `end_line`, ambas inclusive. Este corte reproduce
    exactamente esa ventana para poder comprobar que las dos huellas coinciden.
    """
    desde = min(primera + 1, max(ultima, primera))
    return inicio_de_linea(fuente, desde), fin_de_linea(fuente, ultima)


def sha256(texto: str) -> str:
    return ni.sha256_text(texto)


# --------------------------------------------------------------- extracción


def eventos_de_fuente(
    fuente: Fuente,
    extraccion: ni.Extraction,
    *,
    texto: bool = True,
    solo: set[str] | None = None,
) -> tuple[list[dict[str, Any]], set[str]]:
    """Eventos de una fuente: jerarquía, preceptos y unidades.

    `solo` limita la extracción a esas claves de precepto (`None` = todas); devuelve además las
    claves vistas, para poder informar de las que se pidieron y la fuente no tiene.
    """
    ficha = fuente.ficha
    source_id = fuente.source_id
    salida: list[dict[str, Any]] = []
    vistos: set[str] = set()
    lista = encabezados(fuente)
    preceptos = list(extraccion.precepts)
    por_clave: dict[str, list[int]] = {}
    marcas_por_precepto: list[list[Marca]] = []
    for precepto in preceptos:
        por_clave.setdefault(precepto["key"], []).append(precepto["line"])
        marcas_por_precepto.append(marcas(fuente, precepto["line"], precepto["end_line"]))

    salida.append(
        _evento(
            ficha,
            article=None,
            evidence=[
                f"{fuente.path}:1 fuente fijada en el MANIFEST (`{extraccion.structure}`)",
                f"{fuente.path}:1 sha256 {extraccion.sha256}",
            ],
            review_required=extraccion.structure != "con_encabezados",
            payload={
                "tipo": "fuente",
                "source_id": source_id,
                "path": fuente.path,
                "estructura": extraccion.structure,
                "sha256": extraccion.sha256,
                "preceptos": len(preceptos),
                "unidades": sum(len(lista_marcas) for lista_marcas in marcas_por_precepto),
                "encabezados": len(lista),
                "avisos": [aviso.get("motivo") for aviso in extraccion.warnings],
            },
        )
    )

    if not preceptos:
        salida.append(
            _evento(
                ficha,
                article=None,
                evidence=[f"{fuente.path}:1 ningún encabezado de precepto reconocible"],
                review_required=True,
                payload={
                    "tipo": "sin_indice",
                    "source_id": source_id,
                    "path": fuente.path,
                    "motivo": "sin_encabezados",
                },
            )
        )
        return salida, vistos

    # Claves repetidas: dos encabezados que dan la misma clave en la misma fuente. Se informan, no
    # se descartan: quedarse con uno es exactamente el truncamiento que esta línea corrige.
    for clave, lineas in por_clave.items():
        if len(lineas) > 1 and (solo is None or clave in solo):
            salida.append(
                _evento(
                    ficha,
                    article=id_de_articulo(source_id, clave, []),
                    evidence=[
                        f"{fuente.path}:{linea} encabezado que repite la clave `{clave}`" for linea in lineas
                    ],
                    review_required=True,
                    payload={
                        "tipo": "duplicado",
                        "source_id": source_id,
                        "key": clave,
                        "lineas": lineas,
                        "motivo": "clave_repetida_en_la_fuente",
                    },
                )
            )

    # La jerarquía completa solo se emite en la pasada del corpus: cuando se piden preceptos
    # concretos, la que importa viaja dentro de cada precepto y repetir 10 000 encabezados sería
    # ruido en la respuesta.
    for encabezado in [] if solo is not None else lista:
        if encabezado.es_precepto:
            continue
        salida.append(
            _evento(
                ficha,
                article=None,
                evidence=[
                    f"{fuente.path}:{encabezado.linea} encabezado "
                    f"«{'#' * encabezado.nivel} {encabezado.titulo}»"
                ],
                review_required=encabezado.nivel >= 6,
                payload={
                    "tipo": "estructura",
                    "source_id": source_id,
                    "nivel": encabezado.nivel,
                    "titulo": encabezado.titulo,
                    "ancestro": list(encabezado.ancestro),
                    "es_precepto": False,
                },
            )
        )

    for precepto, marcas_del_precepto in zip(preceptos, marcas_por_precepto):
        clave = precepto["key"]
        vistos.add(clave)
        if solo is not None and clave not in solo:
            continue
        salida.extend(
            _eventos_de_precepto(
                fuente, ficha, lista, precepto, marcas_del_precepto, texto=texto
            )
        )
    return salida, vistos


def _eventos_de_precepto(
    fuente: Fuente,
    ficha: dict[str, Any],
    lista: Sequence[Encabezado],
    precepto: dict[str, Any],
    marcas_del_precepto: Sequence[Marca],
    *,
    texto: bool,
) -> list[dict[str, Any]]:
    """Evento del precepto con su jerarquía y sus unidades, cada una con su ancla exacta."""
    salida: list[dict[str, Any]] = []
    source_id = fuente.source_id
    clave = precepto["key"]
    primera, ultima = precepto["line"], precepto["end_line"]
    offset, offset_fin, _ = corte(fuente, primera, ultima)
    cuerpo = fuente.texto[offset:offset_fin]
    inicio_cuerpo, fin_cuerpo = cuerpo_registrado(fuente, primera, ultima)
    cuerpo_sin_encabezado = fuente.texto[inicio_cuerpo:fin_cuerpo]
    jerarquia = jerarquia_de_precepto(lista, primera)

    motivos: list[str] = []
    if clave.split("-", 1)[-1].startswith("?"):
        motivos.append("ordinal_no_interpretable")
    if not fuente.lineas[indice_de(fuente, primera)].startswith("###### "):
        motivos.append("encabezado_fuera_del_nivel_boe")
    notas = [nota["line"] for nota in ficha.get("notas", []) if primera <= nota["line"] <= ultima]

    salida.append(
        _evento(
            ficha,
            article=id_de_articulo(source_id, clave, []),
            evidence=[
                f"{fuente.path}:{primera}:1 {fuente.lineas[indice_de(fuente, primera)].strip()}",
                f"{fuente.path}:{primera}-{ultima} cuerpo de {len(cuerpo)} caracteres "
                f"(sha256 {sha256(cuerpo)})",
            ]
            + ([f"jerarquía: {SEPARADOR_JERARQUIA.join(jerarquia)}"] if jerarquia else []),
            review_required=bool(motivos),
            payload={
                "tipo": "precepto",
                "source_id": source_id,
                "key": clave,
                "label": ni.precept_citation_label(precepto),
                "kind": precepto["kind"],
                "number": precepto["number"],
                "suffix": precepto.get("suffix") or "",
                "qualifier": precepto.get("qualifier") or "",
                "titulo": precepto.get("title", ""),
                "jerarquia": list(jerarquia),
                "unit_path": [],
                "linea": primera,
                "linea_fin": ultima,
                "ancla": f"{fuente.path}:{primera}:1",
                "offset": offset,
                "offset_fin": offset_fin,
                "texto": cuerpo if texto else None,
                "texto_sha256": sha256(cuerpo),
                "cuerpo_sha256": sha256(cuerpo_sin_encabezado),
                "caracteres": len(cuerpo),
                "unidades": len(marcas_del_precepto),
                "notas": notas,
                "motivos": motivos,
            },
        )
    )

    rutas, roturas = numerar_unidades(marcas_del_precepto)
    emitidas: dict[str, int] = {}
    for indice, marca in enumerate(marcas_del_precepto):
        cierra = _siguiente_que_cierra(marcas_del_precepto, indice)
        ultima_unidad = (cierra - 1) if cierra is not None else ultima
        nota = cierre_por_nota(fuente, marca.ancla.linea, ultima_unidad)
        if nota is not None:
            ultima_unidad = nota - 1
        offset_u, offset_fin_u, linea_fin_u = corte(fuente, marca.ancla.linea, ultima_unidad)
        cuerpo_u = fuente.texto[offset_u:offset_fin_u]
        anterior = marcas_del_precepto[indice - 1] if indice else None
        rotura = roturas.get(indice)
        articulo_u = id_de_articulo(source_id, clave, rutas[indice])
        repetida = articulo_u in emitidas
        linea_previa = emitidas.get(articulo_u)
        motivos_u = motivos_de_unidad(marca, anterior, cuerpo_u, rotura, repetida)
        emitidas.setdefault(articulo_u, marca.ancla.linea)
        salida.append(
            _evento(
                ficha,
                article=articulo_u,
                evidence=[
                    f"{fuente.path}:{marca.ancla.linea}:{marca.ancla.columna} marcador «{marca.marcador}»",
                    f"{fuente.path}:{marca.ancla.linea}-{linea_fin_u} unidad de {len(cuerpo_u)} "
                    f"caracteres (sha256 {sha256(cuerpo_u)})",
                ]
                + ([f"serie de marcadores: {rotura}"] if rotura else [])
                + ([f"el texto repite este mismo identificador en la línea {linea_previa}"] if repetida else []),
                review_required=bool(motivos_u),
                payload={
                    "tipo": "unidad",
                    "source_id": source_id,
                    "key": clave,
                    "nivel": marca.nivel,
                    "marcador": marca.marcador,
                    "unit_path": list(rutas[indice]),
                    "linea": marca.ancla.linea,
                    "columna": marca.ancla.columna,
                    "linea_fin": linea_fin_u,
                    "ancla": f"{fuente.path}:{marca.ancla.linea}:{marca.ancla.columna}",
                    "offset": offset_u,
                    "offset_fin": offset_fin_u,
                    "texto": cuerpo_u if texto else None,
                    "texto_sha256": sha256(cuerpo_u),
                    "caracteres": len(cuerpo_u),
                    "serie": rotura,
                    "repite_identificador_de": linea_previa if repetida else None,
                    "motivos": motivos_u,
                },
            )
        )
    return salida


# -------------------------------------------------------------------- run


def _parte_de_articulo(article: str) -> tuple[str, str]:
    """`CCAA_CATALUNA#art-684-2.5.a` → (`CCAA_CATALUNA`, `art-684-2`). Sin fuente, `""`.

    El apartado se descarta porque la extracción es por precepto: pedir `.5.a` devuelve el artículo
    con sus unidades, y filtrar más fino no tendría a qué anclarse.
    """
    texto = article.strip()
    if "#" in texto:
        source_id, resto = texto.split("#", 1)
    else:
        source_id, resto = "", texto
    clave = resto.partition(".")[0]
    return source_id, clave


def _pedidos(events: Iterable[dict[str, Any]]) -> dict[str, set[str] | None] | None:
    """Preceptos o fuentes enteras que piden los eventos de entrada (`None` = corpus completo).

    Un evento con `payload.source_id` y `article` ausente/nulo selecciona la fuente entera
    (`pedidos[source_id] = None`) sin perder el filtro ni visitar el resto del `MANIFEST`.
    Si la misma fuente se pide entera y también por precepto concreto, prevalece la fuente entera.
    """
    pedidos: dict[str, set[str] | None] = {}
    for event in events:
        if not isinstance(event, dict):
            continue
        payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
        declarada = payload.get("source_id")
        declarada_id = declarada.strip() if isinstance(declarada, str) and declarada.strip() else ""
        article = event.get("article")
        if not isinstance(article, str) or not article.strip():
            if declarada_id:
                pedidos[declarada_id] = None
            continue
        source_id, clave = _parte_de_articulo(article)
        if not clave:
            if declarada_id:
                pedidos[declarada_id] = None
            continue
        if not source_id:
            source_id = declarada_id
        if source_id in pedidos and pedidos[source_id] is None:
            continue
        existentes = pedidos.setdefault(source_id, set())
        assert existentes is not None
        existentes.add(clave)
    return pedidos or None


def fuentes_del_manifest(root: Path) -> list[tuple[dict[str, Any], str]]:
    """Entradas del `MANIFEST` con `local_path`, en orden estable de `id`."""
    manifest = ni.read_json(root / MANIFEST_REL)
    salida: list[tuple[dict[str, Any], str]] = []
    for entry in sorted(manifest.get("norms", []), key=lambda item: item.get("id", "")):
        local = entry.get("local_path")
        if local:
            salida.append((entry, local))
    return salida


def run(
    root: Path,
    events: list[dict[str, Any]],
    *,
    texto: bool = True,
    articulos: Sequence[str] | None = None,
) -> list[dict[str, Any]]:
    """Extrae jerarquía, preceptos y unidades de las fuentes fijadas del repo en `root`.

    Offline y determinista: no hay red, no hay reloj y el orden de salida es estable (fuentes por
    `id`, eventos en orden de lectura). De los `events` de entrada solo se leen `article` y, si
    viene, `payload.source_id`; el resto de su payload se ignora para poder encadenar módulos. La
    lista de entrada no se toca.
    """
    root = Path(root)
    pedidos = _pedidos(events)
    if articulos:
        pedidos = {} if pedidos is None else pedidos
        for article in articulos:
            source_id, clave = _parte_de_articulo(str(article))
            if clave:
                if source_id in pedidos and pedidos[source_id] is None:
                    continue
                existentes = pedidos.setdefault(source_id, set())
                assert existentes is not None
                existentes.add(clave)
        pedidos = pedidos or None

    entradas = fuentes_del_manifest(root)
    por_id = {entry["id"] for entry, _ in entradas}
    sin_fuente_raw = pedidos.get("") if pedidos is not None else None
    sin_fuente = set(sin_fuente_raw) if sin_fuente_raw else set()
    salida: list[dict[str, Any]] = []
    vistos: set[str] = set()
    existen: dict[str, bool] = {}

    for entry, local in entradas:
        source_id = entry["id"]
        propios: set[str] | None = None
        if pedidos is not None:
            if source_id in pedidos:
                pedido_fuente = pedidos[source_id]
                propios = None if pedido_fuente is None else (set(pedido_fuente) | sin_fuente)
            elif sin_fuente:
                propios = set(sin_fuente)
            else:
                continue
        path = root / local
        existen[source_id] = path.exists()
        if not existen[source_id]:
            continue
        extraccion = ni.extract_source(path)
        digest = ni.sha256_bytes(path.read_bytes())
        ficha = ni.describe_source(entry, extraccion, local, digest)
        fuente = leer_fuente(path, ficha, local)
        eventos, claves_vistas = eventos_de_fuente(fuente, extraccion, texto=texto, solo=propios)
        salida.extend(eventos)
        vistos.update(f"{source_id}#{clave}" for clave in claves_vistas)

    for item in _sin_repetir(_ausentes(pedidos, vistos, por_id, existen)):
        salida.append(
            _evento(
                {"id": None, "boe_id": None, "tax_year": None, "commit": None},
                article=None,
                evidence=[f"{MANIFEST_REL.as_posix()} búsqueda de `{item['solicitado']}`"],
                review_required=True,
                payload={
                    "tipo": "no_extraido",
                    "solicitado": item["solicitado"],
                    "motivo": item["motivo"],
                    "detalle": item["detalle"],
                },
            )
        )
    return salida


def _ausentes(
    pedidos: dict[str, set[str] | None] | None,
    vistos: set[str],
    por_id: set[str],
    existen: dict[str, bool],
) -> list[dict[str, Any]]:
    """Preceptos o fuentes pedidas que no se han extraído, con el motivo que lo explica."""
    if pedidos is None:
        return []
    salida: list[dict[str, Any]] = []
    for source_id, claves in sorted(pedidos.items()):
        if claves is None:
            if source_id not in por_id:
                salida.append(
                    {
                        "solicitado": source_id,
                        "motivo": "fuente_no_fijada",
                        "detalle": f"`{source_id}` no está en `{MANIFEST_REL.as_posix()}`",
                    }
                )
            elif not existen.get(source_id, False):
                salida.append(
                    {
                        "solicitado": source_id,
                        "motivo": "fichero_ausente",
                        "detalle": f"el `MANIFEST` declara `{source_id}` y su fichero no está",
                    }
                )
            continue
        for clave in sorted(claves):
            if source_id and f"{source_id}#{clave}" in vistos:
                continue
            if not source_id:
                if any(visto.endswith(f"#{clave}") for visto in vistos):
                    continue
                salida.append(
                    {
                        "solicitado": clave,
                        "motivo": "precepto_no_indexado",
                        "detalle": f"ninguna fuente fijada indexa el precepto `{clave}`",
                    }
                )
                continue
            solicitado = f"{source_id}#{clave}"
            if source_id not in por_id:
                salida.append(
                    {
                        "solicitado": solicitado,
                        "motivo": "fuente_no_fijada",
                        "detalle": f"`{source_id}` no está en `{MANIFEST_REL.as_posix()}`",
                    }
                )
            elif not existen.get(source_id, False):
                salida.append(
                    {
                        "solicitado": solicitado,
                        "motivo": "fichero_ausente",
                        "detalle": f"el `MANIFEST` declara `{source_id}` y su fichero no está",
                    }
                )
            else:
                salida.append(
                    {
                        "solicitado": solicitado,
                        "motivo": "precepto_no_indexado",
                        "detalle": f"la fuente `{source_id}` no indexa el precepto `{clave}`",
                    }
                )
    return salida


def _sin_repetir(faltan: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Un solo `no_extraido` por precepto pedido, con el primer motivo que lo explique."""
    vistos: dict[str, dict[str, Any]] = {}
    for item in faltan:
        vistos.setdefault(item["solicitado"], item)
    return [vistos[clave] for clave in sorted(vistos)]


# ---------------------------------------------------------------- resumen


def resumen(eventos: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Recuento estable de los eventos extraídos, por tipo, motivo y fuente."""
    tipos: dict[str, int] = {}
    motivos: dict[str, int] = {}
    fuentes: dict[str, int] = {}
    for evento in eventos:
        payload = evento.get("payload") or {}
        tipo = str(payload.get("tipo") or "desconocido")
        tipos[tipo] = tipos.get(tipo, 0) + 1
        for motivo in payload.get("motivos") or []:
            motivos[str(motivo)] = motivos.get(str(motivo), 0) + 1
        motivo = payload.get("motivo")
        if isinstance(motivo, str):
            motivos[motivo] = motivos.get(motivo, 0) + 1
        if tipo == "precepto":
            origen = str(payload.get("source_id") or "desconocido")
            fuentes[origen] = fuentes.get(origen, 0) + 1
    return {
        "schema": SCHEMA,
        "eventos": len(eventos),
        "por_tipo": dict(sorted(tipos.items())),
        "por_motivo": dict(sorted(motivos.items())),
        "preceptos_por_fuente": dict(sorted(fuentes.items())),
        "revision": len([evento for evento in eventos if evento.get("review_required")]),
    }


def render_resumen(datos: dict[str, Any]) -> str:
    """Resumen legible para la CLI `--summary`."""
    lineas = [
        f"eventos: {datos['eventos']} (revisión: {datos['revision']})",
        "por tipo: " + ", ".join(f"{clave} {valor}" for clave, valor in datos["por_tipo"].items()),
    ]
    if datos["por_motivo"]:
        lineas.append(
            "por motivo: "
            + ", ".join(f"{clave} {valor}" for clave, valor in datos["por_motivo"].items())
        )
    if datos["preceptos_por_fuente"]:
        lineas.append(
            "preceptos por fuente: "
            + ", ".join(f"{clave} {valor}" for clave, valor in datos["preceptos_por_fuente"].items())
        )
    return "\n".join(lineas)


# -------------------------------------------------------------------- CLI


def cmd_extraer(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    events: list[dict[str, Any]] = []
    if args.events:
        cargado = ni.read_json(Path(args.events))
        if not isinstance(cargado, list):
            raise SystemExit(f"lg_inv_extrae: `--events` debe ser una lista de eventos: {args.events}")
        events = cargado
    salida = run(root, events, texto=not args.sin_texto, articulos=args.articulo)
    datos = resumen(salida)
    if args.summary:
        texto = render_resumen(datos)
    else:
        payload = {"schema": SCHEMA, "root": str(root), "resumen": datos, "eventos": salida}
        texto = json.dumps(payload, ensure_ascii=False, indent=2)
    if args.out:
        destino = Path(args.out)
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(texto + "\n", encoding="utf-8")
    else:
        print(texto)
    faltan = any((evento.get("payload") or {}).get("tipo") == "no_extraido" for evento in salida)
    return EXIT_FALTA if faltan else EXIT_OK


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_inv_extrae",
        description="Jerarquía Markdown, preceptos y apartados/letras de las fuentes fijadas (INV19).",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    extraer = subparsers.add_parser("extraer", help="extrae jerarquía, preceptos y unidades")
    extraer.add_argument("--root", default=str(ROOT), help="raíz del repositorio (por defecto, este)")
    extraer.add_argument("--events", help="JSON con eventos de entrada; solo se lee `article`")
    extraer.add_argument(
        "--articulo",
        action="append",
        metavar="NORMA#art-24",
        help="precepto que extraer (repetible); sin él, el corpus entero",
    )
    extraer.add_argument("--sin-texto", action="store_true", help="no incluye el texto, solo su huella")
    extraer.add_argument("--summary", action="store_true", help="recuento en texto en vez del JSON")
    extraer.add_argument("--out", help="escribe el informe en este fichero")
    extraer.set_defaults(func=cmd_extraer)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
