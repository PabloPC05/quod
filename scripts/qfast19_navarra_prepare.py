#!/usr/bin/env python3
"""Prepara los tickets **candidatos** de Navarra sobre el Planner congelado, sin sembrar en vivo.

El informe `docs/reports/qnext19_navarra_dudas_20261219.md` deja 17 de los 45 tickets
(`W2-NA-01` … `W2-NA-45`) en la lista «realmente desbloqueable»: no les queda ninguna dependencia
por fusionar y ninguna duda de severidad `alta` los alcanza sin decisión. Este módulo **no
recongela nada y no firma ninguna entrada del ADR**: lee el fragmento congelado
(`docs/wave2_backlog/navarra.json`, solo lectura), la clasificación de dudas del ADR-2C
(`docs/reports/qnext19_navarra_decisiones_20261219.json`) y el `MANIFEST` de `sources/`, y decide
si esos 17 se pueden preparar hoy.

Qué comprueba antes de escribir una sola línea:

- **Dependencias.** Que el fragmento esté bien formado (`qnext19_navarra_unblock.Simulation.checks`),
  que cada `depends_on` resuelva a un ticket del fragmento y que el cierre transitivo de cada
  candidato esté vacío: un ticket con cualquier dependencia pendiente no es candidato y se rechaza.
- **Vigencia.** Que `source_norm` esté en `sources/MANIFEST.json` con `tax_year` 2026, que la
  instantánea fijada exista y su SHA-256 y tamaño casen con lo declarado, que los `source_lines` de
  cada ticket caigan dentro de ese fichero y que el fragmento no traiga redacción con efectos 2027.
- **Dudas.** Que ninguna duda `alta` abierta alcance al ticket, ni por la columna del ADR ni por el
  cruce por artículos, y que el ticket no esté en la lista de recongelado.
- **Nombres y contrato.** Que `target_file`, `test_file` y `oracle_test_file` casen con el módulo
  (Catala localiza el módulo por el nombre del fichero) y que la interfaz `produces`/`consumes`
  esté congelada y completa.

Qué escribe, y solo si todo lo anterior pasa: el esqueleto del módulo con la `catala-metadata`
congelada (idéntico al de `scripts/wire_wave2.py`), el test del Coder y el del Oracle, el registro
en el target `ccaa_2026` de `clerk.toml`, la fila `pendiente` de `docs/COVERAGE.md` y el
`docs/SYMBOLS_INDEX.md` regenerado. Los tickets bloqueados **nunca** entran: `prepare()` los
rechaza con su motivo y no toca el árbol.

Uso:

```bash
python3 scripts/qfast19_navarra_prepare.py --check       # verifica y no escribe
python3 scripts/qfast19_navarra_prepare.py --plan        # el plan exacto, en JSON
python3 scripts/qfast19_navarra_prepare.py --simulate    # simulación aislada (2 pasadas)
python3 scripts/qfast19_navarra_prepare.py --prepare --state /ruta/estado.json   # siembra real
python3 scripts/qfast19_navarra_prepare.py --rollback --state /ruta/estado.json  # deshace
```

`--simulate` es la puerta que se ejecutó para este encargo: copia en un directorio temporal las
rutas que la preparación toca, prepara los 17 allí, repite para probar la idempotencia, intenta
sembrar los 28 bloqueados uno a uno para probar que se rechazan y deshace con `--rollback`
comprobando que el árbol queda **byte a byte** como estaba. No toca el repo vivo, ni la cola, ni
`main`, ni ninguna otra rama. La siembra real (`--prepare`) exige autorización y queda fuera de
este encargo; `docs/wave2_backlog/navarra.json` y `docs/WAVE2_BACKLOG.json` no se modifican nunca.

Código de salida: 1 si un candidato no pasa su verificación, si el Planner cambió (SHA-256 del
fragmento o lista de candidatos distinta), si se intenta sembrar un bloqueado, si la simulación no
es idempotente o si el rollback no deja el árbol como estaba.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import qnext19_navarra_unblock as unblock  # noqa: E402  (hermano del script, no un paquete)
import wire_wave2  # noqa: E402  (esqueletos, clerk.toml y COVERAGE.md)

ROOT = Path(__file__).resolve().parents[1]

FRAGMENT_PATH = Path("docs/wave2_backlog/navarra.json")
DECISIONS_PATH = Path("docs/reports/qnext19_navarra_decisiones_20261219.json")
MANIFEST_PATH = Path("sources/MANIFEST.json")
INDEX_PATH = Path("docs") / "SYMBOLS_INDEX.md"

CCAA = "navarra"

# El escenario del informe de QNEXT19 que produce esta lista: el fragmento no se ha tocado, así
# que ninguna duda se cuenta como cerrada. Cambiar de escenario aquí sería sembrar sobre una
# decisión que nadie ha firmado.
SCENARIO = unblock.SCENARIOS[0]

# Año del ejercicio que se prepara y último día en que la instantánea fijada está vigente.
TAX_YEAR = 2026
VIGENCIA_LIMIT = "2026-12-31"

# La lista del informe de QNEXT19 (§4): 17 de 45. Se fija aquí para que un recongelado del Planner
# no cambie lo que se siembra por la puerta de atrás: si la lista deja de ser esta, la preparación
# falla y hay que volver a leer el fragmento (AGENTS.md §5.1).
EXPECTED_CANDIDATES = (
    "W2-NA-01",
    "W2-NA-02",
    "W2-NA-04",
    "W2-NA-07",
    "W2-NA-09",
    "W2-NA-11",
    "W2-NA-13",
    "W2-NA-16",
    "W2-NA-18",
    "W2-NA-19",
    "W2-NA-22",
    "W2-NA-23",
    "W2-NA-29",
    "W2-NA-31",
    "W2-NA-32",
    "W2-NA-34",
    "W2-NA-41",
)

# Rutas que la preparación lee o escribe. La simulación copia exactamente estas y nada más: ni
# `sources/` entero, ni `engine/`, ni `tests/`, ni el historial de git (unos 60 MB como mucho).
SANDBOX_PATHS = (
    "clerk.toml",
    "src",
    "docs/wave2_backlog",
    "docs/COVERAGE.md",
    "docs/SYMBOLS_INDEX.md",
    "docs/reports/qnext19_navarra_decisiones_20261219.json",
    "sources/MANIFEST.json",
    "sources/ccaa/2026/navarra",
)

# Ficheros que la preparación reescribe por completo: se copian antes de tocarlos para poder
# devolverlos tal cual.
BACKUP_PATHS = ("clerk.toml", "docs/COVERAGE.md", "docs/SYMBOLS_INDEX.md")


class PrepareError(RuntimeError):
    """La preparación no se puede hacer: el mensaje dice por qué y qué ticket lo impide."""


# --------------------------------------------------------------------------------------------
# Huellas y lectura del Planner
# --------------------------------------------------------------------------------------------


def sha256_of_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_of_file(path: Path) -> str:
    return sha256_of_bytes(path.read_bytes())


def load_simulation(root: Path) -> tuple[unblock.Simulation, dict]:
    """(simulación, fragmento) del Planner congelado, sin escribir nada."""
    fragment_path = root / FRAGMENT_PATH
    if not fragment_path.is_file():
        raise PrepareError(f"no existe el fragmento del Planner: {FRAGMENT_PATH.as_posix()}")
    fragment = unblock.load_fragment(fragment_path)
    decisions = unblock.load_decisions(root / DECISIONS_PATH)
    tickets = unblock.tickets_of(fragment)
    simulation = unblock.Simulation(
        fragment=fragment,
        decisions=decisions,
        tickets=tickets,
        doubts=unblock.doubts_of(fragment, decisions, tickets),
        fragment_sha256=unblock.sha256_of(fragment_path),
    )
    return simulation, fragment


def candidate_ids(simulation: unblock.Simulation) -> tuple[str, ...]:
    """Los tickets realmente desbloqueables del escenario `hoy`, en el orden del fragmento."""
    found = tuple(simulation.unlockable(SCENARIO))
    if found != EXPECTED_CANDIDATES:
        missing = [ticket for ticket in EXPECTED_CANDIDATES if ticket not in found]
        extra = [ticket for ticket in found if ticket not in EXPECTED_CANDIDATES]
        raise PrepareError(
            "la lista de candidatos cambió respecto al informe de QNEXT19 "
            f"(faltan {missing}, sobran {extra}): el Planner se ha recongelado y hay que volver a "
            "leer el fragmento antes de preparar nada (AGENTS.md §5.1)"
        )
    return found


def blocked_reasons(simulation: unblock.Simulation, ticket_id: str) -> list[str]:
    """Por qué un ticket no es candidato; vacío si lo es."""
    if ticket_id not in simulation.by_id:
        return [f"{ticket_id} no está en el fragmento del Planner"]
    reasons: list[str] = []
    closure = sorted(simulation.closure(ticket_id))
    if closure:
        reasons.append("dependencias pendientes de fusionar: " + ", ".join(closure))
    doubts = sorted(doubt.alias for doubt in simulation.open_alta_doubts(SCENARIO, ticket_id))
    if doubts:
        reasons.append("dudas altas abiertas: " + ", ".join(doubts))
    if ticket_id in simulation.recongelado():
        reasons.append("su `catala-metadata` cambia si se ratifica la lectura propuesta")
    if ticket_id not in EXPECTED_CANDIDATES:
        reasons.append("fuera de la lista de candidatos del informe de QNEXT19")
    return reasons


# --------------------------------------------------------------------------------------------
# Vigencia
# --------------------------------------------------------------------------------------------


def manifest_norm(root: Path, norm_id: str) -> dict | None:
    """La entrada del `MANIFEST` con ese `id`, o `None`."""
    manifest = json.loads((root / MANIFEST_PATH).read_text(encoding="utf-8"))
    for norm in manifest.get("norms") or []:
        if isinstance(norm, dict) and norm.get("id") == norm_id:
            return norm
    return None


def line_span(spec: str) -> tuple[int, int] | None:
    """`ruta:12-34` → (12, 34); `None` si el sufijo no es un rango de líneas."""
    suffix = spec.rpartition(":")[2]
    start, _, end = suffix.partition("-")
    if not start.isdigit():
        return None
    return int(start), int(end) if end.isdigit() else int(start)


def vigencia_problems(root: Path, fragment: dict) -> list[str]:
    """Lo que impide considerar vigente la norma fijada del fragmento."""
    problems: list[str] = []
    norm_id = str(fragment.get("source_norm") or "")
    if not norm_id:
        return ["el fragmento no declara `source_norm`"]
    norm = manifest_norm(root, norm_id)
    if norm is None:
        return [f"`source_norm` = {norm_id} no está en {MANIFEST_PATH.as_posix()}"]

    if str(fragment.get("ccaa") or "") != CCAA:
        problems.append(f"el fragmento no es de {CCAA} (ccaa = {fragment.get('ccaa')!r})")
    if int(fragment.get("wave") or 0) != 2:
        problems.append(f"el fragmento no es de la Oleada 2 (wave = {fragment.get('wave')!r})")
    if int(norm.get("tax_year") or 0) != TAX_YEAR:
        problems.append(f"la norma fijada es del ejercicio {norm.get('tax_year')}, no de {TAX_YEAR}")
    effective = str(norm.get("source_effective_date") or "")
    if not effective:
        problems.append("la norma fijada no declara `source_effective_date`")
    elif effective > VIGENCIA_LIMIT:
        problems.append(
            f"la consolidación fijada ({effective}) es posterior al cierre de {VIGENCIA_LIMIT}: "
            "la instantánea ya no es la vigente del ejercicio"
        )

    local = root / str(norm.get("local_path") or "")
    if not local.is_file():
        problems.append(f"falta la instantánea fijada: {norm.get('local_path')}")
        return problems
    data = local.read_bytes()
    if sha256_of_bytes(data) != str(norm.get("sha256") or ""):
        problems.append(
            f"{norm.get('local_path')} no casa con el SHA-256 del MANIFEST: la fuente se ha movido"
        )
    if int(norm.get("bytes") or 0) != len(data):
        problems.append(f"{norm.get('local_path')} no tiene los {norm.get('bytes')} bytes declarados")

    if fragment.get("excluded_2027_notes"):
        problems.append("el fragmento trae notas «Téngase en cuenta» con efectos 2027 sin excluir")
    if not str(fragment.get("excluded_2027_notes_checked") or "").strip():
        problems.append("el fragmento no documenta la comprobación de la redacción 2027")

    lines = data.decode("utf-8").count("\n") + 1
    for ticket in fragment.get("tickets") or []:
        ticket_id = str(ticket.get("id") or "?")
        source_lines = ticket.get("source_lines") or {}
        if not source_lines:
            problems.append(f"[{ticket_id}] sin `source_lines`: el Coder no puede citar el BOE")
            continue
        for key, spec in source_lines.items():
            path_text = str(spec).rpartition(":")[0]
            if path_text != str(norm.get("local_path")):
                problems.append(
                    f"[{ticket_id}] `source_lines.{key}` apunta a {path_text}, "
                    f"que no es la instantánea fijada ({norm.get('local_path')})"
                )
                continue
            span = line_span(str(spec))
            if span is None:
                problems.append(f"[{ticket_id}] `source_lines.{key}` no declara un rango de líneas")
            elif span[1] > lines or span[0] < 1 or span[0] > span[1]:
                problems.append(
                    f"[{ticket_id}] `source_lines.{key}` sale del fichero fijado "
                    f"({span[0]}-{span[1]} de {lines} líneas)"
                )
    return problems


# --------------------------------------------------------------------------------------------
# Verificación de un ticket
# --------------------------------------------------------------------------------------------


def raw_ticket(fragment: dict, ticket_id: str) -> dict:
    """La entrada del fragmento de ese ticket."""
    for entry in fragment.get("tickets") or []:
        if str(entry.get("id")) == ticket_id:
            return entry
    raise PrepareError(f"{ticket_id} no está en el fragmento del Planner")


def ticket_problems(
    root: Path,
    simulation: unblock.Simulation,
    fragment: dict,
    ticket: unblock.Ticket,
    *,
    expect_absent: bool = True,
) -> list[str]:
    """Todo lo que impide preparar este ticket; vacío si se puede."""
    raw = raw_ticket(fragment, ticket.id)
    problems = [f"[{ticket.id}] {problem}" for problem in wire_wave2.freeze_problems(raw, fragment)]
    problems.extend(f"[{ticket.id}] {problem}" for problem in wire_wave2.name_problems(raw, CCAA, fragment))
    interface_errors, _ = wire_wave2.freeze_interface_problems(raw, fragment)
    problems.extend(f"[{ticket.id}] {problem}" for problem in interface_errors)
    if not raw.get("produces"):
        problems.append(f"[{ticket.id}] la spec congelada no declara `produces`: el Oracle no tiene contrato")

    problems.extend(f"[{ticket.id}] {reason}" for reason in blocked_reasons(simulation, ticket.id))

    if ticket.batch not in (fragment.get("batch_order") or {}):
        problems.append(f"[{ticket.id}] el lote {ticket.batch!r} no está en `batch_order`")
    batch_rounds = [
        simulation.round_of(other.id) for other in simulation.tickets if other.batch == ticket.batch
    ]
    if batch_rounds and simulation.round_of(ticket.id) != min(batch_rounds):
        problems.append(
            f"[{ticket.id}] cae en la ronda {simulation.round_of(ticket.id)} y su lote arranca en la "
            f"{min(batch_rounds)}: no está listo cuando se abre el lote"
        )

    if expect_absent:
        for rel in (ticket.target_file, *wire_wave2.ticket_tests(raw, fragment)):
            if (root / rel).exists():
                problems.append(f"[{ticket.id}] {rel} ya existe: hay algo sembrado en vivo")
    return problems


# --------------------------------------------------------------------------------------------
# Plan
# --------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class PlannedFile:
    """Un fichero que la preparación crearía, con su huella."""

    path: str
    role: str
    sha256: str
    text: str

    def as_json(self) -> dict[str, str]:
        return {"path": self.path, "role": self.role, "sha256": self.sha256}


@dataclass(frozen=True)
class Plan:
    """Lo que la preparación haría sobre el repo, calculado sin escribir."""

    candidates: tuple[str, ...]
    blocked: tuple[str, ...]
    files: tuple[PlannedFile, ...]
    clerk_modules: tuple[str, ...]
    coverage_tickets: tuple[str, ...]
    fragment_sha256: str

    @property
    def plan_sha256(self) -> str:
        """Huella estable del plan: dos ejecuciones sobre el mismo Planner dan la misma."""
        payload = {
            "candidatos": list(self.candidates),
            "bloqueados": list(self.blocked),
            "ficheros": [item.as_json() for item in self.files],
            "clerk": list(self.clerk_modules),
            "coverage": list(self.coverage_tickets),
            "fragmento": self.fragment_sha256,
        }
        return sha256_of_bytes(json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8"))

    def as_json(self) -> dict:
        return {
            "ccaa": CCAA,
            "escenario": SCENARIO,
            "fragment_sha256": self.fragment_sha256,
            "plan_sha256": self.plan_sha256,
            "candidatos": list(self.candidates),
            "bloqueados": list(self.blocked),
            "ficheros": [item.as_json() for item in self.files],
            "clerk": list(self.clerk_modules),
            "coverage": list(self.coverage_tickets),
        }


def ticket_paths(simulation: unblock.Simulation, fragment: dict, ticket_id: str) -> tuple[str, ...]:
    """(módulo, test del Coder, test del Oracle) del ticket."""
    return (
        simulation.by_id[ticket_id].target_file,
        *wire_wave2.ticket_tests(raw_ticket(fragment, ticket_id), fragment),
    )


def build_plan(root: Path, *, expect_absent: bool = True) -> Plan:
    """El plan de preparación, o `PrepareError` con todo lo que no cuadra.

    `expect_absent` es la única diferencia entre planificar una siembra nueva (`--check`,
    `--plan` y la primera `--prepare`) y repetirla sobre lo ya sembrado, que es lo que hace
    idempotente a `--prepare` cuando su fichero de estado ya existe.
    """
    simulation, fragment = load_simulation(root)
    problems = list(simulation.checks())
    if problems:
        raise PrepareError(
            "el Planner congelado y la clasificación de dudas no cuadran:\n  - " + "\n  - ".join(problems)
        )
    problems = vigencia_problems(root, fragment)
    if problems:
        raise PrepareError("vigencia:\n  - " + "\n  - ".join(problems))

    candidates = candidate_ids(simulation)
    tickets = [simulation.by_id[ticket_id] for ticket_id in candidates]
    problems = []
    for ticket in tickets:
        problems.extend(
            ticket_problems(root, simulation, fragment, ticket, expect_absent=expect_absent)
        )
    if problems:
        raise PrepareError("tickets candidatos:\n  - " + "\n  - ".join(problems))

    fragment_rel = wire_wave2.fragment_rel_of(root, CCAA)
    files: list[PlannedFile] = []
    for ticket in tickets:
        raw = raw_ticket(fragment, ticket.id)
        coder_test, oracle_test = wire_wave2.ticket_tests(raw, fragment)
        for path, role, text in (
            (ticket.target_file, "module", wire_wave2.module_skeleton(raw, fragment, CCAA, fragment_rel)),
            (coder_test, "test", wire_wave2.test_skeleton(raw, role="coder")),
            (oracle_test, "oracle", wire_wave2.test_skeleton(raw, role="oracle")),
        ):
            files.append(
                PlannedFile(path=path, role=role, sha256=sha256_of_bytes(text.encode("utf-8")), text=text)
            )

    blocked = tuple(ticket.id for ticket in simulation.tickets if ticket.id not in candidates)
    return Plan(
        candidates=candidates,
        blocked=blocked,
        files=tuple(files),
        clerk_modules=tuple(ticket.module_name for ticket in tickets),
        coverage_tickets=tuple(ticket.id for ticket in tickets),
        fragment_sha256=simulation.fragment_sha256,
    )


# --------------------------------------------------------------------------------------------
# Preparación y rollback
# --------------------------------------------------------------------------------------------


def backup_files(root: Path, state_path: Path) -> dict[str, dict[str, str]]:
    """Copia los ficheros que se van a reescribir al lado del estado; devuelve sus huellas."""
    backup_dir = state_path.with_name(state_path.name + ".backup")
    backup_dir.mkdir(parents=True, exist_ok=True)
    backups: dict[str, dict[str, str]] = {}
    for rel in BACKUP_PATHS:
        source = root / rel
        if not source.is_file():
            continue
        digest = sha256_of_file(source)
        target = backup_dir / rel.replace("/", "__")
        shutil.copy2(source, target)
        backups[rel] = {"sha256": digest, "path": target.as_posix()}
    return backups


def read_state(state_path: Path) -> dict | None:
    if not state_path.is_file():
        return None
    return json.loads(state_path.read_text(encoding="utf-8"))


def prepare(
    root: Path,
    plan: Plan,
    state_path: Path,
    ticket_ids: Sequence[str] | None = None,
) -> list[str]:
    """Siembra los tickets pedidos (los 17 si no se dice nada). Idempotente.

    Un ticket que no sea candidato aborta **antes** de escribir: `prepare()` vuelve a comprobar
    cada ticket con el mismo filtro que `build_plan()` y falla con su motivo. El estado de una
    siembra anterior no se pisa: se reutiliza para que el `rollback` siga sabiendo qué deshacer.
    """
    requested = tuple(ticket_ids) if ticket_ids is not None else plan.candidates
    simulation, fragment = load_simulation(root)
    if simulation.fragment_sha256 != plan.fragment_sha256:
        raise PrepareError("el fragmento del Planner cambió desde que se calculó el plan: vuelve a planificar")

    rejected: list[str] = []
    for ticket_id in requested:
        if ticket_id not in plan.candidates:
            rejected.extend(f"[{ticket_id}] {reason}" for reason in blocked_reasons(simulation, ticket_id))
    if rejected:
        raise PrepareError("no se siembra ningún ticket bloqueado:\n  - " + "\n  - ".join(rejected))

    for ticket_id in requested:
        problems = ticket_problems(
            root, simulation, fragment, simulation.by_id[ticket_id], expect_absent=False
        )
        if problems:
            raise PrepareError("el ticket dejó de cumplir la verificación:\n  - " + "\n  - ".join(problems))

    wanted = {path for ticket_id in requested for path in ticket_paths(simulation, fragment, ticket_id)}
    planned = [item for item in plan.files if item.path in wanted]

    previous = read_state(state_path)
    if previous is not None and previous.get("plan_sha256") != plan.plan_sha256:
        raise PrepareError(f"{state_path} guarda el estado de otro plan: no se reutiliza ni se pisa")
    backups = (previous or {}).get("backups") or backup_files(root, state_path)
    created: list[dict[str, str]] = list((previous or {}).get("created") or [])
    seeded: list[str] = list((previous or {}).get("sembrados") or [])
    index_existed = bool((previous or {}).get("index_existed", (root / INDEX_PATH).is_file()))

    actions: list[str] = []
    for item in planned:
        path = root / item.path
        if path.exists():
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(item.text, encoding="utf-8", newline="\n")
        created.append({"path": item.path, "sha256": item.sha256})
        actions.append(f"creado {item.path}")

    modules = [simulation.by_id[ticket_id].module_name for ticket_id in requested]
    clerk_path = root / wire_wave2.CLERK_PATH
    clerk_text = clerk_path.read_text(encoding="utf-8")
    updated_clerk = wire_wave2.register_modules(clerk_text, wire_wave2.TARGET_NAME, modules)
    if updated_clerk != clerk_text:
        clerk_path.write_text(updated_clerk, encoding="utf-8", newline="\n")
        actions.append(
            f"registrado en el target {wire_wave2.TARGET_NAME} de {wire_wave2.CLERK_PATH}: "
            + ", ".join(modules)
        )

    coverage_path = root / wire_wave2.COVERAGE_PATH
    coverage_text = coverage_path.read_text(encoding="utf-8")
    subset = [raw_ticket(fragment, ticket_id) for ticket_id in requested]
    updated_coverage = wire_wave2.add_coverage_rows(
        coverage_text,
        CCAA,
        subset,
        wire_wave2.fragment_wave_of(fragment, root / FRAGMENT_PATH),
    )
    if updated_coverage != coverage_text:
        coverage_path.write_text(updated_coverage, encoding="utf-8", newline="\n")
        actions.append(
            f"fila `{wire_wave2.PENDING_STATE}` en {wire_wave2.COVERAGE_PATH}: " + ", ".join(requested)
        )

    index_path = root / INDEX_PATH
    before = index_path.read_text(encoding="utf-8") if index_path.is_file() else ""
    wire_wave2.generate_symbol_index.run(root)
    after = index_path.read_text(encoding="utf-8") if index_path.is_file() else ""
    if after != before:
        actions.append(f"regenerado {INDEX_PATH.as_posix()}")

    for ticket_id in requested:
        if ticket_id not in seeded:
            seeded.append(ticket_id)
    state = {
        "ccaa": CCAA,
        "escenario": SCENARIO,
        "fragment_sha256": plan.fragment_sha256,
        "plan_sha256": plan.plan_sha256,
        "candidatos": list(plan.candidates),
        "sembrados": seeded,
        "created": created,
        "backups": backups,
        "index_existed": index_existed,
    }
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(
        json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    if not actions:
        actions.append("sin cambios: los tickets ya estaban preparados")
    return actions


def rollback(root: Path, state_path: Path) -> list[str]:
    """Deshace la preparación registrada en `state_path`.

    Solo borra los ficheros que siguen teniendo la huella con la que se crearon (si el Coder ya
    escribió en ellos, se niega a borrar) y devuelve los tres ficheros reescritos a su copia.
    """
    state = read_state(state_path)
    if state is None:
        raise PrepareError(f"no existe el estado de la preparación: {state_path}")

    actions: list[str] = []
    modified = [
        item["path"]
        for item in state.get("created") or []
        if (root / item["path"]).is_file() and sha256_of_file(root / item["path"]) != item["sha256"]
    ]
    if modified:
        raise PrepareError(
            "rollback cancelado: hay ficheros modificados desde la preparación y borrarlos perdería "
            "trabajo del Coder o del Oracle:\n  - " + "\n  - ".join(modified)
        )

    for item in state.get("created") or []:
        path = root / item["path"]
        if path.is_file():
            path.unlink()
            actions.append(f"borrado {item['path']}")

    for rel, backup in (state.get("backups") or {}).items():
        source = Path(backup["path"])
        if not source.is_file():
            raise PrepareError(f"falta la copia de {rel} en {source}: no se puede deshacer")
        if sha256_of_file(source) != backup["sha256"]:
            raise PrepareError(f"la copia de {rel} en {source} no casa con su huella")
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        actions.append(f"restaurado {rel}")

    if not state.get("index_existed", True) and (root / INDEX_PATH).is_file():
        (root / INDEX_PATH).unlink()
        actions.append(f"borrado {INDEX_PATH.as_posix()}")

    directory = root / wire_wave2.CCAA_SRC_DIR / CCAA
    if directory.is_dir() and not any(directory.iterdir()):
        directory.rmdir()
        actions.append(f"borrado {directory.relative_to(root).as_posix()}/")

    if not actions:
        actions.append("sin cambios: no había nada de esta preparación que deshacer")
    return actions


# --------------------------------------------------------------------------------------------
# Simulación aislada
# --------------------------------------------------------------------------------------------


def clone_tree(root: Path, destination: Path) -> None:
    """Copia al sandbox solo las rutas que la preparación lee o escribe."""
    destination.mkdir(parents=True, exist_ok=True)
    for rel in SANDBOX_PATHS:
        source = root / rel
        if not source.exists():
            continue
        target = destination / rel
        if source.is_dir():
            shutil.copytree(source, target)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)


def tree_manifest(root: Path) -> dict[str, str]:
    """Huella de cada fichero del árbol, para comparar antes y después."""
    return {
        path.relative_to(root).as_posix(): sha256_of_file(path)
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def diff_manifests(before: dict[str, str], after: dict[str, str]) -> dict[str, list[str]]:
    return {
        "faltan": sorted(set(before) - set(after)),
        "sobran": sorted(set(after) - set(before)),
        "cambian": sorted(path for path in set(before) & set(after) if before[path] != after[path]),
    }


def metadata_problems(sandbox: Path, plan: Plan, fragment: dict) -> list[str]:
    """La `catala-metadata` escrita tiene que ser, línea a línea, la que congeló el Planner."""
    problems: list[str] = []
    modules = {item.path: item for item in plan.files if item.role == "module"}
    for ticket in fragment["tickets"]:
        path = str(ticket.get("target_file") or "")
        item = modules.get(path)
        if item is None:
            continue
        text = (sandbox / path).read_text(encoding="utf-8")
        if text != item.text:
            problems.append(f"{path}: el fichero escrito no es el del plan")
            continue
        frozen = str(ticket.get("catala_metadata") or "")
        expected, _ = wire_wave2.comment_subscopes(frozen)
        block = text.split("```catala-metadata\n", 1)[-1].split("\n```", 1)[0]
        if block != expected.rstrip("\n"):
            problems.append(f"{ticket['id']}: la metadata escrita no es la congelada")
        declared = str(ticket.get("catala_metadata_sha256") or "")
        if declared and declared != sha256_of_bytes(frozen.encode("utf-8")):
            problems.append(f"{ticket['id']}: `catala_metadata_sha256` no casa con el texto congelado")
    return problems


def wire_equivalence_problems(root: Path, workdir: Path, plan: Plan) -> list[str]:
    """Los 51 ficheros del plan tienen que ser, byte a byte, los de `wire_wave2.py navarra`.

    Se cablea el fragmento **entero** en un tercer árbol temporal (los 45 tickets, como haría el
    operador) y se comparan solo los 17 del plan: así el subconjunto no se separa del cableado
    oficial mientras el resto sigue bloqueado.
    """
    sandbox = workdir / "wire"
    clone_tree(root, sandbox)
    _, problems = wire_wave2.wire(sandbox, CCAA)
    if problems:
        return [f"wire_wave2 rechaza el fragmento: {problems[0]}"]
    mismatches = [
        item.path
        for item in plan.files
        if not (sandbox / item.path).is_file()
        or (sandbox / item.path).read_text(encoding="utf-8") != item.text
    ]
    return [f"{path}: el esqueleto del plan no es el de wire_wave2" for path in mismatches]


def simulate_once(root: Path, workdir: Path) -> dict:
    """Una pasada completa en un árbol copiado: preparar, repetir y deshacer."""
    sandbox = workdir / "repo"
    clone_tree(root, sandbox)
    state_path = workdir / "estado.json"

    plan = build_plan(sandbox)
    before = tree_manifest(sandbox)

    actions = prepare(sandbox, plan, state_path)
    seeded = tree_manifest(sandbox)
    created = sorted(set(seeded) - set(before))
    expected_created = sorted(item.path for item in plan.files)

    second_actions = prepare(sandbox, plan, state_path)
    after_second = tree_manifest(sandbox)
    idempotent = after_second == seeded and second_actions == [
        "sin cambios: los tickets ya estaban preparados"
    ]
    metadata_errors = metadata_problems(sandbox, plan, fragment_of(sandbox))
    coverage_text = (sandbox / wire_wave2.COVERAGE_PATH).read_text(encoding="utf-8")
    clerk_modules = wire_wave2.registered_modules(sandbox, wire_wave2.TARGET_NAME)

    rejected: dict[str, str] = {}
    before_rejections = tree_manifest(sandbox)
    for ticket_id in plan.blocked:
        try:
            prepare(sandbox, plan, state_path, ticket_ids=[ticket_id])
        except PrepareError as error:
            rejected[ticket_id] = str(error).splitlines()[0]
        else:
            rejected[ticket_id] = ""
    accepted_blocked = sorted(ticket for ticket, reason in rejected.items() if not reason)
    blocked_tree_untouched = tree_manifest(sandbox) == before_rejections

    rollback_actions = rollback(sandbox, state_path)
    rollback_diff = diff_manifests(before, tree_manifest(sandbox))
    equivalence = wire_equivalence_problems(root, workdir, plan)

    return {
        "plan_sha256": plan.plan_sha256,
        "candidatos": list(plan.candidates),
        "bloqueados": list(plan.blocked),
        "acciones": actions,
        "creados": created,
        "creados_inesperados": [path for path in created if path not in expected_created],
        "faltan_tras_preparar": [path for path in expected_created if path not in seeded],
        "metadata_errors": metadata_errors,
        "segunda_pasada": second_actions,
        "idempotente": idempotent,
        "bloqueados_rechazados": len([reason for reason in rejected.values() if reason]),
        "bloqueados_aceptados": accepted_blocked,
        "arbol_intacto_tras_rechazos": blocked_tree_untouched,
        "rollback_acciones": rollback_actions,
        "rollback_diff": rollback_diff,
        "equivalencia_wire": equivalence,
        "clerk_registrados": [module for module in plan.clerk_modules if module in clerk_modules],
        "coverage_filas": [
            ticket for ticket in plan.coverage_tickets if f"| {ticket} |" in coverage_text
        ],
    }


def fragment_of(root: Path) -> dict:
    return unblock.load_fragment(root / FRAGMENT_PATH)


def simulate(root: Path, runs: int = 2) -> dict:
    """Simulación aislada y reproducible: `runs` pasadas independientes en `mktemp -d`."""
    workdirs = [Path(tempfile.mkdtemp(prefix="qfast19_navarra_")) for _ in range(runs)]
    try:
        results = [simulate_once(root, workdir) for workdir in workdirs]
        reproducible = len({result["plan_sha256"] for result in results}) == 1
        problems: list[str] = []
        for index, result in enumerate(results, start=1):
            label = f"pasada {index}"
            if result["creados_inesperados"]:
                problems.append(f"{label}: ficheros inesperados: {result['creados_inesperados']}")
            if result["faltan_tras_preparar"]:
                problems.append(f"{label}: no se crearon: {result['faltan_tras_preparar']}")
            if result["metadata_errors"]:
                problems.append(f"{label}: metadata: {result['metadata_errors']}")
            if not result["idempotente"]:
                problems.append(f"{label}: la segunda pasada escribió: {result['segunda_pasada']}")
            if result["bloqueados_aceptados"]:
                problems.append(f"{label}: entraron bloqueados: {result['bloqueados_aceptados']}")
            if not result["arbol_intacto_tras_rechazos"]:
                problems.append(f"{label}: un rechazo tocó el árbol")
            if any(result["rollback_diff"].values()):
                problems.append(f"{label}: el rollback no dejó el árbol igual: {result['rollback_diff']}")
            if len(result["clerk_registrados"]) != len(result["candidatos"]):
                problems.append(f"{label}: clerk.toml registró {len(result['clerk_registrados'])} módulos")
            if len(result["coverage_filas"]) != len(result["candidatos"]):
                problems.append(f"{label}: COVERAGE.md tiene {len(result['coverage_filas'])} filas")
            if result["bloqueados_rechazados"] != len(result["bloqueados"]):
                problems.append(
                    f"{label}: se rechazaron {result['bloqueados_rechazados']} de "
                    f"{len(result['bloqueados'])} bloqueados"
                )
            if result["equivalencia_wire"]:
                problems.append(f"{label}: {result['equivalencia_wire']}")
        if not reproducible:
            problems.append("las dos pasadas no dan el mismo plan: no es reproducible")
        return {
            "fragment_sha256": unblock.sha256_of(root / FRAGMENT_PATH),
            "plan_sha256": results[0]["plan_sha256"],
            "candidatos": results[0]["candidatos"],
            "bloqueados": results[0]["bloqueados"],
            "pasadas": [
                {
                    "creados": len(result["creados"]),
                    "acciones": result["acciones"],
                    "idempotente": result["idempotente"],
                    "bloqueados_rechazados": result["bloqueados_rechazados"],
                    "rollback_acciones": len(result["rollback_acciones"]),
                    "rollback_diff": result["rollback_diff"],
                    "equivalencia_wire": not result["equivalencia_wire"],
                    "coverage_filas": len(result["coverage_filas"]),
                    "clerk_registrados": len(result["clerk_registrados"]),
                }
                for result in results
            ],
            "reproducible": reproducible,
            "problemas": problems,
        }
    finally:
        for workdir in workdirs:
            shutil.rmtree(workdir, ignore_errors=True)


# --------------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------------


def cmd_check(root: Path) -> int:
    """Verifica el Planner, la vigencia, los 17 candidatos y que no haya nada sembrado."""
    simulation, fragment = load_simulation(root)
    problems = list(simulation.checks()) + vigencia_problems(root, fragment)
    candidates: tuple[str, ...] = ()
    try:
        candidates = candidate_ids(simulation)
    except PrepareError as error:
        problems.append(str(error))
    for ticket_id in candidates:
        problems.extend(ticket_problems(root, simulation, fragment, simulation.by_id[ticket_id]))
    if problems:
        print("ERROR: la preparación de Navarra no pasa la verificación:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1
    norm = manifest_norm(root, str(fragment.get("source_norm"))) or {}
    print(
        f"qfast19_navarra_prepare.py OK: {len(candidates)} candidatos verificados "
        f"({', '.join(candidates)}); vigencia {fragment.get('source_norm')} "
        f"({norm.get('tax_year')}, consolidación {norm.get('source_effective_date')}); "
        "nada sembrado en vivo."
    )
    return 0


def render_simulation(report: dict) -> str:
    lines = [
        "Simulación aislada de la preparación de Navarra (QFAST19)",
        "",
        f"- Fragmento del Planner: SHA-256 `{report['fragment_sha256']}`",
        f"- Plan: SHA-256 `{report['plan_sha256']}`",
        f"- Candidatos ({len(report['candidatos'])}): " + ", ".join(f"`{t}`" for t in report["candidatos"]),
        f"- Bloqueados ({len(report['bloqueados'])}): " + ", ".join(f"`{t}`" for t in report["bloqueados"]),
        f"- Reproducible: {'sí' if report['reproducible'] else 'no'}",
        "",
        "| Pasada | Creados | 2.ª pasada | Bloqueados rechazados | Clerk | COVERAGE | Rollback | Árbol restaurado | = wire_wave2 |",
        "| ---: | ---: | :--- | ---: | ---: | ---: | ---: | :--- | :--- |",
    ]
    for index, run in enumerate(report["pasadas"], start=1):
        restored = not any(run["rollback_diff"].values())
        lines.append(
            f"| {index} | {run['creados']} | {'idempotente' if run['idempotente'] else 'escribe'} "
            f"| {run['bloqueados_rechazados']} | {run['clerk_registrados']} | {run['coverage_filas']} "
            f"| {run['rollback_acciones']} | {'sí' if restored else 'no'} "
            f"| {'sí' if run['equivalencia_wire'] else 'no'} |"
        )
    if report["problemas"]:
        lines.extend(["", "Problemas:"])
        lines.extend(f"- {problem}" for problem in report["problemas"])
    else:
        lines.extend(
            ["", "Sin problemas: ningún bloqueado entró y el rollback dejó el árbol byte a byte igual."]
        )
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Prepara los 17 tickets candidatos de Navarra sobre el Planner congelado."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verifica y no escribe (por defecto)")
    mode.add_argument("--plan", action="store_true", help="imprime el plan en JSON y no escribe")
    mode.add_argument("--simulate", action="store_true", help="simulación aislada en un temporal")
    mode.add_argument("--prepare", action="store_true", help="siembra de verdad (exige autorización)")
    mode.add_argument("--rollback", action="store_true", help="deshace una siembra registrada")
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    parser.add_argument("--state", type=Path, help="estado de la siembra (con --prepare/--rollback)")
    parser.add_argument("--tickets", nargs="+", help="subconjunto de candidatos (solo con --prepare)")
    parser.add_argument("--runs", type=int, default=2, help="pasadas de la simulación (2 por defecto)")
    parser.add_argument("--json", action="store_true", help="salida JSON")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    try:
        if args.rollback:
            if args.state is None:
                parser.error("--rollback necesita --state")
            actions = rollback(root, args.state)
            print(json.dumps({"acciones": actions}, ensure_ascii=False, indent=2) if args.json else "\n".join(actions))
            return 0
        if args.prepare:
            if args.state is None:
                parser.error("--prepare necesita --state para poder deshacer")
            plan = build_plan(root, expect_absent=not args.state.exists())
            actions = prepare(root, plan, args.state, args.tickets)
            print(
                json.dumps({"plan_sha256": plan.plan_sha256, "acciones": actions}, ensure_ascii=False, indent=2)
                if args.json
                else "\n".join(actions)
            )
            return 0
        if args.plan:
            print(json.dumps(build_plan(root).as_json(), ensure_ascii=False, indent=2))
            return 0
        if args.simulate:
            report = simulate(root, runs=max(1, args.runs))
            print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else render_simulation(report))
            return 1 if report["problemas"] else 0
        return cmd_check(root)
    except PrepareError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
