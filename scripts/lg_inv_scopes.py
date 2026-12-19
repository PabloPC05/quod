#!/usr/bin/env python3
"""Cruce del índice de símbolos, el código Catala y las unidades normativas (línea INV19).

Qué mide
--------
`docs/SYMBOLS_INDEX.md` publica los *scopes* declarados; `src/` dice cuáles tienen cuerpo
(`scope X:` con reglas `definition`) y `sources/` fija los preceptos. Este script cruza las tres
cosas y **separa tres ejes que hasta ahora se leían juntos**:

| Eje | Qué afirma | De dónde sale | Qué **no** demuestra |
| :--- | :--- | :--- | :--- |
| `cita` | el módulo menciona el precepto y la cita se resuelve a una norma fijada | aristas `cita` del grafo de `lg_grafo.py` | que el scope implemente ese precepto |
| `implementacion` | el scope tiene cuerpo en el código (`scope X:` con reglas) | `src/…catala_en.md` | que el cuerpo sea correcto |
| `validacion` | hay fila de `docs/COVERAGE.md` que **nombra ese artículo** (el test se informa al lado, no se suma) | `docs/COVERAGE.md` y aristas `cubre` | que la AEAT lo haya validado |

Un vínculo con `cita` y sin `implementacion` es una promesa; con `implementacion` y sin `cita`, un
scope huérfano de norma; con los dos y sin `validacion`, código sin puerta. El resumen cuenta cada
eje por separado y **nunca** suma los tres en un «cubierto» que oculte cuál falta.

No se reimplementa nada de la línea LG19: el registro de fuentes, el índice de `src/` y la
resolución de citas son los de `normative_impact.py` y `lg_grafo.py`.

Contrato de eventos (común a la línea INV19)
--------------------------------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Cada evento:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_scopes"` |
| `boe_id` | identificador BOE de la fuente de la unidad, o `null` |
| `article` | identificador del precepto sin la norma (`art-24`, `da-61`), o `null` |
| `tax_year` | ejercicio de la fuente (`int`) o `null` |
| `source_commit` | commit fijado de la fuente en `sources/MANIFEST.json`, o `null` |
| `evidence` | cadenas `fichero:línea …` con el hecho que sostiene el evento |
| `review_required` | `true` si el vínculo lo sostiene una inferencia (sin cuerpo, sin fila de cobertura, cita con apartado que el texto no lleva) |
| `payload` | objeto libre; `payload.tipo` dice qué es el evento |

`payload.tipo` toma cinco valores:

| `tipo` | Cuándo |
| :--- | :--- |
| `vinculo` | un scope y una unidad normativa, con los tres ejes en `cita`, `implementacion` y `validacion` |
| `huerfano` | un scope o una unidad sin la pareja que AGENTS.md §1.5 exige (índice, `clerk.toml`, cuerpo, norma) |
| `ambiguo` | una atribución que no se puede sostener: cita sin resolver, misma clave en dos normas, índice o cobertura que se contradicen |
| `medicion` | una cifra del cruce, con el nombre de la métrica y su valor |
| `resumen` | el informe completo del cruce en `payload.metricas` |

Todos los eventos de `vinculo`/`huerfano`/`ambiguo` llevan `payload.source_id` (la fuente tal y como
se resolvió, instantánea incluida) y `payload.unit_path` (lista de apartados y letras; vacía si es el
artículo entero). `payload.norma` es la norma canónica (la del `snapshot_of` cuando la cita resolvió a
una instantánea) y es la que se usa para agrupar las métricas.

La historia de entrada se acepta por contrato y **no se lee**: esta etapa mide el corpus del
repositorio, no encadena cambios. Se cuentan los eventos recibidos para que el integrador pueda
comprobarlo (`payload.eventos_de_entrada`).

CLI (JSON por defecto)
----------------------
```bash
python3 scripts/lg_inv_scopes.py cruzar                  # todos los eventos del cruce
python3 scripts/lg_inv_scopes.py cruzar --summary        # el mismo cruce, en Markdown
python3 scripts/lg_inv_scopes.py medir                   # métricas por eje, en JSON
python3 scripts/lg_inv_scopes.py medir --summary         # las métricas, en Markdown
python3 scripts/lg_inv_scopes.py medir --fuente LIRPF_35_2006 --fuente RIRPF_439_2007
```

`--root` apunta a otro repositorio (los tests lo usan), `--cache` reutiliza `_target/lg_inv_scopes/`
y `--strict` sale `1` si hay algún huérfano o ambigüedad. Documentación de uso:
`docs/lg_inv_scopes.md`; tests: `tests/normative/test_lg_inv_scopes.py`.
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

SCHEMA = "quod.lg.inv_scopes/1"
EVENT_KIND = "inv_scopes"
ROOT = Path(__file__).resolve().parents[1]
INDEX_REL = Path("docs") / "SYMBOLS_INDEX.md"
COVERAGE_REL = Path("docs") / "COVERAGE.md"
CLERK_REL = Path("clerk.toml")
MANIFEST_REL = "sources/MANIFEST.json"
CACHE_DIRNAME = Path("_target") / "lg_inv_scopes"

#: Fuentes sobre las que se mide «unidad sin scope». Por defecto el IRPF: es el impuesto del que
#: `docs/COVERAGE.md` sí publica el artículo de cada fila.
FUENTES_POR_DEFECTO = ("LIRPF_35_2006",)

#: Estados de `docs/COVERAGE.md`, de menos a más acreditación. `no_computacional` dice que el
#: precepto no se modela y no es una validación pendiente.
ESTADOS = ("no_computacional", "pendiente", "en_curso", "contrastado", "auditado", "validado_aeat")
ESTADO_VALIDADO = ("contrastado", "auditado", "validado_aeat")

#: Estado de cuerpo de un scope, en el orden en que lo degrada.
CUERPO_IMPLEMENTADO = "implementado"
CUERPO_SIN_REGLAS = "cuerpo_sin_reglas"
CUERPO_AUSENTE = "declarado_sin_cuerpo"
CUERPO_SIN_DECLARACION = "cuerpo_sin_declaracion"

FENCE_RE = re.compile(r"^\s*```(?P<lang>[\w-]*)\s*$")
SCOPE_DEF_RE = re.compile(r"^[ \t]{0,2}scope\s+(?P<name>[A-Za-z_][\w]*)\s*:\s*$")
DECL_SCOPE_RE = re.compile(r"^\s*declaration\s+scope\s+(?P<name>[A-Za-z_][\w]*)\s*:")
DEFINITION_RE = re.compile(r"^[ \t]+definition\s+(?P<name>[A-Za-z_][\w]*)\b")
#: Campo declarado como sub-scope: `output edad scope Fiscal_types.CompletedAge`.
SUBSCOPE_RE = re.compile(r"^[ \t]+(?:(?:input|internal|output)\s+)?[A-Za-z_]\w*\s+scope\s+(?P<ref>[A-Za-z_]\w*\.\w+)\s*$")
INDEX_ROW_RE = re.compile(
    r"^\|\s*`(?P<name>[A-Za-z_][\w]*)`\s*\|\s*(?P<kind>scope|structure|enumeration)\s*"
    r"\|\s*`(?P<module>[A-Za-z_][\w]*)`\s*\|\s*`(?P<path>[^`]+)`\s*\|\s*$"
)
INDEX_TOTAL_RE = re.compile(r"^\|\s*(?P<label>Módulos|Scopes)\s*\|\s*(?P<total>\d+)\s*\|\s*$")
PATH_CELL_RE = re.compile(r"`(?P<path>src/[^`]+?\.catala_en\.md)`")
MODULE_CELL_RE = re.compile(r"^`(?P<module>[A-Za-z_][\w]*)`$")
ESTADO_CELL_RE = re.compile(r"^`(?P<estado>" + "|".join(ESTADOS) + r")`$")
RANGE_DASH_RE = re.compile(r"(?<![\d])(\d{1,3})\s*[–—-]\s*(\d{1,3})(?![\d])")
CLERK_MODULES_RE = re.compile(r"modules\s*=\s*\[(?P<body>[^\]]*)\]", re.DOTALL)
QUOTED_RE = re.compile(r'"(?P<value>[^"]+)"')
EVIDENCE_CITA_RE = re.compile(r"^(?P<path>[^:]+):(?P<line>\d+)\s+cita\s+«(?P<raw>.*?)»")

#: Motivos con los que una cita se queda sin norma. Los demás (`precepto_no_indexado`) dicen que la
#: norma elegida no trae ese artículo, que es otro problema y se cuenta aparte.
MOTIVOS_AMBIGUOS = frozenset({"fuente_ambigua", "sin_fuente", "evidencia_en_conflicto"})


# ------------------------------------------------------------------ estructuras


@dataclass(frozen=True)
class Unidad:
    """Un precepto de una fuente fijada: `(norma, art-24, ('1', 'a'))`."""

    norma: str
    clave: str
    unit_path: tuple[str, ...] = ()
    source_id: str | None = None
    boe_id: str | None = None
    tax_year: int | None = None
    commit: str | None = None
    instantanea: bool = False

    @property
    def clave_completa(self) -> str:
        """`LIRPF_35_2006#art-24.1.a`: la unidad con su apartado, para agrupar y para la evidencia."""
        sufijo = "".join(f".{segment}" for segment in self.unit_path)
        return f"{self.norma}#{self.clave}{sufijo}"


@dataclass
class ScopeCodigo:
    """Un `declaration scope` de `src/` con el estado de su cuerpo en el código real."""

    module: str
    path: str
    name: str
    declarado: bool
    cuerpo: str
    linea_declaracion: int | None = None
    linea_cuerpo: int | None = None
    reglas: list[tuple[int, str]] = field(default_factory=list)
    subscopes: tuple[str, ...] = ()

    @property
    def implementado(self) -> bool:
        return self.cuerpo == CUERPO_IMPLEMENTADO

    @property
    def cualificado(self) -> str:
        return f"{self.module}.{self.name}"


@dataclass
class Indice:
    """Lo que publica `docs/SYMBOLS_INDEX.md`, por si el índice y el código no dicen lo mismo."""

    presente: bool = False
    total_declarado: int | None = None
    modulos: dict[str, str] = field(default_factory=dict)  # módulo -> ruta
    scopes: dict[tuple[str, str], str] = field(default_factory=dict)  # (módulo, scope) -> ruta
    por_ruta: dict[str, str] = field(default_factory=dict)  # ruta -> módulo
    avisos: list[str] = field(default_factory=list)


@dataclass
class FilaCobertura:
    """Una fila de `docs/COVERAGE.md`: módulo, estados que declara y claves de artículo que cubre."""

    modulo: str | None
    path: str
    estados: tuple[str, ...]
    claves: tuple[str, ...]
    linea: int


@dataclass
class Cobertura:
    presente: bool = False
    filas: list[FilaCobertura] = field(default_factory=list)
    por_ruta: dict[str, list[str]] = field(default_factory=dict)  # ruta -> estados
    por_unidad: dict[tuple[str, str], list[str]] = field(default_factory=dict)  # (ruta, clave) -> estados
    avisos: list[str] = field(default_factory=list)


@dataclass
class Vinculo:
    """Un scope y una unidad normativa, con los tres ejes medidos por separado."""

    scope: ScopeCodigo
    unidad: Unidad
    modo: str
    confianza: str
    apariciones: int
    evidencia: list[str]
    apartado_estado: str
    review_required: bool
    tests: tuple[str, ...] = ()
    estado_unidad: tuple[str, ...] = ()
    estado_modulo: tuple[str, ...] = ()

    @property
    def implementado(self) -> bool:
        return self.scope.implementado

    @property
    def validado(self) -> bool:
        """Solo cuenta la fila de cobertura que nombra el artículo: la del módulo no la sustituye."""
        return any(estado in ESTADO_VALIDADO for estado in self.estado_unidad)

    @property
    def nivel(self) -> str:
        """Combinación de los tres ejes, sin sumarlos: `cita`, `cita_cuerpo`, `cita_cuerpo_validacion`…"""
        partes = ["cita"]
        if self.implementado:
            partes.append("cuerpo")
        if self.validado:
            partes.append("validacion")
        return "_".join(partes)


@dataclass
class Analisis:
    """Resultado de una pasada: vínculos, huérfanos, ambigüedades y métricas."""

    root: Path
    indice: Indice
    cobertura: Cobertura
    scopes: list[ScopeCodigo]
    vinculos: list[Vinculo]
    huerfanos: list[dict[str, Any]]
    ambiguos: list[dict[str, Any]]
    citas_de_modulo: list[dict[str, Any]]
    metricas: dict[str, Any]
    fuentes: tuple[str, ...]
    corpus: Any = None
    grafo: Any = None


# --------------------------------------------------------------------- lectura


def leer_indice(root: Path) -> Indice:
    """Lee `docs/SYMBOLS_INDEX.md` sin suponer que está en el formato de hoy.

    Se aceptan las filas del índice alfabético (`| \\`Scope\\` | scope | \\`Módulo\\` | \\`ruta\\` |`) y,
    si el fichero cambiara de forma, el índice queda `presente=False` con su aviso: el cruce sigue
    midiendo el código y las unidades, y la falta de índice se informa como huérfano, no se tapa.
    """
    indice = Indice()
    path = root / INDEX_REL
    if not path.is_file():
        indice.avisos.append(f"falta {INDEX_REL.as_posix()}")
        return indice
    indice.presente = True
    for numero, linea in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        total = INDEX_TOTAL_RE.match(linea.strip())
        if total and total.group("label") == "Scopes":
            indice.total_declarado = int(total.group("total"))
            continue
        fila = INDEX_ROW_RE.match(linea.strip())
        if not fila:
            continue
        modulo = fila.group("module")
        ruta = fila.group("path")
        indice.modulos.setdefault(modulo, ruta)
        indice.por_ruta.setdefault(ruta, modulo)
        if fila.group("kind") == "scope":
            indice.scopes[(modulo, fila.group("name"))] = ruta
        if indice.modulos[modulo] != ruta:
            indice.avisos.append(
                f"{INDEX_REL.as_posix()}:{numero} el módulo {modulo} aparece en dos rutas "
                f"({indice.modulos[modulo]} y {ruta})"
            )
    if indice.total_declarado is not None and indice.total_declarado != len(indice.scopes):
        indice.avisos.append(
            f"{INDEX_REL.as_posix()} declara {indice.total_declarado} scopes y sus filas traen "
            f"{len(indice.scopes)}"
        )
    return indice


def claves_de_articulo(texto: str) -> tuple[str, ...]:
    """Claves de precepto que nombra una etiqueta de cobertura (`Arts. 22–24` → `art-22`, `art-23`…).

    Los rangos con guion o raya se pasan a la forma `N a M` que entiende el analizador de citas de
    `normative_impact.py`; no se inventa ninguna clave que el analizador no produzca.
    """
    normalizado = RANGE_DASH_RE.sub(r"\1 a \2", texto)
    claves: list[str] = []
    for cita in ni.parse_citations(normalizado, 0):
        if cita.key and cita.key not in claves:
            claves.append(cita.key)
    return tuple(claves)


def leer_cobertura(root: Path) -> Cobertura:
    """Lee los estados de `docs/COVERAGE.md`: por módulo y, cuando la tabla trae el artículo, por unidad.

    Cada fila se reconoce por la ruta `src/…catala_en.md` que lleva en una celda; el estado es la celda
    con un estado del vocabulario y las claves de artículo salen de las celdas de la izquierda. Una
    tabla que no nombra artículos (las de esqueletos) da estado de módulo, no de unidad: es lo que hay,
    y decirlo es más honesto que suponer que la fila cubre cada artículo que el módulo cita.
    """
    cobertura = Cobertura()
    path = root / COVERAGE_REL
    if not path.is_file():
        cobertura.avisos.append(f"falta {COVERAGE_REL.as_posix()}")
        return cobertura
    cobertura.presente = True
    for numero, linea in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        texto = linea.strip()
        if not texto.startswith("|") or not texto.endswith("|"):
            continue
        celdas = [celda.strip() for celda in texto.strip("|").split("|")]
        rutas = [indice for indice, celda in enumerate(celdas) if PATH_CELL_RE.search(celda)]
        if not rutas:
            continue
        path_cell = rutas[0]
        ruta = PATH_CELL_RE.search(celdas[path_cell]).group("path")  # type: ignore[union-attr]
        estados = tuple(
            estado.group("estado")
            for celda in celdas
            if (estado := ESTADO_CELL_RE.match(celda))
        )
        modulo: str | None = None
        for celda in celdas[:path_cell][::-1]:
            encontrado = MODULE_CELL_RE.match(celda)
            if encontrado:
                modulo = encontrado.group("module")
                break
        claves: list[str] = []
        for celda in celdas[1:path_cell]:
            for clave in claves_de_articulo(celda):
                if clave not in claves:
                    claves.append(clave)
        if not estados:
            cobertura.avisos.append(
                f"{COVERAGE_REL.as_posix()}:{numero} la fila de {ruta} no declara estado conocido"
            )
        fila = FilaCobertura(
            modulo=modulo,
            path=ruta,
            estados=estados,
            claves=tuple(claves),
            linea=numero,
        )
        cobertura.filas.append(fila)
        lista_estados = cobertura.por_ruta.setdefault(ruta, [])
        for estado in estados:
            if estado not in lista_estados:
                lista_estados.append(estado)
        for clave in fila.claves:
            destino = cobertura.por_unidad.setdefault((ruta, clave), [])
            for estado in estados:
                if estado not in destino:
                    destino.append(estado)
    return cobertura


def leer_clerk(root: Path) -> set[str]:
    """Módulos registrados en los `modules = [...]` de `clerk.toml` (AGENTS.md §1.5)."""
    path = root / CLERK_REL
    if not path.is_file():
        return set()
    modulos: set[str] = set()
    for bloque in CLERK_MODULES_RE.finditer(path.read_text(encoding="utf-8")):
        modulos.update(QUOTED_RE.findall(bloque.group("body")))
    return modulos


def estados_ordenados(estados: Iterable[str]) -> tuple[str, ...]:
    """Estados en el orden de acreditación de `COVERAGE.md`: el más fuerte al final, siempre igual."""
    unicos = [estado for estado in ESTADOS if estado in set(estados)]
    return tuple(unicos)


def leer_codigo(corpus: Any) -> list[ScopeCodigo]:
    """Scopes reales de `src/` con el estado de su cuerpo.

    La declaración (`declaration scope`) sale del índice que `lg_grafo.py` ya construye sobre
    `normative_impact.py`; el cuerpo se lee aquí porque el índice de citas no guarda las definiciones:
    un `scope X:` con al menos una regla `definition` es implementación, sin él es esqueleto. La línea
    de la declaración se guarda para poder atribuir una cita sin resolver al scope que la contiene.
    """
    scopes: list[ScopeCodigo] = []
    for relpath, index in sorted(corpus.files.items()):
        if index.kind != "module":
            continue
        module = index.module or Path(relpath).stem
        bloques = _bloques_de(root=corpus.root, relpath=relpath)
        declarados = list(dict.fromkeys(index.scopes))
        for name in declarados:
            bloque = bloques.get(name) or {}
            linea_declaracion = bloque.get("declaracion")
            linea_cuerpo = bloque.get("cuerpo")
            reglas = list(bloque.get("reglas") or [])
            subscopes = tuple(bloque.get("subscopes") or ())
            if linea_cuerpo is None:
                estado = CUERPO_AUSENTE
            elif reglas:
                estado = CUERPO_IMPLEMENTADO
            else:
                estado = CUERPO_SIN_REGLAS
            scopes.append(
                ScopeCodigo(
                    module=module,
                    path=relpath,
                    name=name,
                    declarado=True,
                    cuerpo=estado,
                    linea_declaracion=linea_declaracion,
                    linea_cuerpo=linea_cuerpo,
                    reglas=reglas,
                    subscopes=subscopes,
                )
            )
        for name in sorted(set(bloques) - set(declarados)):
            bloque = bloques[name]
            reglas = list(bloque.get("reglas") or [])
            estado = CUERPO_IMPLEMENTADO if reglas else CUERPO_SIN_REGLAS
            scopes.append(
                ScopeCodigo(
                    module=module,
                    path=relpath,
                    name=name,
                    declarado=False,
                    cuerpo=CUERPO_SIN_DECLARACION,
                    linea_declaracion=bloque.get("declaracion"),
                    linea_cuerpo=bloque.get("cuerpo"),
                    reglas=reglas,
                    subscopes=tuple(bloque.get("subscopes") or ()),
                )
            )
    return scopes


def _bloques_de(*, root: Path, relpath: str) -> dict[str, dict[str, Any]]:
    """`scope` → {`declaracion`, `cuerpo`, `reglas`} de un módulo, leído de su texto.

    `declaracion` es la línea del `declaration scope` (va en `catala-metadata`), `cuerpo` la del
    `scope X:` del bloque ```catala, `reglas` las `definition` de ese cuerpo con su línea y `subscopes`
    las referencias `Modulo.Scope` que el scope compone.
    """
    path = root / relpath
    if not path.is_file():  # pragma: no cover - el índice acaba de leer el fichero
        return {}
    bloques: dict[str, dict[str, Any]] = {}
    dentro = False
    actual: str | None = None
    for numero, linea in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        valla = FENCE_RE.match(linea)
        if valla:
            dentro = not dentro
            if not dentro:
                actual = None
            continue
        declaracion = DECL_SCOPE_RE.match(linea)
        if declaracion:
            actual = declaracion.group("name")
            entrada = bloques.setdefault(actual, {"reglas": []})
            entrada.setdefault("declaracion", numero)
            continue
        subscope = SUBSCOPE_RE.match(linea)
        if subscope and actual is not None:
            entrada = bloques.setdefault(actual, {"reglas": []})
            entrada.setdefault("subscopes", []).append(subscope.group("ref"))
            continue
        if not dentro:
            continue
        definicion = SCOPE_DEF_RE.match(linea)
        if definicion:
            actual = definicion.group("name")
            entrada = bloques.setdefault(actual, {"reglas": []})
            entrada.setdefault("cuerpo", numero)
            continue
        regla = DEFINITION_RE.match(linea)
        if regla and actual is not None:
            bloques.setdefault(actual, {"reglas": []}).setdefault("reglas", []).append(
                (numero, regla.group("name"))
            )
    return bloques


# ------------------------------------------------------------------- unidades


def _norma_de(source: dict[str, Any]) -> tuple[str, str, bool]:
    """`(norma canónica, source_id, es_instantánea)` de una fuente del registro."""
    base = source.get("snapshot_of") or source.get("historical_of")
    if base:
        return base, source["id"], True
    return source["id"], source["id"], False


def catalogo_de_fuentes(corpus: Any) -> dict[str, dict[str, Any]]:
    """`norma canónica` → ficha con su `boe_id`, ejercicio, commit y preceptos, uniendo instantáneas.

    Las instantáneas (`use_for`, `pre2027/`) comparten los preceptos de la norma base: agrupar por la
    norma canónica evita contar dos veces el art. 24 de la LIRPF solo porque la cita se resolvió a la
    redacción vigente en 2026.
    """
    catalogo: dict[str, dict[str, Any]] = {}
    for source_id, source in sorted(corpus.sources.items()):
        norma, _, instantanea = _norma_de(source)
        ficha = catalogo.setdefault(
            norma,
            {
                "norma": norma,
                "boe_id": source.get("boe_id"),
                "tax_year": source.get("tax_year"),
                "commit": source.get("commit"),
                "local_path": source.get("local_path"),
                "instantaneas": [],
                "preceptos": {},
            },
        )
        if instantanea:
            ficha["instantaneas"].append(source_id)
        for precepto in source.get("preceptos", []):
            ficha["preceptos"].setdefault(precepto["key"], precepto)
    return catalogo


def unidad_de(cita: dict[str, Any], fuente: dict[str, Any], unit_path: Sequence[str]) -> Unidad:
    """Unidad canónica de una arista `cita`: norma base, precepto y camino de apartados."""
    source_id, clave, apartado = lg_grafo.clave_de_articulo(cita["from"])
    norma, resuelta, instantanea = _norma_de(fuente)
    camino = tuple(segment for segment in unit_path if segment)
    if not camino and apartado:
        camino = (apartado,)
    return Unidad(
        norma=norma,
        clave=clave,
        unit_path=camino,
        source_id=resuelta,
        boe_id=fuente.get("boe_id"),
        tax_year=fuente.get("tax_year"),
        commit=fuente.get("commit"),
        instantanea=instantanea,
    )


def camino_de_apartado(raw: str, linea: int, clave: str) -> tuple[str, ...]:
    """Apartados y letras que nombra la cita literal (`art. 24.1.a` → `('1', 'a')`).

    El grafo de LG19 agrega el `pin` en el primer segmento; la letra se recupera del texto de la cita
    con el mismo analizador, sin volver a resolverla. Si el texto no la sostiene, el camino se queda
    en lo que el grafo ya sabía.
    """
    for cita in ni.parse_citations(raw or "", linea):
        if cita.key == clave:
            return tuple(segment for segment in (cita.pin or "").strip(".").split(".") if segment)
    return ()


# ------------------------------------------------------------------- el cruce


def analizar(
    root: Path,
    *,
    fuentes: Sequence[str] = FUENTES_POR_DEFECTO,
    cache: bool = False,
    corpus: Any = None,
    grafo: Any = None,
) -> Analisis:
    """Cruza índice, código y unidades y devuelve vínculos, huérfanos, ambigüedades y métricas."""
    root = Path(root)
    if corpus is None:
        corpus = lg_grafo.load_corpus(root, cache=cache, cache_dir=root / CACHE_DIRNAME)
    if grafo is None:
        grafo = lg_grafo.construir_grafo(corpus)

    indice = leer_indice(root)
    cobertura = leer_cobertura(root)
    clerk = leer_clerk(root)
    catalogo = catalogo_de_fuentes(corpus)
    scopes = leer_codigo(corpus)
    por_cualificado = {scope.cualificado: scope for scope in scopes}

    tests_por_scope: dict[str, list[str]] = {}
    for arista in grafo.aristas:
        if arista["kind"] != "cubre" or not arista["to"].startswith("rule:"):
            continue
        ejercitado = ".".join(arista["to"][len("rule:"):].split(".")[:2])
        for evidencia in arista["evidencia"]:
            relpath = evidencia.split(":", 1)[0]
            lista = tests_por_scope.setdefault(ejercitado, [])
            if relpath not in lista:
                lista.append(relpath)

    vinculos: list[Vinculo] = []
    huerfanos: list[dict[str, Any]] = []
    ambiguos: list[dict[str, Any]] = []
    modulo_citas: dict[tuple[str, str], dict[str, Any]] = {}

    for arista in grafo.aristas:
        if arista["kind"] != "cita":
            continue
        destino = arista["to"]
        for evidencia in arista["evidencia"]:
            encontrada = EVIDENCE_CITA_RE.match(evidencia)
            if encontrada is None:
                continue
            relpath = encontrada.group("path")
            linea = int(encontrada.group("line"))
            raw = encontrada.group("raw")
            fuente = corpus.sources.get(lg_grafo.clave_de_articulo(arista["from"])[0]) or {}
            camino = camino_de_apartado(raw, linea, lg_grafo.clave_de_articulo(arista["from"])[1])
            unidad = unidad_de(arista, fuente, camino)
            if destino.startswith("module:"):
                clave = (relpath, unidad.clave_completa)
                entrada = modulo_citas.setdefault(
                    clave,
                    {
                        "archivo": relpath,
                        "unidad": unidad,
                        "lineas": [],
                        "citas": [],
                    },
                )
                entrada["lineas"].append(linea)
                entrada["citas"].append(raw[:120])
                continue
            if not destino.startswith("rule:"):
                continue
            partes = destino[len("rule:"):].split(".")
            cualificado = ".".join(partes[:2])
            campo = ".".join(partes[2:])
            scope = por_cualificado.get(cualificado)
            if scope is None:
                huerfanos.append(
                    {
                        "clase": "scope_desconocido",
                        "archivo": relpath,
                        "linea": linea,
                        "scope": cualificado,
                        "unidad": unidad,
                        "detalle": (
                            f"la cita del {unidad.clave} apunta a {cualificado}, que no está declarado "
                            "en ningún fichero de src/"
                        ),
                    }
                )
                continue
            vinculos.append(
                Vinculo(
                    scope=scope,
                    unidad=unidad,
                    modo=arista.get("modo", ""),
                    confianza=arista.get("confianza", ""),
                    apariciones=1,
                    evidencia=[f"{relpath}:{linea} cita «{raw[:120]}»" + (f" ({arista.get('modo')})" if arista.get("modo") else "")],
                    apartado_estado=arista.get("apartado_estado", lg_grafo.APARTADO_INDETERMINADO),
                    review_required=bool(arista.get("review_required")),
                    tests=tuple(tests_por_scope.get(cualificado, [])),
                    estado_unidad=estados_ordenados(cobertura.por_unidad.get((relpath, unidad.clave), [])),
                    estado_modulo=estados_ordenados(cobertura.por_ruta.get(relpath, [])),
                )
            )

    vinculos = _consolidar(vinculos)

    # --- huérfanos de índice y de registro
    declarados = {(scope.module, scope.name) for scope in scopes if scope.declarado}
    for scope in scopes:
        if indice.presente and (scope.module, scope.name) not in indice.scopes:
            huerfanos.append(
                {
                    "clase": "scope_fuera_del_indice",
                    "archivo": scope.path,
                    "linea": scope.linea_declaracion or scope.linea_cuerpo or 0,
                    "scope": scope.cualificado,
                    "detalle": (
                        f"{scope.cualificado} existe en el código y no en {INDEX_REL.as_posix()}; "
                        "regenerar con `python3 scripts/generate_symbol_index.py`"
                    ),
                }
            )
        if not scope.declarado:
            huerfanos.append(
                {
                    "clase": "cuerpo_sin_declaracion",
                    "archivo": scope.path,
                    "linea": scope.linea_declaracion or scope.linea_cuerpo or 0,
                    "scope": scope.cualificado,
                    "detalle": (
                        f"{scope.cualificado} tiene cuerpo y ninguna `declaration scope`: no está en el "
                        "índice ni en la cabecera del módulo"
                    ),
                }
            )
        if scope.module not in clerk:
            huerfanos.append(
                {
                    "clase": "modulo_sin_registro",
                    "archivo": scope.path,
                    "linea": 0,
                    "scope": scope.cualificado,
                    "detalle": f"el módulo {scope.module} no está en los `modules` de {CLERK_REL.as_posix()}",
                }
            )
    for (modulo, nombre), ruta in sorted(indice.scopes.items()):
        if (modulo, nombre) not in declarados:
            huerfanos.append(
                {
                    "clase": "scope_fantasma_en_el_indice",
                    "archivo": INDEX_REL.as_posix(),
                    "linea": 0,
                    "scope": f"{modulo}.{nombre}",
                    "detalle": (
                        f"{INDEX_REL.as_posix()} publica {modulo}.{nombre} en {ruta} y el código no lo "
                        "declara"
                    ),
                }
            )

    # --- huérfanos de cuerpo y de norma
    con_unidad = {vinculo.scope.cualificado for vinculo in vinculos}
    heredadas = heredar_unidades(scopes, vinculos)
    for scope in scopes:
        if scope.cuerpo == CUERPO_AUSENTE and scope.declarado:
            huerfanos.append(
                {
                    "clase": "scope_sin_cuerpo",
                    "archivo": scope.path,
                    "linea": 0,
                    "scope": scope.cualificado,
                    "detalle": f"{scope.cualificado} está declarado y no tiene bloque `scope` con reglas",
                }
            )
        elif scope.cuerpo == CUERPO_SIN_REGLAS:
            huerfanos.append(
                {
                    "clase": "scope_sin_reglas",
                    "archivo": scope.path,
                    "linea": scope.linea_declaracion or scope.linea_cuerpo or 0,
                    "scope": scope.cualificado,
                    "detalle": f"{scope.cualificado} abre bloque `scope` y no define ninguna regla",
                }
            )
        if scope.cualificado in con_unidad:
            continue
        if heredadas.get(scope.cualificado):
            continue
        huerfanos.append(
            {
                "clase": "scope_sin_unidad",
                "archivo": scope.path,
                "linea": scope.linea_declaracion or scope.linea_cuerpo or 0,
                "scope": scope.cualificado,
                "detalle": (
                    f"{scope.cualificado} no tiene ninguna cita resuelta a un precepto fijado ni la "
                    "hereda de los sub-scopes que compone; un scope sin norma no se puede auditar"
                ),
            }
        )

    # --- ambigüedades: citas sin resolver, misma clave en dos normas, cobertura que se contradice
    for entrada in grafo.no_resueltos:
        if entrada["motivo"] not in MOTIVOS_AMBIGUOS:
            continue
        fichero = corpus.files.get(entrada["origen"])
        if fichero is None or fichero.kind != "module":
            # Una cita sin resolver en un test o en un ADR no es un scope: se cuenta en `lg_grafo`.
            continue
        scope = _scope_en_linea(scopes, entrada["origen"], entrada["linea"])
        ambiguos.append(
            {
                "clase": "cita_sin_resolver",
                "archivo": entrada["origen"],
                "linea": entrada["linea"],
                "scope": scope.cualificado if scope else None,
                "unidad": None,
                "detalle": (
                    f"«{entrada['cita'][:120]}» ({entrada.get('key') or 'sin clave'}): {entrada['motivo']}"
                    + (f" — {entrada['detalle']}" if entrada.get("detalle") else "")
                ),
            }
        )
    for clave, entradas in _por_unidad_y_scope(vinculos).items():
        normas = {vinculo.unidad.norma for vinculo in entradas}
        if len(normas) > 1:
            primero = entradas[0]
            ambiguos.append(
                {
                    "clase": "misma_clave_en_dos_normas",
                    "archivo": primero.scope.path,
                    "linea": 0,
                    "scope": primero.scope.cualificado,
                    "unidad": primero.unidad,
                    "detalle": (
                        f"{primero.scope.cualificado} cita {primero.unidad.clave} y la atribución cae en "
                        f"{', '.join(sorted(normas))}"
                    ),
                }
            )
    for (ruta, clave), estados in sorted(cobertura.por_unidad.items()):
        validos = [estado for estado in estados if estado != "no_computacional"]
        if len(set(validos)) > 1:
            ambiguos.append(
                {
                    "clase": "cobertura_divergente",
                    "archivo": COVERAGE_REL.as_posix(),
                    "linea": 0,
                    "scope": None,
                    "unidad": None,
                    "detalle": (
                        f"{ruta} {clave} aparece con estados {', '.join(validos)}: la cifra de validación "
                        "no es unívoca"
                    ),
                }
            )

    # --- unidades de las fuentes medidas que ningún scope reclama
    sin_scope: list[dict[str, Any]] = []
    for norma in fuentes:
        ficha = catalogo.get(norma)
        if ficha is None:
            continue
        reclamadas = {
            vinculo.unidad.clave
            for vinculo in vinculos
            if vinculo.unidad.norma == norma
        }
        reclamadas.update(
            unidad.clave
            for (_, _), entrada in modulo_citas.items()
            for unidad in [entrada["unidad"]]
            if unidad.norma == norma
        )
        for clave, precepto in sorted(ficha["preceptos"].items()):
            if clave in reclamadas:
                continue
            sin_scope.append(
                {
                    "clase": "unidad_sin_scope",
                    "archivo": ficha["local_path"],
                    "linea": precepto.get("line", 0),
                    "scope": None,
                    "unidad": Unidad(
                        norma=norma,
                        clave=clave,
                        source_id=ficha["instantaneas"][0] if ficha["instantaneas"] else norma,
                        boe_id=ficha["boe_id"],
                        tax_year=ficha["tax_year"],
                        commit=ficha["commit"],
                    ),
                    "detalle": (
                        f"{norma}#{clave} ({precepto.get('label', '')}) está fijado en sources/ y ningún "
                        "scope de src/ lo cita"
                    ),
                }
            )
    huerfanos.extend(sin_scope)

    metricas = _medir(
        heredadas=heredadas,
        indice=indice,
        cobertura=cobertura,
        scopes=scopes,
        vinculos=vinculos,
        huerfanos=huerfanos,
        ambiguos=ambiguos,
        modulo_citas=modulo_citas,
        catalogo=catalogo,
        fuentes=tuple(fuentes),
        clerk=clerk,
        corpus=corpus,
        grafo=grafo,
    )
    return Analisis(
        root=root,
        indice=indice,
        cobertura=cobertura,
        scopes=scopes,
        vinculos=vinculos,
        huerfanos=huerfanos,
        ambiguos=ambiguos,
        citas_de_modulo=sorted(
            (
                {
                    "archivo": entrada["archivo"],
                    "unidad": entrada["unidad"],
                    "lineas": sorted(set(entrada["lineas"])),
                    "citas": entrada["citas"],
                }
                for entrada in modulo_citas.values()
            ),
            key=lambda item: (item["archivo"], item["unidad"].clave_completa),
        ),
        metricas=metricas,
        fuentes=tuple(fuentes),
        corpus=corpus,
        grafo=grafo,
    )


def heredar_unidades(
    scopes: Sequence[ScopeCodigo], vinculos: Sequence[Vinculo]
) -> dict[str, tuple[str, ...]]:
    """Unidades que un scope compone, tomadas de los sub-scopes que declara.

    Un scope agregador (`Total` con `input … scope Base.Base`) no cita preceptos propios: su norma es
    la de sus partes. La herencia es transitiva y corta los ciclos con un conjunto de visitados, así
    que un scope que se compone con otro no cuelga el cruce. Se informa **aparte** de las citas
    propias: heredar no es citar, y un vínculo heredado no se emite como si lo fuera.
    """
    propios: dict[str, set[str]] = {}
    for vinculo in vinculos:
        propios.setdefault(vinculo.scope.cualificado, set()).add(vinculo.unidad.clave_completa)
    refs = {scope.cualificado: scope.subscopes for scope in scopes}
    memo: dict[str, tuple[str, ...]] = {}

    def unidades(cualificado: str, en_curso: frozenset[str]) -> set[str]:
        if cualificado in memo:
            return set(memo[cualificado])
        if cualificado in en_curso:
            # Ciclo: se corta aquí y no se memoriza, porque el resultado no es el punto fijo.
            return set()
        encontradas = set(propios.get(cualificado, set()))
        for ref in refs.get(cualificado, ()):
            encontradas |= unidades(ref, en_curso | {cualificado})
        if not en_curso:
            memo[cualificado] = tuple(sorted(encontradas))
        return encontradas

    heredadas: dict[str, tuple[str, ...]] = {}
    for scope in scopes:
        propias = propios.get(scope.cualificado, set())
        total = unidades(scope.cualificado, frozenset())
        resto = tuple(sorted(total - propias))
        if resto:
            heredadas[scope.cualificado] = resto
    return heredadas


def _consolidar(vinculos: Sequence[Vinculo]) -> list[Vinculo]:
    """Une las apariciones de la misma pareja scope-unidad: una fila por vínculo, con su cuenta."""
    unidos: dict[tuple[str, str], Vinculo] = {}
    for vinculo in vinculos:
        clave = (vinculo.scope.cualificado, vinculo.unidad.clave_completa)
        existente = unidos.get(clave)
        if existente is None:
            unidos[clave] = vinculo
            continue
        existente.apariciones += vinculo.apariciones
        for evidencia in vinculo.evidencia:
            if evidencia not in existente.evidencia:
                existente.evidencia.append(evidencia)
        existente.review_required = existente.review_required or vinculo.review_required
        if not existente.tests and vinculo.tests:
            existente.tests = vinculo.tests
        if not existente.estado_unidad and vinculo.estado_unidad:
            existente.estado_unidad = vinculo.estado_unidad
        if not existente.estado_modulo and vinculo.estado_modulo:
            existente.estado_modulo = vinculo.estado_modulo
    return sorted(
        unidos.values(),
        key=lambda item: (item.scope.module, item.scope.name, item.unidad.norma, item.unidad.clave, item.unidad.unit_path),
    )


def _por_unidad_y_scope(vinculos: Sequence[Vinculo]) -> dict[tuple[str, str], list[Vinculo]]:
    """Agrupa por (scope, precepto) **sin** el apartado: el desacuerdo de norma es del precepto."""
    grupos: dict[tuple[str, str], list[Vinculo]] = {}
    for vinculo in vinculos:
        grupos.setdefault((vinculo.scope.cualificado, vinculo.unidad.clave), []).append(vinculo)
    return grupos


def _scope_en_linea(scopes: Sequence[ScopeCodigo], relpath: str, linea: int) -> ScopeCodigo | None:
    """Scope que contiene esa línea: el último `declaration scope`/`scope` anterior del fichero.

    La cita de una cabecera o de un comentario va dentro de un scope, así que se toma la declaración
    más cercana por encima; una cita anterior a toda declaración no se atribuye a ninguno.
    """
    mejor: ScopeCodigo | None = None
    for scope in scopes:
        if scope.path != relpath:
            continue
        inicio = scope.linea_declaracion or scope.linea_cuerpo
        if inicio is None or inicio > linea:
            continue
        previo = (mejor.linea_declaracion or mejor.linea_cuerpo) if mejor else 0
        if mejor is None or inicio > (previo or 0):
            mejor = scope
    return mejor


# ------------------------------------------------------------------- medición


def _medir(
    *,
    heredadas: dict[str, tuple[str, ...]],
    indice: Indice,
    cobertura: Cobertura,
    scopes: Sequence[ScopeCodigo],
    vinculos: Sequence[Vinculo],
    huerfanos: Sequence[dict[str, Any]],
    ambiguos: Sequence[dict[str, Any]],
    modulo_citas: dict[tuple[str, str], dict[str, Any]],
    catalogo: dict[str, dict[str, Any]],
    fuentes: Sequence[str],
    clerk: set[str],
    corpus: Any,
    grafo: Any,
) -> dict[str, Any]:
    """Métricas del cruce, con los ejes separados y el desglose de IRPF aparte."""
    declarados = [scope for scope in scopes if scope.declarado]
    por_cuerpo = _contar(scope.cuerpo for scope in scopes)
    con_unidad = {vinculo.scope.cualificado for vinculo in vinculos}
    con_test = {vinculo.scope.cualificado for vinculo in vinculos if vinculo.tests}
    niveles = _contar(vinculo.nivel for vinculo in vinculos)
    clases_huerfano = _contar(entrada["clase"] for entrada in huerfanos)
    clases_ambiguo = _contar(entrada["clase"] for entrada in ambiguos)
    modos = _contar(vinculo.modo for vinculo in vinculos)

    irpf: dict[str, Any] = {}
    for norma in fuentes:
        ficha = catalogo.get(norma)
        if ficha is None:
            irpf[norma] = {"norma": norma, "ausente": True}
            continue
        deltas = [vinculo for vinculo in vinculos if vinculo.unidad.norma == norma]
        scopes_irpf = {vinculo.scope.cualificado for vinculo in deltas}
        modulos_irpf = sorted({vinculo.scope.module for vinculo in deltas})
        scopes_de_modulos = [scope for scope in declarados if scope.module in set(modulos_irpf)]
        reclamadas = {vinculo.unidad.clave for vinculo in deltas}
        reclamadas.update(
            entrada["unidad"].clave
            for entrada in modulo_citas.values()
            if entrada["unidad"].norma == norma
        )
        irpf[norma] = {
            "norma": norma,
            "boe_id": ficha["boe_id"],
            "tax_year": ficha["tax_year"],
            "commit": ficha["commit"],
            "instantaneas": sorted(ficha["instantaneas"]),
            "preceptos": len(ficha["preceptos"]),
            "preceptos_con_scope": len(reclamadas & set(ficha["preceptos"])),
            "preceptos_sin_scope": len(set(ficha["preceptos"]) - reclamadas),
            "modulos": len(modulos_irpf),
            "scopes_de_esos_modulos": len(scopes_de_modulos),
            "scopes_con_unidad": len(scopes_irpf),
            "scopes_con_cuerpo": len(
                {scope.cualificado for scope in scopes_de_modulos if scope.cuerpo == CUERPO_IMPLEMENTADO}
            ),
            "vinculos": len(deltas),
            "vinculos_con_cuerpo": sum(1 for vinculo in deltas if vinculo.implementado),
            "vinculos_validados": sum(1 for vinculo in deltas if vinculo.validado),
            "vinculos_con_test": sum(1 for vinculo in deltas if vinculo.tests),
            "niveles": _contar(vinculo.nivel for vinculo in deltas),
        }

    return {
        "schema": SCHEMA,
        "indice": {
            "presente": indice.presente,
            "total_declarado": indice.total_declarado,
            "scopes": len(indice.scopes),
            "modulos": len(indice.modulos),
            "avisos": list(indice.avisos),
        },
        "codigo": {
            "scopes_declarados": len(declarados),
            "scopes_totales": len(scopes),
            "modulos": len({scope.module for scope in scopes}),
            "por_cuerpo": por_cuerpo,
            "con_unidad": len(con_unidad & {scope.cualificado for scope in declarados}),
            "con_unidad_heredada": len(set(heredadas) - con_unidad),
            "sin_unidad": len(
                {
                    scope.cualificado
                    for scope in declarados
                    if scope.cualificado not in con_unidad and scope.cualificado not in heredadas
                }
            ),
            "con_test": len(con_test & {scope.cualificado for scope in declarados}),
            "registrados_en_clerk": len({scope.module for scope in scopes if scope.module in clerk}),
            "sin_registro": len({scope.module for scope in scopes if scope.module not in clerk}),
        },
        "unidades": {
            "fuentes_fijadas": len(corpus.sources),
            "normas": len(catalogo),
            "preceptos": sum(len(ficha["preceptos"]) for ficha in catalogo.values()),
            "medidas": list(fuentes),
        },
        "vinculos": {
            "total": len(vinculos),
            "apariciones": sum(vinculo.apariciones for vinculo in vinculos),
            "por_nivel": niveles,
            "por_modo": modos,
            "con_revision": sum(1 for vinculo in vinculos if vinculo.review_required),
            "sin_cuerpo": sum(1 for vinculo in vinculos if not vinculo.implementado),
            "sin_validacion": sum(1 for vinculo in vinculos if not vinculo.validado),
            "sin_test": sum(1 for vinculo in vinculos if not vinculo.tests),
            "citas_de_modulo": len(modulo_citas),
        },
        "cobertura": {
            "presente": cobertura.presente,
            "filas": len(cobertura.filas),
            "modulos": len(cobertura.por_ruta),
            "unidades": len(cobertura.por_unidad),
            "modulos_sin_fila": len(
                {
                    scope.path
                    for scope in scopes
                    if scope.path not in cobertura.por_ruta
                }
            ),
            "avisos": list(cobertura.avisos),
        },
        "huerfanos": {"total": len(huerfanos), "por_clase": clases_huerfano},
        "ambiguos": {"total": len(ambiguos), "por_clase": clases_ambiguo},
        "irpf": irpf,
        "grafo": {
            "aristas": len(grafo.aristas),
            "no_resueltos": len(grafo.no_resueltos),
        },
    }


def _contar(items: Iterable[str]) -> dict[str, int]:
    cuenta: dict[str, int] = {}
    for item in items:
        if not item:
            item = "sin_dato"
        cuenta[item] = cuenta.get(item, 0) + 1
    return dict(sorted(cuenta.items()))


# --------------------------------------------------------------------- eventos


def _evento(
    *,
    kind: str = EVENT_KIND,
    boe_id: str | None = None,
    article: str | None = None,
    tax_year: int | None = None,
    source_commit: str | None = None,
    evidence: Sequence[str] = (),
    review_required: bool = False,
    payload: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Evento del contrato: los ocho campos, con `null` donde falta el dato (nunca `""` ni `0`)."""
    return {
        "kind": kind,
        "boe_id": boe_id,
        "article": article,
        "tax_year": tax_year,
        "source_commit": source_commit,
        "evidence": [item for item in evidence if item],
        "review_required": bool(review_required),
        "payload": dict(payload or {}),
    }


def _evidencia_de_unidad(unidad: Unidad) -> list[str]:
    """Evidencia de la unidad: el precepto fijado en `sources/`, con su commit cuando lo hay."""
    fuente = unidad.source_id or unidad.norma
    evidencia = [f"{fuente}#{unidad.clave} fijado en sources/"]
    if unidad.commit:
        evidencia.append(f"commit:{unidad.commit}")
    if unidad.instantanea and unidad.norma != unidad.source_id:
        evidencia.append(f"instantánea de {unidad.norma} (`snapshot_of`)")
    return evidencia


def eventos_de_vinculos(analisis: Analisis) -> list[dict[str, Any]]:
    """Un evento por pareja scope↔unidad, con los tres ejes separados en `payload`."""
    eventos: list[dict[str, Any]] = []
    for vinculo in analisis.vinculos:
        eventos.append(
            _evento(
                boe_id=vinculo.unidad.boe_id,
                article=vinculo.unidad.clave,
                tax_year=vinculo.unidad.tax_year,
                source_commit=vinculo.unidad.commit,
                evidence=[*vinculo.evidencia, *_evidencia_de_unidad(vinculo.unidad)],
                review_required=vinculo.review_required or not vinculo.implementado or not vinculo.validado,
                payload={
                    "tipo": "vinculo",
                    "source_id": vinculo.unidad.source_id,
                    "norma": vinculo.unidad.norma,
                    "unit_path": list(vinculo.unidad.unit_path),
                    "unidad": vinculo.unidad.clave_completa,
                    "scope": vinculo.scope.cualificado,
                    "module": vinculo.scope.module,
                    "file": vinculo.scope.path,
                    "nivel": vinculo.nivel,
                    "cita": {
                        "modo": vinculo.modo,
                        "confianza": vinculo.confianza,
                        "apariciones": vinculo.apariciones,
                        "apartado_estado": vinculo.apartado_estado,
                    },
                    "implementacion": {
                        "cuerpo": vinculo.scope.cuerpo,
                        "reglas": len(vinculo.scope.reglas),
                        "linea": vinculo.scope.linea_declaracion or vinculo.scope.linea_cuerpo,
                    },
                    "validacion": {
                        "estado_unidad": list(vinculo.estado_unidad),
                        "estado_modulo": list(vinculo.estado_modulo),
                        "tests": list(vinculo.tests),
                    },
                },
            )
        )
    return eventos


def eventos_de_huerfanos(analisis: Analisis) -> list[dict[str, Any]]:
    """Un evento por huérfano: scope sin norma, sin cuerpo, fuera del índice, unidad sin scope."""
    eventos: list[dict[str, Any]] = []
    for entrada in analisis.huerfanos:
        unidad: Unidad | None = entrada.get("unidad")
        evidencia = [
            f"{entrada['archivo']}:{entrada['linea']} {entrada['detalle']}" if entrada["linea"] else f"{entrada['archivo']} {entrada['detalle']}"
        ]
        if unidad is not None:
            evidencia.extend(_evidencia_de_unidad(unidad))
        eventos.append(
            _evento(
                boe_id=unidad.boe_id if unidad else None,
                article=unidad.clave if unidad else None,
                tax_year=unidad.tax_year if unidad else None,
                source_commit=unidad.commit if unidad else None,
                evidence=evidencia,
                review_required=True,
                payload={
                    "tipo": "huerfano",
                    "source_id": unidad.source_id if unidad else None,
                    "unit_path": list(unidad.unit_path) if unidad else [],
                    "clase": entrada["clase"],
                    "scope": entrada.get("scope"),
                    "file": entrada["archivo"],
                    "linea": entrada["linea"],
                    "unidad": unidad.clave_completa if unidad else None,
                    "detalle": entrada["detalle"],
                },
            )
        )
    return eventos


def eventos_de_ambiguos(analisis: Analisis) -> list[dict[str, Any]]:
    """Un evento por ambigüedad: la atribución que no se sostiene, con su motivo."""
    eventos: list[dict[str, Any]] = []
    for entrada in analisis.ambiguos:
        unidad: Unidad | None = entrada.get("unidad")
        evidencia = [f"{entrada['archivo']}:{entrada['linea']} {entrada['detalle']}" if entrada["linea"] else f"{entrada['archivo']} {entrada['detalle']}"]
        if unidad is not None:
            evidencia.extend(_evidencia_de_unidad(unidad))
        eventos.append(
            _evento(
                boe_id=unidad.boe_id if unidad else None,
                article=unidad.clave if unidad else None,
                tax_year=unidad.tax_year if unidad else None,
                source_commit=unidad.commit if unidad else None,
                evidence=evidencia,
                review_required=True,
                payload={
                    "tipo": "ambiguo",
                    "source_id": unidad.source_id if unidad else None,
                    "unit_path": list(unidad.unit_path) if unidad else [],
                    "clase": entrada["clase"],
                    "scope": entrada.get("scope"),
                    "file": entrada["archivo"],
                    "linea": entrada["linea"],
                    "unidad": unidad.clave_completa if unidad else None,
                    "detalle": entrada["detalle"],
                },
            )
        )
    return eventos


def eventos_de_medicion(analisis: Analisis) -> list[dict[str, Any]]:
    """Una cifra por evento, para que el integrador pueda cruzar números sin abrir el resumen."""
    eventos: list[dict[str, Any]] = []
    fuentes_medicion = [
        INDEX_REL.as_posix(),
        COVERAGE_REL.as_posix(),
        CLERK_REL.as_posix(),
        MANIFEST_REL,
    ]
    for seccion, valores in analisis.metricas.items():
        if not isinstance(valores, dict):
            continue
        if seccion == "irpf":
            for norma, ficha in valores.items():
                for nombre, valor in ficha.items():
                    if isinstance(valor, (int, float, bool)) or valor is None:
                        eventos.append(
                            _evento(
                                evidence=fuentes_medicion,
                                payload={
                                    "tipo": "medicion",
                                    "seccion": "irpf",
                                    "norma": norma,
                                    "metrica": nombre,
                                    "valor": valor,
                                    "source_id": norma,
                                    "unit_path": [],
                                },
                            )
                        )
            continue
        for nombre, valor in valores.items():
            if isinstance(valor, dict):
                for subnombre, subvalor in valor.items():
                    if isinstance(subvalor, (int, float, bool)) or subvalor is None:
                        eventos.append(
                            _evento(
                                evidence=fuentes_medicion,
                                payload={
                                    "tipo": "medicion",
                                    "seccion": seccion,
                                    "metrica": f"{nombre}.{subnombre}",
                                    "valor": subvalor,
                                    "source_id": None,
                                    "unit_path": [],
                                },
                            )
                        )
                continue
            if isinstance(valor, (int, float, bool)) or valor is None:
                eventos.append(
                    _evento(
                        evidence=fuentes_medicion,
                        payload={
                            "tipo": "medicion",
                            "seccion": seccion,
                            "metrica": nombre,
                            "valor": valor,
                            "source_id": None,
                            "unit_path": [],
                        },
                    )
                )
    return eventos


def evento_resumen(analisis: Analisis, *, eventos_de_entrada: int) -> dict[str, Any]:
    """El informe del cruce en un evento: cifras por eje, huérfanos y ambigüedades."""
    return _evento(
        evidence=[
            INDEX_REL.as_posix(),
            COVERAGE_REL.as_posix(),
            CLERK_REL.as_posix(),
            MANIFEST_REL,
        ],
        review_required=bool(analisis.huerfanos or analisis.ambiguos),
        payload={
            "tipo": "resumen",
            "source_id": list(analisis.fuentes)[0] if analisis.fuentes else None,
            "unit_path": [],
            "schema": SCHEMA,
            "metricas": analisis.metricas,
            "eventos_de_entrada": eventos_de_entrada,
        },
    )


def run(root: Path, events: list[dict] | None = None, *, fuentes: Sequence[str] = FUENTES_POR_DEFECTO,
        cache: bool = False, corpus: Any = None, grafo: Any = None) -> list[dict]:
    """Eventos del cruce. No lee la historia de entrada: mide el corpus (ver el docstring del módulo)."""
    analisis = analizar(root, fuentes=fuentes, cache=cache, corpus=corpus, grafo=grafo)
    entrada = list(events or [])
    salida = eventos_de_vinculos(analisis)
    salida.extend(eventos_de_huerfanos(analisis))
    salida.extend(eventos_de_ambiguos(analisis))
    salida.extend(eventos_de_medicion(analisis))
    salida.append(evento_resumen(analisis, eventos_de_entrada=len(entrada)))
    return salida


# ----------------------------------------------------------------- texto/CLI


def _tabla(cabeceras: Sequence[str], filas: Sequence[Sequence[Any]]) -> list[str]:
    lineas = ["| " + " | ".join(cabeceras) + " |", "| " + " | ".join(":---" for _ in cabeceras) + " |"]
    for fila in filas:
        lineas.append("| " + " | ".join(str(celda) for celda in fila) + " |")
    return lineas


def formato_resumen_texto(analisis: Analisis, *, max_ejemplos: int = 8) -> str:
    """Markdown del cruce: totales por eje, huérfanos, ambigüedades y métricas de IRPF."""
    metricas = analisis.metricas
    lineas = [
        "# Cruce de scopes y unidades normativas (INV19)",
        "",
        "Tres ejes separados: **cita** (el módulo menciona el precepto), **implementación** (el scope",
        "tiene cuerpo en el código) y **validación** (fila de `docs/COVERAGE.md` para ese artículo y",
        "test que lo ejercita). Ninguno se suma a los otros.",
        "",
        "## Scopes",
        "",
    ]
    codigo = metricas["codigo"]
    lineas.extend(
        _tabla(
            ("Magnitud", "Total"),
            [
                ("Scopes declarados en el código", codigo["scopes_declarados"]),
                ("Scopes en `docs/SYMBOLS_INDEX.md`", metricas["indice"]["scopes"]),
                ("Con cuerpo (`scope` con reglas)", codigo["por_cuerpo"].get(CUERPO_IMPLEMENTADO, 0)),
                ("Declarados sin cuerpo", codigo["por_cuerpo"].get(CUERPO_AUSENTE, 0)),
                ("Con cita resuelta a una unidad", codigo["con_unidad"]),
                ("Sin cita propia, con unidad heredada de sus sub-scopes", codigo["con_unidad_heredada"]),
                ("Sin ninguna unidad (ni propia ni heredada)", codigo["sin_unidad"]),
                ("Con test que los ejercita", codigo["con_test"]),
                ("Módulos sin registrar en `clerk.toml`", codigo["sin_registro"]),
            ],
        )
    )
    lineas.extend(["", "## Vínculos scope ↔ unidad", ""])
    vinculos = metricas["vinculos"]
    lineas.extend(
        _tabla(
            ("Nivel", "Vínculos"),
            [
                ("Total", vinculos["total"]),
                *[
                    (nivel, cuenta)
                    for nivel, cuenta in vinculos["por_nivel"].items()
                ],
                ("Con cita, sin cuerpo", vinculos["sin_cuerpo"]),
                ("Con cita, sin validación", vinculos["sin_validacion"]),
                ("Sin test", vinculos["sin_test"]),
                ("Con revisión pedida", vinculos["con_revision"]),
            ],
        )
    )
    lineas.extend(["", "## Huérfanos y ambigüedades", ""])
    lineas.extend(
        _tabla(
            ("Clase", "Eventos"),
            [
                *[(f"huérfano: `{clase}`", cuenta) for clase, cuenta in metricas["huerfanos"]["por_clase"].items()],
                *[(f"ambiguo: `{clase}`", cuenta) for clase, cuenta in metricas["ambiguos"]["por_clase"].items()],
            ],
        )
    )
    for clase, ejemplos in (
        ("Huérfanos", analisis.huerfanos),
        ("Ambigüedades", analisis.ambiguos),
    ):
        if not ejemplos:
            continue
        lineas.extend(["", f"### {clase} (muestra de {min(max_ejemplos, len(ejemplos))} de {len(ejemplos)})", ""])
        for entrada in ejemplos[:max_ejemplos]:
            lugar = f"{entrada['archivo']}:{entrada['linea']}" if entrada["linea"] else entrada["archivo"]
            lineas.append(f"- `{entrada['clase']}` — {lugar}: {entrada['detalle']}")
    lineas.extend(["", "## Métricas IRPF", ""])
    filas_irpf: list[tuple[Any, ...]] = []
    for norma, ficha in metricas["irpf"].items():
        if ficha.get("ausente"):
            filas_irpf.append((norma, "ausente en `sources/`", "—", "—", "—", "—", "—"))
            continue
        filas_irpf.append(
            (
                f"`{norma}` ({ficha['boe_id']}, {ficha['tax_year']})",
                ficha["preceptos"],
                ficha["preceptos_con_scope"],
                ficha["preceptos_sin_scope"],
                ficha["scopes_con_unidad"],
                ficha["vinculos_con_cuerpo"],
                ficha["vinculos_validados"],
            )
        )
    lineas.extend(
        _tabla(
            ("Norma", "Preceptos", "Con scope", "Sin scope", "Scopes con unidad", "Vínculos con cuerpo", "Vínculos validados"),
            filas_irpf,
        )
    )
    lineas.extend(
        [
            "",
            "«Vínculos validados» solo cuenta la fila de cobertura que **nombra** el artículo: la fila del",
            "módulo no se extrapola a sus artículos.",
            "",
        ]
    )
    return "\n".join(lineas)


def _fuentes_solicitadas(valores: Sequence[str] | None) -> tuple[str, ...]:
    if not valores:
        return FUENTES_POR_DEFECTO
    return tuple(dict.fromkeys(valores))


def cmd_cruzar(args: argparse.Namespace) -> int:
    analisis = analizar(args.root, fuentes=_fuentes_solicitadas(args.fuente), cache=args.cache)
    if args.summary:
        print(formato_resumen_texto(analisis))
    else:
        eventos = run(
            args.root,
            [],
            fuentes=_fuentes_solicitadas(args.fuente),
            cache=args.cache,
            corpus=analisis.corpus,
            grafo=analisis.grafo,
        )
        recortados = eventos[: args.max_events] if args.max_events > 0 else eventos
        documento = {
            "schema": SCHEMA,
            "eventos": recortados,
            "eventos_incluidos": len(recortados),
            "eventos_totales": len(eventos),
            "eventos_truncados": len(recortados) < len(eventos),
        }
        print(json.dumps(documento, ensure_ascii=False, indent=2))
    if args.strict and (analisis.huerfanos or analisis.ambiguos):
        return 1
    return 0


def cmd_medir(args: argparse.Namespace) -> int:
    analisis = analizar(args.root, fuentes=_fuentes_solicitadas(args.fuente), cache=args.cache)
    if args.summary:
        print(formato_resumen_texto(analisis))
    else:
        documento = {
            "schema": SCHEMA,
            "metricas": analisis.metricas,
            "eventos_por_tipo": _contar(
                evento["payload"].get("tipo", "") for evento in run(args.root, [], fuentes=_fuentes_solicitadas(args.fuente), cache=args.cache, corpus=analisis.corpus, grafo=analisis.grafo)
            ),
        }
        print(json.dumps(documento, ensure_ascii=False, indent=2))
    if args.strict and (analisis.huerfanos or analisis.ambiguos):
        return 1
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Cruce del índice de símbolos, el código Catala y las unidades normativas (INV19).",
    )
    subparsers = parser.add_subparsers(dest="comando", required=True)

    def comunes(subparser: argparse.ArgumentParser) -> None:
        subparser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
        subparser.add_argument(
            "--fuente",
            action="append",
            metavar="ID",
            help="norma del MANIFEST cuyas unidades sin scope se miden (repetible; por defecto LIRPF_35_2006)",
        )
        subparser.add_argument("--summary", action="store_true", help="Markdown del cruce en vez de JSON")
        subparser.add_argument("--strict", action="store_true", help="sale 1 si hay huérfanos o ambigüedades")
        subparser.add_argument(
            "--cache",
            action="store_true",
            help=f"reutiliza la extracción de {CACHE_DIRNAME.as_posix()}/ (no se borra sola)",
        )

    cruzar = subparsers.add_parser("cruzar", help="resuelve el cruce y emite los eventos")
    comunes(cruzar)
    cruzar.add_argument("--max-events", type=int, default=2000, help="recorte del JSON (0 = todos)")
    cruzar.set_defaults(func=cmd_cruzar)

    medir = subparsers.add_parser("medir", help="métricas del cruce por eje")
    comunes(medir)
    medir.set_defaults(func=cmd_medir)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except BrokenPipeError:  # pragma: no cover - `| head` en la shell
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
