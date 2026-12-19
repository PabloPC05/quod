#!/usr/bin/env python3
"""Remisiones entre leyes y dependencias por unidad (línea INV19, sobre `lg_grafo.py`).

Qué añade sobre `lg_grafo.py`
-----------------------------
`lg_grafo.py` (línea LG19) extrae las remisiones entre preceptos con su marcador literal, resuelve
las citas ambiguas con evidencia y calcula el impacto transitivo. Este módulo **no lo repite**: lo
consume (`load_corpus`, `construir_grafo`, `calcular_impacto`, `apartado_en_texto`) y cambia de
grano. `lg_grafo` habla de preceptos (`NORMA#art-24.1`); aquí la unidad es el **apartado y la
letra**, y el grafo se recompone sobre las mismas aristas, sin volver a leer el BOE para decidir
nada:

1. **Unidad como nodo y `unit_path` como dato.** Cada evento lleva `article` (la clave del
   registro, `art-24`) y `payload.unit_path` (la lista de apartado/letra, vacía en el artículo);
   con `payload.source_id` forman la unidad. El identificador completo con la unidad dentro
   (`art-24.1.a`) no se publica en `article`: viaja en `payload.origen`/`payload.destino` y, en las
   remisiones, en `payload.origen_article`/`payload.destino_article`. La arista de remisión se
   publica en ese grano, con el marcador que la sostiene tal y como lo extrajo `lg_grafo`. Una
   referencia sin resolver es la excepción declarada: si la cita vive en un fichero que no es una
   norma fijada (un módulo, un test, un ADR), el evento no afirma unidad —`article` a `null` y
   `unit_path` vacía— y el precepto citado queda en `payload.clave`/`payload.apartado`. Sin norma no
   hay clave de registro que publicar: la clave del precepto tampoco se inventa.

2. **Dependencias transitivas por unidad.** Cierre de ida (lo que una unidad necesita para leerse)
   y de vuelta (qué unidades dependen de ella), con profundidad, camino y marcador de cada salto.
   La expansión de un nodo usa las remisiones escritas en él **o en una unidad suya**: lo que dice
   el apartado 1 forma parte de lo que dice el artículo.

3. **Ciclos a grano de unidad.** `lg_grafo` escribe el origen de una remisión en el precepto y el
   destino puede llevar apartado (`art-68.4`). Recorrer la arista exacta deja ese salto sin salida,
   así que el ciclo se detecta sobre la misma expansión que usa el cierre de dependencias: es el
   bucle que recorre un impacto, y se marca `solo_en_la_unidad` cuando el camino lleva alguna
   unidad (el artículo no puede decir qué apartados cierran el bucle). Los auto-lazos se dejan
   fuera, igual que `lg_grafo` descarta una auto-referencia.

4. **Remisiones entre leyes.** Se separa la arista que cruza de norma de la interna, y se agrega
   por par ordenado de leyes (cuántas, entre qué unidades, con qué confianza). Un cruce exige
   marcador explícito, así que la convención `ley_propia` de LG19 (una remisión sin norma nombrada
   es de la ley que se transcribe) nunca puede producir un cruce.

5. **Referencias ambiguas y ausentes.** Los `no_resueltos` de `lg_grafo` se clasifican y se les
   añade lo que faltaba para decidir: las normas candidatas que **tienen** el precepto y, si la
   cita trae apartado, si ese apartado existe en cada candidata (`apartado_en_texto`). No se
   resuelve nada aquí: se expone el dato que decidiría. El evento se identifica por el fichero
   que cita (`payload.origen`, `payload.linea`) y, si ese fichero es una fuente fijada, por su
   norma; el precepto citado no puede ser su `article`, porque la norma que lo sostiene es justo
   la que no se conoce.

6. **Efecto de un cambio en reglas y pruebas.** Para cada evento de entrada que declara un cambio
   (`payload.cambio`: `alta`, `modificacion`, `baja`) se resuelve su unidad y se publica el
   impacto que calcula `lg_grafo.calcular_impacto` (reglas, tests, ADR, scopes que usan la regla)
   más las unidades que dependen transitivamente de la cambiada. Un cambio que no se puede
   identificar no se descarta: sale como `cambio_no_resuelto` con su motivo.

Lo que **no** hace: no edita `sources/` ni `src/`, no modifica `lg_grafo.py`, no re-resuelve citas,
no modela Derecho y no convierte una duda en un vínculo.

Contrato de eventos (común a los `scripts/lg_<nombre>.py`)
----------------------------------------------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_remisiones"` |
| `boe_id` | BOE de la norma del sujeto del evento, o `null` |
| `article` | identificador completo de la unidad del sujeto (`art-24.1.a`), o `null` |
| `tax_year` | ejercicio de la fuente (int) o `null` |
| `source_commit` | commit fijado de la fuente en el `MANIFEST`, o `null` |
| `evidence` | lista de cadenas `fichero:línea …` con el hecho que sostiene el vínculo |
| `review_required` | `true` cuando el vínculo lo sostiene una inferencia (no una prueba) |
| `payload` | objeto; `payload.source_id` y `payload.unit_path` siempre presentes |

Un evento afirma una unidad (`article` + `payload.unit_path`) solo cuando esa unidad tiene norma:
una referencia hallada en un fichero que no es una fuente fijada lleva `article: null` y
`payload.unit_path: []`, y la cita queda en `payload.clave`/`payload.apartado`.

`payload.tipo` dice qué es el evento: `remision`, `ley`, `ciclo`, `dependencia`,
`referencia_ambigua`, `referencia_ausente`, `cambio`, `efecto`, `cambio_no_resuelto` o `truncado`.
Los nombres de nodo de `payload` (`origen`, `destino`, `nodo`, `procedencia`) están en la forma de
`lg_grafo` (`NORMA#art-24.1`) para que encadenen con su impacto; `article` + `payload.unit_path` dan
la misma unidad descompuesta.

CLI (JSON por defecto)
----------------------
```bash
python3 scripts/lg_inv_remisiones.py resolver                    # todo el grafo por unidad
python3 scripts/lg_inv_remisiones.py resolver --summary
python3 scripts/lg_inv_remisiones.py dependencias --unidad LIRPF_35_2006#art-24.1
python3 scripts/lg_inv_remisiones.py ciclos --solo-unidad        # solo los que la exigen
python3 scripts/lg_inv_remisiones.py ambiguas
python3 scripts/lg_inv_remisiones.py impacto --cambio LIRPF_35_2006#art-24.1
python3 scripts/lg_inv_remisiones.py impacto --events cambios.json
```

Documentación de uso: `docs/lg_inv_remisiones.md`; tests: `tests/normative/test_lg_inv_remisiones.py`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Sequence

import lg_grafo

#: Nombre del módulo sin el prefijo `lg_`: es el `kind` de todos sus eventos.
KIND = "inv_remisiones"
SCHEMA = "quod.inv.remisiones/1"
ROOT = Path(__file__).resolve().parents[1]

#: Evidencia que un consumidor puede seguir: `fichero:línea` (con columna opcional) o un ancla de
#: precepto `fichero#art-24`. Ni una miga legible (`lg_grafo: motivo …`, `candidatas: …`) ni un
#: identificador de nodo (`remisión en NORMA#art-1`) sirven para saltar a la línea que sostiene el
#: dato, así que no se publican como evidencia: el motivo y las candidatas van en `payload`.
LOCUTOR_RE = re.compile(r"^(?P<locutor>[^\s:]+:\d+(?::\d+)?)(?:\s+(?P<nota>.*))?$")
ANCLA_RE = re.compile(r"^[^\s#]+#(?:art|da|dt|dd|df)-[a-z0-9]+(?:-[a-z]+)?$")

#: Marcas de ordinal que el BOE escribe pegadas al número del precepto (`art-7.º`, `DT 13.ª`).
MARCAS_DE_ORDINAL = frozenset({"º", "ª"})

#: Profundidad por defecto del cierre de dependencias y del impacto.
DEFAULT_MAX_DEPTH = 4
#: Tope de unidades que devuelve una consulta de dependencias: al llegar se dice `truncado`.
MAX_NODOS_POR_UNIDAD = 200
#: Tope de dependencias que se listan por unidad en el flujo de eventos completo. El cierre se
#: calcula entero —`total` lo dice—, pero el flujo lleva las más cercanas: el corpus multiplicado
#: por su cierre son cientos de miles de filas y el detalle se pide con `dependencias --unidad`.
MAX_DEPENDENCIAS_EN_EVENTO = 20
#: Tope de ciclos publicados en una pasada (los que exigen la unidad se emiten primero).
MAX_CICLOS = 2000
#: Tope de unidades dependientes que se listan en un cambio.
MAX_DEPENDIENTES = 100
#: Tope de referencias (ambiguas y ausentes) publicadas en una pasada.
MAX_REFERENCIAS = 20000

#: Clase de cambio de un precepto, con el nombre anterior que se sigue leyendo.
CAMBIO_KEY = "cambio"
CAMBIO_ANTERIOR_KEY = "change"
CAMBIOS = ("alta", "modificacion", "baja")

#: Motivos de `lg_grafo` en los que hay más de una lectura posible: falta la evidencia que decida.
MOTIVOS_AMBIGUOS = {
    "fuente_ambigua": "la cita admite varias fuentes y ninguna evidencia decide",
    "evidencia_en_conflicto": "dos evidencias deciden normas distintas",
    "remision_sin_norma": "la remisión no dice de qué norma es y varias tienen el precepto",
    "sin_fuente": "la cita no nombra norma y ninguna evidencia la resuelve",
}

#: Motivos de `lg_grafo` en los que no hay nada que decidir: el precepto no está indexado.
MOTIVOS_AUSENTES = {
    "precepto_no_indexado": "ninguna fuente transcribe ese precepto",
    "remision_no_indexada": "el precepto citado no está en la norma que la oración nombra",
    "fuente_sin_indice": "la fuente no tiene índice de preceptos",
    "apartado_no_indexado": "el apartado citado no existe en el texto transcrito",
    "ordinal_no_interpretable": "el ordinal de la cita no se puede leer",
}

#: Por qué un cambio declarado no llega a impactar en nada. Se informa, no se descarta en silencio.
MOTIVOS_DE_CAMBIO = {
    "sin_clase_de_cambio": "el evento no declara alta, modificacion ni baja",
    "sin_precepto": "el evento no trae la unidad en `article`",
    "fuente_desconocida": "el evento nombra una fuente que no está en el `MANIFEST`",
    "precepto_no_indexado": "ninguna fuente del corpus transcribe ese precepto",
    "precepto_ambiguo": "varias fuentes transcriben ese precepto y el evento no dice de cuál es",
    "boe_ambiguo": "varias fuentes del `MANIFEST` comparten ese BOE ID",
    "boe_desconocido": "ninguna fuente del `MANIFEST` tiene ese BOE ID",
}


class RemisionError(ValueError):
    """Evento de entrada que no cumple el contrato de la línea y no se puede interpretar."""


# ------------------------------------------------------------------ unidades


def _tramos_de(apartado: str) -> list[str]:
    """`3.ª.a` → `["3.ª", "a"]`; una marca de ordinal suelta no abre tramo.

    El ordinal del BOE lleva un punto dentro (`3.ª`), así que partir por el punto sin más publica
    `["3", "ª"]` — que no es apartado ni letra. La marca se pega al número que la precede. Y una
    marca **sin número delante** (`art-7.º`, `dt-13.ª`) no es una unidad: es el ordinal del propio
    precepto, que ya viaja en la clave, así que no abre tramo.
    """
    tramos: list[str] = []
    for segmento in apartado.split("."):
        if not segmento:
            continue
        if segmento in MARCAS_DE_ORDINAL:
            if tramos:
                tramos[-1] = f"{tramos[-1]}.{segmento}"
            continue
        tramos.append(segmento)
    return tramos


def unit_path_de(nodo: str) -> list[str]:
    """`NORMA#art-24.1.a` → `["1", "a"]`; el artículo entero devuelve `[]`."""
    _, _, apartado = lg_grafo.clave_de_articulo(nodo)
    return _tramos_de(apartado) if apartado else []


def _unidad(clave: str | None, apartado: str | None = None) -> tuple[str | None, list[str]]:
    """Clave del registro y camino de la unidad, dichos una sola vez para todo el módulo."""
    if not clave:
        return None, []
    return clave, _tramos_de(apartado) if apartado else []


def _procedencia(item: str) -> tuple[str, str] | None:
    """`{locutor, nota}` de una evidencia, o `None` si no dice dónde mirar.

    `sources/ley/2026/BOE.md:44 cita «artículo 12»` → `("sources/…/BOE.md:44", "cita «artículo 12»")`.
    La nota no forma parte del localizador: se separa para que el localizador quede en la forma
    exacta que un consumidor sabe seguir, y quien la necesite la encuentra en `payload`.
    """
    if not isinstance(item, str):
        return None
    texto = item.strip()
    if ANCLA_RE.fullmatch(texto):
        return texto, ""
    encontrado = LOCUTOR_RE.match(texto)
    if not encontrado:
        return None
    return encontrado.group("locutor"), (encontrado.group("nota") or "").strip()


def _locutores(items: Sequence[str]) -> list[str]:
    """Solo lo que se puede seguir hasta la línea: `fichero:línea` o ancla `fichero#art-N`."""
    locutores: list[str] = []
    for item in items:
        procedencia = _procedencia(item)
        if procedencia and procedencia[0] not in locutores:
            locutores.append(procedencia[0])
    return locutores


def _notas(items: Sequence[str]) -> list[str]:
    """El texto literal que acompañaba a cada localizador: se conserva, no se descarta.

    Es lo que dice la línea citada (`cita «artículo 12» → NORMA#art-12`). Sin él, el evento diría
    dónde mirar pero no qué vio ahí, así que viaja en `payload.marcadores`.
    """
    notas: list[str] = []
    for item in items:
        procedencia = _procedencia(item)
        if procedencia and procedencia[1] and procedencia[1] not in notas:
            notas.append(procedencia[1])
    return notas


def nodo_de(source_id: str, article: str, unit_path: Sequence[str] = ()) -> str:
    """`LIRPF_35_2006`, `art-24`, `["1", "a"]` → `LIRPF_35_2006#art-24.1.a`."""
    base = article.split("#", 1)[1] if "#" in article else article
    base = ".".join([base, *[str(segment) for segment in unit_path if str(segment)]])
    return f"{source_id}#{base}"


def _clave_de_nodo(nodo: str) -> tuple[str, str, list[str]]:
    """Norma, artículo y `unit_path` de un nodo: la descomposición que viaja en el `payload`."""
    source_id, key, _ = lg_grafo.clave_de_articulo(nodo)
    return source_id, key, unit_path_de(nodo)


@dataclass(frozen=True)
class RemisionDeUnidad:
    """Arista de remisión de `lg_grafo` leída a grano de unidad, con su ley de cada lado."""

    origen: str
    destino: str
    origen_ley: str
    destino_ley: str
    origen_article: str
    destino_article: str
    origen_clave: str
    destino_clave: str
    origen_unidad: tuple[str, ...]
    destino_unidad: tuple[str, ...]
    tipo: str
    confianza: str
    evidencia: tuple[str, ...]
    cuenta: int

    @property
    def entre_leyes(self) -> bool:
        return self.origen_ley != self.destino_ley


@dataclass
class GrafoDeUnidades:
    """Grafo de remisiones por unidad, con los índices que necesitan los cierres."""

    corpus: lg_grafo.Corpus
    remisiones: list[RemisionDeUnidad] = field(default_factory=list)
    _por_articulo_origen: dict[tuple[str, str], list[int]] = field(default_factory=dict, repr=False)
    _por_articulo_destino: dict[tuple[str, str], list[int]] = field(default_factory=dict, repr=False)

    def _indices_que_salen_de(self, nodo: str) -> list[int]:
        """Remisiones escritas en `nodo` o en una unidad suya.

        Lo que dice `art-24.1` lo dice `art-24`: si el cierre de una unidad no expande sus
        subunidades, la dependencia del artículo se queda a medias. El índice por artículo acota
        el barrido y `se_solapan` decide: `art-24.1` no arrastra lo que dice `art-24.2`.
        """
        ley, key, _ = _clave_de_nodo(nodo)
        return [
            indice
            for indice in self._por_articulo_origen.get((ley, key), [])
            if lg_grafo.se_solapan(self.remisiones[indice].origen, nodo)
        ]

    def _indices_que_llegan_a(self, nodo: str) -> list[int]:
        """Remisiones que alcanzan a `nodo`: al nodo, a una unidad suya o al artículo que lo cubre."""
        ley, key, _ = _clave_de_nodo(nodo)
        return [
            indice
            for indice in self._por_articulo_destino.get((ley, key), [])
            if lg_grafo.se_solapan(self.remisiones[indice].destino, nodo)
        ]

    def salientes(self, nodo: str) -> list[int]:
        """Índices de las remisiones que hay que expandir para leer `nodo` (público para tests)."""
        return self._indices_que_salen_de(nodo)

    def nodos(self) -> list[str]:
        """Unidades que participan en alguna remisión (origen o destino), ordenadas."""
        return sorted({item.origen for item in self.remisiones} | {item.destino for item in self.remisiones})


def construir_unidades(grafo: lg_grafo.Grafo) -> GrafoDeUnidades:
    """Recompone las aristas `remite` de `lg_grafo` a grano de unidad. No re-extrae nada."""
    unidades = GrafoDeUnidades(corpus=grafo.corpus)
    for edge in grafo.aristas:
        if edge["kind"] != "remite":
            continue
        origen_ley, origen_key, origen_unidad = _clave_de_nodo(edge["from"])
        destino_ley, destino_key, destino_unidad = _clave_de_nodo(edge["to"])
        remision = RemisionDeUnidad(
            origen=edge["from"],
            destino=edge["to"],
            origen_ley=origen_ley,
            destino_ley=destino_ley,
            origen_article=origen_key + "".join(f".{s}" for s in origen_unidad),
            destino_article=destino_key + "".join(f".{s}" for s in destino_unidad),
            origen_clave=origen_key,
            destino_clave=destino_key,
            origen_unidad=tuple(origen_unidad),
            destino_unidad=tuple(destino_unidad),
            tipo=edge["modo"],
            confianza=edge["confianza"],
            evidencia=tuple(edge["evidencia"]),
            cuenta=int(edge.get("cuenta") or 1),
        )
        indice = len(unidades.remisiones)
        unidades.remisiones.append(remision)
        unidades._por_articulo_origen.setdefault((origen_ley, origen_key), []).append(indice)
        unidades._por_articulo_destino.setdefault((destino_ley, destino_key), []).append(indice)
    for indices in unidades._por_articulo_origen.values():
        indices.sort()
    for indices in unidades._por_articulo_destino.values():
        indices.sort()
    return unidades


# ------------------------------------------------------- contratos y fuentes


def _tax_year(source: dict[str, Any] | None) -> int | None:
    """Ejercicio de la fuente como número; el `MANIFEST` a veces lo declara como texto."""
    value = (source or {}).get("tax_year")
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.strip().isdigit():
        return int(value.strip())
    return None


def _evento(
    payload: dict[str, Any],
    *,
    source: dict[str, Any] | None,
    article: str | None,
    evidencia: Sequence[str],
    review_required: bool,
    unit_path: Sequence[str] = (),
) -> dict[str, Any]:
    """Evento con el contrato común: `null` en todo dato que falte y `payload` con su unidad."""
    body = dict(payload)
    body["schema"] = SCHEMA
    body.setdefault("tipo", "remision")
    body["source_id"] = (source or {}).get("id")
    body["unit_path"] = [str(segment) for segment in unit_path]
    vista: list[str] = []
    for item in evidencia:
        if item and item not in vista:
            vista.append(item)
    return {
        "kind": KIND,
        "boe_id": (source or {}).get("boe_id"),
        "article": article,
        "tax_year": _tax_year(source),
        "source_commit": (source or {}).get("commit"),
        "evidence": vista,
        "review_required": bool(review_required),
        "payload": body,
    }


def _evento_de_truncado(que: str, publicado: int, tope: int, detalle: str) -> dict[str, Any]:
    """Lo que no se publica se dice: un tope alcanzado no es un resultado vacío.

    Un tope no tiene línea en el BOE, así que no lleva evidencia: la cifra y su motivo van en el
    `payload`, que es donde un consumidor los lee.
    """
    return _evento(
        {
            "tipo": "truncado",
            "que": que,
            "publicado": publicado,
            "tope": tope,
            "detalle": detalle,
        },
        source=None,
        article=None,
        evidencia=[],
        review_required=True,
    )


# ------------------------------------------------------------ remisiones


def eventos_de_remisiones(unidades: GrafoDeUnidades) -> list[dict[str, Any]]:
    """Un evento por remisión, a grano de unidad, con el marcador que la sostiene."""
    eventos: list[dict[str, Any]] = []
    for remision in unidades.remisiones:
        source = unidades.corpus.source(remision.origen_ley)
        eventos.append(
            _evento(
                {
                    "tipo": "remision",
                    "origen": remision.origen,
                    "destino": remision.destino,
                    "origen_article": remision.origen_article,
                    "destino_article": remision.destino_article,
                    "origen_unidad": list(remision.origen_unidad),
                    "destino_unidad": list(remision.destino_unidad),
                    "ley_origen": remision.origen_ley,
                    "ley_destino": remision.destino_ley,
                    "entre_leyes": remision.entre_leyes,
                    "tipo_remision": remision.tipo,
                    "confianza": remision.confianza,
                    "ocurrencias": remision.cuenta,
                    # Lo que la línea citada dice, para no perderlo al publicar el localizador seco.
                    "marcadores": _notas(remision.evidencia),
                },
                source=source,
                article=remision.origen_clave,
                evidencia=_locutores(remision.evidencia),
                # `ley_propia` es una convención declarada de LG19, no una prueba: se marca.
                review_required=remision.confianza != "marcador_explicito",
                unit_path=remision.origen_unidad,
            )
        )
    return eventos


def eventos_de_leyes(unidades: GrafoDeUnidades) -> list[dict[str, Any]]:
    """Agregado por par ordenado de leyes: qué leyes se remiten entre sí y con qué confianza."""
    grupos: dict[tuple[str, str], dict[str, Any]] = {}
    for remision in unidades.remisiones:
        if not remision.entre_leyes:
            continue
        grupo = grupos.setdefault(
            (remision.origen_ley, remision.destino_ley),
            {"unidades": set(), "remisiones": 0, "confianza": {}, "muestras": [], "evidencia": []},
        )
        grupo["remisiones"] += remision.cuenta
        grupo["unidades"].add(remision.origen)
        grupo["confianza"][remision.confianza] = grupo["confianza"].get(remision.confianza, 0) + 1
        pareja = {"origen": remision.origen, "destino": remision.destino}
        if pareja not in grupo["muestras"] and len(grupo["muestras"]) < 5:
            grupo["muestras"].append(pareja)
        for item in remision.evidencia:
            if item not in grupo["evidencia"]:
                grupo["evidencia"].append(item)
    eventos: list[dict[str, Any]] = []
    for (origen_ley, destino_ley), grupo in sorted(grupos.items()):
        source = unidades.corpus.source(origen_ley)
        destino = unidades.corpus.source(destino_ley) or {}
        eventos.append(
            _evento(
                {
                    "tipo": "ley",
                    "ley_origen": origen_ley,
                    "ley_destino": destino_ley,
                    "boe_destino": destino.get("boe_id"),
                    "titulo_destino": destino.get("title"),
                    "remisiones": grupo["remisiones"],
                    "unidades_origen": len(grupo["unidades"]),
                    "confianza": dict(sorted(grupo["confianza"].items())),
                    "muestras": grupo["muestras"],
                },
                source=source,
                article=None,
                evidencia=_locutores(grupo["evidencia"])[:10],
                review_required=any(clave != "marcador_explicito" for clave in grupo["confianza"]),
            )
        )
    return eventos


# ------------------------------------------------------- dependencias


def dependencias(
    unidades: GrafoDeUnidades,
    nodo: str,
    *,
    max_depth: int = DEFAULT_MAX_DEPTH,
    max_nodos: int = MAX_NODOS_POR_UNIDAD,
    minimo_profundidad: int = 1,
) -> tuple[list[dict[str, Any]], bool]:
    """Cierre de ida: unidades que `nodo` necesita, con su camino y sus marcadores.

    Recorre con conjunto de visitados (el primer camino que llega es el más corto) y devuelve
    `(filas, truncado)`. Las filas llevan `profundidad >= minimo_profundidad`: con `2` se publica
    solo lo transitivo, que es lo que la arista no dice ya.
    """
    filas: list[dict[str, Any]] = []
    mejor: dict[str, int] = {nodo: 0}
    cola: list[tuple[str, int, list[str], list[str]]] = [(nodo, 0, [nodo], [])]
    truncado = False
    while cola:
        actual, profundidad, camino, marcadores = cola.pop(0)
        if profundidad >= max_depth:
            continue
        for indice in unidades.salientes(actual):
            remision = unidades.remisiones[indice]
            destino = remision.destino
            nueva = profundidad + 1
            if mejor.get(destino, nueva + 1) <= nueva:
                continue  # ya alcanzado por un camino más corto: no se repite
            if len(filas) >= max_nodos:
                truncado = True
                break
            mejor[destino] = nueva
            procedencia = camino + [destino]
            cadena_marcadores = marcadores + [remision.evidencia[0] if remision.evidencia else ""]
            if nueva >= minimo_profundidad:
                filas.append(
                    {
                        "nodo": destino,
                        "profundidad": nueva,
                        "procedencia": procedencia,
                        "marcadores": cadena_marcadores,
                        "tipo_remision": remision.tipo,
                        "confianza": remision.confianza,
                        "entre_leyes": remision.entre_leyes,
                        "ley_destino": remision.destino_ley,
                        "destino_article": remision.destino_article,
                        "destino_unidad": list(remision.destino_unidad),
                        "evidencia": list(remision.evidencia),
                    }
                )
            cola.append((destino, nueva, procedencia, cadena_marcadores))
        if truncado:
            break
    return filas, truncado


def dependientes(
    unidades: GrafoDeUnidades,
    nodo: str,
    *,
    max_depth: int = DEFAULT_MAX_DEPTH,
    max_nodos: int = MAX_NODOS_POR_UNIDAD,
) -> tuple[list[dict[str, Any]], bool]:
    """Cierre de vuelta: unidades que llegan a `nodo` remitiendo, con su camino.

    Un cambio en `nodo` alcanza a todas ellas. Se recorre el grafo al revés y se filtra por
    solapamiento: una remisión al artículo entero alcanza a cualquiera de sus apartados.
    """
    filas: list[dict[str, Any]] = []
    mejor: dict[str, int] = {nodo: 0}
    cola: list[tuple[str, int, list[str]]] = [(nodo, 0, [nodo])]
    truncado = False
    while cola:
        actual, profundidad, camino = cola.pop(0)
        if profundidad >= max_depth:
            continue
        for indice in unidades._indices_que_llegan_a(actual):
            remision = unidades.remisiones[indice]
            origen = remision.origen
            nueva = profundidad + 1
            if mejor.get(origen, nueva + 1) <= nueva:
                continue
            if len(filas) >= max_nodos:
                truncado = True
                break
            mejor[origen] = nueva
            procedencia = [origen, *camino]
            filas.append(
                {
                    "nodo": origen,
                    "profundidad": nueva,
                    "procedencia": procedencia,
                    "tipo_remision": remision.tipo,
                    "confianza": remision.confianza,
                    "article": remision.origen_article,
                    "unit_path": list(remision.origen_unidad),
                    "evidencia": list(remision.evidencia),
                }
            )
            cola.append((origen, nueva, procedencia))
        if truncado:
            break
    return filas, truncado


def eventos_de_dependencias(
    unidades: GrafoDeUnidades,
    *,
    max_depth: int = DEFAULT_MAX_DEPTH,
    max_nodos: int = MAX_DEPENDENCIAS_EN_EVENTO,
) -> list[dict[str, Any]]:
    """Un evento por unidad con sus dependencias transitivas: lo que la arista no dice.

    El evento es la unidad y su `payload.dependencias` es el cierre (profundidad >= 2), con el
    nodo del salto anterior (`via`) para poder reconstruir la cadena y la confianza de cada salto.
    La lista lleva las `max_nodos` más cercanas —`publicadas` y `truncado` dicen cuántas son y si
    quedan fuera—. La cadena completa y el marcador de cada salto se piden
    con `dependencias --unidad`: una fila por par en el flujo de eventos multiplicaría el corpus
    por su cierre sin añadir un hecho distinto.
    """
    eventos: list[dict[str, Any]] = []
    for nodo in unidades.nodos():
        filas, truncado = dependencias(
            unidades, nodo, max_depth=max_depth, max_nodos=max_nodos, minimo_profundidad=2
        )
        if not filas:
            continue
        origen_ley, origen_key, origen_unidad = _clave_de_nodo(nodo)
        source = unidades.corpus.source(origen_ley)
        salientes = unidades.salientes(nodo)
        eventos.append(
            _evento(
                {
                    "tipo": "dependencia",
                    "desde": nodo,
                    "max_depth": max_depth,
                    "max_nodos": max_nodos,
                    "publicadas": len(filas),
                    "truncado": truncado,
                    "entre_leyes": len([fila for fila in filas if fila["entre_leyes"]]),
                    "con_convencion": len(
                        [fila for fila in filas if fila["confianza"] != "marcador_explicito"]
                    ),
                    "dependencias": [
                        {
                            "nodo": fila["nodo"],
                            "profundidad": fila["profundidad"],
                            "via": fila["procedencia"][-2],
                            "confianza": fila["confianza"],
                            "entre_leyes": fila["entre_leyes"],
                        }
                        for fila in filas
                    ],
                },
                source=source,
                article=origen_key,
                evidencia=_locutores(
                    [
                        item
                        for indice in salientes[:3]
                        for item in unidades.remisiones[indice].evidencia[:1]
                    ]
                ),
                review_required=truncado
                or any(fila["confianza"] != "marcador_explicito" for fila in filas),
                unit_path=origen_unidad,
            )
        )
    return eventos


# ---------------------------------------------------------------- ciclos


def _ciclo_canonico(camino: Sequence[str]) -> tuple[str, ...]:
    """Cuerpo del ciclo sin repetir el nodo de cierre, girado a su forma mínima."""
    body = list(camino[:-1]) if len(camino) > 1 and camino[0] == camino[-1] else list(camino)
    if not body:
        return ()
    return min(tuple(body[i:] + body[:i]) for i in range(len(body)))


def _proyectar_a_articulo(camino: Sequence[str]) -> tuple[str, ...]:
    """Camino de unidades llevado a artículos, sin repetir el artículo de al lado."""
    body = list(camino[:-1]) if len(camino) > 1 and camino[0] == camino[-1] else list(camino)
    proyectado: list[str] = []
    for nodo in body:
        ley, key, _ = _clave_de_nodo(nodo)
        articulo = f"{ley}#{key}"
        if not proyectado or proyectado[-1] != articulo:
            proyectado.append(articulo)
    return tuple(proyectado)


def grafo_de_expansion(unidades: GrafoDeUnidades) -> dict[str, list[str]]:
    """Adyacencia por unidad con la misma expansión que el cierre de dependencias.

    `lg_grafo` escribe el origen de una remisión en el precepto (`LEY#art-24`), nunca en su
    apartado, y el destino sí puede llevarlo (`LEY#art-68.4`). Recorrer la arista exacta dejaría
    el salto `art-68.4 → …` sin salida; expandir un nodo a las remisiones escritas en él o en una
    unidad suya es lo que hace que el bucle se pueda seguir, y es el mismo criterio que usa
    `dependencias`. Los auto-lazos se dejan fuera por el mismo motivo que `lg_grafo` descarta una
    auto-referencia: un apartado que se remite a sí mismo a través de su artículo no cierra nada.
    """
    adjacency: dict[str, list[str]] = {}
    pendientes = list(unidades.nodos())
    vistos: set[str] = set()
    while pendientes:
        nodo = pendientes.pop(0)
        if nodo in vistos:
            continue
        vistos.add(nodo)
        destinos = sorted(
            {
                unidades.remisiones[indice].destino
                for indice in unidades.salientes(nodo)
            }
            - {nodo}
        )
        if destinos:
            adjacency[nodo] = destinos
            pendientes.extend(destino for destino in destinos if destino not in vistos)
    return adjacency


def ciclos_de_unidad(unidades: GrafoDeUnidades) -> list[dict[str, Any]]:
    """Ciclos del grafo de remisiones por unidad, con el camino que los cierra.

    Se detectan con DFS y colores sobre la adyacencia expandida, así que un ciclo se puede cerrar
    en un apartado (`art-68.4 → art-30.1 → art-68.4`): eso es lo que el grano de artículo no puede
    decir, porque al proyectar los dos saltos se convierten en el mismo par. Cada ciclo se
    canoniza para no publicar el mismo bucle dos veces ni colgar el recorrido.
    """
    adjacency = grafo_de_expansion(unidades)
    WHITE, GREY, BLACK = 0, 1, 2
    color: dict[str, int] = {}
    pila: list[str] = []
    encontrados: dict[tuple[str, ...], dict[str, Any]] = {}

    def visitar(nodo: str) -> None:
        color[nodo] = GREY
        pila.append(nodo)
        for destino in adjacency.get(nodo, []):
            estado = color.get(destino, WHITE)
            if estado == WHITE:
                visitar(destino)
            elif estado == GREY and destino in pila:
                camino = pila[pila.index(destino):] + [destino]
                clave = _ciclo_canonico(camino)
                if clave and clave not in encontrados:
                    proyectado = _proyectar_a_articulo(list(clave) + [clave[0]])
                    encontrados[clave] = {
                        "camino": list(clave) + [clave[0]],
                        "longitud": len(clave),
                        "proyeccion": list(proyectado),
                        "solo_en_la_unidad": any(unit_path_de(nodo) for nodo in camino),
                    }
        pila.pop()
        color[nodo] = BLACK

    for nodo in sorted(adjacency):
        if color.get(nodo, WHITE) == WHITE:
            visitar(nodo)
    ordenados = [encontrados[clave] for clave in sorted(encontrados)]
    # Los que necesitan la unidad para nombrarse primero: es lo que este grano aporta.
    ordenados.sort(
        key=lambda item: (not item["solo_en_la_unidad"], item["longitud"], item["camino"])
    )
    return ordenados


def _evidencia_de_camino(unidades: GrafoDeUnidades, camino: Sequence[str]) -> list[str]:
    """Locutores de las aristas que cierran el ciclo, en el orden en que se recorren.

    El camino es lo que el ciclo afirma y cada salto ya está sostenido por el marcador que
    `lg_grafo` extrajo de su fuente: se citan esas líneas en vez de describir el bucle. Un salto
    sin arista localizada no inventa evidencia; sencillamente no aporta ninguna.
    """
    locutores: list[str] = []
    for origen, destino in zip(camino, camino[1:]):
        for indice in unidades.salientes(origen):
            remision = unidades.remisiones[indice]
            if remision.destino != destino:
                continue
            for item in _locutores(remision.evidencia):
                if item not in locutores:
                    locutores.append(item)
            break
    return locutores


def eventos_de_ciclos(
    unidades: GrafoDeUnidades, *, max_ciclos: int = MAX_CICLOS
) -> list[dict[str, Any]]:
    """Un evento por ciclo entre unidades, con su camino y si necesita la unidad para nombrarse."""
    eventos: list[dict[str, Any]] = []
    ciclos = ciclos_de_unidad(unidades)
    for ciclo in ciclos[:max_ciclos]:
        primero = ciclo["camino"][0]
        ley, key, unidad = _clave_de_nodo(primero)
        eventos.append(
            _evento(
                {
                    "tipo": "ciclo",
                    "camino": ciclo["camino"],
                    "longitud": ciclo["longitud"],
                    "proyeccion": ciclo["proyeccion"],
                    "solo_en_la_unidad": ciclo["solo_en_la_unidad"],
                },
                source=unidades.corpus.source(ley),
                article=key,
                evidencia=_evidencia_de_camino(unidades, ciclo["camino"]),
                review_required=False,
                unit_path=unidad,
            )
        )
    if len(ciclos) > max_ciclos:
        eventos.append(
            _evento_de_truncado("ciclo", max_ciclos, len(ciclos), "quedan ciclos sin publicar")
        )
    return eventos


# ------------------------------------------------------------- referencias


def _candidatos(
    corpus: lg_grafo.Corpus, key: str | None, apartado: str | None
) -> list[dict[str, Any]]:
    """Normas que transcriben el precepto y, si la cita trae apartado, si lo llevan.

    Es el dato que faltaba para decidir: `apartado_en_el_texto` solo resuelve cuando el apartado
    existe en una única candidata, y aquí se publica el estado de todas para poder verlo.
    """
    candidatos: list[dict[str, Any]] = []
    if not key:
        return candidatos
    for source_id, source in sorted(corpus.sources.items()):
        if not corpus.has_precept(source_id, key):
            continue
        candidatos.append(
            {
                "source_id": source_id,
                "boe_id": source.get("boe_id"),
                "tax_year": _tax_year(source),
                "apartado": (
                    lg_grafo.apartado_en_texto(corpus.cuerpo(source_id, key), apartado)
                    if apartado
                    else None
                ),
            }
        )
    return candidatos


def eventos_de_referencias(
    grafo: lg_grafo.Grafo, *, max_referencias: int = MAX_REFERENCIAS
) -> list[dict[str, Any]]:
    """Los no resueltos de `lg_grafo`, clasificados y con las normas candidatas que quedaban.

    El sujeto del evento es el fichero que hace la cita (`payload.origen` y `payload.linea`), no
    una unidad de una norma: la cita está sin resolver justamente porque no se sabe de qué norma
    es. Por eso `article` y `payload.unit_path` solo se publican cuando el fichero citante **es**
    una norma fijada, que es cuando el precepto citado es una unidad suya y `payload.source_id` la
    sostiene. En cualquier otro caso el precepto citado se queda donde el corpus lo deja, en
    `payload.clave` y `payload.apartado`: afirmarlo como `article` le atribuía la norma del
    identificador que nadie ha demostrado.
    """
    eventos: list[dict[str, Any]] = []
    for entrada in grafo.no_resueltos[:max_referencias]:
        motivo = entrada.get("motivo") or "sin_fuente"
        ambiguo = motivo in MOTIVOS_AMBIGUOS
        tipo = "referencia_ambigua" if ambiguo else "referencia_ausente"
        candidatos = _candidatos(grafo.corpus, entrada.get("key"), entrada.get("apartado"))
        ley_origen = None
        for source_id, source in grafo.corpus.sources.items():
            if source.get("local_path") == entrada.get("origen"):
                ley_origen = source_id
                break
        evidencia = _locutores(entrada.get("evidencia") or [])
        # `fichero:línea` seco: la cita literal que sostiene el dato va en `payload.cita`, así que
        # no hace falta repetirla en la evidencia para que se pueda seguir hasta la línea.
        cita_locutor = f"{entrada.get('origen')}:{entrada.get('linea')}"
        if entrada.get("linea") and cita_locutor not in evidencia:
            evidencia.insert(0, cita_locutor)
        clave = entrada.get("key")
        apartado = entrada.get("apartado")
        # La norma del evento es la del fichero que cita. Un módulo, un test o un ADR no son
        # normas del `MANIFEST`: sin norma no hay unidad que afirmar, y el precepto citado se queda
        # en `payload.clave`/`payload.apartado`. Publicar aquí `article` era lo que dejaba 4 492
        # eventos afirmando una unidad sin `payload.source_id` y lo que colapsaba en la misma clave
        # («», `art-73`, []) las citas de ficheros distintos.
        norma = grafo.corpus.source(ley_origen) if ley_origen else None
        # Con norma, el precepto citado es una unidad suya y se dice como todo el módulo lo dice: la
        # clave del registro en `article` y los tramos en `unit_path`.
        article, unidad = _unidad(clave, apartado) if norma is not None else (None, [])
        eventos.append(
            _evento(
                {
                    "tipo": tipo,
                    "clase": "ambigua" if ambiguo else "ausente",
                    "motivo": motivo,
                    "detalle": MOTIVOS_AMBIGUOS.get(motivo) or MOTIVOS_AUSENTES.get(motivo) or "",
                    "origen": entrada.get("origen"),
                    "ley_origen": ley_origen,
                    "linea": entrada.get("linea"),
                    "cita": entrada.get("cita"),
                    "clave": clave,
                    "apartado": apartado,
                    "candidatos": candidatos,
                },
                source=norma,
                article=article,
                evidencia=evidencia,
                review_required=True,
                unit_path=unidad,
            )
        )
    if len(grafo.no_resueltos) > max_referencias:
        eventos.append(
            _evento_de_truncado(
                "referencia", max_referencias, len(grafo.no_resueltos), "quedan referencias sin publicar"
            )
        )
    return eventos


# ---------------------------------------------------------------- cambios


@dataclass(frozen=True)
class Cambio:
    """Un cambio de entrada ya identificado: su unidad y cómo se supo de qué norma es."""

    nodo: str
    source_id: str
    article: str
    unit_path: tuple[str, ...]
    clase: str
    identidad: str
    apartado_estado: str | None


def clase_de_cambio(payload: Any) -> str | None:
    """Clase de cambio del payload, leyendo `cambio` y el anterior `change`.

    Las dos claves valen lo mismo o el evento se rechaza: una contradicción no se resuelve
    eligiendo una de las dos.
    """
    if not isinstance(payload, dict):
        return None
    actual = payload.get(CAMBIO_KEY)
    anterior = payload.get(CAMBIO_ANTERIOR_KEY)
    if actual is not None and anterior is not None and actual != anterior:
        raise RemisionError(
            f"el evento declara {CAMBIO_KEY}={actual!r} y {CAMBIO_ANTERIOR_KEY}={anterior!r}: "
            "un cambio no puede ser dos cosas"
        )
    valor = actual if actual is not None else anterior
    return valor if valor in CAMBIOS else None


def _fuente_del_evento(
    corpus: lg_grafo.Corpus,
    event: dict[str, Any],
    prefijo: str | None,
    key: str,
) -> tuple[str | None, str]:
    """Norma del cambio: la declarada, la del `boe_id` o la única que transcribe el precepto."""
    payload = event.get("payload") or {}
    declarada = payload.get("source_id") or payload.get("entry_id") or prefijo
    if declarada:
        return (declarada, "source_id") if declarada in corpus.sources else (None, "fuente_desconocida")
    boe_id = event.get("boe_id")
    if boe_id:
        con_boe = [source_id for source_id, source in sorted(corpus.sources.items()) if source.get("boe_id") == boe_id]
        if len(con_boe) == 1:
            return con_boe[0], "boe_id"
        return (None, "boe_ambiguo") if con_boe else (None, "boe_desconocido")
    con_precepto = [
        source_id for source_id in sorted(corpus.sources) if corpus.has_precept(source_id, key)
    ]
    if len(con_precepto) == 1:
        return con_precepto[0], "unico_precepto"
    return (None, "precepto_ambiguo") if con_precepto else (None, "precepto_no_indexado")


def resolver_cambio(corpus: lg_grafo.Corpus, event: dict[str, Any]) -> tuple[Cambio | None, str]:
    """Unidad del cambio, con la identidad que la sostiene (`source_id`, `boe_id` o única)."""
    if not isinstance(event, dict):
        return None, "sin_precepto"
    article = str(event.get("article") or "").strip()
    if not article:
        return None, "sin_precepto"
    # El `article` puede traer ya la norma delante (`NORMA#art-24.1`); si no, se resuelve abajo.
    prefijo = article.split("#", 1)[0] if "#" in article else None
    body = article.split("#", 1)[1] if "#" in article else article
    key = body.split(".")[0]
    payload = event.get("payload") or {}
    declarada = payload.get("unit_path")
    if declarada is None:
        unit_path = [segment for segment in body.split(".")[1:] if segment]
    else:
        unit_path = [str(segment) for segment in declarada if str(segment)]
    source_id, identidad = _fuente_del_evento(corpus, event, prefijo, key)
    if source_id is None:
        return None, identidad
    if not corpus.has_precept(source_id, key):
        # Una fuente identificada no basta: si no transcribe el precepto, no hay unidad que impactar.
        return None, "precepto_no_indexado"
    estado: str | None = None
    if unit_path:
        estado = lg_grafo.apartado_en_texto(corpus.cuerpo(source_id, key), unit_path[0])
    return (
        Cambio(
            nodo=nodo_de(source_id, key, unit_path),
            source_id=source_id,
            article=key,
            unit_path=tuple(unit_path),
            clase=clase_de_cambio(payload) or "",
            identidad=identidad,
            apartado_estado=estado,
        ),
        "",
    )


def eventos_de_cambios(
    corpus: lg_grafo.Corpus,
    grafo: lg_grafo.Grafo,
    unidades: GrafoDeUnidades,
    events: Sequence[Any],
    *,
    max_depth: int = DEFAULT_MAX_DEPTH,
) -> list[dict[str, Any]]:
    """Efecto de cada cambio de entrada: reglas, tests y ADR afectados, y unidades que dependen."""
    eventos: list[dict[str, Any]] = []
    for event in events or []:
        if not isinstance(event, dict):
            continue
        payload = event.get("payload") or {}
        clase = clase_de_cambio(payload)
        if clase is None:
            if event.get("article") and (CAMBIO_KEY in payload or CAMBIO_ANTERIOR_KEY in payload):
                eventos.append(
                    _evento(
                        {
                            "tipo": "cambio_no_resuelto",
                            "motivo": "sin_clase_de_cambio",
                            "detalle": MOTIVOS_DE_CAMBIO["sin_clase_de_cambio"],
                            "article": event.get("article"),
                        },
                        source=None,
                        article=None,
                        evidencia=[],
                        review_required=True,
                    )
                )
            continue
        cambio, motivo = resolver_cambio(corpus, event)
        if cambio is None:
            eventos.append(
                _evento(
                    {
                        "tipo": "cambio_no_resuelto",
                        "motivo": motivo,
                        "detalle": MOTIVOS_DE_CAMBIO.get(motivo, ""),
                        "article": event.get("article"),
                        "boe_id": event.get("boe_id"),
                    },
                    source=None,
                    article=None,
                    evidencia=[],
                    review_required=True,
                )
            )
            continue
        source = corpus.source(cambio.source_id)
        dependientes_filas, truncado = dependientes(unidades, cambio.nodo, max_depth=max_depth)
        eventos.append(
            _evento(
                {
                    "tipo": "cambio",
                    "clase": cambio.clase,
                    "nodo": cambio.nodo,
                    "identidad": cambio.identidad,
                    "apartado_estado": cambio.apartado_estado,
                    "dependientes": [
                        {
                            "nodo": fila["nodo"],
                            "profundidad": fila["profundidad"],
                            "article": fila["article"],
                            "unit_path": fila["unit_path"],
                        }
                        for fila in dependientes_filas[:MAX_DEPENDIENTES]
                    ],
                    "dependientes_total": len(dependientes_filas),
                    "dependientes_truncados": truncado or len(dependientes_filas) > MAX_DEPENDIENTES,
                },
                source=source,
                article=cambio.article,
                evidencia=_locutores(
                    [
                        item
                        for fila in dependientes_filas[:5]
                        for item in fila["evidencia"][:1]
                    ]
                ),
                review_required=cambio.identidad != "source_id"
                or cambio.apartado_estado == lg_grafo.APARTADO_NO_EXISTE,
                unit_path=cambio.unit_path,
            )
        )
        filas = lg_grafo.calcular_impacto(grafo, [cambio.nodo], max_depth=max_depth)
        for fila in filas:
            eventos.append(
                _evento(
                    {
                        "tipo": "efecto",
                        "clase": cambio.clase,
                        "nodo": fila["nodo"],
                        "tipo_nodo": fila["tipo_nodo"],
                        "kind_arista": fila["kind"],
                        "via": fila["via"],
                        "profundidad": fila["profundidad"],
                        "procedencia": fila["procedencia"],
                        "marcadores": fila["marcadores"],
                        "unidad_cambiada": cambio.nodo,
                    },
                    source=source,
                    article=cambio.article,
                    evidencia=_locutores(fila["evidencia"]),
                    review_required=bool(fila["review_required"]),
                    unit_path=cambio.unit_path,
                )
            )
    return eventos


# -------------------------------------------------------------------- run


def construir(root: Path, *, cache: bool = True, cache_dir: Path | None = None) -> tuple[
    lg_grafo.Corpus, lg_grafo.Grafo, GrafoDeUnidades
]:
    """Corpus, grafo de LG19 y su relectura por unidad: la misma pasada para todos los comandos."""
    corpus = lg_grafo.load_corpus(Path(root), cache=cache, cache_dir=cache_dir)
    grafo = lg_grafo.construir_grafo(corpus)
    return corpus, grafo, construir_unidades(grafo)


def run(
    root: Path,
    events: list[dict[str, Any]],
    *,
    max_depth: int = DEFAULT_MAX_DEPTH,
    cache: bool = True,
    cache_dir: Path | None = None,
) -> list[dict[str, Any]]:
    """Grafo por unidad del repo en `root`, más el efecto de los cambios de `events`.

    Offline y determinista: sin red, sin reloj y con orden estable. De los eventos de entrada solo
    se usan `article`, `boe_id`, `payload.source_id`/`entry_id`, `payload.unit_path` y la clase de
    cambio, para que el módulo encadene con los demás sin acoplarse a su payload.
    """
    corpus, grafo, unidades = construir(root, cache=cache, cache_dir=cache_dir)
    salida = (
        eventos_de_remisiones(unidades)
        + eventos_de_leyes(unidades)
        + eventos_de_ciclos(unidades)
        + eventos_de_dependencias(unidades, max_depth=max_depth)
        + eventos_de_referencias(grafo)
    )
    salida += eventos_de_cambios(corpus, grafo, unidades, events, max_depth=max_depth)
    return salida


def resumen(eventos: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Conteo por `payload.tipo`, con el desglose que se mira en cada revisión."""
    por_tipo: dict[str, int] = {}
    for evento in eventos:
        tipo = (evento.get("payload") or {}).get("tipo") or "sin_tipo"
        por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
    remisiones = [evento for evento in eventos if evento["payload"]["tipo"] == "remision"]
    ciclos = [evento for evento in eventos if evento["payload"]["tipo"] == "ciclo"]
    return {
        "schema": SCHEMA,
        "eventos": len(eventos),
        "por_tipo": dict(sorted(por_tipo.items())),
        "remisiones_entre_leyes": len([item for item in remisiones if item["payload"]["entre_leyes"]]),
        "aristas_con_unidad": len(
            [item for item in remisiones if item["payload"]["destino_unidad"]]
        ),
        "ciclos_solo_en_la_unidad": len(
            [item for item in ciclos if item["payload"].get("solo_en_la_unidad")]
        ),
        "referencias_ambiguas": len(
            [item for item in eventos if item["payload"]["tipo"] == "referencia_ambigua"]
        ),
        "dependencias_publicadas": sum(
            int(item["payload"].get("publicadas") or 0)
            for item in eventos
            if item["payload"]["tipo"] == "dependencia"
        ),
        "con_revision": len([item for item in eventos if item["review_required"]]),
    }


# -------------------------------------------------------------------- CLI


def _texto_resumen(datos: dict[str, Any]) -> str:
    lineas = [f"eventos: {datos['eventos']}"]
    for tipo, cuenta in datos["por_tipo"].items():
        lineas.append(f"  {tipo}: {cuenta}")
    lineas.append(f"remisiones entre leyes: {datos['remisiones_entre_leyes']}")
    lineas.append(f"aristas que remiten a una unidad: {datos['aristas_con_unidad']}")
    lineas.append(f"ciclos que exigen la unidad: {datos['ciclos_solo_en_la_unidad']}")
    lineas.append(f"referencias ambiguas: {datos['referencias_ambiguas']}")
    lineas.append(f"dependencias transitivas publicadas: {datos['dependencias_publicadas']}")
    lineas.append(f"eventos con revisión obligatoria: {datos['con_revision']}")
    return "\n".join(lineas)


def _cargar_eventos(texto: str) -> list[dict[str, Any]]:
    datos = json.loads(texto)
    if isinstance(datos, dict):
        datos = datos.get("events", [datos])
    return [item for item in datos if isinstance(item, dict)]


def cmd_resolver(args: argparse.Namespace) -> int:
    eventos = run(Path(args.root).resolve(), [], max_depth=args.max_depth, cache=not args.no_cache)
    if args.summary:
        print(_texto_resumen(resumen(eventos)))
        return 0
    print(json.dumps(eventos, ensure_ascii=False, indent=2))
    return 0


def cmd_dependencias(args: argparse.Namespace) -> int:
    _, _, unidades = construir(Path(args.root).resolve(), cache=not args.no_cache)
    nodo = args.unidad if "#" in args.unidad else None
    if nodo is None:
        print("lg_inv_remisiones: --unidad necesita la norma delante (NORMA#art-24.1)", file=sys.stderr)
        return 2
    filas, truncado = dependencias(
        unidades, nodo, max_depth=args.max_depth, max_nodos=args.max_nodos
    )
    if args.summary:
        print(f"{nodo}: {len(filas)} dependencia(s) hasta profundidad {args.max_depth}")
        for fila in filas:
            print(f"  {'  ' * (fila['profundidad'] - 1)}{fila['nodo']}  (marcador: {fila['marcadores'][-1][:80]})")
        if truncado:
            print(f"  (truncado en {args.max_nodos} nodos)")
        return 0
    print(
        json.dumps(
            {
                "schema": SCHEMA,
                "unidad": nodo,
                "profundidad": args.max_depth,
                "truncado": truncado,
                "dependencias": filas,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


def cmd_ciclos(args: argparse.Namespace) -> int:
    _, _, unidades = construir(Path(args.root).resolve(), cache=not args.no_cache)
    ciclos = ciclos_de_unidad(unidades)
    if args.solo_unidad:
        ciclos = [ciclo for ciclo in ciclos if ciclo["solo_en_la_unidad"]]
    if args.summary:
        print(f"ciclos entre unidades: {len(ciclos)}")
        for ciclo in ciclos[:40]:
            marca = " (solo se puede decir con la unidad)" if ciclo["solo_en_la_unidad"] else ""
            print(f"  {' → '.join(ciclo['camino'])}{marca}")
        if len(ciclos) > 40:
            print(f"  … {len(ciclos) - 40} más")
        return 0
    print(json.dumps({"schema": SCHEMA, "ciclos": ciclos}, ensure_ascii=False, indent=2))
    return 0


def cmd_ambiguas(args: argparse.Namespace) -> int:
    _, grafo, _ = construir(Path(args.root).resolve(), cache=not args.no_cache)
    eventos = eventos_de_referencias(grafo)
    ambiguas = [item for item in eventos if item["payload"]["tipo"] == "referencia_ambigua"]
    if args.summary:
        por_motivo: dict[str, int] = {}
        for item in ambiguas:
            motivo = item["payload"]["motivo"]
            por_motivo[motivo] = por_motivo.get(motivo, 0) + 1
        print(f"referencias ambiguas: {len(ambiguas)}")
        for motivo, cuenta in sorted(por_motivo.items()):
            print(f"  {motivo}: {cuenta} — {MOTIVOS_AMBIGUOS.get(motivo, '')}")
        return 0
    print(json.dumps({"schema": SCHEMA, "referencias": ambiguas}, ensure_ascii=False, indent=2))
    return 0


def cmd_impacto(args: argparse.Namespace) -> int:
    eventos_entrada: list[dict[str, Any]] = []
    if args.events:
        eventos_entrada.extend(_cargar_eventos(Path(args.events).read_text(encoding="utf-8")))
    for cambio in args.cambio or []:
        eventos_entrada.append(
            {
                "kind": KIND,
                "boe_id": None,
                "article": cambio,
                "tax_year": None,
                "source_commit": None,
                "evidence": [],
                "review_required": False,
                "payload": {CAMBIO_KEY: args.clase},
            }
        )
    if not eventos_entrada:
        print(
            "lg_inv_remisiones: sin cambios que impactar; usa --cambio NORMA#art-24.1 "
            "o --events fichero.json",
            file=sys.stderr,
        )
        return 2
    cambios = eventos_de_cambios(
        *construir(Path(args.root).resolve(), cache=not args.no_cache),
        eventos_entrada,
        max_depth=args.max_depth,
    )
    if args.summary:
        for evento in cambios:
            payload = evento["payload"]
            if payload["tipo"] == "cambio":
                print(f"cambio {payload['clase']} en {payload['nodo']} ({payload['identidad']})")
                print(f"  unidades que dependen: {payload['dependientes_total']}")
            elif payload["tipo"] == "efecto":
                print(f"  {payload['tipo_nodo']:6} {payload['nodo']}  (profundidad {payload['profundidad']})")
            else:
                print(f"  {payload['tipo']}: {payload.get('motivo')}")
        return 0
    print(json.dumps({"schema": SCHEMA, "eventos": cambios}, ensure_ascii=False, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_inv_remisiones.py",
        description=(
            "Remisiones entre leyes y dependencias por unidad sobre lg_grafo.py: apartado y letra "
            "como nodo, con ciclos, referencias ambiguas y efecto de un cambio."
        ),
    )
    parser.add_argument("--root", default=str(ROOT), help="raíz del repo (por defecto, la de este script)")
    parser.add_argument("--no-cache", action="store_true", help="no lee ni escribe la caché de _target")
    sub = parser.add_subparsers(dest="command", required=True)

    resolver = sub.add_parser("resolver", help="grafo por unidad completo (JSON)")
    resolver.add_argument("--max-depth", type=int, default=DEFAULT_MAX_DEPTH)
    resolver.add_argument("--summary", action="store_true")
    resolver.set_defaults(func=cmd_resolver)

    dep = sub.add_parser("dependencias", help="cierre transitivo de una unidad")
    dep.add_argument("--unidad", required=True, help="NORMA#art-24.1")
    dep.add_argument("--max-depth", type=int, default=DEFAULT_MAX_DEPTH)
    dep.add_argument("--max-nodos", type=int, default=MAX_NODOS_POR_UNIDAD)
    dep.add_argument("--summary", action="store_true")
    dep.set_defaults(func=cmd_dependencias)

    ciclos = sub.add_parser("ciclos", help="ciclos entre unidades")
    ciclos.add_argument(
        "--solo-unidad",
        action="store_true",
        help="solo los ciclos que necesitan la unidad para nombrarse",
    )
    ciclos.add_argument("--summary", action="store_true")
    ciclos.set_defaults(func=cmd_ciclos)

    ambiguas = sub.add_parser("ambiguas", help="referencias ambiguas y sus candidatas")
    ambiguas.add_argument("--summary", action="store_true")
    ambiguas.set_defaults(func=cmd_ambiguas)

    impacto = sub.add_parser("impacto", help="efecto de uno o varios cambios")
    impacto.add_argument("--cambio", action="append", default=None, help="NORMA#art-24.1 (repetible)")
    impacto.add_argument(
        "--clase",
        default="modificacion",
        choices=list(CAMBIOS),
        help="clase de cambio para --cambio (por defecto, modificacion)",
    )
    impacto.add_argument("--events", default=None, help="JSON con eventos de entrada")
    impacto.add_argument("--max-depth", type=int, default=DEFAULT_MAX_DEPTH)
    impacto.add_argument("--summary", action="store_true")
    impacto.set_defaults(func=cmd_impacto)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except RemisionError as exc:
        # Un evento que se contradice no se impacta a medias: se dice y se sale con error.
        print(f"lg_inv_remisiones: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
