#!/usr/bin/env python3
"""INV19 — adaptador de vigencia por ejercicio y fecha de conocimiento sobre LG19 (offline).

Qué hace
--------
Contesta, para una **unidad del inventario INV19** —el identificador completo del precepto
(`art-24`, `art-684-2`, `da-61`) más su `unit_path` de apartado/letra—, tres preguntas que el
resto de la oleada INV19 necesita antes de leer texto alguno:

1. **Qué redacción del corpus fijado rige** en el ejercicio consultado (o en la fecha `as_of`).
2. **Qué se podía conocer** en la fecha de conocimiento declarada.
3. **Qué tramos del precepto no se pueden demostrar** con `sources/` y, por tanto, bloquean.

No reimplementa nada de esa decisión: `scripts/lg_temporal.py` (LG19) ya selecciona la redacción,
deduce las fases por huella SHA-256, clasifica la retroactividad y emite las lagunas. Este módulo
es el **adaptador** entre el contrato de eventos de INV19 y el de LG19, y añade solo lo que a LG19
le falta para servir a INV19: la traducción del identificador completo, el grano de la `unit_path`,
el control de **versiones desconocidas** del consumidor y la noción de **bloqueo** explícita.

| Pieza | De dónde sale |
| :--- | :--- |
| redacción aplicable, rol, cobertura, vigencia | `lg_temporal.resolve` |
| fases del precepto y lagunas | `lg_temporal.resolve` |
| efectos por precepto y clase de retroactividad | `lg_temporal.resolve` |
| identificador `art-24` → cita `art. 24` y grano de la `unit_path` | **este módulo** |
| fecha de conocimiento aplicada a la redacción elegida | **este módulo** |
| versiones desconocidas para el consumidor y versión esperada | **este módulo** |
| `estado` (`resuelto`/`bloqueado`) | **este módulo** |

Qué no hace
-----------
- **No edita `sources/` ni `src/`** y no escribe nada: `run()` es de solo lectura sobre el árbol
  que se le pasa y la CLI escribe el JSON por la salida estándar.
- **No inventa una versión.** Si LG19 no fija redacción para el tramo, o el consumidor declara
  una versión que el `MANIFEST` no fija, la respuesta se marca `bloqueado` con su motivo; el
  `source_id` que se devuelve es la candidata, nunca una respuesta demostrada.
- **No simula reformas.** `payload.reformas` es de LG19 (`lg_temporal.py`); INV19 no lo reexpone
  para no duplicar su contrato.
- **No es una puerta de CI.** Como el resto de la familia `lg_*`, es auditoría: no está enganchado
  a `scripts/check_repo.py`.

Contrato de eventos
-------------------
`run(root: pathlib.Path, events: list[dict]) -> list[dict]` es offline y determinista. Cada evento
—de entrada y de salida— tiene exactamente las claves del formato LG19:

| Clave | Tipo | Contenido |
| :--- | :--- | :--- |
| `kind` | `str` | `"inv_vigencia"` |
| `boe_id` | `str` | identificador del BOE de la norma (`BOE-A-2006-20764`) |
| `article` | `str` | **identificador completo** de INV19: `art-24`, `art-684-2`, `da-61` |
| `tax_year` | `int` o `null` | ejercicio consultado (admite `"2026"`) |
| `source_commit` | `str` o `null` | commit de la redacción aplicable; `null` si no hay ninguna |
| `evidence` | `list[str]` | hechos citables del `MANIFEST`, del fichero y de la nota |
| `review_required` | `bool` | la respuesta está bloqueada (ver «Bloqueos») |
| `payload` | `object` | en la entrada, las opciones; en la salida, el resultado |

Un dato que falta es `null`, nunca un valor supuesto.

Entrada: opciones (`payload`)
-----------------------------
| Clave | Tipo | Efecto |
| :--- | :--- | :--- |
| `unit_path` | `list[str]` | apartado/letra de la unidad; `[]` (o ausente) = el precepto entero |
| `as_of` | `YYYY-MM-DD` o `null` | fecha de consulta; por defecto, el cierre del ejercicio |
| `knowledge_date` | `YYYY-MM-DD` o `null` | fecha de conocimiento (ver «Conocimiento») |
| `known_source_ids` | `list[str]` o `null` | versiones que el consumidor ya tiene fijadas |
| `expected_source_id` | `str` o `null` | versión que el consumidor cree aplicable |
| `etiqueta` | `str` o `null` | nombre libre del caso, se copia en el resultado |

Identificador y grano de la `unit_path`
---------------------------------------
`article` es el identificador completo de INV19, que coincide con la clave canónica de LG19:
`<kind>-<número>[-<sufijo>|-<cualificador>]` con `kind` en `art`, `da`, `dt`, `dd`, `df`. Se traduce
a la cita que LG19 entiende (`art-24` → `art. 24`, `art-684-2` → `art. 684-2`, `da-61` → `DA 61.ª`)
y se **comprueba de vuelta** contra la clave y el pin que devuelve LG19: si el identificador no es
la forma de INV19, o LG19 lo lee como otro precepto, el evento se bloquea.

`unit_path` es una lista de tramos, del más grueso al más fino: `[]` el artículo, `["1"]` el
apartado 1, `["1","a"]` la letra a del apartado 1. LG19 solo puede expresar **un apartado**
(numérico, sin anidar: su `pin` descarta las letras y une los números). Por eso:

| `unit_path` | Grano que se resuelve | Estado |
| :--- | :--- | :--- |
| `[]` | el precepto | `resuelto` |
| `["1"]` | el apartado 1 | `resuelto` |
| `["1","a"]` | el apartado 1, con bloqueo por letra | `bloqueado` |
| `["1","2"]` | el apartado 1, con bloqueo por anidamiento | `bloqueado` |
| `["a"]` | nada | `bloqueado` |

Una letra no se resuelve como si estuviera probada: la huella que LG19 compara es la del **cuerpo
del artículo** y sus notas se filtran por apartado, así que la vigencia de una letra no se puede
demostrar con el corpus fijado. El adaptador devuelve la del apartado que la contiene —para que el
revisor pueda leer el texto— y bloquea el evento con `unidad_mas_fina_que_el_apartado`.

Salida: el `payload` del resultado
----------------------------------
| Clave | Contenido |
| :--- | :--- |
| `estado` | `resuelto` o `bloqueado` |
| `source_id` | redacción aplicable (o candidata, si el evento está bloqueado); `null` si no hay |
| `unit_path` | la ruta pedida, normalizada |
| `precepto` | `identifier`, `key`, `kind`, `numero`, `sufijo`, `cualificador`, `cita_lg19`, `etiqueta`, `grano`, `pin` |
| `consulta` | `tax_year`, `as_of`, `devengo`, `knowledge_date`, `ejercicio`, `etiqueta` |
| `norma` | `boe_id`, `title`, `ccaa`, `entradas`, `instantaneas` |
| `vigencia` | `desde`, `hasta`, `desde_evidencia`, `entry_into_force`, `rol`, `cobertura`, `motivo` |
| `fases` | `desde`, `hasta`, `source_id`, `rol`, `motivo`, `detalle`, `review_required`, `es_la_del_devengo` |
| `retroactividad` | `clase`, `efectos`, `afecta_al_ejercicio`, `review_required`, `detalle` |
| `conocimiento` | `fecha`, `ancla`, `conocida`, `motivo`, `reformas_posteriores` |
| `versiones` | las redacciones fijadas con su rol, vigencia, `use_for` y si son la aplicable |
| `versiones_desconocidas` | las que el consumidor no declaró, con sus tramos |
| `lagunas` | tramos sin redacción demostrable, tal como los emite LG19 |
| `avisos` | divergencias del corpus (`huella_divergente`, `tax_year_no_casa_con_vigencia`, ...) |
| `bloqueos` | `motivo`, `origen` (`inv19` o `lg19_temporal`) y `detalle` |
| `revision` | `requiere` y `motivos` (lista ordenada) |

Conocimiento
------------
La fecha de conocimiento no selecciona la redacción —eso lo hace LG19 con el ejercicio y el
`as_of`—, sino que decide si **el texto aplicable se podía conocer** en esa fecha. El ancla es la
fecha que la propia nota del precepto atribuye a la norma que lo modifica (la más reciente de las
que LG19 extrae); si no hay ninguna nota fechada, la `publication_date` del frontmatter. Con
`knowledge_date` anterior al ancla, la redacción incorpora una reforma que aún no se había
publicado: el evento se bloquea con `vigencia_no_conocida_en_la_fecha_de_conocimiento` en lugar de
dar por aplicable un texto que el consumidor no podía leer.

Versiones desconocidas
----------------------
Dos sentidos, ambos explícitos:

- **Del consumidor** (`known_source_ids`): toda versión que aparezca en la respuesta —la aplicable
  o cualquier fase— y no esté en la lista se informa en `versiones_desconocidas` con sus tramos.
  Si la **aplicable** es desconocida, el evento se bloquea: no se puede consumir un texto que no
  se tiene.
- **Del `MANIFEST`** (`expected_source_id`): si el consumidor espera una versión que el `MANIFEST`
  no fija, o que no es la que rige, el evento se bloquea (`version_esperada_no_fijada_en_el_manifest`
  / `version_esperada_no_coincide`).

Bloqueos (`estado: bloqueado`)
------------------------------
`review_required` y `estado` salen de una sola cosa: la lista `bloqueos`. Se bloquea cuando

| `motivo` | Cuándo |
| :--- | :--- |
| `evento_ilegible` | el evento de entrada no es un objeto |
| `articulo_no_interpretable` | el identificador no es la forma de INV19 o LG19 lee otro precepto |
| `unit_path_no_interpretable` | la ruta no es una lista de tramos no vacíos, o no empieza por apartado |
| `unidad_mas_fina_que_el_apartado` | hay letra o anidamiento: LG19 no puede probarlo |
| `fecha_de_consulta_ilegible` / `fecha_de_conocimiento_ilegible` | la fecha escrita no es ISO válida |
| `consulta_sin_ejercicio_ni_fecha` | no hay `tax_year` ni `as_of`: la pregunta no está acotada |
| `vigencia_ambigua_por_use_for_duplicado` | dos instantáneas declaran el precepto para el mismo ejercicio |
| `vigencia_ambigua_por_misma_fecha_de_vigencia` | dos redacciones fijadas con la misma fecha y el precepto presente |
| `versiones_declaradas_ilegibles` | `known_source_ids` no es una lista de cadenas |
| `version_aplicable_no_declarada` | la redacción aplicable no está en `known_source_ids` |
| `version_esperada_no_fijada_en_el_manifest` | `expected_source_id` no existe en el `MANIFEST` |
| `version_esperada_no_coincide` | `expected_source_id` existe pero no es la aplicable |
| `vigencia_no_conocida_en_la_fecha_de_conocimiento` | el ancla del texto es posterior a la fecha de conocimiento |
| los motivos de LG19 (`norma_no_fijada`, `precepto_no_indexado_en_ninguna_redaccion`, `precepto_derogado`, `devengo_en_periodo_sin_redaccion_fijada`, `reforma_retroactiva_en_el_periodo_consultado`, ...) | LG19 pide revisión; se copian con `origen: lg19_temporal` |

Una laguna de LG19 que no toca el devengo se informa en `lagunas` pero no bloquea: es el mismo
criterio que LG19 documenta.

Uso
---
```bash
python3 scripts/lg_inv_vigencia.py --cases --pretty
python3 scripts/lg_inv_vigencia.py --event '{"kind":"inv_vigencia","boe_id":"BOE-A-2006-20764",
  "article":"art-24","tax_year":2026,"payload":{"unit_path":[],"as_of":"2026-12-31"}}'
python3 scripts/lg_inv_vigencia.py --events consultas.json --check
```

Salida: `{"schema": "quod.inv.vigencia/1", "kind": "inv_vigencia", "events": [...], "summary":
{"eventos", "bloqueados", "resueltos", "versiones_desconocidas"}}`. Códigos de salida: `0` correcto;
`1` con `--check` si algún evento está bloqueado; `2` error de uso o JSON ilegible.

Documentación: `docs/lg_inv_vigencia.md`; tests: `tests/normative/test_lg_inv_vigencia.py`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lg_temporal as lt  # noqa: E402  (hermano del script: INV19 no duplica LG19)
import normative_impact as ni  # noqa: E402  (fechas ISO del registro, ya fijadas por el repo)

SCHEMA = "quod.inv.vigencia/1"
KIND = "inv_vigencia"

KIND_LABEL = {"art": "art.", "da": "DA", "dt": "DT", "dd": "DD", "df": "DF"}

IDENT_RE = re.compile(
    r"^(?P<kind>art|da|dt|dd|df)-(?P<numero>\d{1,3})"
    r"(?:-(?P<sufijo>\d{1,2}))?(?:-(?P<cualificador>bis|ter|quater))?$"
)
APARTADO_RE = re.compile(r"^\d{1,3}$")


# ------------------------------------------------------------------ identificador


def _identificador(texto: Any) -> dict[str, Any] | None:
    """`art-24`, `art-684-2`, `da-61` → piezas del identificador completo de INV19."""
    if not isinstance(texto, str) or not texto.strip():
        return None
    match = IDENT_RE.match(texto.strip())
    if not match:
        return None
    pieces = {
        "identifier": texto.strip(),
        "key": texto.strip(),
        "kind": match.group("kind"),
        "numero": int(match.group("numero")),
        "sufijo": match.group("sufijo"),
        "cualificador": match.group("cualificador"),
    }
    return pieces


def _cita(ident: dict[str, Any], pin: str) -> str:
    """Identificador de INV19 + apartado → cita que `lg_temporal` normaliza a la misma clave."""
    kind = ident["kind"]
    if kind == "art":
        base = f"{KIND_LABEL[kind]} {ident['numero']}"
        if ident["sufijo"]:
            base += f"-{ident['sufijo']}"
        elif ident["cualificador"]:
            base += f" {ident['cualificador']}"
    else:
        base = f"{KIND_LABEL[kind]} {ident['numero']}.ª"
    return f"{base}.{pin}" if pin else base


def _unidad(unit_path: Any) -> tuple[list[str] | None, dict[str, Any]]:
    """`unit_path` → ruta normalizada y su proyección sobre el grano que LG19 puede probar.

    LG19 expresa **un** apartado numérico (su `pin` descarta letras y une los números anidados), así
    que una letra o un apartado anidado se resuelven en su apartado y se bloquean: la huella que
    LG19 compara es la del cuerpo del artículo, no la de la unidad.
    """
    if unit_path is None:
        return [], {"pin": "", "grano": "precepto", "motivo": None, "detalle": None}
    if not isinstance(unit_path, list) or any(
        not isinstance(tramo, str) or not tramo.strip() for tramo in unit_path
    ):
        return None, {
            "pin": "",
            "grano": None,
            "motivo": "unit_path_no_interpretable",
            "detalle": f"«{unit_path!r}» no es una lista de tramos no vacíos",
        }
    ruta = [tramo.strip() for tramo in unit_path]
    if not ruta:
        return [], {"pin": "", "grano": "precepto", "motivo": None, "detalle": None}
    if not APARTADO_RE.match(ruta[0]):
        return ruta, {
            "pin": "",
            "grano": None,
            "motivo": "unit_path_no_interpretable",
            "detalle": (
                f"el primer tramo {ruta[0]!r} no es un apartado numérico: la ruta tiene que empezar "
                f"por el apartado del precepto"
            ),
        }
    if len(ruta) == 1:
        return ruta, {"pin": ruta[0], "grano": "apartado", "motivo": None, "detalle": None}
    return ruta, {
        "pin": ruta[0],
        "grano": "apartado",
        "motivo": "unidad_mas_fina_que_el_apartado",
        "detalle": (
            f"la ruta {'.'.join(ruta)} baja de la letra o anida apartados: LG19 compara la huella "
            f"del cuerpo del artículo y filtra sus notas por apartado, así que la vigencia de "
            f"{'.'.join(ruta)} no se puede demostrar con el corpus fijado. Se resuelve el apartado "
            f"{ruta[0]}, que la contiene"
        ),
    }


def _etiqueta(ident: dict[str, Any], ruta: Sequence[str]) -> str:
    """Etiqueta legible de la unidad pedida: el precepto y su ruta de apartado/letra."""
    base = _cita(ident, "")
    return f"{base}.{'.'.join(ruta)}" if ruta else base


def _payload_ilegible(motivo: str, detalle: str) -> dict[str, Any]:
    """Payload de un evento que no se puede leer, con las mismas claves que uno resuelto."""
    return {
        "estado": "bloqueado",
        "source_id": None,
        "unit_path": [],
        "precepto": None,
        "consulta": {
            "tax_year": None,
            "as_of": None,
            "devengo": None,
            "knowledge_date": None,
            "ejercicio": None,
            "etiqueta": None,
        },
        "norma": None,
        "vigencia": None,
        "fases": [],
        "retroactividad": {
            "clase": None,
            "efectos": [],
            "afecta_al_ejercicio": [],
            "review_required": False,
            "detalle": None,
        },
        "conocimiento": {
            "fecha": None,
            "ancla": None,
            "conocida": None,
            "motivo": "evento_ilegible",
            "reformas_posteriores": [],
        },
        "versiones": [],
        "versiones_desconocidas": [],
        "lagunas": [],
        "avisos": [],
        "bloqueos": [_bloqueo(motivo, "inv19", detalle)],
        "revision": {"requiere": True, "motivos": [motivo]},
    }


# ------------------------------------------------------------------ piezas del payload


def _bloqueo(motivo: str, origen: str, detalle: str) -> dict[str, Any]:
    return {"motivo": motivo, "origen": origen, "detalle": detalle}


def _fecha(valor: Any) -> str | None:
    return ni.parse_iso_date(valor if isinstance(valor, str) else None)


def _en_intervalo(desde: str | None, hasta: str | None, fecha: str | None) -> bool:
    """¿`fecha` cae en `[desde, hasta)`? Un extremo `None` es abierto por ese lado."""
    if not fecha:
        return False
    if desde and fecha < desde:
        return False
    if hasta and fecha >= hasta:
        return False
    return True


def _fases(temporal: dict[str, Any], devengo: str | None) -> list[dict[str, Any]]:
    """Fases de LG19 con el grano de INV19: marca la fase en la que cae el devengo."""
    fases: list[dict[str, Any]] = []
    for fase in temporal.get("fases") or []:
        fases.append(
            {
                "desde": fase.get("desde"),
                "hasta": fase.get("hasta"),
                "source_id": fase.get("source_id"),
                "rol": fase.get("rol"),
                "motivo": fase.get("motivo"),
                "detalle": fase.get("detalle"),
                "review_required": bool(fase.get("review_required")),
                "es_la_del_devengo": _en_intervalo(
                    fase.get("desde"), fase.get("hasta"), devengo
                ),
            }
        )
    return fases


def _retroactividad(temporal: dict[str, Any]) -> dict[str, Any]:
    """Efectos retroactivos por precepto, con la norma que la nota cita y su fecha."""
    retro = temporal.get("retroactividad") or {}
    efectos: list[dict[str, Any]] = []
    for efecto in retro.get("reformas") or []:
        norma = efecto.get("norma") or {}
        efectos.append(
            {
                "fecha_de_efectos": efecto.get("fecha"),
                "fecha_de_la_norma": norma.get("fecha"),
                "norma": norma.get("nombre"),
                "clase": efecto.get("retroactividad"),
                "cambio_de_redaccion": bool(efecto.get("cambio_de_redaccion")),
                "deja_sin_efecto": bool(efecto.get("deja_sin_efecto")),
                "linea": efecto.get("linea"),
                "texto": efecto.get("texto"),
            }
        )
    return {
        "clase": retro.get("clase"),
        "efectos": efectos,
        "afecta_al_ejercicio": list(retro.get("afecta_al_ejercicio") or []),
        "review_required": bool(retro.get("review_required")),
        "detalle": retro.get("detalle"),
    }


def _conocimiento(redaccion: dict[str, Any] | None, knowledge_date: str | None) -> dict[str, Any]:
    """Qué se podía conocer en `knowledge_date` de la redacción aplicable.

    El ancla es la fecha que la nota del precepto atribuye a la norma que lo modifica (la más
    reciente de las fechadas). Sin nota fechada, la `publication_date` del frontmatter. La fecha de
    conocimiento no selecciona la redacción: dice si su texto ya se había publicado.
    """
    if knowledge_date is None:
        return {
            "fecha": None,
            "ancla": None,
            "conocida": None,
            "motivo": "sin_fecha_de_conocimiento",
            "reformas_posteriores": [],
        }
    efectos = [e for e in (redaccion or {}).get("efectos") or [] if e.get("cambio_de_redaccion")]
    fechadas = [e for e in efectos if (e.get("norma") or {}).get("fecha")]
    ancla: dict[str, Any] | None = None
    if fechadas:
        ultima = max(fechadas, key=lambda e: (e["norma"]["fecha"], e.get("linea") or 0))
        ancla = {
            "fecha": ultima["norma"]["fecha"],
            "tipo": "norma_que_la_nota_cita",
            "norma": ultima["norma"].get("nombre"),
            "linea": ultima.get("linea"),
            "fecha_de_efectos": ultima.get("fecha"),
        }
    else:
        publicacion = (redaccion or {}).get("publicacion") or {}
        if publicacion.get("fecha"):
            ancla = {
                "fecha": publicacion["fecha"],
                "tipo": "publicacion_de_la_norma",
                "norma": None,
                "linea": None,
                "fecha_de_efectos": None,
            }
    if ancla is None:
        return {
            "fecha": knowledge_date,
            "ancla": None,
            "conocida": None,
            "motivo": "sin_fecha_que_situe_el_texto",
            "reformas_posteriores": [],
        }
    conocida = ancla["fecha"] <= knowledge_date
    posteriores = sorted(
        (
            {
                "fecha_de_la_norma": efecto["norma"]["fecha"],
                "fecha_de_efectos": efecto.get("fecha"),
                "norma": efecto["norma"].get("nombre"),
            }
            for efecto in fechadas
            if efecto["norma"]["fecha"] > knowledge_date
        ),
        key=lambda item: (item["fecha_de_la_norma"], item["norma"] or ""),
    )
    return {
        "fecha": knowledge_date,
        "ancla": ancla,
        "conocida": conocida,
        "motivo": (
            "texto_publicado_antes_de_la_fecha_de_conocimiento"
            if conocida
            else "reforma_publicada_despues_de_la_fecha_de_conocimiento"
        ),
        "reformas_posteriores": posteriores,
    }


def _desconocidas(
    versiones: Sequence[dict[str, Any]],
    fases: Sequence[dict[str, Any]],
    source_id: str | None,
    conocidas: Sequence[str],
) -> list[dict[str, Any]]:
    """Versiones que aparecen en la respuesta y el consumidor no había declarado como conocidas."""
    declaradas = set(conocidas)
    tramos: dict[str, list[dict[str, Any]]] = {}
    for fase in fases:
        identificador = fase.get("source_id")
        if not identificador or identificador in declaradas:
            continue
        tramos.setdefault(identificador, []).append(
            {"desde": fase.get("desde"), "hasta": fase.get("hasta"), "motivo": fase.get("motivo")}
        )
    fijadas = {version.get("source_id") for version in versiones}
    if source_id and source_id not in declaradas:
        tramos.setdefault(source_id, [])
    return [
        {
            "source_id": candidata,
            "motivo": "no_declarada_por_el_consumidor",
            "es_la_aplicable": candidata == source_id,
            "fijada_en_el_manifest": candidata in fijadas,
            "tramos": tramos[candidata],
        }
        for candidata in sorted(tramos)
    ]


def _versiones(temporal: dict[str, Any], source_id: str | None) -> list[dict[str, Any]]:
    versiones: list[dict[str, Any]] = []
    for version in temporal.get("versiones") or []:
        versiones.append(
            {
                "source_id": version.get("source_id"),
                "tax_year": version.get("tax_year"),
                "commit": version.get("commit"),
                "publicacion": version.get("publicacion"),
                "vigencia_desde": version.get("vigencia_desde"),
                "snapshot_of": version.get("snapshot_of"),
                "historical_of": version.get("historical_of"),
                "use_for": version.get("use_for"),
                "precepto": version.get("precepto"),
                "es_la_aplicable": version.get("source_id") == source_id,
            }
        )
    return versiones


def _detalle_de_motivo(temporal: dict[str, Any], motivo: str) -> str:
    """Detalle legible de un motivo de revisión de LG19: la laguna que lo nombra, si existe."""
    for laguna in temporal.get("lagunas") or []:
        if laguna.get("motivo") == motivo:
            return str(laguna.get("detalle") or motivo)
    redaccion = temporal.get("redaccion") or {}
    for efecto in redaccion.get("efectos") or []:
        if efecto.get("retroactividad") == motivo:
            return str(efecto.get("texto") or motivo)
    if redaccion.get("motivo"):
        return str(redaccion["motivo"])
    return f"LG19 pide revisión por {motivo}"


# ------------------------------------------------------------------ resolución


def resolve(root: Path, event: dict[str, Any]) -> dict[str, Any]:
    """Adapta una consulta INV19 al contrato de LG19 y devuelve `payload`, `evidence` y estado."""
    root = Path(root)
    crudo = event.get("payload")
    opciones: dict[str, Any] = crudo if isinstance(crudo, dict) else {}
    bloqueos: list[dict[str, Any]] = []

    ident = _identificador(event.get("article"))
    if ident is None:
        bloqueos.append(
            _bloqueo(
                "articulo_no_interpretable",
                "inv19",
                f"«{event.get('article')}» no es un identificador completo de INV19 "
                f"(art-NN, art-NNN-N, art-NN-bis, da-NN, dt-NN, dd-NN, df-NN)",
            )
        )

    ruta, unidad = _unidad(opciones.get("unit_path"))
    if unidad["motivo"]:
        bloqueos.append(_bloqueo(unidad["motivo"], "inv19", str(unidad["detalle"])))

    as_of_crudo = opciones.get("as_of")
    knowledge_crudo = opciones.get("knowledge_date")
    as_of = _fecha(as_of_crudo)
    knowledge_date = _fecha(knowledge_crudo)
    if as_of_crudo is not None and as_of is None:
        bloqueos.append(
            _bloqueo(
                "fecha_de_consulta_ilegible",
                "inv19",
                f"«{as_of_crudo}» no es una fecha ISO válida (YYYY-MM-DD)",
            )
        )
    if knowledge_crudo is not None and knowledge_date is None:
        bloqueos.append(
            _bloqueo(
                "fecha_de_conocimiento_ilegible",
                "inv19",
                f"«{knowledge_crudo}» no es una fecha ISO válida (YYYY-MM-DD)",
            )
        )

    tax_year = event.get("tax_year")
    if isinstance(tax_year, str) and tax_year.strip().isdigit():
        tax_year = int(tax_year.strip())

    cita = _cita(ident, unidad["pin"]) if ident is not None else None
    temporal: dict[str, Any] = {}
    resuelto: dict[str, Any] = {"payload": {}, "evidence": [], "source_commit": None}
    if cita is not None:
        resuelto = lt.resolve(
            root,
            {
                "kind": lt.KIND,
                "boe_id": event.get("boe_id"),
                "article": cita,
                "tax_year": tax_year,
                "payload": {"as_of": as_of, "knowledge_date": knowledge_date},
            },
        )
        temporal = resuelto["payload"] or {}

    consulta_temporal = temporal.get("consulta") or {}
    precepto_temporal = consulta_temporal.get("precepto")
    if ident is not None and precepto_temporal is None:
        bloqueos.append(
            _bloqueo(
                "articulo_no_interpretable",
                "inv19",
                f"LG19 no puede leer la cita «{cita}» que corresponde a «{ident['identifier']}»",
            )
        )
    elif ident is not None and precepto_temporal is not None:
        if precepto_temporal.get("key") != ident["key"]:
            bloqueos.append(
                _bloqueo(
                    "articulo_no_interpretable",
                    "inv19",
                    f"«{ident['identifier']}» se tradujo a «{cita}» y LG19 lo lee como "
                    f"{precepto_temporal.get('key')!r}",
                )
            )
        elif str(precepto_temporal.get("pin") or "") != unidad["pin"]:
            bloqueos.append(
                _bloqueo(
                    "unit_path_no_interpretable",
                    "inv19",
                    f"la ruta {ruta} se tradujo al pin {unidad['pin']!r} y LG19 lo lee como "
                    f"{precepto_temporal.get('pin')!r}",
                )
            )

    tax_year_temporal = consulta_temporal.get("tax_year")
    if tax_year is not None and not isinstance(tax_year, int):
        bloqueos.append(
            _bloqueo(
                "tax_year_no_interpretable",
                "inv19",
                f"«{tax_year!r}» no es un ejercicio",
            )
        )
    elif tax_year is not None and tax_year_temporal is None and not bloqueos:
        bloqueos.append(
            _bloqueo(
                "tax_year_no_interpretable",
                "inv19",
                f"LG19 no pudo leer el ejercicio {tax_year!r}",
            )
        )

    devengo = consulta_temporal.get("as_of") or (
        f"{tax_year_temporal}-12-31" if tax_year_temporal is not None else None
    )
    if tax_year is None and as_of is None:
        bloqueos.append(
            _bloqueo(
                "consulta_sin_ejercicio_ni_fecha",
                "inv19",
                "la consulta no declara tax_year ni as_of: la vigencia no está acotada a un "
                "periodo y LG19 devolvería la redacción más reciente sin periodo que contrastar",
            )
        )

    redaccion = temporal.get("redaccion")
    source_id = redaccion.get("source_id") if isinstance(redaccion, dict) else None
    fases = _fases(temporal, devengo)
    versiones = _versiones(temporal, source_id)

    # Ambigüedades que el corpus puede presentar y LG19 resuelve por orden del MANIFEST.
    if tax_year_temporal is not None:
        con_use_for = [
            version
            for version in versiones
            if version["use_for"] and version["tax_year"] == tax_year_temporal
        ]
        if len(con_use_for) > 1:
            bloqueos.append(
                _bloqueo(
                    "vigencia_ambigua_por_use_for_duplicado",
                    "inv19",
                    f"{len(con_use_for)} instantáneas declaran el precepto para el ejercicio "
                    f"{tax_year_temporal}: "
                    + ", ".join(str(version["source_id"]) for version in con_use_for),
                )
            )
    por_fecha: dict[str, list[str]] = {}
    for version in versiones:
        if version["precepto"] and version["precepto"].get("presente") and version["vigencia_desde"]:
            por_fecha.setdefault(version["vigencia_desde"], []).append(str(version["source_id"]))
    for fecha, identificadores in sorted(por_fecha.items()):
        if len(identificadores) > 1:
            bloqueos.append(
                _bloqueo(
                    "vigencia_ambigua_por_misma_fecha_de_vigencia",
                    "inv19",
                    f"{', '.join(sorted(identificadores))} declaran la misma fecha de vigencia "
                    f"({fecha}) y contienen el precepto",
                )
            )

    conocimiento = _conocimiento(redaccion if isinstance(redaccion, dict) else None, knowledge_date)
    if conocimiento["conocida"] is False:
        bloqueos.append(
            _bloqueo(
                "vigencia_no_conocida_en_la_fecha_de_conocimiento",
                "inv19",
                f"la redacción {source_id} incorpora una reforma publicada el "
                f"{conocimiento['ancla']['fecha']} "
                f"({conocimiento['ancla']['norma'] or 'sin norma citada'}), posterior a la fecha "
                f"de conocimiento {knowledge_date}",
            )
        )

    conocidas = opciones.get("known_source_ids")
    declaradas: Sequence[str] = ()
    if conocidas is None:
        declaradas = ()
    elif isinstance(conocidas, list) and all(isinstance(item, str) for item in conocidas):
        declaradas = conocidas
    else:
        bloqueos.append(
            _bloqueo(
                "versiones_declaradas_ilegibles",
                "inv19",
                f"«{conocidas!r}» no es una lista de identificadores de versión",
            )
        )
    desconocidas = (
        _desconocidas(versiones, fases, source_id, declaradas) if declaradas else []
    )
    if declaradas and source_id and source_id not in set(declaradas):
        bloqueos.append(
            _bloqueo(
                "version_aplicable_no_declarada",
                "inv19",
                f"la redacción aplicable {source_id} no está entre las versiones conocidas del "
                f"consumidor ({', '.join(sorted(set(declaradas)))})",
            )
        )

    esperada = opciones.get("expected_source_id")
    fijadas = {version["source_id"] for version in versiones}
    if isinstance(esperada, str) and versiones:
        if esperada not in fijadas:
            bloqueos.append(
                _bloqueo(
                    "version_esperada_no_fijada_en_el_manifest",
                    "inv19",
                    f"«{esperada}» no es una entrada del MANIFEST para {event.get('boe_id')}",
                )
            )
        elif esperada != source_id:
            bloqueos.append(
                _bloqueo(
                    "version_esperada_no_coincide",
                    "inv19",
                    f"el consumidor espera {esperada} y la redacción aplicable es {source_id}",
                )
            )
    elif esperada is not None and not isinstance(esperada, str):
        bloqueos.append(
            _bloqueo(
                "versiones_declaradas_ilegibles",
                "inv19",
                f"expected_source_id «{esperada!r}» no es un identificador de versión",
            )
        )

    # Lo que LG19 ya marca como revisable se copia sin reinterpretarlo.
    for motivo in temporal.get("revision", {}).get("motivos") or []:
        bloqueos.append(_bloqueo(motivo, "lg19_temporal", _detalle_de_motivo(temporal, motivo)))
    for laguna in temporal.get("lagunas") or []:
        if laguna.get("review_required") and laguna.get("afecta_al_devengo"):
            if not any(bloqueo["motivo"] == laguna.get("motivo") for bloqueo in bloqueos):
                bloqueos.append(
                    _bloqueo(
                        str(laguna.get("motivo")),
                        "lg19_temporal",
                        str(laguna.get("detalle") or ""),
                    )
                )

    vistos: dict[str, dict[str, Any]] = {}
    for bloqueo in bloqueos:
        vistos.setdefault(bloqueo["motivo"], bloqueo)
    bloqueos = list(vistos.values())

    evidence: list[str] = list(resuelto.get("evidence") or [])
    if ident is not None:
        evidence.append(
            f"article › {ident['identifier']} → cita LG19 «{_cita(ident, unidad['pin'])}» "
            f"(payload.unit_path = {list(ruta or [])}, grano {unidad['grano']})"
        )
    for bloqueo in bloqueos:
        if bloqueo["origen"] == "inv19":
            evidence.append(f"inv19:{bloqueo['motivo']} › {bloqueo['detalle']}")
    if conocimiento["ancla"] is not None:
        evidence.append(
            f"payload.knowledge_date = {knowledge_date} › ancla del texto "
            f"{conocimiento['ancla']['fecha']} ({conocimiento['ancla']['tipo']})"
        )
    validadas: list[str] = []
    for linea in evidence:
        if linea and linea not in validadas:
            validadas.append(linea)

    payload = {
        "estado": "bloqueado" if bloqueos else "resuelto",
        "source_id": source_id,
        "unit_path": list(ruta or []),
        "precepto": (
            {
                "identifier": ident["identifier"],
                "key": ident["key"],
                "kind": ident["kind"],
                "numero": ident["numero"],
                "sufijo": ident["sufijo"],
                "cualificador": ident["cualificador"],
                "cita_lg19": _cita(ident, unidad["pin"]),
                "etiqueta": _etiqueta(ident, ruta or []),
                "grano": unidad["grano"],
                "pin": unidad["pin"],
            }
            if ident is not None
            else None
        ),
        "consulta": {
            "tax_year": tax_year_temporal,
            "as_of": consulta_temporal.get("as_of"),
            "devengo": devengo,
            "knowledge_date": knowledge_date,
            "ejercicio": consulta_temporal.get("ejercicio"),
            "etiqueta": opciones.get("etiqueta"),
        },
        "norma": temporal.get("norma"),
        "vigencia": (
            {
                "desde": (redaccion.get("vigencia") or {}).get("desde"),
                "hasta": (redaccion.get("vigencia") or {}).get("hasta"),
                "desde_evidencia": (redaccion.get("vigencia") or {}).get("desde_evidencia"),
                "entry_into_force": (redaccion.get("vigencia") or {}).get("entry_into_force"),
                "rol": redaccion.get("rol"),
                "cobertura": redaccion.get("cobertura"),
                "motivo": redaccion.get("motivo"),
            }
            if isinstance(redaccion, dict)
            else None
        ),
        "fases": fases,
        "retroactividad": _retroactividad(temporal),
        "conocimiento": conocimiento,
        "versiones": versiones,
        "versiones_desconocidas": desconocidas,
        "lagunas": temporal.get("lagunas") or [],
        "avisos": temporal.get("avisos") or [],
        "bloqueos": bloqueos,
        "revision": {
            "requiere": bool(bloqueos),
            "motivos": sorted({bloqueo["motivo"] for bloqueo in bloqueos}),
        },
    }

    return {
        "payload": payload,
        "evidence": validadas,
        "review_required": bool(bloqueos),
        "source_commit": resuelto.get("source_commit"),
    }


def run(root: Path, events: list[dict]) -> list[dict]:
    """Aplica cada consulta INV19 sobre `root` y devuelve los eventos (offline, sin escrituras)."""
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
                    "payload": _payload_ilegible(
                        "evento_ilegible", "el evento de entrada no es un objeto"
                    ),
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
    """Casos de referencia: IRPF pre2027 (2026), IRPF 2012 (art. 68.1) y los bloqueos típicos."""
    return [
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {
                "etiqueta": "irpf-2026-pre2027",
                "unit_path": [],
                "as_of": "2026-12-31",
                "knowledge_date": "2026-12-31",
            },
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art-68",
            "tax_year": 2012,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {
                "etiqueta": "irpf-2012-vivienda",
                "unit_path": ["1"],
                "as_of": "2012-12-31",
            },
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {
                "etiqueta": "irpf-2026-letra-sin-huella",
                "unit_path": ["1", "a"],
                "as_of": "2026-12-31",
            },
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art-24",
            "tax_year": 2027,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {
                "etiqueta": "irpf-2027-conocimiento-anterior",
                "unit_path": [],
                "as_of": "2027-12-31",
                "knowledge_date": "2026-06-01",
            },
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {
                "etiqueta": "irpf-2026-version-esperada-distinta",
                "unit_path": [],
                "as_of": "2026-12-31",
                "expected_source_id": "LIRPF_35_2006",
            },
        },
        {
            "kind": KIND,
            "boe_id": "BOE-A-2006-20764",
            "article": "art-500",
            "tax_year": 2026,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {"etiqueta": "irpf-articulo-inexistente", "unit_path": []},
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
        description="INV19: vigencia por ejercicio y fecha de conocimiento sobre LG19 (offline)."
    )
    parser.add_argument(
        "--root", default=".", help="raíz del repo (por defecto, el directorio actual)"
    )
    grupo = parser.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--event", help="un evento JSON")
    grupo.add_argument("--events", help="fichero JSON con eventos, o ‘-’ para leer de stdin")
    grupo.add_argument(
        "--cases", action="store_true", help="casos de referencia (IRPF pre2027, 2012 y bloqueos)"
    )
    parser.add_argument("--pretty", action="store_true", help="JSON indentado")
    parser.add_argument("--check", action="store_true", help="sale 1 si algún evento está bloqueado")
    args = parser.parse_args(argv)

    if args.cases:
        eventos = casos()
    elif args.event:
        try:
            eventos = [_cargar_eventos(args.event)[0]]
        except (ValueError, json.JSONDecodeError) as exc:
            print(f"lg_inv_vigencia: {exc}", file=sys.stderr)
            return 2
    else:
        try:
            if args.events == "-":
                eventos = _cargar_eventos(sys.stdin.read())
            else:
                eventos = _cargar_eventos(Path(args.events).read_text(encoding="utf-8"))
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"lg_inv_vigencia: {exc}", file=sys.stderr)
            return 2

    salida = run(Path(args.root), eventos)
    bloqueados = sum(1 for evento in salida if evento["review_required"])
    documento = {
        "schema": SCHEMA,
        "kind": KIND,
        "events": salida,
        "summary": {
            "eventos": len(salida),
            "bloqueados": bloqueados,
            "resueltos": len(salida) - bloqueados,
            "versiones_desconocidas": sum(
                len(evento["payload"].get("versiones_desconocidas") or []) for evento in salida
            ),
        },
    }
    print(json.dumps(documento, ensure_ascii=False, indent=2 if args.pretty else None))
    if args.check and bloqueados:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
