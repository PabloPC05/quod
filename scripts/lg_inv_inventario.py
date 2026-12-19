#!/usr/bin/env python3
"""Inventario maestro determinista e incremental, con almacén reconstruible y sin doble conteo.

Qué es y qué no es
------------------
Este módulo no vuelve a leer el corpus ni a decidir qué está formalizado: **eso es LG19**
(`scripts/lg_backlog.py`, con la medición de cobertura de la ronda 2), y aquí se reutiliza tal cual.
Lo que añade INV19 3/12 es la capa que faltaba para que el inventario sirva a los demás módulos de
la línea:

1. **Clave por versión y unidad.** Cada registro se identifica por `(norma, versión, unidad)`, no
   por el fichero ni por la línea: `clave = source_id|tax_year|commit|sha256|unidad_id`. La versión
   es la entrada del `MANIFEST` que declara la redacción de esa unidad (la base o una instantánea o
   histórica que la nombra en `use_for`); la unidad es el precepto (`art-24`) o el apartado
   (`art-24.1`, `art-85.1`).
2. **Delta incremental.** `run(root, events)` devuelve **solo** las unidades cuyo estado cambió
   respecto de la historia de eventos `inv_inventario` que recibe. Reaplicar el delta devuelve la
   lista vacía: la ingestión es idempotente y nunca reemite lo que ya está.
3. **Almacén reconstruible.** `almacen(root, events)` compone el almacén desde el `MANIFEST` y los
   registros (el diario de cambios que viaja en `registros`), con una huella SHA-256 sobre su forma
   canónica. `verificar` reconstruye el almacén desde el manifiesto y los registros, lo compara con
   el fichero guardado y comprueba los invariantes.
4. **Exportación para los demás.** `exportar(root, events)` publica el inventario consolidado en un
   JSON estable (claves, versiones, estados, evidencias y huellas) que los módulos siguientes de la
   línea consumen sin volver a leer `sources/`.

Historial y doble conteo
------------------------
Las dos reglas que no se pueden relajar:

- **No se pierde historial.** Una redacción sustituida no se borra: sigue en el almacén como su
  propio registro (su propia clave), marcada `cuenta: false` con su motivo, y el historial de cada
  clave conserva una entrada por huella distinta. Una unidad que desaparece del manifiesto pasa a
  `retirado`: conserva sus huellas y su última versión, aunque su `datos` ya no se pueda releer.
- **No se cuenta dos veces.** Una unidad solo es contable (`cuenta: true`) si (a) es la hoja —el
  apartado, o el artículo cuando no tiene apartados numerados—, (b) su versión es la que LG19
  atribuye hoy (`source_entry`) y (c) no es una redacción histórica. El contenedor de un precepto
  con apartados numerados (`unit_path` vacío) se publica, pero **no cuenta**: su estado se deriva
  de sus hojas. Varias entradas del manifiesto con el mismo `(commit, sha256)` son **una** versión,
  no dos: se funden en un registro cuya `version.entradas` las lista todas.

Los ejes de estado (`completa`, `parcial`, `cita`, `exclusion`, `planificado`, `sin_evidencia`) y la
atribución de la redacción vigente no se reinventan: se leen de `lg_backlog` (`_EJE_POR_ESTADO`,
`_EJE_APARTADO`, `source_entry`, `_use_for_preceptos`).

Qué entra en la huella de una unidad
------------------------------------
La huella SHA-256 de una unidad se calcula sobre la **proyección** de su estado: el texto del
precepto en esa versión (`huella_texto`, del fichero de la entrada del manifiesto), el estado de
inventario, la precisión de la evidencia, los `gaps`, los módulos que la citan y los ficheros que la
formalizan o la excluyen —**sin números de línea**. Mover una definición dentro de un módulo no es
un cambio de inventario; que un módulo entre o salga de su formalización, sí.

Contrato común de la línea Legalize
-----------------------------------
```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]
```
`run` es puro y offline: no escribe, no descarga y no ejecuta Catala. Devuelve eventos con `kind`
(`"inv_inventario"`), `boe_id`, `article` (el identificador completo, `art-24`), `tax_year`,
`source_commit`, `evidence`, `review_required` y `payload` con `source_id`, `unit_path` (lista de
apartados; vacía si la unidad es el artículo), `clave`, `nivel`, `version`, `estado`, `huella`,
`resumen`, `historial`, `cambios`, `datos` e `ingesta`. Los datos que faltan van a `null`.

Qué eventos ingiere
-------------------
- Los suyos (`inv_inventario`): son la **historia**. De cada uno se toma `payload.historial` (o, si
  no viene, `huella` + `version`) y se funde por clave sin perder entradas.
- Los de los demás módulos `lg_*` (`monitor`, `temporal`, `grafo`, `auditoria`, `backlog`, `cola`):
  se pasan a `lg_backlog.build_inventory` como evidencia (esa es la vía por la que un impacto o una
  reforma suben `review_required`) y se anotan en la unidad que declaran (`boe_id` + `article`).

CLI
---
```bash
python3 scripts/lg_inv_inventario.py run       --root . --pretty
python3 scripts/lg_inv_inventario.py almacen   --root . --out _target/lg19/inv19/almacen.json
python3 scripts/lg_inv_inventario.py exportar  --root . --nivel apartado --norma LIRPF_35_2006
python3 scripts/lg_inv_inventario.py verificar --root . --almacen _target/lg19/inv19/almacen.json
python3 scripts/lg_inv_inventario.py esquema
python3 scripts/lg_inv_inventario.py run --root . --events otros.json --fail-on-review
```

Códigos de salida: `0` correcto; `1` con `--fail-on-review` si algún evento pide revisión, o si
`verificar` encuentra un invariante roto; `2` error de uso o fichero de eventos ilegible.

Límites conocidos
-----------------
- La huella de texto es la del **precepto entero** de la versión, no la de cada apartado: el
  inventario de LG19 indexa apartados por identificador, no por texto aislado. Un cambio de
  redacción en el apartado 2 mueve la huella de todas las hojas de ese precepto.
- `datos` lleva una muestra de la evidencia con su total; la lista completa sigue saliendo de
  `python3 scripts/lg_backlog.py inventory`. La huella usa la lista completa de rutas.
- `verificar` cuesta una lectura del corpus (dos con `--cobertura`, que añade la de la cobertura
  medida de `lg_backlog`) más la comprobación de idempotencia.
- No se valida el fondo jurídico: se comprueba forma, trazabilidad, historial y ausencia de doble
  conteo. Que una unidad salga `formalizado` no acredita que el precepto esté bien transcrito; eso
  es la revisión del rol 3 de `AGENTS.md` §2.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable, Sequence

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import lg_backlog  # noqa: E402  (reutiliza el inventario LG19 y la cobertura medida de la ronda 2)

GENERATED_BY = "scripts/lg_inv_inventario.py"
SCHEMA = "quod.lg.inv.inventario/1"
ALMACEN_SCHEMA = "quod.lg.inv.almacen/1"
EVENT_SCHEMA = "quod.lg.inv.unidad/1"
EXPORT_SCHEMA = "quod.lg.inv.export/1"
VERIFICACION_SCHEMA = "quod.lg.inv.verificacion/1"
ESQUEMA_SCHEMA = "quod.lg.inv.esquema/1"
EVENT_KIND = "inv_inventario"

# Niveles. `articulo` es la unidad de un precepto sin apartados numerados y también el contenedor
# de uno con apartados; `cuenta` es lo que distingue el contenedor (derivado) de la hoja (contable).
NIVEL_ARTICULO = "articulo"
NIVEL_APARTADO = "apartado"
NIVELES = (NIVEL_ARTICULO, NIVEL_APARTADO)

# Estados del delta. `sin_cambio` no se emite: se cuenta y se queda en el almacén.
ESTADO_NUEVO = "nuevo"
ESTADO_ACTUALIZADO = "actualizado"
ESTADO_SIN_CAMBIO = "sin_cambio"
ESTADO_RETIRADO = "retirado"
ESTADOS_ALMACEN = (ESTADO_NUEVO, ESTADO_ACTUALIZADO, ESTADO_SIN_CAMBIO, ESTADO_RETIRADO)
ESTADOS_DELTA = (ESTADO_NUEVO, ESTADO_ACTUALIZADO, ESTADO_RETIRADO)

# Roles del manifiesto, con el vocabulario del almacén.
ROL_BASE = "base"
ROL_INSTANTANEA = "instantanea"
ROL_HISTORICA = "historica"
_ROLES = {"base": ROL_BASE, "snapshot": ROL_INSTANTANEA, "historical": ROL_HISTORICA}

MOTIVO_CONTENEDOR = "contenedor_de_apartados"
MOTIVO_RETIRADA = "retirada_del_manifiesto"

ARTICULO_RE = re.compile(r"^(?:art|da|dt|dd|df)-[a-z0-9][a-z0-9-]*$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
HUELLA_RE = re.compile(r"^[0-9a-f]{64}$")
_LINEA_RE = re.compile(r"^(?P<ruta>[^:]+):(?P<linea>\d+)$")

MAX_EVIDENCIA_EVENTO = 6
MAX_EVIDENCIA_DATOS = 8
MAX_ANOTACIONES = 5
MAX_EJEMPLOS = 20

CONTRATO_EVENTO = {
    "kind": f"`{EVENT_KIND}`",
    "boe_id": "identificador BOE de la norma, o `null`",
    "article": "identificador completo del precepto (`art-24`, `da-61`), o `null`",
    "tax_year": "ejercicio de la versión, o `null` si el manifiesto no lo declara",
    "source_commit": "SHA-1 de 40 hex del commit de la versión, o `null`",
    "evidence": "lista de cadenas con la gramática de `docs/lg_integracion.md`",
    "review_required": "`true` si un humano tiene que revisarlo; nunca `null`",
    "payload": "forma descrita en `payload` de este esquema",
}

CONTRATO_PAYLOAD = {
    "schema": f"`{EVENT_SCHEMA}`",
    "clave": "clave por versión y unidad: `source_id|tax_year|commit|sha256|unidad_id`",
    "source_id": "norma base a la que pertenece la unidad",
    "unidad_id": "`art-24` si la unidad es el artículo, `art-24.1` si es un apartado",
    "unit_path": "lista de apartados (vacía si la unidad es el artículo)",
    "nivel": "`articulo` o `apartado`",
    "version": "`entradas`, `rol`, `tax_year`, `commit` y `sha256` de la versión",
    "estado": "`nuevo`, `actualizado` o `retirado` (nunca `sin_cambio`: no se emite)",
    "huella": "SHA-256 de la proyección del estado (texto + inventario, sin líneas)",
    "historial": "una entrada por huella distinta, en orden de llegada",
    "cambios": "campos de la proyección que cambiaron respecto de la última entrada",
    "datos": "estado del inventario LG19 de la unidad, con muestra de evidencia y totales",
    "ingesta": "eventos de otros módulos que declaran esta unidad (`boe_id` + `article`)",
}


# --------------------------------------------------------------------------------------
# Utilidades deterministas
# --------------------------------------------------------------------------------------


def _requiere_lg19() -> Any:
    """`lg_backlog` con la API que este módulo reutiliza; falla si falta la ronda 2."""

    faltan = [
        nombre
        for nombre in (
            "load_manifest",
            "build_inventory",
            "index_preceptos",
            "build_cobertura",
            "_use_for_preceptos",
            "_EJE_POR_ESTADO",
            "_EJE_APARTADO",
        )
        if not hasattr(lg_backlog, nombre)
    ]
    if faltan:
        raise RuntimeError(
            "lg_backlog no expone "
            + ", ".join(sorted(faltan))
            + ": integra origin/feat/lg19-r2-cobertura (el inventario maestro reutiliza su "
            "medición de cobertura y su atribución de la redacción vigente)"
        )
    return lg_backlog


def _canonico(data: Any) -> str:
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _huella(data: Any) -> str:
    """Huella SHA-256 de una forma canónica: dos ejecuciones iguales dan la misma."""

    return hashlib.sha256(_canonico(data).encode("utf-8")).hexdigest()


def _texto_huella(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def _ruta_sin_linea(referencia: str) -> str:
    """`src/x.catala_en.md:42` → `src/x.catala_en.md`; lo que no es `ruta:línea` se deja igual."""

    coincidencia = _LINEA_RE.match(referencia)
    return coincidencia.group("ruta") if coincidencia else referencia


def _rutas(referencias: Iterable[str]) -> list[str]:
    return sorted({_ruta_sin_linea(referencia) for referencia in referencias})


def _muestra(items: Iterable[str], limite: int) -> list[str]:
    return sorted(items)[:limite]


def _lista(value: Any) -> list[Any]:
    return list(value) if isinstance(value, (list, tuple)) else []


def _texto(value: Any) -> str | None:
    return value if isinstance(value, str) and value else None


def _entero(value: Any) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


# --------------------------------------------------------------------------------------
# Clave por versión y unidad
# --------------------------------------------------------------------------------------


def unidad_id_de(article: str, unit_path: Sequence[str]) -> str:
    """Identificador de la unidad: `art-24` si es el artículo, `art-24.1` si es un apartado."""

    if not unit_path:
        return article
    return f"{article}.{'.'.join(unit_path)}"


def version_de(entrada: Any) -> dict[str, Any]:
    """Versión de una entrada del `MANIFEST`: ejercicio, commit, huella y rol."""

    return {
        "tax_year": _entero(getattr(entrada, "tax_year", None)),
        "commit": _texto(getattr(entrada, "commit", None)),
        "sha256": _texto(getattr(entrada, "sha256", None)),
        "rol": _ROLES.get(getattr(entrada, "role", "base"), ROL_BASE),
    }


def _discriminante(version: dict[str, Any], entradas: Sequence[str]) -> str:
    """Última pieza de la clave cuando la versión no se distingue por `commit`/`sha256`.

    Dos entradas del manifiesto sin commit ni huella no son la misma versión: sin este
    discriminante se fundirían dos redacciones distintas en una sola clave.
    """

    if version["commit"] or version["sha256"]:
        return ""
    return "entrada:" + ",".join(sorted(entradas))


def clave_de(
    source_id: str, version: dict[str, Any], unidad_id: str, entradas: Sequence[str]
) -> str:
    """Clave por versión y unidad: `source_id|tax_year|commit|sha256|unidad_id`."""

    piezas = [
        source_id,
        "" if version["tax_year"] is None else str(version["tax_year"]),
        version["commit"] or "",
        version["sha256"] or "",
    ]
    discriminante = _discriminante(version, entradas)
    if discriminante:
        piezas.append(discriminante)
    piezas.append(unidad_id)
    return "|".join(piezas)


def _clave_version(source_id: str, version: dict[str, Any], entradas: Sequence[str]) -> str:
    """Identidad de versión sin la unidad: agrupa todas las unidades de una misma redacción."""

    return clave_de(source_id, version, "*", entradas)


# --------------------------------------------------------------------------------------
# Corpus: reutilización del inventario LG19
# --------------------------------------------------------------------------------------


def _indices_de_texto(root: Path, norms: Sequence[Any]) -> dict[str, dict[str, str]]:
    """Huella del texto de cada precepto en cada entrada del manifiesto.

    Es la parte de la huella de una unidad que detecta un cambio de redacción. Se indexa el fichero
    de la entrada (la base, la instantánea o la histórica), no el de la norma base: la redacción de
    una unidad puede vivir en una instantánea.
    """

    cache: dict[str, dict[str, str]] = {}
    for norm in norms:
        ruta = getattr(norm, "path", None)
        if ruta is None:
            continue
        clave = Path(ruta).as_posix()
        if clave in cache:
            continue
        fichero = root / ruta
        if not fichero.is_file():
            cache[clave] = {}
            continue
        try:
            texto = fichero.read_text(encoding="utf-8")
        except OSError:
            cache[clave] = {}
            continue
        cache[clave] = {
            precepto.id: _texto_huella(precepto.text)
            for precepto in lg_backlog.index_preceptos(texto)
        }
    indices: dict[str, dict[str, str]] = {}
    for norm in norms:
        ruta = getattr(norm, "path", None)
        indices[norm.id] = cache.get(Path(ruta).as_posix(), {}) if ruta is not None else {}
    return indices


def _declaraciones(norms: Sequence[Any]) -> dict[tuple[str, str, str | None], list[Any]]:
    """Unidades que cada entrada no base declara en `use_for`.

    Clave `(norma base, precepto, apartado)`. Un `use_for` sin apartado declara el precepto entero
    (`apartado=None`); con apartado declara solo ese. Los apartados son los de LG19, no una lectura
    nueva del BOE.
    """

    declaraciones: dict[tuple[str, str, str | None], list[Any]] = {}
    for norm in norms:
        if getattr(norm, "role", "base") == "base":
            continue
        base = getattr(norm, "snapshot_of", None) or getattr(norm, "historical_of", None)
        if not base:
            continue
        for ref in lg_backlog._use_for_preceptos(norm):
            for apartado in tuple(ref.apartados) or (None,):
                declaraciones.setdefault((base, ref.id, apartado), []).append(norm)
    return declaraciones


def _fuentes(norms: Sequence[Any], indices: dict[str, dict[str, str]]) -> list[dict[str, Any]]:
    """Las fuentes fijadas que entran en el almacén, con su rol y su índice."""

    fuentes = []
    for norm in norms:
        rol = _ROLES.get(getattr(norm, "role", "base"), ROL_BASE)
        base = getattr(norm, "snapshot_of", None) or getattr(norm, "historical_of", None)
        fuentes.append(
            {
                "id": norm.id,
                "source_id": base or norm.id,
                "rol": rol,
                "sustituye_a": base,
                "boe_id": _texto(getattr(norm, "boe_id", None)),
                "tax_year": _entero(getattr(norm, "tax_year", None)),
                "commit": _texto(getattr(norm, "commit", None)),
                "sha256": _texto(getattr(norm, "sha256", None)),
                "local_path": _texto(getattr(norm, "local_path", None)),
                "use_for": list(getattr(norm, "use_for", ()) or ()),
                "preceptos_indexados": len(indices.get(norm.id, {})),
                "suma_al_denominador": rol == ROL_BASE and bool(indices.get(norm.id)),
            }
        )
    return fuentes


def _huella_fuentes(fuentes: Sequence[dict[str, Any]]) -> str:
    """Huella del manifiesto: cambiar el sha256 de una entrada cambia la huella."""

    lineas = [
        "|".join(
            [
                str(fuente["id"]),
                fuente["rol"],
                fuente["sha256"] or "",
                fuente["commit"] or "",
                str(fuente["preceptos_indexados"]),
            ]
        )
        for fuente in fuentes
    ]
    return hashlib.sha256("\n".join(sorted(lineas)).encode("utf-8")).hexdigest()


def _anotaciones(ajenos: Sequence[dict]) -> dict[tuple[str | None, str | None], dict[str, Any]]:
    """Anotaciones de otros módulos por `(boe_id, article)`."""

    anotaciones: dict[tuple[str | None, str | None], dict[str, Any]] = {}
    for event in ajenos:
        clave = (_texto(event.get("boe_id")), _texto(event.get("article")))
        entrada = anotaciones.setdefault(clave, {"total": 0, "por_kind": {}, "evidencia": []})
        entrada["total"] += 1
        kind = _texto(event.get("kind")) or "desconocido"
        entrada["por_kind"][kind] = entrada["por_kind"].get(kind, 0) + 1
        for item in _lista(event.get("evidence")):
            if isinstance(item, str) and item not in entrada["evidencia"]:
                entrada["evidencia"].append(item)
    for entrada in anotaciones.values():
        entrada["por_kind"] = dict(sorted(entrada["por_kind"].items()))
        entrada["evidencia"] = _muestra(entrada["evidencia"], MAX_ANOTACIONES)
    return anotaciones


def _evidencia_de_unidad(
    local_path: str | None,
    article: str,
    version: dict[str, Any],
    referencias: Sequence[str],
) -> list[str]:
    """Evidencia del evento: fuente fijada, commit y hasta seis `fichero:línea` de módulos."""

    evidencia: list[str] = []
    if local_path:
        evidencia.append(f"{local_path}#{article}")
    if version["commit"] and COMMIT_RE.match(version["commit"]):
        evidencia.append(f"commit:{version['commit']}")
    for referencia in _muestra(referencias, MAX_EVIDENCIA_EVENTO):
        if referencia not in evidencia:
            evidencia.append(referencia)
    return evidencia


def _proyeccion_hoja(apartado: dict[str, Any], huella_texto: str | None) -> dict[str, Any]:
    """Lo que entra en la huella de una hoja: estado del inventario, nunca números de línea."""

    return {
        "nivel": NIVEL_APARTADO,
        "texto": huella_texto,
        "estado_inventario": apartado.get("status"),
        "precision": apartado.get("evidence_precision"),
        "formalizado_en": _rutas(apartado.get("formalized_in") or []),
        "excluido_por": _rutas(apartado.get("excluded_by") or []),
    }


def _proyeccion_contenedor(entry: dict[str, Any], huella_texto: str | None) -> dict[str, Any]:
    """Lo que entra en la huella de un contenedor: los estados de sus apartados."""

    return {
        "nivel": NIVEL_ARTICULO,
        "texto": huella_texto,
        "estado_inventario": entry.get("status"),
        "apartados": [
            [apartado.get("id"), apartado.get("status")]
            for apartado in entry.get("apartados") or []
        ],
    }


def _resumen(proyeccion: dict[str, Any], record: dict[str, Any]) -> dict[str, Any]:
    """Vista compacta de la proyección: es lo que se compara para nombrar los cambios."""

    resumen: dict[str, Any] = {
        "nivel": proyeccion["nivel"],
        "texto": proyeccion["texto"],
        "estado_inventario": proyeccion["estado_inventario"],
    }
    if proyeccion["nivel"] == NIVEL_APARTADO:
        resumen["precision"] = proyeccion["precision"]
        resumen["evidencia_de_formalizacion"] = _huella(proyeccion["formalizado_en"])
        resumen["evidencia_de_exclusion"] = _huella(proyeccion["excluido_por"])
    else:
        resumen["apartados"] = proyeccion["apartados"]
    resumen["modulos"] = list(record["modulos"])
    resumen["gaps"] = list(record["gaps"])
    resumen["review_required"] = bool(record["review_required"])
    return resumen


def _datos_hoja(entry: dict[str, Any], apartado: dict[str, Any]) -> dict[str, Any]:
    formalizado = [item for item in apartado.get("formalized_in") or [] if isinstance(item, str)]
    citado = [item for item in apartado.get("cited_in") or [] if isinstance(item, str)]
    return {
        "nivel": NIVEL_APARTADO,
        "precepto": entry["id"],
        "apartado": apartado.get("id"),
        "titulo": entry.get("title") or "",
        "estado_inventario": apartado.get("status"),
        "eje": lg_backlog._EJE_APARTADO.get(apartado.get("status"), "sin_evidencia"),
        "precision": apartado.get("evidence_precision"),
        "gaps": sorted(entry.get("gaps") or []),
        "clasificacion": {
            eje: valores
            for eje, valores in (entry.get("classification") or {}).items()
            if valores
        },
        "formalizado_en": _muestra(formalizado, MAX_EVIDENCIA_DATOS),
        "formalizado_total": len(formalizado),
        "declarado_en": list(apartado.get("declared_in") or []),
        "citado_en": _muestra(citado, MAX_EVIDENCIA_DATOS),
        "citado_total": len(citado),
        "excluido_por": list(apartado.get("excluded_by") or []),
        "modulos": list(entry.get("modules") or []),
        "planificado": list(entry.get("planned") or []),
        "lineas": [entry.get("line_start"), entry.get("line_end")],
    }


def _datos_contenedor(entry: dict[str, Any]) -> dict[str, Any]:
    apartados = entry.get("apartados") or []
    return {
        "nivel": NIVEL_ARTICULO,
        "precepto": entry["id"],
        "titulo": entry.get("title") or "",
        "estado_inventario": entry.get("status"),
        "eje": lg_backlog._EJE_POR_ESTADO.get(entry.get("status"), "sin_evidencia"),
        "apartados": [
            {
                "id": apartado.get("id"),
                "estado": apartado.get("status"),
                "eje": lg_backlog._EJE_APARTADO.get(apartado.get("status"), "sin_evidencia"),
                "precision": apartado.get("evidence_precision"),
            }
            for apartado in apartados
        ],
        "resumen": {
            "apartados": len(apartados),
            "formalizados": sum(1 for item in apartados if item.get("status") == "formalizado"),
        },
        "gaps": sorted(entry.get("gaps") or []),
        "modulos": list(entry.get("modules") or []),
        "planificado": list(entry.get("planned") or []),
        "lineas": [entry.get("line_start"), entry.get("line_end")],
    }


def _motivo_no_cuenta(
    hoja: bool, version: dict[str, Any], vigente: bool, referencia: str, apartados: int
) -> str | None:
    """Por qué una unidad no entra en el denominador. `None` si cuenta."""

    if not hoja:
        return f"{MOTIVO_CONTENEDOR}:{apartados}"
    if version["rol"] == ROL_HISTORICA:
        ejercicio = version["tax_year"]
        if ejercicio is None:
            return "redaccion_historica"
        return f"redaccion_historica:{ejercicio}"
    if not vigente:
        return f"redaccion_sustituida_por:{referencia}"
    return None


def _candidatas(
    base: Any,
    declaraciones: dict[tuple[str, str, str | None], list[Any]],
    source_id: str,
    article: str,
    apartado_id: str | None,
) -> list[Any]:
    """Entradas del manifiesto que pueden sostener la redacción de una unidad.

    La entrada base siempre está; después las que declaran la unidad en `use_for`, primero al
    apartado exacto y luego al precepto entero. El orden es fijo (base, apartado, precepto), que es
    lo que mantiene la clave y la huella deterministas.
    """

    candidatas = [base]
    vistas = {getattr(base, "id", None)}
    for clave in ((source_id, article, apartado_id), (source_id, article, None)):
        for entrada in declaraciones.get(clave, []):
            if entrada.id in vistas:
                continue
            vistas.add(entrada.id)
            candidatas.append(entrada)
    return candidatas


def _registro(
    *,
    source_id: str,
    boe_id: str | None,
    article: str,
    unit_path: Sequence[str],
    nivel: str,
    entrada: Any,
    entradas: Sequence[str],
    version: dict[str, Any],
    vigente: bool,
    proyeccion: dict[str, Any],
    datos: dict[str, Any],
    review_required: bool,
    modulos: Sequence[str],
    gaps: Sequence[str],
    referencias: Sequence[str],
    ingesta: dict[str, Any],
) -> dict[str, Any]:
    """Registro del almacén: identidad, huella, proyección compacta, datos y evidencia."""

    unidad_id = unidad_id_de(article, unit_path)
    record: dict[str, Any] = {
        "clave": clave_de(
            source_id,
            version,
            unidad_id,
            entradas,
        ),
        "source_id": source_id,
        "boe_id": boe_id,
        "article": article,
        "unit_path": list(unit_path),
        "unidad_id": unidad_id,
        "nivel": nivel,
        "version": {
            "entradas": list(entradas),
            "rol": version["rol"],
            "tax_year": version["tax_year"],
            "commit": version["commit"],
            "sha256": version["sha256"],
        },
        "vigente": bool(vigente),
        "huella_texto": proyeccion["texto"],
        "review_required": bool(review_required),
        "modulos": list(modulos),
        "gaps": list(gaps),
        "datos": datos,
        "ingesta": ingesta,
        "evidence": _evidencia_de_unidad(
            _texto(getattr(entrada, "local_path", None)), article, version, referencias
        ),
    }
    record["resumen"] = _resumen(proyeccion, record)
    record["huella"] = _huella(
        {
            "clave_version": _clave_version(source_id, version, entradas),
            "unidad": unidad_id,
            "proyeccion": proyeccion,
        }
    )
    return record


def _finalizar(record: dict[str, Any]) -> dict[str, Any]:
    """Cierra un registro: resuelve `cuenta`/`motivo_no_cuenta` y quita las marcas internas."""

    hoja = bool(record.pop("_hoja", False))
    referencia = str(record.pop("_referencia", record["version"]["entradas"][0]))
    apartados = 0 if hoja else int((record["datos"].get("resumen") or {}).get("apartados", 0))
    motivo = _motivo_no_cuenta(
        hoja=hoja,
        version={
            "rol": record["version"]["rol"],
            "tax_year": record["version"]["tax_year"],
            "commit": record["version"]["commit"],
            "sha256": record["version"]["sha256"],
        },
        vigente=record["vigente"],
        referencia=referencia,
        apartados=apartados,
    )
    record["cuenta"] = motivo is None
    record["motivo_no_cuenta"] = motivo
    return record


def _corpus(root: Path, ajenos: Sequence[dict]) -> dict[str, Any]:
    """Unidades del corpus con su versión y su estado de inventario. Solo lee y reutiliza LG19."""

    root = Path(root)
    _requiere_lg19()
    norms = lg_backlog.load_manifest(root)
    if not norms:
        return {
            "unidades": [],
            "fuentes": [],
            "versiones": [],
            "preceptos": 0,
            "manifiesto": {"fuentes": 0, "huella": None},
            "anotadas": 0,
            "limites": ["sources/MANIFEST.json ausente o ilegible: no hay inventario maestro"],
        }

    inventario = lg_backlog.build_inventory(root, list(ajenos))
    indices = _indices_de_texto(root, norms)
    fuentes = _fuentes(norms, indices)
    por_id = {norm.id: norm for norm in norms}
    anotaciones = _anotaciones(ajenos)
    declaraciones = _declaraciones(norms)

    registros: dict[str, dict[str, Any]] = {}
    anotadas: set[tuple[str | None, str | None]] = set()

    for entry in inventario["preceptos"]:
        source_id = entry["norm_id"]
        base = por_id.get(source_id)
        if base is None:  # pragma: no cover - `build_inventory` solo indexa normas del manifiesto
            continue
        article = entry["id"]
        boe_id = _texto(entry.get("boe_id")) or _texto(getattr(base, "boe_id", None))
        review = bool(entry.get("review_required"))
        modulos = [module for module in entry.get("modules") or [] if isinstance(module, str)]
        gaps = sorted(entry.get("gaps") or [])
        ingesta = anotaciones.get((boe_id, article)) or {
            "total": 0,
            "por_kind": {},
            "evidencia": [],
        }
        if ingesta["total"]:
            anotadas.add((boe_id, article))
        apartados = entry.get("apartados") or []
        if not apartados:  # pragma: no cover - `_apartados_of` siempre devuelve al menos `unico`
            apartados = [{"id": "unico", "status": entry.get("status")}]
        numerados = [apartado for apartado in apartados if apartado.get("id") != "unico"]
        referencia = _texto(entry.get("source_entry")) or source_id

        # Hojas: una por apartado, o una de nivel artículo cuando el precepto no los numera.
        hojas: list[dict[str, Any] | None] = list(numerados) or [None]
        for apartado in hojas:
            apartado_id = apartado.get("id") if apartado is not None else None
            unit_path = [] if apartado_id in (None, "unico") else [apartado_id]
            nivel = NIVEL_APARTADO if unit_path else NIVEL_ARTICULO
            candidatas = _candidatas(base, declaraciones, source_id, article, apartado_id)
            entrada_referencia = referencia
            if all(getattr(norm, "id", None) != entrada_referencia for norm in candidatas):
                entrada_referencia = source_id
            vistas: set[str] = set()
            for entrada in candidatas:
                if entrada.id in vistas:
                    continue
                vistas.add(entrada.id)
                version = version_de(entrada)
                vigente = entrada.id == entrada_referencia
                huella_texto = indices.get(entrada.id, {}).get(article)
                cuerpo = apartado if apartado is not None else apartados[0]
                proyeccion = _proyeccion_hoja(cuerpo, huella_texto)
                datos = _datos_hoja(entry, cuerpo)
                record = _registro(
                    source_id=source_id,
                    boe_id=boe_id,
                    article=article,
                    unit_path=unit_path,
                    nivel=nivel,
                    entrada=entrada,
                    entradas=[entrada.id],
                    version=version,
                    vigente=vigente,
                    proyeccion=proyeccion,
                    datos=datos,
                    review_required=review,
                    modulos=modulos,
                    gaps=gaps,
                    referencias=datos["formalizado_en"] + datos["excluido_por"],
                    ingesta=ingesta,
                )
                record["_hoja"] = True
                record["_referencia"] = entrada_referencia
                existente = registros.get(record["clave"])
                if existente is None:
                    registros[record["clave"]] = record
                else:
                    if entrada.id not in existente["version"]["entradas"]:
                        existente["version"]["entradas"].append(entrada.id)
                    existente["vigente"] = existente["vigente"] or vigente

        # Contenedor: solo cuando el precepto numera apartados. Nunca cuenta.
        if not numerados:
            continue
        contenedoras = _candidatas(base, declaraciones, source_id, article, None)
        entrada_referencia = referencia
        if all(getattr(norm, "id", None) != entrada_referencia for norm in contenedoras):
            entrada_referencia = source_id
        for entrada in contenedoras:
            vigente = entrada.id == entrada_referencia
            version = version_de(entrada)
            huella_texto = indices.get(entrada.id, {}).get(article)
            proyeccion = _proyeccion_contenedor(entry, huella_texto)
            record = _registro(
                source_id=source_id,
                boe_id=boe_id,
                article=article,
                unit_path=[],
                nivel=NIVEL_ARTICULO,
                entrada=entrada,
                entradas=[entrada.id],
                version=version,
                vigente=vigente,
                proyeccion=proyeccion,
                datos=_datos_contenedor(entry),
                review_required=review,
                modulos=modulos,
                gaps=gaps,
                referencias=[],
                ingesta=ingesta,
            )
            record["_hoja"] = False
            record["_referencia"] = entrada_referencia
            existente = registros.get(record["clave"])
            if existente is None:
                registros[record["clave"]] = record
            else:
                if entrada.id not in existente["version"]["entradas"]:
                    existente["version"]["entradas"].append(entrada.id)
                existente["vigente"] = existente["vigente"] or vigente

    unidades = [_finalizar(record) for record in registros.values()]
    unidades.sort(key=lambda record: record["clave"])

    versiones: dict[str, dict[str, Any]] = {}
    for record in unidades:
        clave_version = _clave_version(
            record["source_id"],
            {
                "tax_year": record["version"]["tax_year"],
                "commit": record["version"]["commit"],
                "sha256": record["version"]["sha256"],
            },
            record["version"]["entradas"],
        )
        entrada_version = versiones.setdefault(
            clave_version,
            {
                "id": clave_version,
                "source_id": record["source_id"],
                "rol": record["version"]["rol"],
                "tax_year": record["version"]["tax_year"],
                "commit": record["version"]["commit"],
                "sha256": record["version"]["sha256"],
                "entradas": sorted(record["version"]["entradas"]),
                "unidades": 0,
                "unidades_contables": 0,
            },
        )
        entrada_version["unidades"] += 1
        entrada_version["unidades_contables"] += 1 if record["cuenta"] else 0

    return {
        "unidades": unidades,
        "fuentes": fuentes,
        "versiones": sorted(versiones.values(), key=lambda item: item["id"]),
        "preceptos": len(inventario["preceptos"]),
        "manifiesto": {"fuentes": len(fuentes), "huella": _huella_fuentes(fuentes)},
        "anotadas": len(anotadas),
        "limites": list(inventario.get("limits") or []),
    }


# --------------------------------------------------------------------------------------
# Ingestión de eventos e historial
# --------------------------------------------------------------------------------------


def _separar_eventos(events: Sequence[dict]) -> tuple[list[dict], list[dict], dict[str, Any]]:
    """Separa los eventos propios (historia) de los de los demás módulos (evidencia)."""

    propios: list[dict] = []
    ajenos: list[dict] = []
    por_kind: dict[str, int] = {}
    for event in events:
        kind = _texto(event.get("kind")) or "desconocido"
        por_kind[kind] = por_kind.get(kind, 0) + 1
        if kind == EVENT_KIND:
            propios.append(event)
        else:
            ajenos.append(event)
    resumen = {
        "recibidos": len(events),
        "propios": len(propios),
        "ajenos": len(ajenos),
        "por_kind": dict(sorted(por_kind.items())),
    }
    return propios, ajenos, resumen


def _entradas_de_historial(payload: dict[str, Any]) -> list[dict[str, Any]]:
    """Entradas de historial de un evento propio, con respaldo si no trae la lista."""

    validas = [
        entrada
        for entrada in _lista(payload.get("historial"))
        if isinstance(entrada, dict) and isinstance(entrada.get("huella"), str)
    ]
    if validas:
        return validas
    huella = payload.get("huella")
    if not isinstance(huella, str):
        return []
    return [
        {
            "huella": huella,
            "estado": payload.get("estado"),
            "version": payload.get("version"),
            "resumen": payload.get("resumen"),
        }
    ]


def _fusionar_historial(
    previas: Sequence[dict[str, Any]], nuevas: Sequence[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Une dos historiales sin perder entradas y sin repetir huellas consecutivas."""

    if not previas:
        return [dict(entrada) for entrada in nuevas]
    if not nuevas:
        return [dict(entrada) for entrada in previas]
    if len(nuevas) >= len(previas) and all(
        nueva.get("huella") == previa.get("huella")
        for nueva, previa in zip(nuevas, previas)
    ):
        return [dict(entrada) for entrada in nuevas]
    fusion = [dict(entrada) for entrada in previas]
    for entrada in nuevas:
        if fusion[-1].get("huella") != entrada.get("huella"):
            fusion.append(dict(entrada))
    return fusion


def _historial_de(
    propios: Sequence[dict],
) -> tuple[dict[str, list[dict[str, Any]]], dict[str, dict[str, Any]], int]:
    """Historial por clave e identidad de cada clave, a partir de los eventos propios."""

    historial: dict[str, list[dict[str, Any]]] = {}
    identidad: dict[str, dict[str, Any]] = {}
    descartados = 0
    for event in propios:
        payload = event.get("payload")
        if not isinstance(payload, dict):
            descartados += 1
            continue
        clave = payload.get("clave")
        if not isinstance(clave, str) or not clave:
            descartados += 1
            continue
        entradas = _entradas_de_historial(payload)
        if not entradas:
            descartados += 1
            continue
        identidad.setdefault(
            clave,
            {
                "source_id": _texto(payload.get("source_id")),
                "boe_id": _texto(event.get("boe_id")),
                "article": _texto(event.get("article")),
                "unit_path": [str(item) for item in _lista(payload.get("unit_path"))],
                "nivel": payload.get("nivel"),
                "review_required": bool(event.get("review_required")),
                "evidence": [
                    item for item in _lista(event.get("evidence")) if isinstance(item, str)
                ],
            },
        )
        historial[clave] = _fusionar_historial(historial.get(clave, []), entradas)
    return historial, identidad, descartados


def _entrada_historial(record: dict[str, Any], estado: str) -> dict[str, Any]:
    """Una entrada de historial: huella, estado, versión y resumen compacto."""

    return {
        "huella": record["huella"],
        "estado": estado,
        "version": record["version"],
        "resumen": record["resumen"],
    }


def _cambios(ultima: dict[str, Any], record: dict[str, Any]) -> list[str]:
    """Nombre de los campos que cambiaron respecto de la última entrada del historial."""

    cambios: list[str] = []
    previo = ultima.get("resumen") if isinstance(ultima.get("resumen"), dict) else {}
    actual = record["resumen"]
    for campo in sorted(set(previo) | set(actual)):
        if previo.get(campo) != actual.get(campo):
            cambios.append(campo)
    if ultima.get("version") != record["version"]:
        cambios.append("version")
    if not cambios:
        cambios.append("huella")
    return cambios


# --------------------------------------------------------------------------------------
# Almacén, delta y exportación
# --------------------------------------------------------------------------------------


def construir_almacen(
    root: Path, events: Sequence[dict] | None = None, *, cobertura: bool = False
) -> dict[str, Any]:
    """Almacén maestro: manifiesto + registros, con su delta, sus índices y sus invariantes."""

    lista = [dict(event) for event in (events or []) if isinstance(event, dict)]
    propios, ajenos, ingesta = _separar_eventos(lista)
    historial, identidad, descartados = _historial_de(propios)
    corpus = _corpus(root, ajenos)

    delta: dict[str, list[str]] = {estado: [] for estado in ESTADOS_ALMACEN}
    claves: set[str] = set()
    for record in corpus["unidades"]:
        claves.add(record["clave"])
        previas = historial.get(record["clave"]) or []
        ultima = previas[-1] if previas else None
        if ultima is None:
            estado = ESTADO_NUEVO
        elif ultima.get("huella") == record["huella"]:
            estado = ESTADO_SIN_CAMBIO
        else:
            estado = ESTADO_ACTUALIZADO
        record["estado"] = estado
        record["cambios"] = (
            [] if estado in (ESTADO_NUEVO, ESTADO_SIN_CAMBIO) else _cambios(ultima, record)
        )
        record["historial"] = (
            [dict(entrada) for entrada in previas]
            if estado == ESTADO_SIN_CAMBIO
            else [dict(entrada) for entrada in previas] + [_entrada_historial(record, estado)]
        )
        delta[estado].append(record["clave"])

    for clave in sorted(set(historial) - claves):
        ident = identidad.get(clave) or {}
        entradas = historial[clave]
        version = dict(entradas[-1].get("version") or {})
        article = ident.get("article")
        unit_path = list(ident.get("unit_path") or [])
        record = {
            "clave": clave,
            "source_id": ident.get("source_id"),
            "boe_id": ident.get("boe_id"),
            "article": article,
            "unit_path": unit_path,
            "unidad_id": unidad_id_de(article, unit_path) if article else None,
            "nivel": ident.get("nivel") or (NIVEL_APARTADO if unit_path else NIVEL_ARTICULO),
            "version": version,
            "vigente": False,
            "cuenta": False,
            "motivo_no_cuenta": MOTIVO_RETIRADA,
            "huella": entradas[-1].get("huella"),
            "huella_texto": None,
            "review_required": bool(ident.get("review_required")),
            "modulos": [],
            "gaps": [],
            "datos": None,
            "ingesta": {"total": 0, "por_kind": {}, "evidencia": []},
            "evidence": list(ident.get("evidence") or []),
            "resumen": entradas[-1].get("resumen"),
            "estado": ESTADO_RETIRADO,
            "cambios": [],
            "historial": [dict(entrada) for entrada in entradas],
        }
        delta[ESTADO_RETIRADO].append(clave)
        corpus["unidades"].append(record)

    unidades = sorted(corpus["unidades"], key=lambda record: record["clave"])
    registros = [
        _evento(record) for record in unidades if record["estado"] != ESTADO_SIN_CAMBIO
    ]

    almacen: dict[str, Any] = {
        "schema": ALMACEN_SCHEMA,
        "generated_by": GENERATED_BY,
        "manifiesto": corpus["manifiesto"],
        "fuentes": corpus["fuentes"],
        "versiones": corpus["versiones"],
        "unidades": unidades,
        "registros": registros,
        "indice": _indice(unidades),
        "delta": {
            "por_estado": {estado: len(claves_delta) for estado, claves_delta in delta.items()},
            "claves": {estado: sorted(claves_delta) for estado, claves_delta in delta.items()},
        },
        "no_doble_conteo": _no_doble_conteo(unidades, corpus["fuentes"]),
        "ingesta": {
            **ingesta,
            "descartados": descartados,
            "unidades_anotadas": corpus["anotadas"],
        },
    }
    if cobertura:
        almacen["cobertura"] = _cobertura(root, ajenos)
    almacen["invariantes"] = _invariantes(almacen, corpus["preceptos"])
    almacen["huella"] = {
        "manifiesto": corpus["manifiesto"]["huella"],
        "unidades": _huella(
            [
                [record["clave"], record["huella"]]
                for record in unidades
                if record["estado"] != ESTADO_RETIRADO
            ]
        ),
    }
    almacen["huella"]["almacen"] = _huella_almacen(almacen)
    almacen["limites"] = _limites(corpus)
    return almacen


def _huella_almacen(almacen: dict[str, Any]) -> str:
    """Huella del almacén: todo menos el propio bloque de huellas y lo que depende del historial.

    El delta no entra porque depende de la historia recibida, no del contenido; así un almacén
    reconstruido desde el manifiesto y los registros da la misma huella que el que los produjo.
    """

    cuerpo = {
        clave: valor
        for clave, valor in almacen.items()
        if clave not in ("huella", "delta", "invariantes", "cobertura", "limites")
    }
    return _huella(cuerpo)


def _indice(unidades: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Índices del almacén: por norma, por nivel, por estado de inventario y por eje."""

    por_source: dict[str, dict[str, int]] = {}
    por_nivel: dict[str, int] = {nivel: 0 for nivel in NIVELES}
    por_estado_inventario: dict[str, int] = {}
    por_eje: dict[str, int] = {}
    for record in unidades:
        fuente = por_source.setdefault(
            str(record["source_id"]), {"unidades": 0, "contables": 0, "retiradas": 0}
        )
        fuente["unidades"] += 1
        fuente["contables"] += 1 if record["cuenta"] else 0
        fuente["retiradas"] += 1 if record["estado"] == ESTADO_RETIRADO else 0
        por_nivel[record["nivel"]] = por_nivel.get(record["nivel"], 0) + 1
        datos = record.get("datos") or {}
        estado = datos.get("estado_inventario")
        if isinstance(estado, str):
            por_estado_inventario[estado] = por_estado_inventario.get(estado, 0) + 1
        eje = datos.get("eje")
        if isinstance(eje, str):
            por_eje[eje] = por_eje.get(eje, 0) + 1
    return {
        "por_source_id": dict(sorted(por_source.items())),
        "por_nivel": dict(sorted(por_nivel.items())),
        "por_estado_inventario": dict(sorted(por_estado_inventario.items())),
        "por_eje": dict(sorted(por_eje.items())),
        "unidades": len(unidades),
        "contables": sum(1 for record in unidades if record["cuenta"]),
        "retiradas": sum(1 for record in unidades if record["estado"] == ESTADO_RETIRADO),
    }


def _no_doble_conteo(
    unidades: Sequence[dict[str, Any]], fuentes: Sequence[dict[str, Any]]
) -> dict[str, Any]:
    """Las reglas que impiden contar dos veces, con lo que evitan en este corpus."""

    contenedores = [
        record
        for record in unidades
        if record["nivel"] == NIVEL_ARTICULO and not record["cuenta"]
    ]
    sustituidas = [
        record
        for record in unidades
        if not record["cuenta"]
        and str(record["motivo_no_cuenta"] or "").startswith("redaccion_")
    ]
    historicas = [
        record
        for record in unidades
        if not record["cuenta"] and record["version"]["rol"] == ROL_HISTORICA
    ]
    fundidas = [record for record in unidades if len(record["version"]["entradas"]) > 1]
    return {
        "reglas": [
            "solo cuenta la hoja: el apartado, o el artículo si el precepto no numera apartados",
            "el contenedor de un precepto con apartados publica su estado derivado y no cuenta",
            "una sola versión por unidad cuenta: la que LG19 atribuye hoy (`source_entry`)",
            "una redacción histórica se conserva y no cuenta",
            "las entradas del manifiesto con el mismo (commit, sha256) son una versión, no dos",
        ],
        "contenedores": len(contenedores),
        "redacciones_sustituidas": len(sustituidas) - len(historicas),
        "redacciones_historicas": len(historicas),
        "versiones_fundidas": len(fundidas),
        "entradas_fundidas": sum(len(record["version"]["entradas"]) for record in fundidas),
        "fuentes_fuera_del_denominador": [
            {"id": fuente["id"], "rol": fuente["rol"]}
            for fuente in fuentes
            if not fuente["suma_al_denominador"]
        ],
    }


def _cobertura(root: Path, ajenos: Sequence[dict]) -> dict[str, Any]:
    """Denominadores de la cobertura medida de `lg_backlog` (ronda 2), solo los contadores."""

    medido = lg_backlog.build_cobertura(Path(root), list(ajenos), nivel="norma")
    return {
        "schema": medido.get("schema"),
        "denominadores": medido.get("denominadores"),
        "huella": medido.get("huella"),
    }


def _invariantes(almacen: dict[str, Any], preceptos: int) -> list[dict[str, Any]]:
    """Los invariantes del esquema: cada uno se publica con su nombre y su detalle."""

    unidades = almacen["unidades"]
    comprobaciones: list[dict[str, Any]] = []

    claves = [record["clave"] for record in unidades]
    comprobaciones.append(
        {
            "id": "claves_unicas",
            "ok": len(claves) == len(set(claves)),
            "detalle": f"{len(claves)} unidades, {len(set(claves))} claves distintas",
        }
    )

    delta = almacen["delta"]["por_estado"]
    vigentes = sum(1 for record in unidades if record["estado"] != ESTADO_RETIRADO)
    suma = delta[ESTADO_NUEVO] + delta[ESTADO_ACTUALIZADO] + delta[ESTADO_SIN_CAMBIO]
    comprobaciones.append(
        {
            "id": "suma_del_delta",
            "ok": suma == vigentes and delta[ESTADO_RETIRADO] == len(unidades) - vigentes,
            "detalle": (
                f"nuevo+actualizado+sin_cambio={suma} frente a {vigentes} unidades vigentes; "
                f"retiradas={delta[ESTADO_RETIRADO]}"
            ),
        }
    )

    incoherentes = [
        record["clave"]
        for record in unidades
        if not record["historial"]
        or record["historial"][-1].get("huella") != record["huella"]
        or any(
            anterior.get("huella") == siguiente.get("huella")
            for anterior, siguiente in zip(record["historial"], record["historial"][1:])
        )
    ]
    comprobaciones.append(
        {
            "id": "historial_coherente",
            "ok": not incoherentes,
            "detalle": (
                "cada unidad cierra con su huella y ninguna repite huella consecutiva"
                if not incoherentes
                else f"{len(incoherentes)} incoherentes: {incoherentes[:MAX_EJEMPLOS]}"
            ),
        }
    )

    contables: dict[tuple[str, str], int] = {}
    for record in unidades:
        if record["cuenta"]:
            clave_unidad = (str(record["source_id"]), str(record["unidad_id"]))
            contables[clave_unidad] = contables.get(clave_unidad, 0) + 1
    dobles = sorted(clave for clave, total in contables.items() if total > 1)
    comprobaciones.append(
        {
            "id": "una_version_contable_por_unidad",
            "ok": not dobles,
            "detalle": (
                "cada unidad tiene como máximo una versión contable"
                if not dobles
                else f"{len(dobles)} unidades con dos versiones contables: {dobles[:MAX_EJEMPLOS]}"
            ),
        }
    )

    contenedores_contables = [
        record["clave"]
        for record in unidades
        if record["nivel"] == NIVEL_ARTICULO
        and isinstance(record.get("datos"), dict)
        and (record["datos"].get("resumen") or {}).get("apartados", 0) > 0
        and record["cuenta"]
    ]
    comprobaciones.append(
        {
            "id": "contenedor_no_cuenta",
            "ok": not contenedores_contables,
            "detalle": (
                "ningún contenedor entra en el denominador"
                if not contenedores_contables
                else f"{len(contenedores_contables)} contenedores contables"
            ),
        }
    )

    citas_formalizadas = [
        record["clave"]
        for record in unidades
        if isinstance(record.get("datos"), dict)
        and record["datos"].get("eje") == "cita"
        and record["datos"].get("formalizado_en")
    ]
    comprobaciones.append(
        {
            "id": "cita_no_formaliza",
            "ok": not citas_formalizadas,
            "detalle": (
                "una unidad del eje `cita` no tiene evidencia de formalización"
                if not citas_formalizadas
                else f"{len(citas_formalizadas)} citas con evidencia de formalización"
            ),
        }
    )

    sin_evidencia = [
        record["clave"]
        for record in unidades
        if record["estado"] != ESTADO_RETIRADO and not record["evidence"]
    ]
    formalizadas_sin_fichero = [
        record["clave"]
        for record in unidades
        if record["estado"] != ESTADO_RETIRADO
        and isinstance(record.get("datos"), dict)
        and record["datos"].get("eje") in ("completa", "parcial")
        and record["datos"].get("formalizado_total", 0) > 0
        and not record["datos"].get("formalizado_en")
    ]
    comprobaciones.append(
        {
            "id": "evidencia_obligatoria",
            "ok": not sin_evidencia and not formalizadas_sin_fichero,
            "detalle": (
                "toda unidad vigente lleva evidencia y toda formalizada nombra un fichero"
                if not sin_evidencia and not formalizadas_sin_fichero
                else f"sin evidencia: {sin_evidencia[:MAX_EJEMPLOS]}; "
                f"formalizadas sin fichero: {formalizadas_sin_fichero[:MAX_EJEMPLOS]}"
            ),
        }
    )

    reconstruidas: dict[str, str] = {}
    for registro in almacen["registros"]:
        payload = registro.get("payload") or {}
        reconstruidas[str(payload.get("clave"))] = str(payload.get("huella"))
    perdidas = sorted(
        record["clave"]
        for record in unidades
        if record["estado"] != ESTADO_SIN_CAMBIO
        and reconstruidas.get(record["clave"]) != record["huella"]
    )
    comprobaciones.append(
        {
            "id": "reconstruible_desde_registros",
            "ok": not perdidas,
            "detalle": (
                f"{len(reconstruidas)} registros reproducen las huellas del almacén"
                if not perdidas
                else f"{len(perdidas)} claves no se reconstruyen: {perdidas[:MAX_EJEMPLOS]}"
            ),
        }
    )

    if "cobertura" in almacen:
        comprobaciones.append(_invariante_cobertura(almacen))

    comprobaciones.append(
        {
            "id": "preceptos_indexados",
            "ok": sum(
                1
                for record in unidades
                if record["estado"] != ESTADO_RETIRADO
                and record["nivel"] == NIVEL_ARTICULO
                and ((record.get("datos") or {}).get("resumen") or {}).get("apartados", 0) > 0
            )
            <= preceptos,
            "detalle": (
                f"{preceptos} preceptos indexados por LG19; los contenedores del almacén no "
                "pueden superarlos"
            ),
        }
    )
    return comprobaciones


def _invariante_cobertura(almacen: dict[str, Any]) -> dict[str, Any]:
    """Los contables del almacén tienen que cuadrar con el denominador de la cobertura medida."""

    denominadores = (almacen.get("cobertura") or {}).get("denominadores") or {}
    contables = [record for record in almacen["unidades"] if record["cuenta"]]
    preceptos_cubiertos = {(record["source_id"], record["article"]) for record in contables}
    apartados = denominadores.get("apartados")
    preceptos = denominadores.get("preceptos")
    ok = (
        apartados is not None
        and preceptos is not None
        and len(contables) == apartados
        and len(preceptos_cubiertos) == preceptos
    )
    return {
        "id": "denominador_coincide_con_lg_backlog",
        "ok": bool(ok),
        "detalle": (
            f"unidades contables={len(contables)} frente a {apartados} apartados del denominador; "
            f"preceptos cubiertos={len(preceptos_cubiertos)} frente a {preceptos}"
        ),
    }


def _limites(corpus: dict[str, Any]) -> list[str]:
    """Límites publicados con el almacén: lo que este módulo no promete."""

    limites = list(corpus.get("limites") or [])
    limites.extend(
        [
            "La clave es (norma, versión, unidad): la versión es la entrada del manifiesto que "
            "declara la redacción, no una fecha de publicación.",
            "La huella de texto es la del precepto entero en su versión: no aísla el apartado, y "
            "un cambio de redacción en un apartado mueve la huella de todas sus hojas.",
            "La huella no lleva números de línea: el almacén detecta cambios de estado y de texto, "
            "no de maquetación de los módulos.",
            "Una unidad retirada conserva sus huellas y su última versión, pero su `datos` no se "
            "puede releer: ya no está en el manifiesto.",
            "El inventario no valida el fondo jurídico: mide inventario, evidencia y trazabilidad.",
        ]
    )
    return limites


def _evento(record: dict[str, Any]) -> dict[str, Any]:
    """Evento del contrato común de la línea para un registro del almacén."""

    version = record["version"]
    return {
        "kind": EVENT_KIND,
        "boe_id": record["boe_id"],
        "article": record["article"],
        "tax_year": version["tax_year"],
        "source_commit": version["commit"],
        "evidence": list(record["evidence"]),
        "review_required": bool(record["review_required"]),
        "payload": {
            "schema": EVENT_SCHEMA,
            "clave": record["clave"],
            "source_id": record["source_id"],
            "unidad_id": record["unidad_id"],
            "unit_path": list(record["unit_path"]),
            "nivel": record["nivel"],
            "version": dict(version),
            "estado": record["estado"],
            "cuenta": bool(record["cuenta"]),
            "motivo_no_cuenta": record["motivo_no_cuenta"],
            "huella": record["huella"],
            "huella_texto": record["huella_texto"],
            "resumen": record["resumen"],
            "historial": [dict(entrada) for entrada in record["historial"]],
            "cambios": list(record["cambios"]),
            "datos": record["datos"],
            "ingesta": dict(record["ingesta"]),
        },
    }


def _orden_de_evento(event: dict[str, Any]) -> tuple[str, str, tuple[str, ...], str]:
    payload = event["payload"]
    return (
        event["boe_id"] or "",
        event["article"] or "",
        tuple(str(item) for item in payload["unit_path"]),
        payload["clave"],
    )


def run(root: Path, events: list[dict] | None = None) -> list[dict]:
    """Contrato común: delta del inventario maestro respecto de la historia recibida."""

    datos = construir_almacen(Path(root), list(events or []))
    eventos = [
        _evento(record)
        for record in datos["unidades"]
        if record["estado"] in ESTADOS_DELTA
    ]
    eventos.sort(key=_orden_de_evento)
    return eventos


def almacen(
    root: Path, events: list[dict] | None = None, *, cobertura: bool = False
) -> dict[str, Any]:
    """Almacén maestro completo, con delta, índices, invariantes y huellas."""

    return construir_almacen(Path(root), list(events or []), cobertura=cobertura)


def exportar(
    root: Path,
    events: list[dict] | None = None,
    *,
    nivel: str = "apartado",
    norma: str | None = None,
    limite: int = 0,
    incluir_historial: bool = False,
) -> dict[str, Any]:
    """Inventario consolidado para los demás módulos: claves, versiones, estados y evidencias."""

    if nivel not in ("articulo", "apartado", "todo"):
        raise ValueError(f"nivel desconocido: {nivel}")
    datos_almacen = construir_almacen(Path(root), list(events or []))
    unidades = [
        record
        for record in datos_almacen["unidades"]
        if norma is None or record["source_id"] == norma
    ]
    if nivel == "articulo":
        unidades = [record for record in unidades if record["nivel"] == NIVEL_ARTICULO]
    elif nivel == "apartado":
        unidades = [record for record in unidades if record["nivel"] == NIVEL_APARTADO]
    seleccion = unidades[: int(limite)] if limite else unidades
    filas = []
    for record in seleccion:
        datos = record.get("datos") or {}
        fila = {
            "clave": record["clave"],
            "source_id": record["source_id"],
            "boe_id": record["boe_id"],
            "article": record["article"],
            "unit_path": list(record["unit_path"]),
            "unidad_id": record["unidad_id"],
            "nivel": record["nivel"],
            "version": dict(record["version"]),
            "cuenta": bool(record["cuenta"]),
            "motivo_no_cuenta": record["motivo_no_cuenta"],
            "estado": record["estado"],
            "estado_inventario": datos.get("estado_inventario"),
            "eje": datos.get("eje"),
            "precision": datos.get("precision"),
            "review_required": bool(record["review_required"]),
            "modulos": list(record["modulos"]),
            "gaps": list(record["gaps"]),
            "huella": record["huella"],
            "huella_texto": record["huella_texto"],
            "evidence": list(record["evidence"]),
        }
        if incluir_historial:
            fila["historial"] = [dict(entrada) for entrada in record["historial"]]
            fila["datos"] = datos
        filas.append(fila)
    exportacion = {
        "schema": EXPORT_SCHEMA,
        "generated_by": GENERATED_BY,
        "contrato": {"evento": dict(CONTRATO_EVENTO), "payload": dict(CONTRATO_PAYLOAD)},
        "huella": dict(datos_almacen["huella"]),
        "resumen": {
            "unidades": len(filas),
            "contables": sum(1 for fila in filas if fila["cuenta"]),
            "retiradas": sum(1 for fila in filas if fila["estado"] == ESTADO_RETIRADO),
            "por_nivel": {
                nombre: sum(1 for fila in filas if fila["nivel"] == nombre) for nombre in NIVELES
            },
            "delta": dict(datos_almacen["delta"]["por_estado"]),
        },
        "fuentes": datos_almacen["fuentes"],
        "versiones": datos_almacen["versiones"],
        "unidades": filas,
        "limites": datos_almacen["limites"],
        "detalle": {
            "nivel": nivel,
            "filtro_norma": norma,
            "limite": int(limite),
            "truncado": bool(limite) and len(unidades) > int(limite),
            "incluye_historial": bool(incluir_historial),
        },
    }
    exportacion["huella"]["export"] = _huella(
        [[fila["clave"], fila["huella"], fila["estado"]] for fila in filas]
    )
    return exportacion


# --------------------------------------------------------------------------------------
# Esquema comprobable y verificación
# --------------------------------------------------------------------------------------


def esquema() -> dict[str, Any]:
    """Descripción comprobable del evento y del almacén que este módulo publica."""

    return {
        "schema": ESQUEMA_SCHEMA,
        "generated_by": GENERATED_BY,
        "inventario": SCHEMA,
        "evento": {
            "campos": dict(CONTRATO_EVENTO),
            "payload": dict(CONTRATO_PAYLOAD),
            "estados_emitidos": list(ESTADOS_DELTA),
            "niveles": list(NIVELES),
            "clave": {
                "forma": "source_id|tax_year|commit|sha256[|entrada:…]|unidad_id",
                "unidad_id": "art-24 (artículo) o art-24.1 (apartado)",
                "regla": "la clave cambia con la versión o la unidad, nunca con la línea",
            },
            "huella": {
                "forma": "SHA-256 en hexadecimal minúscula de 64 caracteres",
                "entra": [
                    "el texto del precepto en esa versión",
                    "el estado de inventario y la precisión de la evidencia",
                    "los gaps y los módulos que la citan",
                    "los ficheros que la formalizan o la excluyen, sin números de línea",
                ],
                "no_entra": [
                    "números de línea",
                    "marcas de tiempo",
                    "el orden de los eventos recibidos",
                ],
            },
        },
        "almacen": {
            "schema": ALMACEN_SCHEMA,
            "claves": [
                "manifiesto",
                "fuentes",
                "versiones",
                "unidades",
                "registros",
                "indice",
                "delta",
                "no_doble_conteo",
                "ingesta",
                "invariantes",
                "huella",
                "limites",
            ],
            "invariantes": [
                "claves_unicas",
                "suma_del_delta",
                "historial_coherente",
                "una_version_contable_por_unidad",
                "contenedor_no_cuenta",
                "cita_no_formaliza",
                "evidencia_obligatoria",
                "reconstruible_desde_registros",
                "preceptos_indexados",
                "denominador_coincide_con_lg_backlog",
            ],
            "reglas_de_no_doble_conteo": [
                "una hoja por unidad contable: el contenedor no cuenta",
                "una versión por unidad: la que LG19 atribuye hoy",
                "la redacción histórica se conserva y no cuenta",
                "mismo (commit, sha256) es una versión, no dos",
            ],
        },
        "exportacion": {
            "schema": EXPORT_SCHEMA,
            "claves": [
                "contrato",
                "huella",
                "resumen",
                "fuentes",
                "versiones",
                "unidades",
                "limites",
                "detalle",
            ],
        },
    }


def validar_eventos(events: Sequence[dict]) -> list[dict[str, Any]]:
    """Comprueba la forma de los eventos contra el esquema; devuelve la lista de problemas."""

    problemas: list[dict[str, Any]] = []

    def anota(posicion: int, campo: str | None, problema: str) -> None:
        problemas.append({"evento": posicion, "campo": campo, "problema": problema})

    for posicion, event in enumerate(events):
        if not isinstance(event, dict):
            anota(posicion, None, "no es un objeto")
            continue
        if set(event) != set(CONTRATO_EVENTO):
            anota(
                posicion,
                "campos",
                f"campos {sorted(event)} frente a {sorted(CONTRATO_EVENTO)}",
            )
        if event.get("kind") != EVENT_KIND:
            anota(posicion, "kind", f"`{event.get('kind')}`")
        boe_id = event.get("boe_id")
        if boe_id is not None and not isinstance(boe_id, str):
            anota(posicion, "boe_id", "no es texto")
        article = event.get("article")
        if article is not None and not (
            isinstance(article, str) and ARTICULO_RE.match(article)
        ):
            anota(posicion, "article", f"`{article}`")
        if event.get("tax_year") is not None and not isinstance(event.get("tax_year"), int):
            anota(posicion, "tax_year", "no es entero")
        commit = event.get("source_commit")
        if commit is not None and not (isinstance(commit, str) and COMMIT_RE.match(commit)):
            anota(posicion, "source_commit", f"`{commit}`")
        evidence = event.get("evidence")
        if not isinstance(evidence, list) or not all(
            isinstance(item, str) for item in evidence
        ):
            anota(posicion, "evidence", "no es lista de cadenas")
        if not isinstance(event.get("review_required"), bool):
            anota(posicion, "review_required", "no es booleano")
        payload = event.get("payload")
        if not isinstance(payload, dict):
            anota(posicion, "payload", "no es objeto")
            continue
        if payload.get("schema") != EVENT_SCHEMA:
            anota(posicion, "payload.schema", f"`{payload.get('schema')}`")
        for campo in ("clave", "source_id", "unidad_id"):
            if not isinstance(payload.get(campo), str) or not payload.get(campo):
                anota(posicion, f"payload.{campo}", "falta")
        if payload.get("nivel") not in NIVELES:
            anota(posicion, "payload.nivel", f"`{payload.get('nivel')}`")
        if payload.get("estado") not in ESTADOS_DELTA:
            anota(posicion, "payload.estado", f"`{payload.get('estado')}`")
        unit_path = payload.get("unit_path")
        if not isinstance(unit_path, list) or not all(
            isinstance(item, str) for item in unit_path
        ):
            anota(posicion, "payload.unit_path", "no es lista de cadenas")
        huella = payload.get("huella")
        if not isinstance(huella, str) or not HUELLA_RE.match(huella):
            anota(posicion, "payload.huella", f"`{huella}`")
        unidad_id = payload.get("unidad_id")
        if isinstance(article, str) and isinstance(unidad_id, str) and not unidad_id.startswith(
            article
        ):
            anota(posicion, "payload.unidad_id", "no empieza por el artículo")
        version = payload.get("version")
        if not isinstance(version, dict):
            anota(posicion, "payload.version", "no es objeto")
        elif not isinstance(version.get("entradas"), list) or not version.get("entradas"):
            anota(posicion, "payload.version.entradas", "falta la lista de entradas")
        historial = payload.get("historial")
        if not isinstance(historial, list) or not historial:
            anota(posicion, "payload.historial", "falta el historial")
        elif not isinstance(historial[-1], dict) or historial[-1].get("huella") != huella:
            anota(posicion, "payload.historial", "no cierra con la huella del evento")
    return problemas


def verificar(
    root: Path,
    events: list[dict] | None = None,
    *,
    almacen_dato: dict[str, Any] | None = None,
    cobertura: bool = True,
) -> dict[str, Any]:
    """Reconstruye el almacén, lo compara con el guardado y comprueba todos los invariantes."""

    reconstruido = construir_almacen(Path(root), list(events or []), cobertura=cobertura)
    comprobaciones = [dict(comprobacion) for comprobacion in reconstruido["invariantes"]]

    if almacen_dato is not None:
        huella_guardada = (almacen_dato.get("huella") or {}).get("almacen")
        comprobaciones.append(
            {
                "id": "almacen_guardado_integro",
                "ok": huella_guardada == _huella_almacen(almacen_dato),
                "detalle": (
                    "la huella del fichero guardado coincide con su contenido"
                    if huella_guardada == _huella_almacen(almacen_dato)
                    else f"huella declarada={huella_guardada} "
                    f"contenido={_huella_almacen(almacen_dato)}"
                ),
            }
        )
        claves_guardadas = sorted(
            str(unidad.get("clave")) for unidad in almacen_dato.get("unidades") or []
        )
        comprobaciones.append(
            {
                "id": "almacen_guardado_coincide",
                "ok": huella_guardada == reconstruido["huella"]["almacen"]
                and claves_guardadas
                == sorted(record["clave"] for record in reconstruido["unidades"]),
                "detalle": (
                    f"guardado={huella_guardada} "
                    f"reconstruido={reconstruido['huella']['almacen']}; "
                    f"{len(claves_guardadas)} claves guardadas frente a "
                    f"{len(reconstruido['unidades'])} reconstruidas"
                ),
            }
        )
        guardado_delta = (almacen_dato.get("delta") or {}).get("por_estado", {})
        comprobaciones.append(
            {
                "id": "almacen_al_dia",
                "ok": all(
                    guardado_delta.get(estado, 0) == reconstruido["delta"]["por_estado"][estado]
                    for estado in ESTADOS_ALMACEN
                ),
                "detalle": (
                    f"delta guardado={guardado_delta} "
                    f"reconstruido={reconstruido['delta']['por_estado']}"
                ),
            }
        )

    eventos = [
        _evento(record)
        for record in reconstruido["unidades"]
        if record["estado"] in ESTADOS_DELTA
    ]
    eventos.sort(key=_orden_de_evento)
    problemas = validar_eventos(eventos)
    comprobaciones.append(
        {
            "id": "delta_cumple_el_esquema",
            "ok": not problemas,
            "detalle": (
                f"{len(eventos)} eventos válidos"
                if not problemas
                else f"{len(problemas)} problemas: {problemas[:MAX_EJEMPLOS]}"
            ),
        }
    )
    reaplicado = run(Path(root), eventos)
    comprobaciones.append(
        {
            "id": "delta_es_idempotente",
            "ok": not reaplicado,
            "detalle": (
                "reaplicar el delta no produce eventos nuevos"
                if not reaplicado
                else f"reaplicar el delta vuelve a emitir {len(reaplicado)} eventos"
            ),
        }
    )

    fallos = [
        {"id": comprobacion["id"], "detalle": comprobacion["detalle"]}
        for comprobacion in comprobaciones
        if not comprobacion["ok"]
    ]
    return {
        "schema": VERIFICACION_SCHEMA,
        "generated_by": GENERATED_BY,
        "ok": not fallos,
        "huella": reconstruido["huella"],
        "comprobaciones": comprobaciones,
        "fallos": fallos,
        "resumen": {
            "unidades": len(reconstruido["unidades"]),
            "contables": sum(1 for record in reconstruido["unidades"] if record["cuenta"]),
            "registros": len(reconstruido["registros"]),
            "delta": dict(reconstruido["delta"]["por_estado"]),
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
        for clave in ("events", "registros", "unidades"):
            if isinstance(data.get(clave), list):
                data = data[clave]
                break
        else:
            raise SystemExit(_usage_error("el fichero de eventos no trae una lista JSON"))
    if not isinstance(data, list):
        raise SystemExit(_usage_error("el fichero de eventos debe ser una lista JSON"))
    return [item for item in data if isinstance(item, dict)]


def _load_almacen(path: str | None) -> dict[str, Any] | None:
    if not path:
        return None
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise SystemExit(_usage_error(f"almacén ilegible en {path}: {error}"))
    if not isinstance(data, dict):
        raise SystemExit(_usage_error(f"el almacén de {path} no es un objeto JSON"))
    return data


def _usage_error(message: str) -> int:
    print(f"lg_inv_inventario.py: {message}", file=sys.stderr)
    return 2


def _dump(data: Any, pretty: bool) -> None:
    if pretty:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(data, ensure_ascii=False))


def _escribir(data: Any, ruta: str | None, pretty: bool) -> None:
    if not ruta or ruta == "-":
        _dump(data, pretty)
        return
    destino = Path(ruta)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(
        json.dumps(data, ensure_ascii=False, indent=2 if pretty else None) + "\n",
        encoding="utf-8",
    )


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_inv_inventario.py",
        description=(
            "Inventario maestro determinista e incremental por versión y unidad, con almacén "
            "reconstruible y exportación JSON para los demás módulos (línea INV19)."
        ),
    )
    subparsers = parser.add_subparsers(dest="comando", required=True)

    def comunes(sub: argparse.ArgumentParser) -> None:
        sub.add_argument("--root", default=".", help="raíz del repositorio (por defecto, `.`)")
        sub.add_argument(
            "--events", default=None, help="lista JSON de eventos de la línea (`-` para stdin)"
        )
        sub.add_argument("--pretty", action="store_true", help="JSON con indentación")
        sub.add_argument("--out", default=None, help="escribe el JSON en esta ruta")

    run_cmd = subparsers.add_parser("run", help="delta de eventos `inv_inventario`")
    comunes(run_cmd)
    run_cmd.add_argument(
        "--fail-on-review", action="store_true", help="sale con 1 si algún evento pide revisión"
    )

    almacen_cmd = subparsers.add_parser("almacen", help="almacén maestro completo")
    comunes(almacen_cmd)
    almacen_cmd.add_argument(
        "--cobertura",
        action="store_true",
        help="incluye los denominadores de la cobertura medida de lg_backlog",
    )

    exportar_cmd = subparsers.add_parser("exportar", help="inventario consolidado para los demás")
    comunes(exportar_cmd)
    exportar_cmd.add_argument(
        "--nivel", default="apartado", choices=("articulo", "apartado", "todo")
    )
    exportar_cmd.add_argument("--norma", default=None, help="filtra por `source_id`")
    exportar_cmd.add_argument("--limite", type=int, default=0, help="recorta la lista de unidades")
    exportar_cmd.add_argument(
        "--historial", action="store_true", help="incluye historial y datos de cada unidad"
    )

    verificar_cmd = subparsers.add_parser("verificar", help="reconstruye y comprueba el almacén")
    comunes(verificar_cmd)
    verificar_cmd.add_argument(
        "--almacen", default=None, help="almacén guardado con el que comparar"
    )
    verificar_cmd.add_argument(
        "--no-cobertura", action="store_true", help="omite el contraste con la cobertura medida"
    )

    esquema_cmd = subparsers.add_parser(
        "esquema", help="esquema comprobable del evento y del almacén"
    )
    esquema_cmd.add_argument("--pretty", action="store_true", help="JSON con indentación")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)

    if args.comando == "esquema":
        _dump(esquema(), args.pretty)
        return 0

    root = Path(args.root)

    events = _load_events(args.events)

    if args.comando == "run":
        eventos = run(root, events)
        problemas = validar_eventos(eventos)
        if problemas:
            _dump({"problemas": problemas}, args.pretty)
            return 1
        _escribir(eventos, args.out, args.pretty)
        if args.fail_on_review and any(evento["review_required"] for evento in eventos):
            return 1
        return 0

    if args.comando == "almacen":
        _escribir(almacen(root, events, cobertura=args.cobertura), args.out, args.pretty)
        return 0

    if args.comando == "exportar":
        _escribir(
            exportar(
                root,
                events,
                nivel=args.nivel,
                norma=args.norma,
                limite=args.limite,
                incluir_historial=args.historial,
            ),
            args.out,
            args.pretty,
        )
        return 0

    if args.comando == "verificar":
        informe = verificar(
            root,
            events,
            almacen_dato=_load_almacen(args.almacen),
            cobertura=not args.no_cobertura,
        )
        _escribir(informe, args.out, args.pretty)
        return 0 if informe["ok"] else 1

    return _usage_error(f"comando desconocido: {args.comando}")


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
