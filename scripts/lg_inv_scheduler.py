#!/usr/bin/env python3
"""Scheduler de unidades del inventario INV19 (INV19 10/12).

Este módulo cierra el hueco que la segunda ronda de la cola LG19 dejó dicho: las tareas sintéticas
`LG19-…` son válidas para el motor (`Task`, `TaskStore`, `task_problems`), pero el despacho real
(`build_prompt`, `find_ticket`, `thinking_of`, la puerta de lanzamiento) solo resuelve tickets de
`docs/wave*_backlog/`. Aquí se adapta una **unidad del inventario INV19** —el identificador
completo del precepto (`art-24`, `art-684-2`, `da-61`) más su `unit_path` de apartado/letra/ordinal—
a la interfaz real del scheduler y se resuelve su ticket desde el propio módulo, sin tocar
`scripts/wave2c_scheduler.py`, la cola viva ni `src/`.

Qué hace, en orden, con la historia de eventos que recibe:

1. **Valida el sobre y la fuente fijada** con el contrato común de la línea (el de LG19, que INV19
   hereda): `kind`, `boe_id`, `article`, `tax_year`, `source_commit`, `evidence`,
   `review_required` y `payload`, más `payload.source_id` y `payload.unit_path`. El `article` es el
   identificador **completo** de INV19 y se conserva tal cual: `art-684-2` no se degrada a
   `art-684`. Lo que falta o no casa con `sources/MANIFEST.json` **bloquea** la unidad; no se
   adivina.
2. **Compone el ticket de la unidad** (`INV19-<norma>-<unidad>-<ejercicio>`), su versión
   `sha256(source_id, commit, article, unit_path, tax_year, sha256)` y su registro de ticket con la
   forma que el motor real entiende (`module_name`, `target_file`, `test_file`,
   `oracle_test_file`, `articles`, `catala_metadata` congelada y su huella), para que
   `orchestrate_wave2.build_coder_prompt` / `build_oracle_prompt` / `build_auditor_prompt` emitan su
   prompt sin reescribirlos.
3. **Calcula los prerrequisitos** de la unidad (fuente fijada, unidad hoja, evidencia literal,
   spec congelada, aprobación del Planner, vigencia resuelta, cierre de revisión, destino y tests)
   con su estado (`cumple`, `pendiente` del propio plan, `bloqueado`) y su evidencia. Una tarea de
   ejecución nace `BLOCKED` mientras un prerrequisito bloqueante no se cumpla.
4. **Crea las tareas** del scheduler —Planner (F0), revisión jurídica (Auditor, F2), corrección
   (Coder, P4) y regresión (fuzz, F3)— con `brief` (nunca `feedback`: el encargo se perdería en el
   primer reintento), dependencias, ficheros propios y prioridad. **Deduplica** por id determinista
   contra la cola propia y contra el propio lote: el mismo evento dos veces no duplica tareas y un
   commit nuevo (versión nueva) sí genera trabajo nuevo.
5. **Resuelve `find_ticket`** para los tickets `INV19-…` desde el registro propio
   (`tickets.json`) con un contexto explícito (`tickets_resueltos`) que envuelve la función del
   scheduler y cae a la original para los tickets de las oleadas. El motor compartido no se edita:
   la resolución vive aquí y se documenta como tal.
6. **Simula el despacho hasta el comando de T3** (`simular`): construye el prompt real de cada
   tarea lanzable y arranca el runner con un **ejecutor falso** que captura el `t3 thread start …`
   sin lanzar un agente. La CLI no ofrece ningún camino que ejecute un `t3` de verdad.

Modo **simulación por defecto**: `run(root, events)` calcula todo, valida las tareas con las puertas
reales del scheduler y **no escribe nada**. Escribir exige `apply=True` (CLI `--apply`) y solo en los
ficheros propios (`_target/lg_inv_scheduler/cola.json` y `tickets.json`): cualquier ruta que apunte
a una cola viva (`_target/wave_state_dev.json`, `_target/wave_2c_dev.json`, …) se rechaza.

Uso:
    python3 scripts/lg_inv_scheduler.py run --events unidades.json             # simulación
    python3 scripts/lg_inv_scheduler.py run --events unidades.json --apply     # cola + tickets
    python3 scripts/lg_inv_scheduler.py simular --events unidades.json         # + comando de T3
    python3 scripts/lg_inv_scheduler.py tickets                                # registro de tickets

Código de salida: 0 sin bloqueos, 1 si algún evento queda bloqueado, 2 si los argumentos o la ruta
de escritura no son válidos.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lg_cola  # noqa: E402  (contrato de la línea: sobre, fuentes fijadas y grafo de impacto)
import normative_impact  # noqa: E402  (SHA-256 canónico y escritura atómica)
import run_wave2_queue as rq  # noqa: E402  (ejecutor, runner de T3 y ramas base)
import wave2c_scheduler as scheduler  # noqa: E402  (interfaz real del scheduler de tareas)

SCHEMA = "quod.inv.scheduler/1"
TICKETS_SCHEMA = "quod.inv.scheduler.tickets/1"
SIMULACION_SCHEMA = "quod.inv.scheduler.simulacion/1"
STATUS_SCHEMA = "quod.inv.scheduler.status/1"
KIND = "inv_scheduler"

WORK_DIR_REL = Path("_target") / "lg_inv_scheduler"
QUEUE_REL = WORK_DIR_REL / "cola.json"
TICKETS_REL = WORK_DIR_REL / "tickets.json"
MANIFEST_REL = normative_impact.MANIFEST_REL

# Rutas que este adaptador no abre nunca: las colas vivas del motor compartido.
LIVE_QUEUES = lg_cola.LIVE_QUEUES

# Formas que el adaptador reconoce de los productores de INV19.
KIND_SPEC = "inv_spec"
KIND_VIGENCIA = "inv_vigencia"

# Identificador completo de INV19: `art-24`, `art-684-2`, `da-61`, `df-unica`.
IDENT_RE = re.compile(
    r"^(?P<kind>art|da|dt|dd|df)-(?P<numero>\d{1,3}|unica)"
    r"(?:-(?P<sufijo>\d{1,3}))?(?:-(?P<cualificador>bis|ter|quater))?$"
)
#: El mismo identificador **sin anclar al final**: delante puede venir la ruta de la unidad que el
#: extractor pega con puntos (`art-24.1.a`), y detrás no puede seguir nada más.
IDENT_PREFIX_RE = re.compile(
    r"^(?P<kind>art|da|dt|dd|df)-(?P<numero>\d{1,3}|unica)"
    r"(?:-(?P<sufijo>\d{1,3}))?(?:-(?P<cualificador>bis|ter|quater))?"
)
#: Tramos que puede traer la ruta pegada al identificador (apartado, letra, ordinal, bis…).
UNIT_TRAMO_RE = re.compile(r"^(?:\d{1,3}[ºª]?|[a-z]|bis|ter|quater|quinquies|sexies|septies)$")
APARTADO_RE = re.compile(r"^\d{1,3}$")
LETRA_RE = re.compile(r"^[a-z]$")
ORDINAL_RE = re.compile(r"^\d{1,2}$")
COMMIT_RE = lg_cola.COMMIT_RE
DEPENDENCIA_RE = re.compile(
    r"^[A-Za-z0-9_.-]+#(?:art|da|dt|dd|df)-(?:\d{1,3}|unica)"
    r"(?:-\d{1,3})?(?:-[a-z]+)?(?:\.[0-9a-z]+(?:\.[0-9a-z]+){0,2})?$"
)
KIND_LABEL = {"art": "art.", "da": "DA", "dt": "DT", "dd": "DD", "df": "DF"}

# Tope de pruebas que caben en el encargo (`brief`), como en la segunda ronda de la cola LG19.
BRIEF_EVIDENCE_LIMIT = 8
# Profundidad máxima de una unidad: apartado, letra y ordinal (el grano de `lg_inv_clasifica`).
UNIT_PROFUNDIDAD = 3

ROLE_LABEL = {
    "planner": "Planner de Quod en sandbox (congela la spec de la unidad)",
    "auditor": "revisión jurídica de la unidad",
    "coder": "corrección del módulo que formaliza la unidad",
    "fuzz": "regresión diferencial de la unidad",
}

# Estados de prerrequisito.
CUMPLE = "cumple"
PENDIENTE = "pendiente"
BLOQUEADO = "bloqueado"

# Filtros con nombre propio (los de la ronda 2 de la cola LG19, con el grano de INV19).
FILTRO_CORRECCION_SIN_DESTINO = "correccion_sin_destino"
FILTRO_REGRESION_SIN_DESTINO = "regresion_sin_destino"
FILTRO_REVISION_POR_DEFECTO = "revision_por_defecto"
FILTRO_PLANNER_SANDBOX = "planner_en_sandbox"
MOTIVO_UNIDAD_NO_EJECUTABLE = "unidad_no_ejecutable"


# ---------------------------------------------------------------------------------------------
# Identificador, unidad y versión
# ---------------------------------------------------------------------------------------------


def _identificador(texto: Any) -> dict[str, Any] | None:
    """`art-24`, `LIRPF_35_2006#art-24`, `art-24.1.a` → piezas del identificador de INV19.

    No se normaliza a la clave de LG19: el identificador completo de INV19 distingue `art-684-2`
    de `art-684`, y perder el sufijo haría que dos unidades distintas compartieran ticket.

    Se aceptan las dos formas que el contrato de la línea da por buenas —el precepto suelto
    (`art-24`) y el calificado con su fuente (`LIRPF_35_2006#art-24`)— y se separa lo **derivable**:
    el extractor identifica la unidad con el precepto y su ruta pegada con puntos
    (`LIRPF_35_2006#art-24.1.a`), así que aquí se devuelve el precepto en `identifier` y la ruta en
    `unit_path`, sin inventar ni tirar nada. Si el texto no casa, `None`: el evento se bloquea.
    """
    if not isinstance(texto, str) or not texto.strip():
        return None
    texto = texto.strip()
    cuerpo = texto.split("#", 1)[1] if "#" in texto else texto
    match = IDENT_PREFIX_RE.match(cuerpo)
    if not match:
        return None
    resto = cuerpo[match.end():]
    if resto and not resto.startswith("."):
        return None
    unit_path = [tramo for tramo in resto.split(".") if tramo]
    if any(not UNIT_TRAMO_RE.match(tramo) for tramo in unit_path):
        return None
    return {
        "identifier": match.group(0),
        "raw": texto,
        "unit_path": unit_path,
        "kind": match.group("kind"),
        "numero": match.group("numero"),
        "sufijo": match.group("sufijo"),
        "cualificador": match.group("cualificador"),
    }


def cita_de(ident: Mapping[str, Any], unit_path: Sequence[str] = ()) -> str:
    """Identificador de INV19 + unidad → cita legible (`art. 24.1.a`, `DA 61.ª`, `art. 684-2.2`)."""
    kind = str(ident.get("kind") or "")
    if kind not in KIND_LABEL:
        return ".".join([str(ident.get("identifier") or "?")] + [str(t) for t in unit_path])
    if kind == "art":
        base = f"{KIND_LABEL[kind]} {ident['numero']}"
        if ident.get("sufijo"):
            base += f"-{ident['sufijo']}"
        elif ident.get("cualificador"):
            base += f" {ident['cualificador']}"
    elif ident["numero"] == "unica":
        base = f"{KIND_LABEL[kind]} única"
    else:
        base = f"{KIND_LABEL[kind]} {ident['numero']}.ª"
    ruta = ".".join(str(tramo) for tramo in unit_path)
    return f"{base}.{ruta}" if ruta else base


def normalise_unit_path(raw: Any) -> tuple[list[str] | None, str]:
    """`payload.unit_path` → ruta normalizada y, si no se puede leer, el motivo.

    El grano es el de `lg_inv_clasifica`: `[]` el precepto, `["1"]` el apartado, `["1","b"]` la
    letra y `["2","a","1"]` el ordinal. Una ruta más profunda, un tramo vacío o una letra en la
    primera posición no se interpretan: el evento se bloquea en vez de inventar la unidad.
    """
    if raw is None:
        return [], ""
    if not isinstance(raw, list):
        return None, f"unit_path_no_interpretable: `{raw!r}` no es una lista"
    ruta: list[str] = []
    for tramo in raw:
        if not isinstance(tramo, str) or not tramo.strip():
            return None, f"unit_path_no_interpretable: `{tramo!r}` no es un tramo no vacío"
        ruta.append(tramo.strip())
    if not ruta:
        return [], ""
    if len(ruta) > UNIT_PROFUNDIDAD:
        return None, (
            f"unit_path_demasiado_profundo: {'.'.join(ruta)} baja del ordinal; el grano de INV19 "
            "es apartado, letra y ordinal"
        )
    if not APARTADO_RE.match(ruta[0]):
        return None, (
            f"unit_path_no_interpretable: el primer tramo `{ruta[0]}` no es un apartado numérico"
        )
    if len(ruta) >= 2 and not LETRA_RE.match(ruta[1]):
        return None, f"unit_path_no_interpretable: el segundo tramo `{ruta[1]}` no es una letra"
    if len(ruta) >= 3 and not ORDINAL_RE.match(ruta[2]):
        return None, f"unit_path_no_interpretable: el tercer tramo `{ruta[2]}` no es un ordinal"
    return ruta, ""


def unidad_id(article: str, unit_path: Sequence[str]) -> str:
    """`art-24` + `["1","a"]` → `art-24.1.a` (la unidad, con el punto del precepto)."""
    ruta = ".".join(unit_path)
    return f"{article}.{ruta}" if ruta else article


def version_of(
    source_id: str,
    commit: str,
    article: str,
    unit_path: Sequence[str],
    tax_year: int | None,
    sha256: str = "",
) -> str:
    """Versión de una unidad: huella corta de (norma, commit, precepto, unidad, ejercicio, texto).

    Es la convención que fijó la ronda 2 de la cola LG19 (`version_of` con `source_id`) más el grano
    de INV19: `unit_path` entra en la versión porque dos apartados del mismo artículo son dos
    unidades distintas. El `sha256` de la redacción entra cuando el evento lo trae: un texto que
    cambia sin cambiar de commit es trabajo nuevo, no un duplicado.
    """
    payload = [source_id, commit, article, list(unit_path), tax_year, sha256]
    digest = normative_impact.sha256_text(json.dumps(payload, ensure_ascii=False))
    return "v" + digest[:12]


def ticket_of(spec: Mapping[str, Any]) -> str:
    """Ticket sintético de la unidad: `INV19-<norma>-<unidad>-<ejercicio>` (sin espacios)."""
    year = spec["tax_year"] if spec.get("tax_year") is not None else "na"
    return f"INV19-{spec['source_id']}-{spec['unidad_id']}-{year}"


def rule_of(source_id: str, unidad: str) -> str:
    """Clave de la regla (`rule_id`) de la unidad: `LIRPF_35_2006#art-24.1.a`."""
    return f"{source_id}#{unidad}"


# ---------------------------------------------------------------------------------------------
# Rutas de escritura propias
# ---------------------------------------------------------------------------------------------


def ruta_propia(root: Path, path: Path | None, default: Path) -> Path:
    """Ruta de escritura propia y nunca una cola viva (ValueError con el motivo si no lo es)."""
    candidate = Path(path) if path is not None else root / default
    resolved = candidate if candidate.is_absolute() else (root / candidate)
    resolved = resolved.resolve()
    root_resolved = root.resolve()
    work = (root_resolved / WORK_DIR_REL).resolve()
    for live in LIVE_QUEUES:
        if resolved == (root_resolved / live).resolve():
            raise ValueError(
                f"`{resolved}` es una cola viva ({live.as_posix()}): este adaptador no la toca"
            )
    if resolved.name in {live.name for live in LIVE_QUEUES}:
        raise ValueError(f"`{resolved}` se llama como una cola viva: este adaptador no la toca")
    if work not in resolved.parents and resolved != work:
        raise ValueError(
            f"`{resolved}` queda fuera de {WORK_DIR_REL.as_posix()}: la cola y el registro de "
            "tickets propios viven ahí y en ningún otro sitio"
        )
    return resolved


def _ruta_problema(path: Any) -> str:
    """Motivo por el que una ruta de `files_owned` no vale (vacío si vale).

    Las reglas son las de la cola LG19: bajo `src/`, `tests/` o `docs/` y nunca un fichero que
    regenera el `merge_worker`.
    """
    if not isinstance(path, str) or not path.strip():
        return f"ruta_no_valida: `{path!r}` no es una ruta"
    candidate = path.strip().replace("\\", "/")
    if candidate.startswith("/") or ".." in candidate.split("/"):
        return f"ruta_no_valida: `{candidate}` sale del repositorio"
    for forbidden in scheduler.F1_FORBIDDEN_FILES:
        if candidate == forbidden or (forbidden.endswith("/") and candidate.startswith(forbidden)):
            return f"ruta_no_valida: `{candidate}` lo regenera el merge_worker"
    if not candidate.startswith(("src/", "tests/", "docs/ADR/", "docs/glossary_proposals/")):
        return f"ruta_no_valida: `{candidate}` no está bajo src/, tests/ ni docs/"
    return ""


# ---------------------------------------------------------------------------------------------
# Índice de la historia: unidades, specs y vigencias
# ---------------------------------------------------------------------------------------------


def indexar(events: Sequence[Any]) -> tuple[list[Any], dict[Any, dict], dict[Any, dict]]:
    """Separa la historia en unidades, borradores de spec y resoluciones de vigencia.

    - Las unidades son los eventos que no son `inv_spec` ni `inv_vigencia`.
    - Un `inv_spec` se indexa por `payload.rule_id` **y** por `(source_id, article, unit_path)`; es
      el borrador que dice si la spec de la unidad está congelada, escalada o no arrancable.
    - Un `inv_vigencia` se indexa por `(source_id o boe_id, article, unit_path)`; su `estado` decide
      el prerrequisito `vigencia_resuelta`.
    """
    unidades: list[Any] = []
    specs: dict[Any, dict] = {}
    vigencias: dict[Any, dict] = {}
    for raw in events:
        if not isinstance(raw, Mapping):
            unidades.append(raw)
            continue
        kind = lg_cola.normalise_kind(raw.get("kind"))
        payload = raw.get("payload") if isinstance(raw.get("payload"), dict) else {}
        ruta, _ = normalise_unit_path(payload.get("unit_path"))
        article = raw.get("article") if isinstance(raw.get("article"), str) else ""
        source_id = payload.get("source_id") if isinstance(payload.get("source_id"), str) else ""
        if kind == KIND_SPEC:
            specs[(source_id, article, tuple(ruta or []))] = dict(raw)
            rule = payload.get("rule_id")
            if isinstance(rule, str) and rule:
                specs[rule] = dict(raw)
            continue
        if kind == KIND_VIGENCIA:
            key = (source_id or str(raw.get("boe_id") or ""), article, tuple(ruta or []))
            vigencias[key] = dict(raw)
            continue
        unidades.append(raw)
    return unidades, specs, vigencias


def spec_de(
    specs: Mapping[Any, dict], source_id: str, article: str, unit_path: Sequence[str]
) -> dict | None:
    """Borrador de spec de la unidad, por `rule_id` o por la terna (norma, precepto, unidad)."""
    return specs.get(rule_of(source_id, unidad_id(article, unit_path))) or specs.get(
        (source_id, article, tuple(unit_path))
    )


def vigencia_de(
    vigencias: Mapping[Any, dict], source_id: str, article: str, unit_path: Sequence[str]
) -> dict | None:
    """Resolución de vigencia de la unidad, si el lote la trae."""
    return vigencias.get((source_id, article, tuple(unit_path)))


# ---------------------------------------------------------------------------------------------
# Validación del evento
# ---------------------------------------------------------------------------------------------


def _tax_year(raw: Any) -> tuple[int | None, str]:
    """Ejercicio del evento: `2026` o `"2026"`; cualquier otra cosa no se adivina."""
    if raw is None:
        return None, ""
    if isinstance(raw, bool):
        return None, f"tax_year_invalido: `{raw!r}` (entero o null)"
    if isinstance(raw, int):
        return raw, ""
    if isinstance(raw, str) and raw.strip().isdigit():
        return int(raw.strip()), ""
    return None, f"tax_year_invalido: `{raw!r}` (entero o null)"


def _impacto(
    root: Path,
    source_id: str,
    article: str,
    snapshot: str,
    registry_dir: Path | None,
) -> dict[str, Any]:
    """Impacto declarado en el grafo para el precepto de la unidad (informativo, no bloqueante).

    El grafo de `normative_impact` indexa preceptos de LG19, no unidades de INV19, y su clave une
    los sufijos numéricos (`art-684` para `art-684-2`). Por eso el impacto se intenta con el
    identificador completo y, si el índice no lo tiene, con su precepto base; en ningún caso
    bloquea la unidad: la autoridad sobre la unidad es el inventario y la fuente fijada.
    """
    impact = lg_cola.impact_for(
        root, source_id, article, snapshot=snapshot, registry_dir=registry_dir
    )
    impact["article_usado"] = article
    if impact.get("precepto_indexado") is False and article.startswith("art-"):
        base = "-".join(article.split("-")[:2])
        if base != article:
            fallback = lg_cola.impact_for(
                root, source_id, base, snapshot=snapshot, registry_dir=registry_dir
            )
            if fallback.get("disponible"):
                fallback["article_usado"] = base
                fallback["motivo"] = f"impacto_del_precepto_base:{base}"
                return fallback
    return impact


def _entry_por_id(
    manifest: Mapping[str, Any], boe_id: str, tax_year: int | None, source_id: str
) -> dict[str, Any] | None:
    """Entrada del `MANIFEST` con ese `id` para la misma norma y ejercicio (base o instantánea)."""
    for norm in lg_cola.manifest_norms(manifest):
        if str(norm.get("id") or "") != source_id:
            continue
        if boe_id not in (str(norm.get("boe_id") or ""), str(norm.get("id") or "")):
            continue
        if tax_year is not None and norm.get("tax_year") not in (None, tax_year):
            continue
        return norm
    return None


def validate_event(
    root: Path,
    raw: Any,
    manifest: Mapping[str, Any] | None,
    *,
    specs: Mapping[Any, dict] | None = None,
    vigencias: Mapping[Any, dict] | None = None,
    impact_snapshot: str = "",
    impact_registry: Path | None = None,
) -> dict[str, Any]:
    """Evalúa una unidad: sobre, fuente fijada, unidad, evidencia, URLs y grafo de impacto.

    Devuelve `{ok, motivos, spec}`. Con `ok=False` la unidad se bloquea y no crea tareas; los
    motivos se listan todos, no el primero, para que un reenvío se pueda arreglar de una vez.
    """
    motivos: list[str] = []
    if not isinstance(raw, Mapping):
        return {"ok": False, "motivos": ["evento_invalido: no es un objeto"], "spec": None}

    kind = lg_cola.normalise_kind(raw.get("kind"))
    if not kind:
        motivos.append(
            f"kind_invalido: `{raw.get('kind')!r}` (se espera el nombre del módulo sin `lg_`)"
        )

    boe_id = raw.get("boe_id")
    if not isinstance(boe_id, str) or not boe_id.strip():
        motivos.append("fuente_sin_identificar: falta `boe_id`")
        boe_id = ""
    else:
        boe_id = boe_id.strip()

    ident = _identificador(raw.get("article"))
    if ident is None:
        motivos.append(
            f"articulo_no_interpretable: `{raw.get('article')!r}` "
            "(usa el identificador completo: `art-24`, `art-684-2`, `da-61`, "
            "calificado con su fuente `LIRPF_35_2006#art-24` y con la ruta de la unidad "
            "pegada `LIRPF_35_2006#art-24.1.a`)"
        )
    article = str(ident["identifier"]) if ident else ""

    tax_year, year_motivo = _tax_year(raw.get("tax_year"))
    if year_motivo:
        motivos.append(year_motivo)

    source_commit = raw.get("source_commit")
    if not isinstance(source_commit, str) or not COMMIT_RE.fullmatch(source_commit.strip().lower()):
        motivos.append(f"commit_invalido: `{source_commit!r}` (40 o 64 hex en minúsculas)")
        source_commit = ""
    else:
        source_commit = source_commit.strip().lower()

    evidence = raw.get("evidence")
    if evidence is None:
        evidence = []
    if not isinstance(evidence, list):
        motivos.append(f"evidencia_invalida: `evidence` no es una lista ({type(evidence).__name__})")
        evidence = []
    else:
        cleaned: list[str] = []
        for item in evidence:
            if not isinstance(item, str) or not item.strip():
                motivos.append(f"evidencia_invalida: `{item!r}` no es una cadena con contenido")
                continue
            cleaned.append(item.strip())
        evidence = cleaned
    if not evidence:
        motivos.append("sin_evidencia: el evento no cita ninguna evidencia")

    review = raw.get("review_required", False)
    if review is None:
        review = False
    if not isinstance(review, bool):
        motivos.append(f"review_requerida_invalida: `{review!r}` (booleano)")
        review = True

    payload = raw.get("payload")
    if payload is None:
        payload = {}
    if not isinstance(payload, dict):
        motivos.append(f"payload_invalido: `payload` no es un objeto ({type(payload).__name__})")
        payload = {}

    declared_source = payload.get("source_id")
    if declared_source is not None and not isinstance(declared_source, str):
        motivos.append(f"payload_invalido: `source_id` no es una cadena ({declared_source!r})")
        declared_source = ""
    source_id = (declared_source or "").strip()

    ruta, ruta_motivo = normalise_unit_path(payload.get("unit_path"))
    if ruta_motivo:
        motivos.append(ruta_motivo)
    unit_path = ruta or []

    # La ruta puede venir pegada al identificador (`LIRPF_35_2006#art-24.1.a`, que es como la
    # publica el extractor): se usa la que se deduce, y si el sobre dice otra cosa se bloquea en vez
    # de elegir una. Así el evento nunca sale con `unit_path` y sin precepto.
    deducida = list(ident.get("unit_path") or []) if ident else []
    if deducida:
        deducida_normal, deducida_motivo = normalise_unit_path(deducida)
        if deducida_motivo:
            motivos.append(f"identificador_no_interpretable: {deducida_motivo}")
            deducida = []
        else:
            deducida = deducida_normal or []
    if deducida and unit_path and deducida != unit_path:
        motivos.append(
            f"unidad_incoherente: el identificador `{ident['raw']}` lleva la ruta "
            f"`{'.'.join(deducida)}` y `payload.unit_path` dice `{'.'.join(unit_path)}`"
        )
    elif deducida and not unit_path:
        unit_path = deducida

    declared_unidad = payload.get("unidad_id")
    if isinstance(declared_unidad, str) and article and declared_unidad.strip():
        compuesta = unidad_id(article, unit_path)
        if declared_unidad.strip() != compuesta:
            motivos.append(
                f"unidad_incoherente: `{declared_unidad}` no es `{compuesta}` "
                "(article + unit_path)"
            )

    if payload.get("estado") == "retirado":
        motivos.append("unidad_retirada: la unidad ya no está en el manifiesto y no se encola")
    if payload.get("cuenta") is False:
        motivo_no_cuenta = str(payload.get("motivo_no_cuenta") or "no cuenta para el inventario")
        motivos.append(f"unidad_no_cuenta: {motivo_no_cuenta}")

    targets: list[str] = []
    declared_targets = payload.get("targets")
    if declared_targets is not None and not isinstance(declared_targets, list):
        motivos.append("payload_invalido: `targets` no es una lista")
    elif isinstance(declared_targets, list):
        for item in declared_targets:
            problem = _ruta_problema(item)
            if problem:
                motivos.append(problem)
            else:
                targets.append(str(item).strip().replace("\\", "/"))

    declared_tests: list[str] = []
    tests_declared = payload.get("tests")
    if tests_declared is not None and not isinstance(tests_declared, list):
        motivos.append("payload_invalido: `tests` no es una lista")
    elif isinstance(tests_declared, list):
        for item in tests_declared:
            problem = _ruta_problema(item)
            if problem:
                motivos.append(problem)
            else:
                declared_tests.append(str(item).strip().replace("\\", "/"))

    depends_on: list[str] = []
    declared_deps = payload.get("depends_on")
    if declared_deps is not None and not isinstance(declared_deps, list):
        motivos.append("payload_invalido: `depends_on` no es una lista")
    elif isinstance(declared_deps, list):
        for item in declared_deps:
            if not isinstance(item, str) or not DEPENDENCIA_RE.fullmatch(item.strip()):
                motivos.append(
                    f"dependencia_invalida: `{item!r}` no es una clave `NORMA#art-N[.unidad]`"
                )
                continue
            depends_on.append(item.strip())

    for url in lg_cola.urls_in({"payload": payload, "evidence": evidence}):
        motivos.extend(lg_cola.host_problems(url))

    entry: dict[str, Any] | None = None
    local_path = ""
    if manifest is None:
        motivos.append(f"sin_manifest: no se puede leer {MANIFEST_REL.as_posix()}")
    elif boe_id:
        entry, entry_motivos = lg_cola.source_entry(manifest, boe_id, tax_year)
        motivos.extend(entry_motivos)
        if entry is not None:
            entry_id = str(entry.get("id") or "")
            if source_id and source_id != entry_id:
                # Un evento de INV19 cita la entrada que transcribe la unidad: puede ser la base o
                # su instantánea (`pre2027`). Se busca esa entrada por su id antes de decir que la
                # fuente diverge; solo si no pertenece a la misma norma es una divergencia.
                pinned_entry = _entry_por_id(manifest, boe_id, tax_year, source_id)
                if pinned_entry is None:
                    motivos.append(
                        f"fuente_divergente: el evento declara `{source_id}` y `{boe_id}` fija "
                        f"`{entry_id}`"
                    )
                else:
                    entry = pinned_entry
                    entry_id = source_id
            source_id = source_id or entry_id
            if tax_year is None and isinstance(entry.get("tax_year"), int):
                tax_year = entry["tax_year"]
            if tax_year is None:
                motivos.append(f"tax_year_desconocido: `{source_id}` no declara ejercicio")
            allowed = lg_cola.pinned_for(manifest, boe_id, tax_year)
            if allowed and source_commit not in allowed:
                motivos.append(
                    f"commit_no_fijado: `{source_commit}` no es la huella de `{source_id}` en "
                    f"{MANIFEST_REL.as_posix()} ({', '.join(sorted(allowed))})"
                )
            declared_local = entry.get("local_path")
            if not isinstance(declared_local, str) or not declared_local:
                motivos.append(f"fuente_ausente: `{source_id}` no declara `local_path`")
            elif not (root / declared_local).is_file():
                motivos.append(f"fuente_ausente: `{declared_local}` no existe en el repositorio")
            else:
                local_path = declared_local

    version_payload = payload.get("version") if isinstance(payload.get("version"), dict) else {}
    text_sha = version_payload.get("sha256") if isinstance(version_payload.get("sha256"), str) else ""
    if not text_sha:
        text_sha = str(payload.get("huella_texto") or "")

    impact: dict[str, Any] = {
        "disponible": False,
        "instantanea": None,
        "motivo": "sin_fuente",
        "article_usado": None,
        "modules": [],
        "rules": [],
        "tests": [],
        "adrs": [],
        "precepto_indexado": None,
        "evidencia": [],
    }
    if source_id and article:
        impact = _impacto(root, source_id, article, impact_snapshot, impact_registry)

    unidad = unidad_id(article, unit_path) if article else ""
    spec: dict[str, Any] = {
        "kind": kind,
        "boe_id": boe_id,
        "source_id": source_id,
        "local_path": local_path,
        "article": article,
        "article_raw": (ident or {}).get("raw")
        if isinstance(ident, dict)
        else (raw.get("article") if isinstance(raw.get("article"), str) else None),
        "unit_path": unit_path,
        "unidad_id": unidad,
        "rule_id": rule_of(source_id, unidad) if source_id and unidad else "",
        "tax_year": tax_year,
        "commit": source_commit,
        "sha256": text_sha,
        "evidence": evidence,
        "review": review,
        "payload": payload,
        "targets": targets,
        "tests_declarados": declared_tests,
        "depends_on": depends_on,
        "impact": impact,
        "version": "",
        "spec_event": spec_de(specs or {}, source_id, article, unit_path) if article else None,
        "vigencia_event": vigencia_de(vigencias or {}, source_id, article, unit_path)
        if article
        else None,
        "filtros": [],
        "motivo_revision": "",
    }
    if not motivos and source_id and article:
        spec["version"] = version_of(
            source_id, source_commit, article, unit_path, tax_year, text_sha
        )
    return {"ok": not motivos, "motivos": motivos, "spec": spec}


# ---------------------------------------------------------------------------------------------
# Prerrequisitos de la unidad
# ---------------------------------------------------------------------------------------------


def _prerrequisito(
    ident: str,
    estado: str,
    motivo: str,
    *,
    bloqueante: bool = True,
    evidencia: str = "",
) -> dict[str, Any]:
    return {
        "id": ident,
        "estado": estado,
        "bloqueante": bool(bloqueante),
        "motivo": motivo,
        "evidencia": evidencia or None,
    }


def _metadata_congelada(spec_event: Mapping[str, Any] | None) -> tuple[str, str]:
    """(`catala_metadata` congelada, huella) del borrador de spec, si su huella se puede recalcular.

    El evento de `inv_spec` viaja con los bloques de la metadata de los scopes del ticket. Solo se
    acepta como spec congelada cuando la huella recalculada de la metadata que se reconstruye es la
    que declara el evento: una metadata que no casa se deja vacía (y la tarea de ejecución queda
    bloqueada) en vez de entregarle al Coder un texto que no es el congelado.
    """
    if not isinstance(spec_event, Mapping):
        return "", ""
    payload = spec_event.get("payload") if isinstance(spec_event.get("payload"), dict) else {}
    freeze = payload.get("freeze") if isinstance(payload.get("freeze"), dict) else {}
    ticket_freeze = freeze.get("ticket") if isinstance(freeze.get("ticket"), dict) else {}
    declared = ticket_freeze.get("catala_metadata_sha256")
    declared = declared if isinstance(declared, str) else ""
    blocks = ticket_freeze.get("bloques") if isinstance(ticket_freeze.get("bloques"), list) else []
    textos = [
        block["texto"]
        for block in blocks
        if isinstance(block, dict) and isinstance(block.get("texto"), str) and block["texto"].strip()
    ]
    if not textos:
        return "", declared
    metadata = "\n\n".join(textos)
    digest = hashlib.sha256(metadata.encode("utf-8")).hexdigest()
    if declared and digest != declared:
        return "", declared
    return metadata, declared or digest


def _freeze_verificada(spec_event: Mapping[str, Any] | None) -> bool:
    """`True` si el borrador trae la spec congelada y su huella verificada."""
    if not isinstance(spec_event, Mapping):
        return False
    payload = spec_event.get("payload") if isinstance(spec_event.get("payload"), dict) else {}
    freeze = payload.get("freeze") if isinstance(payload.get("freeze"), dict) else {}
    ticket_freeze = freeze.get("ticket") if isinstance(freeze.get("ticket"), dict) else {}
    if ticket_freeze.get("estado") != "congelada" or not ticket_freeze.get("verificada"):
        return False
    # Una huella que no casa con la metadata reconstruida no es una spec congelada utilizable.
    return bool(_metadata_congelada(spec_event)[0])


def _estado_spec(spec_event: Mapping[str, Any] | None) -> str:
    payload = (spec_event or {}).get("payload") if isinstance(spec_event, Mapping) else {}
    return str((payload or {}).get("estado") or "") if isinstance(payload, dict) else ""


def _aprobada(spec_event: Mapping[str, Any] | None) -> bool:
    payload = (spec_event or {}).get("payload") if isinstance(spec_event, Mapping) else {}
    return bool((payload or {}).get("aprobado")) if isinstance(payload, dict) else False


def _needs_adr(spec_event: Mapping[str, Any] | None) -> bool:
    payload = (spec_event or {}).get("payload") if isinstance(spec_event, Mapping) else {}
    return bool((payload or {}).get("needs_adr")) if isinstance(payload, dict) else False


def _vigencia(spec: Mapping[str, Any]) -> tuple[str, str]:
    """(`estado`, `motivo`) de la resolución de vigencia de la unidad, si el lote la trae."""
    event = spec.get("vigencia_event")
    if not isinstance(event, Mapping):
        return "ausente", "el lote no trae resolución de vigencia de la unidad"
    payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
    estado = str(payload.get("estado") or "")
    motivos = [
        str(item.get("motivo"))
        for item in payload.get("bloqueos") or []
        if isinstance(item, dict) and item.get("motivo")
    ]
    return estado or "ilegible", ", ".join(motivos) or "sin bloqueos"


def _cierre_de_revision(root: Path, ticket: str) -> list[str]:
    """Motivos por los que el cierre de la revisión jurídica impide ejecutar (vacío si no hay).

    Es la lectura del motor real (`scheduler.report_blockers`): una duda con `needs_adr` o una
    comprobación en `fail` no la resuelve un reintento.
    """
    path = root / "docs" / "ticket_reports" / f"{ticket}__auditor.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    return scheduler.report_blockers(data)


def prerrequisitos(
    root: Path, spec: Mapping[str, Any], *, owned: Sequence[str], tests: Sequence[str]
) -> list[dict[str, Any]]:
    """Prerrequisitos de la unidad, con su estado y su evidencia.

    `cumple`: se puede comprobar ahora. `pendiente`: lo satisface otra tarea del propio plan (el
    Planner congela la spec y su aprobación llega por `REVIEW_OPUS`). `bloqueado`: no lo satisface
    este plan (fuente, unidad o revisión) y la tarea de ejecución no debe nacer lanzable.
    """
    items: list[dict[str, Any]] = []
    entry_ok = bool(spec["source_id"] and spec["commit"] and spec["local_path"])
    items.append(
        _prerrequisito(
            "fuente_fijada",
            CUMPLE if entry_ok else BLOQUEADO,
            "la fuente está fijada en el MANIFEST con commit y fichero"
            if entry_ok
            else "la fuente no resuelve a una entrada fijada con commit y local_path",
            evidencia=f"{MANIFEST_REL.as_posix()}#{spec['source_id']}" if spec["source_id"] else "",
        )
    )

    payload = spec.get("payload") if isinstance(spec.get("payload"), dict) else {}
    hoja = payload.get("cuenta") is not False and payload.get("estado") != "retirado"
    items.append(
        _prerrequisito(
            "unidad_hoja",
            CUMPLE if hoja else BLOQUEADO,
            "la unidad es una hoja contable del inventario"
            if hoja
            else "la unidad es contenedor, está retirada o no cuenta para el inventario",
            evidencia=f"{spec['unidad_id']} (inventario INV19)",
        )
    )

    literal = [item for item in spec["evidence"] if item.startswith("sources/")]
    items.append(
        _prerrequisito(
            "evidencia_literal",
            CUMPLE if literal else BLOQUEADO,
            "la evidencia cita el texto fijado"
            if literal
            else "la evidencia no cita ningún fichero de sources/",
            evidencia=literal[0] if literal else "",
        )
    )

    spec_event = spec.get("spec_event")
    estado_spec = _estado_spec(spec_event)
    congelada = _freeze_verificada(spec_event)
    if spec_event is None:
        estado = PENDIENTE
        motivo = "el lote no trae borrador de spec de la unidad: lo produce el Planner"
    elif estado_spec == "no_arrancable":
        estado = BLOQUEADO
        motivo = "la spec de la unidad es `no_arrancable` (sin spec congelada verificada)"
    elif congelada:
        estado = CUMPLE
        motivo = "la spec de la unidad está congelada y su huella verifica"
    else:
        estado = PENDIENTE
        motivo = f"la spec está en `{estado_spec or 'sin estado'}` y su huella no verifica"
    items.append(
        _prerrequisito(
            "spec_congelada",
            estado,
            motivo,
            evidencia=f"{spec['rule_id']} (inv_spec)" if spec.get("rule_id") else "",
        )
    )

    aprobada = _aprobada(spec_event)
    items.append(
        _prerrequisito(
            "spec_aprobada",
            CUMPLE if aprobada else PENDIENTE,
            "la spec está aprobada"
            if aprobada
            else "la spec sigue sin aprobar: la aprueba el Planner (REVIEW_OPUS), no este módulo",
            evidencia=f"{spec['rule_id']} aprobado=false",
        )
    )

    estado_vigencia, motivo_vigencia = _vigencia(spec)
    if estado_vigencia == "resuelto":
        estado, motivo = CUMPLE, "la vigencia de la unidad está resuelta"
    elif estado_vigencia == "bloqueado":
        estado, motivo = BLOQUEADO, f"vigencia bloqueada: {motivo_vigencia}"
    elif estado_vigencia == "ausente":
        estado, motivo = PENDIENTE, motivo_vigencia
    else:
        estado, motivo = PENDIENTE, f"vigencia en estado `{estado_vigencia}`: {motivo_vigencia}"
    items.append(
        _prerrequisito(
            "vigencia_resuelta", estado, motivo, evidencia=f"inv_vigencia {spec['unidad_id']}"
        )
    )

    bloqueos = _cierre_de_revision(root, ticket_of(spec))
    items.append(
        _prerrequisito(
            "cierre_de_revision",
            BLOQUEADO if bloqueos else CUMPLE,
            "; ".join(bloqueos)
            if bloqueos
            else "no hay cierre de revisión con dudas que pidan ADR ni comprobaciones en fail",
            evidencia=f"docs/ticket_reports/{ticket_of(spec)}__auditor.json" if bloqueos else "",
        )
    )

    items.append(
        _prerrequisito(
            "destino_ejecutable",
            CUMPLE if owned else BLOQUEADO,
            f"la unidad tiene {len(owned)} fichero(s) donde formalizarse"
            if owned
            else "la unidad no tiene destino ejecutable (ningún módulo la cita)",
            evidencia=owned[0] if owned else "",
        )
    )
    items.append(
        _prerrequisito(
            "tests_de_regresion",
            CUMPLE if tests else BLOQUEADO,
            f"la unidad cita {len(tests)} test(s) que pueden servir de regresión"
            if tests
            else "la unidad no cita ningún test: la regresión no sería verificable",
            evidencia=tests[0] if tests else "",
            bloqueante=False,
        )
    )
    return items


def _bloqueantes(items: Sequence[Mapping[str, Any]]) -> list[str]:
    """Ids de los prerrequisitos bloqueantes que no se cumplen."""
    return [
        str(item["id"])
        for item in items
        if item.get("bloqueante") and item.get("estado") != CUMPLE
    ]


# ---------------------------------------------------------------------------------------------
# Encargo (`brief`)
# ---------------------------------------------------------------------------------------------


def brief_of(spec: Mapping[str, Any], role: str) -> str:
    """Encargo de la tarea (campo `brief`, el que el scheduler inyecta como `## Encargo`).

    Va en `brief` y **no** en `feedback`: `build_prompt` usa `brief` como encargo y `feedback` como
    «reintento», así que un encargo en `feedback` se perdería en el primer relanzamiento (hallazgo 6
    de la ronda 2 de la cola LG19).
    """
    evidence = list(spec["evidence"])
    shown = evidence[:BRIEF_EVIDENCE_LIMIT]
    rest = len(evidence) - len(shown)
    impact = spec["impact"]
    citas = ", ".join(
        str(item.get("file")) for item in impact.get("modules") or [] if item.get("file")
    )
    ident = _identificador(spec["article"]) or {}
    parts = [
        f"INV19 — {ROLE_LABEL.get(role, role)}.",
        f"Unidad del inventario: `{spec['unidad_id']}` ({cita_de(ident, spec['unit_path'])}), "
        f"norma {spec['source_id']} ({spec['boe_id']}), ejercicio {spec['tax_year']}, "
        f"commit {spec['commit']}.",
        f"Regla: `{spec['rule_id']}`; evidencia ({len(evidence)}): "
        + " | ".join(shown)
        + (f" | … y {rest} más" if rest > 0 else ""),
    ]
    if citas:
        parts.append(f"Módulos que citan el precepto: {citas}.")
    if impact.get("tests"):
        parts.append("Tests que lo citan: " + ", ".join(str(item) for item in impact["tests"]) + ".")
    if not impact.get("disponible"):
        parts.append(f"Sin grafo de impacto: {impact.get('motivo') or 'sin_instantanea'}.")
    elif str(impact.get("motivo") or "").startswith("impacto_del_precepto_base"):
        parts.append(
            f"Impacto leído del precepto base `{impact.get('article_usado')}`: el grafo no indexa "
            "la unidad con sufijo."
        )
    if spec.get("filtros"):
        parts.append("Filtros aplicados: " + ", ".join(spec["filtros"]) + ".")
    if spec.get("motivo_revision"):
        parts.append(f"Motivo de la revisión: {spec['motivo_revision']}.")
    pendientes = [
        f"{item['id']} ({item['estado']})"
        for item in spec.get("prerrequisitos") or []
        if item.get("estado") != CUMPLE
    ]
    if pendientes:
        parts.append("Prerrequisitos sin cumplir: " + ", ".join(pendientes) + ".")
    if role == "planner":
        parts.append(
            "Trabajas en sandbox: lee el texto fijado y congela la spec de esta unidad "
            "(`catala-metadata`, umbrales y clases de entrada) sin tocar `src/`, el backlog ni "
            "`docs/`; entrega la spec y sus dudas en tu cierre, no en un commit de código."
        )
    elif role == "auditor":
        parts.append("Cierra el informe de la unidad y no toques módulos: la ejecución no es tuya.")
    elif role == "coder":
        if spec.get("owned"):
            parts.append("Ficheros que puedes tocar: " + ", ".join(spec["owned"]) + ".")
        parts.append(
            "No escribas el fichero del Oracle; el texto legal se copia literalmente de `sources/`."
        )
    elif role == "fuzz" and spec.get("tests"):
        parts.append("Tests de regresión: " + ", ".join(spec["tests"]) + ".")
    parts.append(
        "Si el BOE no sostiene la spec de la unidad, abre la duda en el cierre JSON en vez de "
        "ajustar el caso."
    )
    return " ".join(parts)


# ---------------------------------------------------------------------------------------------
# Plan de tareas
# ---------------------------------------------------------------------------------------------


def _destinos(spec: Mapping[str, Any]) -> tuple[list[str], list[str]]:
    """(ficheros donde formalizar, tests citados) de la unidad, sin duplicados."""
    impact = spec["impact"]
    module_files = [
        str(item.get("file"))
        for item in impact.get("modules") or []
        if isinstance(item, dict) and item.get("file")
    ]
    owned = sorted(dict.fromkeys(list(spec["targets"]) + module_files))
    tests = sorted(
        dict.fromkeys(
            [str(item) for item in impact.get("tests") or [] if item]
            + list(spec.get("tests_declarados") or [])
        )
    )
    return owned, tests


def _dependencias_de_evidencia(spec: Mapping[str, Any]) -> list[str]:
    """Tareas de las que depende esta unidad por `payload.depends_on`, si están en el lote.

    Sin tarea en el lote la dependencia **no se inventa** (un id colgante rompería el lanzamiento):
    la clave se informa en `payload.dependencias_sin_tarea` y la unidad se sigue encolando.
    """
    ids: list[str] = []
    sin_tarea: list[str] = []
    tickets = list(spec.get("tareas_por_ticket") or ())
    for clave in spec.get("depends_on") or []:
        norma, _, unidad = clave.partition("#")
        prefijo = f"INV19-{norma}-{unidad}-"
        candidato = next((ticket for ticket in tickets if ticket.startswith(prefijo)), "")
        if not candidato:
            sin_tarea.append(clave)
            continue
        ids.append(f"{candidato}:coder")
    spec["dependencias_sin_tarea"] = sin_tarea
    return ids


def plan_tasks(spec: Mapping[str, Any]) -> list[scheduler.Task]:
    """Tareas del scheduler para una unidad válida, con revisión aparte y ejecución con destino.

    Fases y roles son los del motor real (`PHASES`, `ROLES`): F0 Planner, F2 Auditor, F3 fuzz y P4
    Coder. El Planner nace `READY` (es el único que puede arrancar: congela la spec en sandbox); la
    revisión y la corrección nacen `BLOCKED` con sus dependencias, y la corrección lo está además
    por los prerrequisitos bloqueantes de la unidad. Sin destino no hay corrección (se escala a
    revisión jurídica) y sin tests citados no hay regresión: son los filtros de la ronda 2 de la
    cola LG19, aplicados al grano de INV19.
    """
    ticket = ticket_of(spec)
    version = spec["version"]
    base = rq.BASE_BRANCH
    planner_id = f"{ticket}:planner:{version}"
    auditor_id = f"{ticket}:auditor:{version}"
    coder_id = f"{ticket}:coder:{version}"
    fuzz_id = f"{ticket}:fuzz:{version}"

    owned, tests = _destinos(spec)
    spec["owned"] = owned
    spec["tests"] = tests
    filtros: list[str] = [FILTRO_PLANNER_SANDBOX]

    review = bool(spec["review"])
    motivo = spec.get("motivo_revision") or ("revision_pedida" if review else "")
    if not owned:
        filtros.append(FILTRO_CORRECCION_SIN_DESTINO)
        motivo = "sin_destino_ejecutable"
        if not review:
            review = True
            filtros.append(FILTRO_REVISION_POR_DEFECTO)
    elif not tests:
        filtros.append(FILTRO_REGRESION_SIN_DESTINO)

    root = Path(str(spec.get("root") or "."))
    items = prerrequisitos(root, spec, owned=owned, tests=tests)
    spec["prerrequisitos"] = items
    spec["filtros"] = filtros
    spec["motivo_revision"] = motivo
    bloqueantes = _bloqueantes(items)
    # El Planner solo nace lanzable cuando la unidad es ejecutable: si la fuente, la unidad o su
    # evidencia no se sostienen, no hay nada que congelar.
    planner_bloqueado = any(
        ident in bloqueantes
        for ident in ("fuente_fijada", "unidad_hoja", "evidencia_literal")
    )
    if planner_bloqueado:
        filtros.append(MOTIVO_UNIDAD_NO_EJECUTABLE)

    planner = scheduler.Task(
        id=planner_id,
        kind="agent",
        role="planner",
        ticket=ticket,
        phase="F0",
        priority=scheduler.PRIORITY_FIX,
        files_owned=[],
        target_branch=base,
        state="BLOCKED" if planner_bloqueado else "READY",
        branch=f"inv19/{ticket}/planner/{version}",
        brief=brief_of(spec, "planner"),
    )

    created = [planner]
    review_deps: list[str] = []
    if review:
        auditor = scheduler.Task(
            id=auditor_id,
            kind="agent",
            role="auditor",
            ticket=ticket,
            phase="F2",
            priority=scheduler.PRIORITY_AUDIT,
            depends_on=[planner_id],
            files_owned=[f"docs/ticket_reports/{ticket}__auditor.json"],
            target_branch=base,
            state="BLOCKED",
            branch=f"inv19/{ticket}/auditor/{version}",
            brief=brief_of(spec, "auditor"),
        )
        created.append(auditor)
        review_deps = [auditor_id]

    if owned:
        extra_deps = _dependencias_de_evidencia(spec)
        priority = (
            scheduler.PRIORITY_FIX
            if any(path.startswith("src/") for path in owned)
            else scheduler.PRIORITY_BACKFILL
        )
        coder = scheduler.Task(
            id=coder_id,
            kind="agent",
            role="coder",
            ticket=ticket,
            phase="P4",
            priority=priority,
            depends_on=[planner_id] + review_deps + extra_deps,
            files_owned=owned,
            target_branch=base,
            state="BLOCKED",
            branch=f"inv19/{ticket}/coder/{version}",
            brief=brief_of(spec, "coder"),
        )
        created.append(coder)
        if tests:
            created.append(
                scheduler.Task(
                    id=fuzz_id,
                    kind="mechanical",
                    role="fuzz",
                    ticket=ticket,
                    phase="F3",
                    priority=scheduler.PRIORITY_AUDIT,
                    depends_on=[coder_id],
                    files_owned=tests,
                    target_branch=base,
                    state="BLOCKED",
                    branch="",
                    brief=brief_of(spec, "fuzz"),
                )
            )
    return created


# ---------------------------------------------------------------------------------------------
# Registro de tickets: la forma que el motor real entiende
# ---------------------------------------------------------------------------------------------


def _titulo(spec: Mapping[str, Any]) -> str:
    spec_event = spec.get("spec_event") or {}
    payload = spec_event.get("payload") if isinstance(spec_event.get("payload"), dict) else {}
    ticket = payload.get("ticket") if isinstance(payload.get("ticket"), dict) else {}
    title = ticket.get("titulo")
    if isinstance(title, str) and title.strip():
        return title.strip()
    return cita_de(_identificador(spec["article"]) or {}, spec["unit_path"])


def ticket_record(spec: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    """(ticket, backlog) del registro propio, con la forma que leen los builders reales.

    El ticket se compone con los campos que usan `orchestrate_wave2.build_coder_prompt`,
    `build_oracle_prompt` y `build_auditor_prompt` (`module_name`, `target_file`, `test_file`,
    `oracle_test_file`, `articles`, `catala_metadata`, `boundary_thresholds`, `edge_classes`,
    `scopes`), más los de INV19 que identifican la unidad. El `backlog` imita a un fragmento de
    oleada (`wave`, `identifier`, `source_norm`, `freeze`, `tickets`) para que `prompt_scope`,
    `freeze_problems` y `launch_gate_problems` lean lo que esperan sin ningún caso especial.
    """
    spec_event = spec.get("spec_event") or {}
    payload = spec_event.get("payload") if isinstance(spec_event.get("payload"), dict) else {}
    ticket_ref = payload.get("ticket") if isinstance(payload.get("ticket"), dict) else {}
    metadata, metadata_sha = _metadata_congelada(spec_event)
    target_file = str(ticket_ref.get("target_file") or "")
    module_name = str(ticket_ref.get("modulo") or "")
    if not module_name and target_file:
        module_name = Path(target_file).stem
    edges = payload.get("edge_classes")
    if isinstance(edges, dict):
        edge_classes = list(edges.get("declaradas") or [])
    else:
        edge_classes = list(edges or [])
    ticket = {
        "id": ticket_of(spec),
        "title": _titulo(spec),
        "ccaa": "",
        "module_name": module_name,
        "target_file": target_file,
        "test_file": str(ticket_ref.get("test_file") or ""),
        "oracle_test_file": str(ticket_ref.get("oracle_test_file") or ""),
        "articles": [cita_de(_identificador(spec["article"]) or {}, ())],
        "scopes": list(ticket_ref.get("scopes") or []),
        "catala_metadata": metadata,
        "catala_metadata_sha256": metadata_sha,
        "boundary_thresholds": [
            item.get("valor")
            for item in payload.get("limites") or []
            if isinstance(item, dict) and item.get("valor") is not None
        ],
        "edge_classes": edge_classes,
        "depends_on": list(spec.get("depends_on") or []),
        # Datos de INV19 que no existen en una oleada y viajan con el ticket.
        "inv19": {
            "source_id": spec["source_id"],
            "article": spec["article"],
            "unit_path": list(spec["unit_path"]),
            "unidad_id": spec["unidad_id"],
            "rule_id": spec["rule_id"],
            "version": spec["version"],
            "estado_spec": _estado_spec(spec_event) or None,
            "needs_adr": _needs_adr(spec_event),
            "prerrequisitos": [item["id"] for item in spec.get("prerrequisitos") or []],
        },
    }
    if spec.get("review"):
        ticket["review_required"] = True
    backlog = {
        "path": f"{TICKETS_REL.as_posix()}#{ticket['id']}",
        "ccaa": None,
        "wave": "19",
        "tax": "",
        "tax_year": spec.get("tax_year"),
        "identifier": spec["source_id"],
        "source_norm": spec["source_id"],
        "norm_ids": [spec["source_id"]],
        "source": {
            "kind": "inv19",
            "rule_id": spec["rule_id"],
            "unit_path": list(spec["unit_path"]),
            "boe_id": spec["boe_id"],
            "commit": spec["commit"],
        },
        "freeze": {
            "catala_metadata": metadata,
            "catala_metadata_sha256": metadata_sha,
            "frozen_at": None,
        },
        "tickets": [ticket],
    }
    return ticket, backlog


def load_tickets(path: Path) -> dict[str, Any]:
    """Registro propio de tickets; un JSON ilegible no se sobrescribe en silencio."""
    if not path.is_file():
        return {"schema": TICKETS_SCHEMA, "tickets": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: el registro no es un objeto JSON; no se sobrescribe")
    if data.get("schema") not in (None, TICKETS_SCHEMA):
        raise ValueError(f"{path}: schema `{data.get('schema')}` desconocido; no se sobrescribe")
    data["schema"] = TICKETS_SCHEMA
    if not isinstance(data.get("tickets"), dict):
        data["tickets"] = {}
    return data


def _lookup_ticket(
    path: Path, ticket_id: str, records: Mapping[str, tuple[dict, dict]] | None = None
) -> tuple[dict, dict] | None:
    """(ticket, backlog) del registro propio o de los de la simulación, o `None` si no está."""
    if records and ticket_id in records:
        return records[ticket_id]
    try:
        data = load_tickets(path)
    except (OSError, ValueError, json.JSONDecodeError):
        return None
    entry = (data.get("tickets") or {}).get(ticket_id)
    if not isinstance(entry, dict):
        return None
    ticket = entry.get("ticket")
    backlog = entry.get("backlog")
    if isinstance(ticket, dict) and isinstance(backlog, dict):
        return ticket, backlog
    return None


def find_ticket(
    root: Path,
    ticket_id: str,
    *,
    tickets_path: Path | None = None,
    records: Mapping[str, tuple[dict, dict]] | None = None,
) -> tuple[dict, dict]:
    """`find_ticket` de los tickets de INV19: `(ticket, backlog)` o `RuntimeError`.

    Es la resolución que le faltaba al despacho real: el scheduler compartido resuelve tickets de
    `docs/wave*_backlog/` y levanta `RuntimeError` con un ticket sintético. Este módulo la aporta
    desde su registro propio sin editar el motor; `tickets_resueltos` la engancha en el contexto en
    el que se construye el prompt.
    """
    path = Path(tickets_path) if tickets_path is not None else Path(root) / TICKETS_REL
    found = _lookup_ticket(path, ticket_id, records)
    if found is None:
        raise RuntimeError(
            f"{ticket_id}: no está en {path} (tickets de INV19) ni en docs/wave*_backlog/"
        )
    return found


@contextlib.contextmanager
def tickets_resueltos(
    root: Path,
    *,
    tickets_path: Path | None = None,
    records: Mapping[str, tuple[dict, dict]] | None = None,
) -> Iterator[None]:
    """Contexto en el que `scheduler.find_ticket` resuelve también los tickets `INV19-…`.

    Envuelve la función del módulo del scheduler (no la edita) y cae a la original para los tickets
    de las oleadas: así `build_prompt`, `thinking_of` y la puerta de lanzamiento leen el ticket
    real de la unidad sin ningún caso especial en el motor compartido.
    """
    original = scheduler.find_ticket
    path = Path(tickets_path) if tickets_path is not None else Path(root) / TICKETS_REL

    def resolver(root_arg: Path, ticket_id: str) -> tuple[dict, dict]:
        found = _lookup_ticket(path, ticket_id, records)
        if found is not None:
            return found
        return original(root_arg, ticket_id)

    scheduler.find_ticket = resolver  # type: ignore[assignment]
    try:
        yield
    finally:
        scheduler.find_ticket = original  # type: ignore[assignment]


# ---------------------------------------------------------------------------------------------
# Prompts y despacho simulado hasta el comando de T3
# ---------------------------------------------------------------------------------------------


def planner_prompt(
    root: Path,
    task: scheduler.Task,
    worktree: Path | None,
    *,
    records: Mapping[str, tuple[dict, dict]] | None = None,
) -> str:
    """Prompt del Planner de Quod en sandbox para una unidad del inventario.

    El Planner de las oleadas congela la spec de una comunidad y su prompt sale de
    `build_planner_prompt`; una unidad de INV19 no es una comunidad. Este prompt le pide lo mismo
    —la spec congelada de la regla— con las reglas del sandbox: leer el texto fijado, no escribir
    `src/`, ni el backlog, ni `docs/`, y cerrar en su informe.
    """
    ticket, backlog = (
        find_ticket(root, task.ticket, records=records) if task.ticket else ({}, {})
    )
    inv = ticket.get("inv19") if isinstance(ticket, dict) else {}
    inv = inv if isinstance(inv, dict) else {}
    where = f"`{worktree}`" if worktree is not None else "el worktree que T3 cree para este hilo"
    source = str(backlog.get("source_norm") or inv.get("source_id") or "")
    return (
        f"# {task.id} — Planner de Quod en sandbox (INV19)\n\n"
        "Lee antes `AGENTS.md` (=CLAUDE.md) y `docs/GLOSSARY.md`. Respeta sus principios "
        "innegociables: el texto legal se copia literalmente de `sources/` y no se resume.\n\n"
        "## Encargo\n\n"
        f"{task.brief}\n\n"
        "## Reglas del sandbox\n\n"
        f"- Trabajas en {where}, rama `{task.branch}` (sale de `{task.target_branch}`).\n"
        f"- Fuente fijada: `{source}`; precepto `{inv.get('article')}`, unidad "
        f"`{inv.get('unidad_id')}` (`rule_id` `{inv.get('rule_id')}`).\n"
        "- Congela la spec de **esta** unidad: `catala-metadata` de los scopes que la implementan, "
        "umbrales de frontera (`0`, `u-0.01`, `u`, `u+0.01`) y clases de entrada.\n"
        "- No escribas en `src/`, no edites el backlog ni `docs/COVERAGE.md`, no toques "
        "`clerk.toml` y no ejecutes `clerk`: el Planner no implementa el contrato, lo congela.\n"
        "- Si el BOE no sostiene la spec o la regla es ambigua, abre la duda (`needs_adr` cuando "
        "pida ADR) en tu cierre JSON en vez de simplificarla.\n"
        "- Commitea tu entrega en esta rama; no hagas push ni cambies de rama.\n"
    )


def prompt_of(
    root: Path,
    task: scheduler.Task,
    worktree: Path | None = None,
    *,
    records: Mapping[str, tuple[dict, dict]] | None = None,
) -> str:
    """Prompt real de una tarea: el del motor para sus roles y el de sandbox para el Planner."""
    if task.role == "planner" or not task.ticket:
        return planner_prompt(root, task, worktree, records=records)
    with tickets_resueltos(root, records=records):
        return scheduler.build_prompt(root, task, worktree)


def ejecutor_falso(comandos: list[dict[str, Any]] | None = None) -> Callable[..., rq.CommandResult]:
    """Ejecutor de mentira: apunta el comando y contesta como `t3 thread start --json`.

    No lanza nada. Es el que usa `simular`, de modo que el camino se ejercita **hasta** el comando
    de T3 —incluido el `argv` exacto— sin abrir un hilo ni gastar cuota.
    """
    registrados = comandos if comandos is not None else []

    def run(argv, cwd, stdin=None, env=None) -> rq.CommandResult:
        registrados.append({"argv": [str(item) for item in argv], "cwd": str(cwd)})
        salida = {
            "threadId": f"inv19-fake-{len(registrados)}",
            "worktreePath": str(cwd),
            "status": "queued",
        }
        return rq.CommandResult(0, json.dumps(salida, ensure_ascii=False), "")

    return run


def despachar(
    root: Path,
    tasks: Sequence[scheduler.Task],
    *,
    run: Callable[..., rq.CommandResult] | None = None,
    runner: object | None = None,
    worktree: Path | None = None,
    tickets_path: Path | None = None,
    records: Mapping[str, tuple[dict, dict]] | None = None,
    thinking: str | None = None,
) -> list[dict[str, Any]]:
    """Simula el despacho de las tareas lanzables hasta el comando de T3.

    Para cada tarea: puertas reales del motor (`task_problems`), estado, prompt real y arranque del
    runner. El runner por defecto es el de T3 con el **ejecutor falso**; nunca se arranca un agente
    real desde aquí. Devuelve un registro por tarea con el `argv` capturado.
    """
    comandos: list[dict[str, Any]] = []
    runner = runner or scheduler.T3PoolRunner(
        root, run=run if run is not None else ejecutor_falso(comandos)
    )
    base = Path(worktree) if worktree is not None else Path(root)
    registros: list[dict[str, Any]] = []
    for task in tasks:
        problemas = scheduler.task_problems(task)
        if problemas:
            registros.append(
                {"tarea": task.id, "rol": task.role, "lanzada": False, "motivos": problemas}
            )
            continue
        if task.state != "READY":
            registros.append(
                {
                    "tarea": task.id,
                    "rol": task.role,
                    "lanzada": False,
                    "motivos": [f"estado_no_lanzable: `{task.state}`"],
                }
            )
            continue
        try:
            with tickets_resueltos(root, tickets_path=tickets_path, records=records):
                prompt = prompt_of(base, task, base, records=records)
                elegido = thinking or scheduler.thinking_of(
                    base, task, rq.DEFAULT_THINKING_POLICY
                )
        except (ValueError, RuntimeError) as error:
            registros.append(
                {"tarea": task.id, "rol": task.role, "lanzada": False, "motivos": [str(error)]}
            )
            continue
        titulo = f"{task.id} · {task.role}" + (" (rebase)" if task.rebase_only else "")
        resultado = runner.start(  # type: ignore[attr-defined]
            base,
            prompt,
            title=titulo,
            thinking=elegido,
            worktree_base="",
            branch="",
        )
        if getattr(runner, "calls", None):
            argv = runner.calls[-1]["argv"]  # type: ignore[attr-defined]
        elif comandos:
            argv = comandos[-1]["argv"]
        else:
            argv = []
        registros.append(
            {
                "tarea": task.id,
                "rol": task.role,
                "lanzada": bool(resultado.ok),
                "hilo": resultado.thread_id,
                "comando": argv,
                "prompt": {
                    "bytes": len(prompt),
                    "sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
                },
                "motivos": [] if resultado.ok else [resultado.output or "el runner falló"],
            }
        )
    return registros


# ---------------------------------------------------------------------------------------------
# Contrato: `run`
# ---------------------------------------------------------------------------------------------


def read_queue(path: Path) -> list[scheduler.Task]:
    """Lee la cola propia sin `flock` ni crear directorios: la simulación no escribe nada."""
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    raw = data.get("tasks") if isinstance(data, dict) else data
    if not isinstance(raw, list):
        raise ValueError("no es una lista de tareas")
    return [scheduler.Task.from_dict(item) for item in raw if isinstance(item, dict)]


def _evento(
    spec: Mapping[str, Any], accion: str, payload: Mapping[str, Any]
) -> dict[str, Any]:
    """Evento de salida del contrato INV19, con el sobre de ocho claves completo.

    Un evento nunca publica `payload.unit_path` sin `article`: un apartado sin precepto no es
    inventariable (el integrador lo rechaza, con razón). Si el precepto no se pudo interpretar, la
    ruta no se publica como inventariable y el texto original que sí se leyó queda en
    `payload.unidad_original`, para no perder el rastro de qué se bloqueó.
    """
    article = spec.get("article") or None
    ruta = list(spec.get("unit_path") or [])
    body = {
        "schema": SCHEMA,
        "accion": accion,
        "source_id": spec.get("source_id") or None,
        "unit_path": ruta if article else [],
        "unidad_id": spec.get("unidad_id") or None,
        "rule_id": spec.get("rule_id") or None,
        "ticket": ticket_of(spec) if spec.get("source_id") and spec.get("article") else None,
        "version": spec.get("version") or None,
    }
    if not article and (ruta or spec.get("article_raw")):
        body["unidad_original"] = spec.get("article_raw") or ".".join(ruta) or None
    body.update(payload)
    return lg_cola.envelope(
        kind=KIND,
        boe_id=spec.get("boe_id") or None,
        article=article,
        tax_year=spec.get("tax_year"),
        source_commit=spec.get("commit") or None,
        evidence=list(spec.get("evidence") or []),
        review_required=bool(spec.get("review")),
        payload=body,
    )


def _payload_tarea(spec: Mapping[str, Any], tarea: scheduler.Task) -> dict[str, Any]:
    return {
        "tarea": tarea.to_dict(),
        "depende_de": list(tarea.depends_on),
        "prerrequisitos": list(spec.get("prerrequisitos") or []),
        "filtros": list(spec.get("filtros") or []),
        "motivo_revision": spec.get("motivo_revision") or None,
        "dependencias_sin_tarea": list(spec.get("dependencias_sin_tarea") or []),
        "impacto": {
            "disponible": spec["impact"].get("disponible"),
            "instantanea": spec["impact"].get("instantanea"),
            "motivo": spec["impact"].get("motivo") or None,
            "article_usado": spec["impact"].get("article_usado"),
            "modules": [
                item.get("file")
                for item in spec["impact"].get("modules") or []
                if item.get("file")
            ],
            "tests": list(spec["impact"].get("tests") or []),
        },
    }


def run(
    root: Path,
    events: Sequence[Mapping[str, Any]],
    *,
    apply: bool = False,
    queue_path: Path | None = None,
    tickets_path: Path | None = None,
    impact_snapshot: str = "",
    impact_registry: Path | None = None,
) -> list[dict[str, Any]]:
    """Procesa la historia de INV19 y devuelve los eventos del scheduler (offline, sin procesos).

    Por defecto es **simulación**: valida, calcula prerrequisitos, construye las tareas, las valida
    con `scheduler.task_problems` y deduplica contra la cola propia en lectura, pero no escribe
    nada. Con `apply=True` escribe solo en las rutas propias: primero la cola con la interfaz real
    (`scheduler.TaskStore`), después el registro de tickets.

    Eventos de salida (`payload.accion`): `tarea` (una por tarea creada, con su `tarea`
    serializada), `sin_cambios` (tarea ya presente, deduplicada) y `bloqueo` (no se ha creado nada,
    con `motivos`).
    """
    root = Path(root).resolve()
    if isinstance(events, Mapping):
        events = [events]
    queue = ruta_propia(root, queue_path, QUEUE_REL)
    tickets_file = ruta_propia(root, tickets_path, TICKETS_REL)
    manifest = lg_cola.read_manifest(root)
    try:
        existentes = {task.id for task in read_queue(queue)}
    except (ValueError, json.JSONDecodeError) as error:
        raise ValueError(f"{queue}: la cola de destino no se puede leer ({error})") from error
    registro = load_tickets(tickets_file)
    registro_antes = json.dumps(registro, ensure_ascii=False, sort_keys=True)

    unidades, specs, vigencias = indexar(events)
    evaluaciones = [
        validate_event(
            root,
            raw,
            manifest,
            specs=specs,
            vigencias=vigencias,
            impact_snapshot=impact_snapshot,
            impact_registry=impact_registry,
        )
        for raw in unidades
    ]

    validos = [
        evaluation["spec"]
        for evaluation in evaluaciones
        if evaluation["ok"] and isinstance(evaluation.get("spec"), dict)
    ]
    # La misma unidad con dos versiones distintas en el mismo lote es una duda, no una carrera:
    # ninguna de las dos se encola (el resto de versiones de unidades distintas son trabajo nuevo).
    por_unidad: dict[tuple[str, str, tuple[str, ...]], set[str]] = {}
    for spec in validos:
        por_unidad.setdefault(
            (spec["source_id"], spec["article"], tuple(spec["unit_path"])), set()
        ).add(spec["version"])
    en_conflicto = {clave for clave, versiones in por_unidad.items() if len(versiones) > 1}
    tareas_por_ticket = {
        ticket_of(spec): spec
        for spec in validos
        if (spec["source_id"], spec["article"], tuple(spec["unit_path"])) not in en_conflicto
    }

    planificados: list[tuple[dict[str, Any], list[scheduler.Task]]] = []
    salidas: list[dict[str, Any]] = []

    for evaluacion in evaluaciones:
        spec = evaluacion.get("spec")
        if not evaluacion["ok"] or not isinstance(spec, dict):
            sink = dict(spec or {})
            salidas.append(_evento(sink, "bloqueo", {"motivos": list(evaluacion["motivos"])}))
            continue
        spec["root"] = str(root)
        clave = (spec["source_id"], spec["article"], tuple(spec["unit_path"]))
        if clave in en_conflicto:
            salidas.append(
                _evento(
                    spec,
                    "bloqueo",
                    {
                        "motivos": [
                            "unidad_en_conflicto: dos eventos del lote fijan versiones distintas "
                            f"de `{spec['unidad_id']}` "
                            f"({', '.join(sorted(por_unidad[clave]))})"
                        ]
                    },
                )
            )
            continue
        spec["tareas_por_ticket"] = tareas_por_ticket
        try:
            tareas = plan_tasks(spec)
        except (ValueError, TypeError) as error:
            salidas.append(_evento(spec, "bloqueo", {"motivos": [f"tarea_invalida: {error}"]}))
            continue
        problemas: list[str] = []
        for tarea in tareas:
            problemas.extend(f"{tarea.id}: {motivo}" for motivo in scheduler.task_problems(tarea))
        if problemas:
            salidas.append(
                _evento(
                    spec,
                    "bloqueo",
                    {"motivos": [f"tarea_invalida: {motivo}" for motivo in problemas]},
                )
            )
            continue
        planificados.append((spec, tareas))

    añadidas: set[str] = set()
    if apply and planificados:
        store = scheduler.TaskStore(queue)
        with store.edit() as guardadas:
            for spec, tareas in planificados:
                for tarea in tareas:
                    if guardadas.get(tarea.id) is not None:
                        continue
                    guardadas.add(tarea)
                    añadidas.add(tarea.id)

    for spec, tareas in planificados:
        ticket = ticket_of(spec)
        if apply:
            record = ticket_record(spec)
            registro.setdefault("tickets", {})[ticket] = {
                "ticket": record[0],
                "backlog": record[1],
            }
        for tarea in tareas:
            if apply:
                nueva = tarea.id in añadidas
            else:
                nueva = tarea.id not in existentes and tarea.id not in añadidas
                if nueva:
                    añadidas.add(tarea.id)
            if nueva:
                salidas.append(_evento(spec, "tarea", _payload_tarea(spec, tarea)))
            else:
                salidas.append(
                    _evento(
                        spec,
                        "sin_cambios",
                        {
                            "motivo": "duplicada: la tarea ya está en la cola",
                            "tarea_id": tarea.id,
                            "prerrequisitos": list(spec.get("prerrequisitos") or []),
                        },
                    )
                )

    if apply and planificados:
        despues = json.dumps(registro, ensure_ascii=False, sort_keys=True)
        if despues != registro_antes:
            normative_impact.write_json(tickets_file, registro)

    return salidas


def registros_de_la_simulacion(
    root: Path,
    events: Sequence[Mapping[str, Any]],
    *,
    impact_snapshot: str = "",
    impact_registry: Path | None = None,
) -> dict[str, tuple[dict, dict]]:
    """Tickets que el plan acaba de componer, en memoria, para resolver el prompt sin escribir.

    La simulación no escribe el registro (`apply=False`), así que `find_ticket` no puede leerlo del
    disco. Este mapa es el mismo `ticket_record` que se escribiría: la simulación resuelve con él y
    no deja rastro.
    """
    unidades, specs, vigencias = indexar(events)
    manifest = lg_cola.read_manifest(root)
    registros: dict[str, tuple[dict, dict]] = {}
    for raw in unidades:
        evaluacion = validate_event(
            root,
            raw,
            manifest,
            specs=specs,
            vigencias=vigencias,
            impact_snapshot=impact_snapshot,
            impact_registry=impact_registry,
        )
        spec = evaluacion.get("spec")
        if not evaluacion["ok"] or not isinstance(spec, dict):
            continue
        spec["root"] = str(root)
        try:
            plan_tasks(spec)
        except (ValueError, TypeError):
            continue
        ticket, backlog = ticket_record(spec)
        registros[ticket["id"]] = (ticket, backlog)
    return registros


def simular(
    root: Path,
    events: Sequence[Mapping[str, Any]],
    *,
    executor: Callable[..., rq.CommandResult] | None = None,
    queue_path: Path | None = None,
    tickets_path: Path | None = None,
    limit: int = 0,
    worktree: Path | None = None,
) -> dict[str, Any]:
    """Simulación completa: contrato, tareas y despacho hasta el comando de T3 con ejecutor falso.

    No escribe ni la cola ni el registro y no lanza agentes: el despacho usa un ejecutor falso por
    defecto, de modo que se ejercita el camino entero (prompt real incluido) sin abrir un hilo.
    """
    root = Path(root).resolve()
    salidas = run(
        root,
        events,
        apply=False,
        queue_path=queue_path,
        tickets_path=tickets_path,
    )
    tareas: list[scheduler.Task] = []
    for salida in salidas:
        payload = salida.get("payload") if isinstance(salida.get("payload"), dict) else {}
        if payload.get("accion") != "tarea":
            continue
        data = payload.get("tarea")
        if isinstance(data, dict):
            tareas.append(scheduler.Task.from_dict(data))
        if limit and len(tareas) >= limit:
            break
    comandos: list[dict[str, Any]] = []
    ejecutor = executor if executor is not None else ejecutor_falso(comandos)
    despachos = despachar(
        root,
        tareas,
        run=ejecutor,
        worktree=worktree,
        tickets_path=tickets_path,
        records=registros_de_la_simulacion(root, events),
    )
    return {
        "schema": SIMULACION_SCHEMA,
        "objetivo": "ejecutor_falso",
        "eventos": salidas,
        "despacho": despachos,
        "resumen": {
            "eventos": len(salidas),
            "tareas": sum(
                1 for salida in salidas if (salida.get("payload") or {}).get("accion") == "tarea"
            ),
            "bloqueos": sum(
                1 for salida in salidas if (salida.get("payload") or {}).get("accion") == "bloqueo"
            ),
            "deduplicadas": sum(
                1
                for salida in salidas
                if (salida.get("payload") or {}).get("accion") == "sin_cambios"
            ),
            "lanzadas": sum(1 for item in despachos if item.get("lanzada")),
            "no_lanzadas": sum(1 for item in despachos if not item.get("lanzada")),
            "comandos": len(comandos),
        },
    }


# ---------------------------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------------------------


def read_events(paths: Sequence[str]) -> list[dict[str, Any]]:
    """Eventos de ficheros JSON (lista u objeto con `events`/`eventos`) o JSONL; `-` es stdin."""
    eventos: list[dict[str, Any]] = []
    if not paths:
        paths = ["-"]
    for name in paths:
        text = sys.stdin.read() if name == "-" else Path(name).read_text(encoding="utf-8")
        text = text.strip()
        if not text:
            continue
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            for number, line in enumerate(text.splitlines(), start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    item = json.loads(line)
                except json.JSONDecodeError as error:
                    raise ValueError(f"{name}:{number}: JSON no válido ({error})") from error
                if isinstance(item, dict):
                    eventos.append(item)
            continue
        if isinstance(data, list):
            eventos.extend(item for item in data if isinstance(item, dict))
        elif isinstance(data, dict):
            nested = data.get("events") or data.get("eventos") or data.get("unidades")
            if isinstance(nested, list):
                eventos.extend(item for item in nested if isinstance(item, dict))
            else:
                eventos.append(data)
        else:
            raise ValueError(f"{name}: no es un objeto ni una lista de eventos")
    return eventos


def status_payload(root: Path, queue: Path | None, tickets: Path | None) -> dict[str, Any]:
    """Resumen de la cola y del registro propios (solo lectura)."""
    root = Path(root).resolve()
    queue_path = ruta_propia(root, queue, QUEUE_REL)
    tickets_path = ruta_propia(root, tickets, TICKETS_REL)
    tareas = read_queue(queue_path) if queue_path.is_file() else []
    data = load_tickets(tickets_path) if tickets_path.is_file() else {"tickets": {}}
    por_estado: dict[str, int] = {}
    for tarea in tareas:
        por_estado[tarea.state] = por_estado.get(tarea.state, 0) + 1
    return {
        "schema": STATUS_SCHEMA,
        "cola": {
            "ruta": str(queue_path),
            "existe": queue_path.is_file(),
            "tareas": len(tareas),
            "por_estado": dict(sorted(por_estado.items())),
            "tickets": sorted({tarea.ticket for tarea in tareas if tarea.ticket}),
        },
        "tickets": {
            "ruta": str(tickets_path),
            "existe": tickets_path.is_file(),
            "registrados": sorted((data.get("tickets") or {})),
        },
    }


def format_status(payload: Mapping[str, Any]) -> str:
    cola = payload["cola"]
    tickets = payload["tickets"]
    lines = [
        f"cola: {cola['tareas']} tarea(s) en {cola['ruta']}"
        + ("" if cola["existe"] else " (no existe)")
    ]
    if cola["por_estado"]:
        lines.append("  " + ", ".join(f"{k}={v}" for k, v in cola["por_estado"].items()))
    lines.append(
        f"tickets: {len(tickets['registrados'])} registrado(s) en {tickets['ruta']}"
        + ("" if tickets["existe"] else " (no existe)")
    )
    return "\n".join(lines)


def format_outputs(outputs: Sequence[Mapping[str, Any]]) -> str:
    lines: list[str] = []
    for evento in outputs:
        payload = evento.get("payload") if isinstance(evento.get("payload"), dict) else {}
        accion = payload.get("accion")
        unidad = payload.get("unidad_id") or evento.get("article") or "?"
        if accion == "tarea":
            tarea = payload.get("tarea") or {}
            estado = tarea.get("state")
            pendientes = [
                item["id"]
                for item in payload.get("prerrequisitos") or []
                if item.get("estado") != CUMPLE and item.get("bloqueante")
            ]
            extra = f" pendientes={','.join(pendientes)}" if pendientes else ""
            lines.append(
                f"[tarea] {unidad} {tarea.get('role')} {tarea.get('id')} ({estado}){extra}"
            )
        elif accion == "sin_cambios":
            lines.append(f"[sin_cambios] {unidad} {payload.get('tarea_id')}")
        else:
            motivos = "; ".join(payload.get("motivos") or [])
            lines.append(f"[bloqueo] {unidad}: {motivos}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scheduler de unidades del inventario INV19 (offline, sin cola viva)."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def common(subparser: argparse.ArgumentParser) -> None:
        subparser.add_argument("--root", default=".", help="raíz del repositorio")
        subparser.add_argument("--events", nargs="*", default=[], help="JSON/JSONL de eventos")
        subparser.add_argument(
            "--queue", default=None, help="cola propia (por defecto, la del módulo)"
        )
        subparser.add_argument("--tickets", default=None, help="registro de tickets propio")
        subparser.add_argument("--format", choices=("json", "text"), default="json")
        subparser.add_argument("--out", default=None, help="escribe el JSON en este fichero")
        subparser.add_argument("--pretty", action="store_true", help="JSON indentado")

    run_parser = sub.add_parser("run", help="traduce la historia a tareas del scheduler")
    common(run_parser)
    run_parser.add_argument("--apply", action="store_true", help="escribe cola y tickets propios")
    run_parser.add_argument("--impact-snapshot", default="", help="instantánea del registro")
    run_parser.add_argument("--impact-registry", default=None, help="directorio del registro")

    sim_parser = sub.add_parser("simular", help="run + despacho simulado hasta el comando de T3")
    common(sim_parser)
    sim_parser.add_argument("--limit", type=int, default=0, help="máximo de tareas a simular")

    tickets_parser = sub.add_parser("tickets", help="registro de tickets de INV19")
    common(tickets_parser)

    status_parser = sub.add_parser("status", help="estado de la cola y del registro propios")
    common(status_parser)
    return parser


def _emit(payload: Any, *, out: str | None, pretty: bool) -> None:
    text = json.dumps(payload, ensure_ascii=False, indent=2 if pretty else None)
    if out:
        Path(out).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"la raíz `{root}` no existe", file=sys.stderr)
        return 2
    try:
        if args.command == "status":
            payload = status_payload(root, args.queue, args.tickets)
            if args.format == "text":
                print(format_status(payload))
            else:
                _emit(payload, out=args.out, pretty=args.pretty)
            return 0
        if args.command == "tickets":
            path = ruta_propia(root, args.tickets, TICKETS_REL)
            data = load_tickets(path)
            payload = {"schema": TICKETS_SCHEMA, "ruta": str(path), "tickets": data["tickets"]}
            if args.format == "text":
                for ticket in sorted(data["tickets"]):
                    print(ticket)
            else:
                _emit(payload, out=args.out, pretty=args.pretty)
            return 0
        if args.command == "simular":
            eventos = read_events(args.events)
            informe = simular(
                root,
                eventos,
                queue_path=args.queue,
                tickets_path=args.tickets,
                limit=args.limit,
            )
            if args.format == "text":
                print(format_outputs(informe["eventos"]))
                for item in informe["despacho"]:
                    estado = "lanza" if item.get("lanzada") else "no lanza"
                    comando = " ".join(item.get("comando") or [])
                    motivos = "; ".join(item.get("motivos") or [])
                    print(f"[{estado}] {item['tarea']}: {comando} {motivos}".rstrip())
            else:
                _emit(informe, out=args.out, pretty=args.pretty)
            return 1 if informe["resumen"]["bloqueos"] else 0
        eventos = read_events(args.events)
        salidas = run(
            root,
            eventos,
            apply=bool(args.apply),
            queue_path=args.queue,
            tickets_path=args.tickets,
            impact_snapshot=args.impact_snapshot,
            impact_registry=Path(args.impact_registry) if args.impact_registry else None,
        )
        if args.format == "text":
            print(format_outputs(salidas))
        else:
            _emit(salidas, out=args.out, pretty=args.pretty)
        bloqueos = sum(
            1 for item in salidas if (item.get("payload") or {}).get("accion") == "bloqueo"
        )
        return 1 if bloqueos else 0
    except ValueError as error:
        print(f"lg_inv_scheduler: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
