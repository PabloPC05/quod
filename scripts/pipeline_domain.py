#!/usr/bin/env python3
"""Dominio puro de la cola de tickets: backlog, DAG, `thinking`, veredicto del cruce y *feedback*.

Extraído en la fase Q1 de la migración a `quod-pipeline` (`docs/MIGRATION_PLAN.md` de ese
repositorio) desde `scripts/run_wave2_queue.py` y `scripts/wave2c_scheduler.py`, sin cambiar su
comportamiento salvo el saneado del typecheck para el Oracle en `judge()` (`P6`).

Aquí no hay procesos, hilos, `git` ni estado persistente: solo lo que decide **qué** es un ticket,
en qué orden se lanza, qué razonamiento necesita y qué puede leer cada rol tras el cruce ciego
(`AGENTS.md` §5.2). La orquestación (cola, *scheduler*, worktrees, runners) sigue en
`run_wave2_queue.py` y `wave2c_scheduler.py`, que reexportan estos nombres hasta la fase Q5.

Este módulo no importa `run_wave2_queue` ni `wave2c_scheduler`.
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (fragmentos de todas las oleadas)
import check_repo  # noqa: E402  (hermano del script, no un paquete)
import collect_reports  # noqa: E402
import orchestrate_wave2  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

# Política de `thinking` del modelo (`--option thinking=…`). `t3 thread start --help` lo pasa como
# opción del modelo y el registro ACP de Mistral Vibe declara `thinking` con `off|low|high|max`
# (por defecto `high` para `deepseek-v4-1-flash-1017`). Bajarlo a `low` casi duplica la velocidad
# por turno; subirlo a `high` es lo que necesita el cálculo de una escala o un cierre.
THINKING_POLICIES = ("adaptive", "high", "low")
DEFAULT_THINKING_POLICY = "adaptive"
THINKING_FAST = "low"
THINKING_CAREFUL = "high"
# Módulos donde `low` no es negociable: escalas, mínimos, cierres y topes de deducciones.
THINKING_CAREFUL_MARKERS = (
    "_scale",
    "_gross_tax",
    "_minimum",
    "_tax_liability",
    "_settlement",
    "_deduction_limits",
)


# --------------------------------------------------------------------------------------------
# Descubrimiento de tickets
# --------------------------------------------------------------------------------------------


@dataclass
class Ticket:
    """Un ticket de la Oleada 2 con lo que la cola necesita para lanzarlo y cerrarlo."""

    id: str
    ccaa: str
    batch: str
    module_name: str
    target_file: str
    test_file: str
    oracle_test_file: str
    depends_on: tuple[str, ...]
    articles: tuple[str, ...]
    needs_adr: bool
    is_closing: bool
    fragment: str
    raw: dict = field(repr=False, default_factory=dict)
    backlog: dict = field(repr=False, default_factory=dict)

    @property
    def closing_label(self) -> str:
        return "cierre" if self.is_closing else "módulo"

    @property
    def launch_problems(self) -> list[str]:
        """Por qué la cola no puede lanzar este ticket (ADR 038 §17.10).

        La lectura de `launch`, `contract_state` y `scope_states` es la de
        `orchestrate_wave2.launch_gate_problems`: si la cola y el *scheduler* la escribieran cada uno a
        su manera, una de las dos se quedaría atrás.
        """
        return orchestrate_wave2.launch_gate_problems(self.raw, self.backlog)


@dataclass
class Discovery:
    """Lo que dice el backlog: tickets, cuáles están integrados y qué ticket cierra cada CCAA."""

    tickets: dict[str, Ticket] = field(default_factory=dict)
    integrated: set[str] = field(default_factory=set)
    not_frozen: dict[str, list[str]] = field(default_factory=dict)
    problems: list[str] = field(default_factory=list)

    def of_ccaa(self, ccaa: str) -> list[Ticket]:
        """Tickets de una comunidad en orden de id, que es el orden del Planner."""
        return sorted(
            (ticket for ticket in self.tickets.values() if ticket.ccaa == ccaa),
            key=lambda ticket: ticket.id,
        )

    def ccaa_order(self) -> list[str]:
        """Las comunidades con tickets, en el orden de `docs/GLOSSARY.md` y luego alfabético."""
        present = {ticket.ccaa for ticket in self.tickets.values()}
        known = [ccaa for ccaa in orchestrate_wave2.COMMON_REGIME_CCAA if ccaa in present]
        return known + sorted(present - set(known))


def fragment_paths(root: Path = ROOT) -> list[Path]:
    """Fragmentos del Planner de todas las oleadas, sin sus esquemas.

    Los localiza `scripts/backlog_fragments.py`: `docs/wave2_backlog/<ccaa>.json` en la Oleada 2 y
    `docs/wave4_backlog/<slug>.json`, `docs/wave5_backlog/<slug>.json`, … en las estatales, donde el
    nombre del fragmento es su `identifier` (`sociedades`, `isd_donaciones`).
    """
    try:
        return backlog_fragments.fragment_paths(root)
    except (OSError, json.JSONDecodeError):
        return []


def backlog_slug(backlog: dict) -> str:
    """Slug de un backlog cargado: su `ccaa` (Oleada 2), su `identifier` o el nombre del fichero."""
    for key in ("ccaa", "identifier"):
        value = backlog.get(key)
        if isinstance(value, str) and value:
            return value
    path = str(backlog.get("path") or "")
    return Path(path).stem if path else ""


def aggregated_ticket_ids(root: Path = ROOT) -> set[str]:
    """Ids de las fusiones `docs/WAVE<N>_BACKLOG.json`, que son las que mantiene el Integrador.

    Cada oleada tiene la suya (`WAVE2_BACKLOG.json`, `WAVE4_BACKLOG.json`, …); se leen todas las que
    existan y una oleada sin fusión todavía no aporta ningún integrado.
    """
    ids: set[str] = set()
    for path in sorted((root / "docs").glob("WAVE*_BACKLOG.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict):
            continue
        ids |= {
            str(ticket.get("id"))
            for ticket in data.get("tickets") or []
            if isinstance(ticket, dict) and ticket.get("id")
        }
    return ids


def is_integrated(root: Path, ticket: dict, aggregated: set[str]) -> bool:
    """Un ticket está integrado si su fusión lo recoge y su módulo ya tiene código efectivo.

    Que el fichero exista no basta: `wire_wave2.py` deja esqueletos con la `catala-metadata`
    congelada y nada más, y un esqueleto no es una entrega (`check_repo.py`, cierre de Oleada 2).
    """
    if str(ticket.get("id")) not in aggregated:
        return False
    return bool(check_repo.implemented_target_files(root, ticket))


def ticket_needs_adr(ticket: dict) -> bool:
    """El Planner marcó el ticket como dependiente de un ADR antes de implementarlo."""
    if ticket.get("needs_adr") is True:
        return True
    for doubt in ticket.get("open_doubts") or []:
        if isinstance(doubt, dict) and doubt.get("needs_adr") is True:
            return True
    return False


def build_ticket(raw: dict, backlog: dict) -> Ticket:
    """Ticket tipado a partir del JSON del Planner."""
    depends_on = raw.get("depends_on") or []
    if not isinstance(depends_on, list):
        depends_on = []
    articles = raw.get("articles") or []
    if not isinstance(articles, list):
        articles = []
    return Ticket(
        id=str(raw.get("id") or ""),
        ccaa=str(backlog.get("ccaa") or raw.get("ccaa") or backlog_slug(backlog)),
        batch=str(raw.get("batch") or ""),
        module_name=str(raw.get("module_name") or ""),
        target_file=str(raw.get("target_file") or ""),
        test_file=str(raw.get("test_file") or ""),
        oracle_test_file=str(raw.get("oracle_test_file") or ""),
        depends_on=tuple(str(dep) for dep in depends_on if dep),
        articles=tuple(str(article) for article in articles),
        needs_adr=ticket_needs_adr(raw),
        is_closing=False,
        fragment=backlog.get("path", ""),
        raw=raw,
        backlog=backlog,
    )


def discover(root: Path = ROOT) -> Discovery:
    """Tickets del Planner, cuáles están integrados y qué ticket cierra cada comunidad.

    Se leen **solo** los fragmentos: `docs/WAVE2_BACKLOG.json` es la fusión que mantiene el
    Integrador y contarla también duplicaría cada ticket integrado.
    """
    discovery = Discovery()
    aggregated = aggregated_ticket_ids(root)
    paths = fragment_paths(root)
    if not paths:
        discovery.problems.append(
            "no hay fragmentos del Planner en docs/wave*_backlog/*.json: no hay cola que llenar"
        )
        return discovery

    for path in paths:
        relative = path.relative_to(root).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            discovery.problems.append(f"{relative}: JSON no válido ({error})")
            continue
        if not isinstance(data, dict):
            discovery.problems.append(f"{relative}: el fragmento debe ser un objeto JSON")
            continue
        backlog = orchestrate_wave2.wrap_backlog(data, relative)
        closing = str((data.get("closing_interface") or {}).get("ticket") or "")
        for raw in backlog["tickets"]:
            ticket_id = str(raw.get("id") or "")
            if not ticket_id:
                discovery.problems.append(f"{relative}: hay un ticket sin `id`")
                continue
            if ticket_id in discovery.tickets:
                discovery.problems.append(
                    f"{relative}: el ticket '{ticket_id}' ya lo declara "
                    f"{discovery.tickets[ticket_id].fragment}; dos fragmentos no pueden declararlo"
                )
                continue
            ticket = build_ticket(raw, backlog)
            ticket.is_closing = ticket_id == closing
            discovery.tickets[ticket_id] = ticket
            if is_integrated(root, raw, aggregated):
                discovery.integrated.add(ticket_id)
            problems = orchestrate_wave2.freeze_problems(raw, backlog)
            if problems:
                discovery.not_frozen[ticket_id] = problems
    return discovery


# --------------------------------------------------------------------------------------------
# Reparto por comunidad (dos máquinas, una mitad del backlog cada una)
# --------------------------------------------------------------------------------------------


def ccaa_selection_problems(
    discovery: Discovery, include: Sequence[str] = (), exclude: Sequence[str] = ()
) -> list[str]:
    """Errores del reparto pedido con `--ccaa` / `--exclude-ccaa`.

    Se validan las dos cosas que sí puede equivocar quien reparte el trabajo entre máquinas: un
    slug que no existe (una errata dejaría una cola vacía sin avisar, o tickets sin lanzar para
    siempre) y un solape entre las dos listas (el mismo ticket en las dos máquinas, que es justo la
    colisión que el reparto tiene que evitar).
    """
    available = discovery.ccaa_order()
    problems: list[str] = []
    for option, slugs in (("--ccaa", include), ("--exclude-ccaa", exclude)):
        unknown = sorted({slug for slug in slugs if slug and slug not in available})
        if unknown:
            problems.append(
                f"{option} con comunidades que no están en docs/wave*_backlog/*.json: "
                + ", ".join(unknown)
                + (f". Disponibles: {', '.join(available)}" if available else ". No hay ninguna")
            )
    overlap = sorted({slug for slug in include if slug} & {slug for slug in exclude if slug})
    if overlap:
        problems.append(
            "--ccaa y --exclude-ccaa se solapan en: "
            + ", ".join(overlap)
            + " (el mismo ticket no puede estar en las dos máquinas)"
        )
    return problems


def filter_discovery(
    discovery: Discovery, include: Sequence[str] = (), exclude: Sequence[str] = ()
) -> Discovery:
    """Descubrimiento reducido a las comunidades del reparto.

    `integrated` se conserva entero a propósito: un ticket integrado en `main` está hecho aunque su
    comunidad la lleve la otra máquina, y contarlo como pendiente bloquearía un `depends_on` que ya
    no existe. Lo que se filtra son los tickets a lanzar y sus problemas de congelación.
    """
    included = {slug for slug in include if slug}
    excluded = {slug for slug in exclude if slug}
    filtered = Discovery(integrated=set(discovery.integrated), problems=list(discovery.problems))
    for ticket_id, ticket in discovery.tickets.items():
        if included and ticket.ccaa not in included:
            continue
        if ticket.ccaa in excluded:
            continue
        filtered.tickets[ticket_id] = ticket
        if ticket_id in discovery.not_frozen:
            filtered.not_frozen[ticket_id] = discovery.not_frozen[ticket_id]
    return filtered


# --------------------------------------------------------------------------------------------
# Política de `thinking` (velocidad frente a cálculo)
# --------------------------------------------------------------------------------------------


def requires_careful_thinking(ticket: Ticket) -> bool:
    """El ticket necesita `thinking: high` ya en el primer intento.

    Escalas, mínimos, topes de deducciones y cierres de comunidad son cálculo fino (tramos,
    redondeo único, agregación de todos los módulos de la CCAA): ahí bajar el razonamiento es
    tirar el ticket. Un ticket con `depends_on` también se considera estructural: su interfaz
    depende de otro módulo y el error se paga en el cruce.
    """
    haystack = f"{ticket.module_name} {Path(ticket.target_file).stem}".lower()
    if any(marker in haystack for marker in THINKING_CAREFUL_MARKERS):
        return True
    return ticket.is_closing or bool(ticket.depends_on)


def thinking_for(
    ticket: Ticket, attempt: int, policy: str = DEFAULT_THINKING_POLICY
) -> str:
    """`thinking` del modelo para este ticket en este intento, según la política pedida.

    - `high` / `low`: fija el valor para todos los intentos.
    - `adaptive`: el intento 1 de una deducción estándar va en `low` (casi el doble de rápido por
      turno) y escala, mínimo, cierre o dependiente va en `high`; **cualquier reintento** sube a
      `high`, porque un fallo ya demostró que el ticket no era trivial.
    """
    if policy in ("high", "low"):
        return policy
    if policy != "adaptive":
        raise ValueError(
            f"política de thinking desconocida: '{policy}'. Válidas: {', '.join(THINKING_POLICIES)}"
        )
    if attempt >= 2:
        return THINKING_CAREFUL
    return THINKING_CAREFUL if requires_careful_thinking(ticket) else THINKING_FAST


# --------------------------------------------------------------------------------------------
# DAG de dependencias
# --------------------------------------------------------------------------------------------


def ccaa_peers(discovery: Discovery, ticket: Ticket) -> list[str]:
    """Los demás tickets de la comunidad del ticket (los que consume su cierre)."""
    return [other.id for other in discovery.of_ccaa(ticket.ccaa) if other.id != ticket.id]


def blocking_dependencies(discovery: Discovery, ticket: Ticket, done: set[str]) -> list[str]:
    """Lo que falta para lanzar el ticket: `depends_on` sin cerrar y, en un cierre, su comunidad.

    El cierre de una comunidad importa los módulos de todos sus tickets (`closing_interface`), así
    que se lanza **siempre al final de su CCAA**, aunque el Planner no haya declarado el
    `depends_on` completo (en Extremadura y Baleares lo dejó vacío).
    """
    missing = [dep for dep in ticket.depends_on if dep not in done]
    if ticket.is_closing:
        missing.extend(peer for peer in ccaa_peers(discovery, ticket) if peer not in done)
    return sorted(dict.fromkeys(missing))


def resolve_order(discovery: Discovery) -> list[Ticket]:
    """Orden topológico estable: `depends_on` primero y el cierre de cada CCAA al final de la suya.

    Un ciclo en `depends_on` es un error del Planner y la cola lo dice en vez de tragarse tickets.
    """
    ordered: list[Ticket] = []
    placed: set[str] = set()
    pending = list(discovery.tickets.values())
    for _round in range(len(pending) + 1):
        progress = False
        for ccaa in discovery.ccaa_order():
            for ticket in discovery.of_ccaa(ccaa):
                if ticket.id in placed:
                    continue
                if any(dep in discovery.tickets and dep not in placed for dep in ticket.depends_on):
                    continue
                if ticket.is_closing and any(
                    peer not in placed for peer in ccaa_peers(discovery, ticket)
                ):
                    continue
                ordered.append(ticket)
                placed.add(ticket.id)
                progress = True
        if not progress:
            break
    leftover = [ticket.id for ticket in pending if ticket.id not in placed]
    if leftover:
        raise ValueError(
            "el DAG de depends_on tiene un ciclo (o un cierre imposible de ordenar): "
            + ", ".join(sorted(leftover))
        )
    return ordered


# --------------------------------------------------------------------------------------------
# Veredicto del cruce y feedback acotado por rol
# --------------------------------------------------------------------------------------------


@dataclass
class Verdict:
    """Lo que devuelve el cruce, ya repartido: nada del Coder va al Oracle."""

    ok: bool = False
    infra: bool = False
    coder: list[str] = field(default_factory=list)
    oracle: list[str] = field(default_factory=list)
    shared: list[str] = field(default_factory=list)
    summary: list[str] = field(default_factory=list)


class IsolationError(RuntimeError):
    """El mensaje pensado para el Oracle contenía material del Coder: se aborta, no se envía."""


def role_failures(report: dict, role: str, own_file: str) -> list[str]:
    """Fallos del fichero de un rol: sus backends y sus propias aserciones."""
    lines: list[str] = []
    per_backend = (report.get("files") or {}).get(role) or {}
    for backend, data in per_backend.items():
        if data.get("status") == "ok":
            continue
        lines.append(
            f"backend {backend}: {data.get('failed', 0)} fallidos de {data.get('total', 0)} "
            f"({data.get('ratio', '?')})"
        )
    name = Path(own_file).name
    for data in per_backend.values():
        for assertion in data.get("failed_assertions") or []:
            location = str(assertion.get("location") or "")
            # Solo se citan líneas del fichero del propio rol: el cruce corre los dos ficheros y
            # la salida de `clerk` puede traer aserciones del otro.
            if name and name not in location:
                continue
            lines.append(f"{location}: {assertion.get('message', '')}".strip())
    return lines


def judge(
    ticket: Ticket, report: dict | None, *, coder_scope: str = "", oracle_scope: str = ""
) -> Verdict:
    """Reparte el resultado del cruce entre los dos roles sin mezclar su material.

    El reparto es la regla de oro de la Oleada 2: al Oracle solo le llega **su** fichero, **su**
    typecheck y **sus** aserciones. Un fallo del módulo del Coder, de su `test_file` o de su
    `verify-scope` no se le menciona jamás.
    """
    verdict = Verdict()
    if coder_scope:
        verdict.coder.append(coder_scope)
    if oracle_scope:
        verdict.oracle.append(oracle_scope)

    if report is None:
        verdict.infra = True
        verdict.shared.append("no se pudo ejecutar el cruce ciego")
        return verdict

    for problem in report.get("problems") or []:
        verdict.shared.append(str(problem))
    for problem in report.get("contract_problems") or []:
        # El contrato de su propio fichero sí es información del Oracle, y de nadie más.
        verdict.oracle.append(str(problem))

    # Huecos de fronteras y clases de borde: el cruce ya no da verde con ellos, y cada rol recibe
    # solo el hueco de *su* fichero de tests. Si no se pueden atribuir (el ticket no declara tests),
    # el hueco es del ticket y va al canal compartido.
    boundaries = report.get("boundaries") or {}
    if boundaries.get("problems"):
        per_role = boundaries.get("per_role") or {}
        if per_role.get("coder") or per_role.get("oracle"):
            verdict.coder.extend(str(problem) for problem in per_role.get("coder") or [])
            verdict.oracle.extend(str(problem) for problem in per_role.get("oracle") or [])
        else:
            verdict.shared.extend(str(problem) for problem in boundaries["problems"])

    typecheck = report.get("typecheck") or {}
    if typecheck.get("status") == "fail":
        tail = [str(line) for line in typecheck.get("tail") or []]
        errors = [str(line) for line in typecheck.get("errors") or []]
        oracle_name = Path(ticket.oracle_test_file).name
        coder_names = [name for name in (Path(ticket.target_file).name,
                                         Path(ticket.test_file).name) if name]
        # Con `errors` (mensaje + posición extraídos de la salida completa) la atribución y el
        # detalle dejan de depender de los últimos renglones de la caja de `clerk`.
        evidence = errors + tail
        blames_oracle = bool(oracle_name) and any(oracle_name in line for line in evidence)
        blames_coder = any(any(name in line for line in evidence) for name in coder_names)
        detail = "; ".join(errors[:3] or tail[-3:]) or "sin detalle"
        if blames_oracle:
            # El detalle del Oracle no reutiliza `detail`: sale solo de sus propias líneas (`P6`).
            oracle_detail = oracle_typecheck_detail(ticket, errors, tail)
            verdict.oracle.append(f"el `clerk typecheck` global falla en tu fichero ({oracle_detail})")
        if blames_coder or not (blames_oracle or blames_coder):
            verdict.coder.append(f"el `clerk typecheck` global falla ({detail})")

    verdict.coder.extend(role_failures(report, "coder", ticket.test_file))
    verdict.oracle.extend(role_failures(report, "oracle", ticket.oracle_test_file))

    verdict.summary = [
        f"cruce: {'verde' if report.get('ok') else 'rojo'}",
        f"typecheck: {typecheck.get('status', 'no ejecutado')}",
    ]
    for role in ("coder", "oracle"):
        for backend, data in ((report.get("files") or {}).get(role) or {}).items():
            verdict.summary.append(
                f"{role} · {backend}: {data.get('passed', 0)} pasados, "
                f"{data.get('failed', 0)} fallidos [{data.get('status')}]"
            )
    verdict.ok = bool(report.get("ok")) and not (verdict.coder or verdict.oracle or verdict.shared)
    return verdict


ORACLE_FORBIDDEN_MARKERS = ("diff --git", "--- a/", "+++ b/", "git diff", "```diff")
# Lo que lee el Oracle cuando el typecheck le acusa pero no queda ninguna línea suya presentable.
ORACLE_NEUTRAL_TYPECHECK_DETAIL = (
    "sin detalle atribuible solo a tu fichero: repite `clerk typecheck` en tu worktree"
)


def oracle_typecheck_detail(ticket: Ticket, errors: Sequence[str], tail: Sequence[str]) -> str:
    """Detalle del typecheck global que puede leer el Oracle (`P6`, `AGENTS.md` §5.2).

    Se filtran **tanto `errors` como `tail`** antes de elegir: solo cuentan las líneas que citan el
    fichero del Oracle, con las rutas del Coder tachadas, y se descarta cualquier línea que aún
    nombre un fichero del Coder o parezca un diff. Se prefieren las de `errors` (mensaje y posición
    extraídos de la salida completa) y, si no queda ninguna, las de `tail`. Sin evidencia propia, el
    Oracle recibe un mensaje neutro en lugar de los últimos renglones de la caja de `clerk`, que
    pueden ser código o errores del Coder.
    """
    oracle_name = Path(ticket.oracle_test_file).name
    coder_names = [name for name in (Path(ticket.target_file).name, Path(ticket.test_file).name) if name]

    def own(lines: Sequence[str]) -> list[str]:
        selected: list[str] = []
        for line in lines:
            if not oracle_name or oracle_name not in line:
                continue
            clean = redact_for_oracle(line, ticket).strip()
            if any(name in clean for name in coder_names):
                continue
            if any(marker in clean for marker in ORACLE_FORBIDDEN_MARKERS):
                continue
            selected.append(clean)
        return selected

    lines = own(errors)[:3] or own(tail)[-3:]
    return "; ".join(lines) or ORACLE_NEUTRAL_TYPECHECK_DETAIL


def oracle_isolation_problems(
    message: str, ticket: Ticket, *, extra_forbidden: Sequence[str] = ()
) -> list[str]:
    """Lo que un mensaje al Oracle no puede contener nunca (`AGENTS.md` §5.2).

    Se comprueba sobre el mensaje ya construido, así que sirve de red de seguridad aunque alguien
    cambie `oracle_feedback()` en el futuro: aparece la ruta del módulo del Coder, la de sus tests,
    su rama o un diff, y el envío se aborta con `IsolationError`.
    """
    forbidden = [ticket.target_file, ticket.test_file, *extra_forbidden]
    problems = [
        f"el mensaje al Oracle menciona material del Coder: '{token}'"
        for token in forbidden
        if token and token in message
    ]
    problems.extend(
        f"el mensaje al Oracle parece llevar un diff ('{marker}')"
        for marker in ORACLE_FORBIDDEN_MARKERS
        if marker in message
    )
    return problems


def assert_oracle_isolation(
    message: str, ticket: Ticket, *, extra_forbidden: Sequence[str] = ()
) -> None:
    """Aborta el envío si el mensaje al Oracle filtra algo del Coder."""
    problems = oracle_isolation_problems(message, ticket, extra_forbidden=extra_forbidden)
    if problems:
        raise IsolationError(
            f"[{ticket.id}] mensaje al Oracle descartado por aislamiento: " + "; ".join(problems)
        )


def redact_for_oracle(
    text: str, ticket: Ticket, *, extra_forbidden: Sequence[str] = ()
) -> str:
    """Tacha del texto cualquier ruta o rama del Coder antes de que llegue al Oracle.

    No basta con no citarlas al construirlo: si el Oracle se salió de su contrato, el mensaje de
    `verify-scope` puede nombrar el módulo del Coder y entonces el filtro se activaría. Se tacha
    aquí, y `assert_oracle_isolation()` sigue siendo la red que aborta si algo se escapa.
    """
    redacted = text
    for token in (ticket.target_file, ticket.test_file, *extra_forbidden):
        if token:
            redacted = redacted.replace(token, "<fichero que no es el tuyo>")
    return redacted


def oracle_feedback(
    ticket: Ticket, verdict: Verdict, *, extra_forbidden: Sequence[str] = ()
) -> str:
    """Mensaje de reintento para el Oracle: solo su contrato, su typecheck y sus casos.

    Nunca dice qué implementó el Coder ni qué valores esperaba. Si un caso suyo divergió, se le
    pide que lo recalcule **a mano desde el BOE** y que, si el texto no sostiene el cálculo, abra
    una duda `needs_adr`: ajustar el caso para que cuadre con el código es lo que la Oleada 2
    prohíbe (`AGENTS.md` §5.2 y §5.13).
    """
    lines = [
        f"[{ticket.id}] verificación ciega de tu fichero de tests: no cuadra.",
        f"Tu fichero: {ticket.oracle_test_file} (módulo `{ticket.module_name}`).",
        "",
        "Lo que hay que revisar de tu entrega:",
    ]
    lines.extend(
        f"- {redact_for_oracle(reason, ticket, extra_forbidden=extra_forbidden)}"
        for reason in verdict.oracle
    )
    lines.extend(
        [
            "",
            "Qué hacer, en este orden:",
            "1. Recalcula a mano cada caso implicado desde el texto literal del BOE fijado en",
            "   `sources/`, sin mirar ninguna implementación: tus valores salen de la ley.",
            "2. Si tu cálculo era correcto y el texto no deja lugar a dudas, deja el caso como está",
            "   y abre una duda con `needs_adr: true` en tu cierre",
            f"   `docs/ticket_reports/{ticket.id}__oracle.json` explicando la divergencia.",
            "3. Si el error era tuyo (tramo mal leído, redondeo, frontera `u±0.01`), corrige el caso.",
            "",
            "No adaptes ningún caso a lo que devuelva el módulo: el valor del Oracle es que sus",
            "cifras se deducen del BOE y no de la implementación (`AGENTS.md` §5.2).",
        ]
    )
    return "\n".join(lines) + "\n"


def coder_feedback(ticket: Ticket, verdict: Verdict) -> str:
    """Mensaje de reintento para el Coder: su contrato, su typecheck y sus fallos."""
    lines = [
        f"[{ticket.id}] el cruce ciego sigue en rojo.",
        f"Tu módulo: {ticket.target_file} · tus tests: {ticket.test_file}.",
        "",
        "Lo que hay que corregir:",
    ]
    lines.extend(f"- {reason}" for reason in verdict.coder + verdict.shared)
    lines.extend(
        [
            "",
            "Reglas de la entrega (AGENTS.md §5):",
            "- Solo tu módulo y tu `test_file`; el fichero del Oracle no se toca.",
            "- Redondeo único al final (ADR 003 §3.d): arrastra en `decimal` y convierte a `money`",
            "  una sola vez.",
            "- Catala se detiene en el primer error de cada módulo: arregla uno y repite el mismo",
            "  comando hasta verde; no des por hecho que el que ves es el único.",
            "- Corrige el módulo, nunca la puerta: no borres, comentes ni relajes un caso o un umbral,",
            "  ni cambies un valor esperado para que cuadre con tu código (AGENTS.md §5.14). Si el BOE",
            "  no lo sostiene, abre la duda en `open_doubts` de tu cierre.",
            "- `clerk typecheck` global en verde y `clerk test` de tu módulo en verde.",
            f"- Cierre en `docs/ticket_reports/{ticket.id}__coder.json`.",
        ]
    )
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------------------------
# Puerta de cierres: escalado y hallazgos del Blind Auditor
# --------------------------------------------------------------------------------------------


def escalation_reasons(worktree: Path, ticket: Ticket) -> list[str]:
    """Cierres del ticket que piden ADR o que dejan una comprobación en rojo.

    Se leen del worktree del agente (donde viven sus `docs/ticket_reports/`), no del repo base.
    """
    errors, _warnings, collection = collect_reports.collect(worktree, strict=False)
    reasons: list[str] = []
    for doubt in collection.doubts:
        if doubt.ticket_id != ticket.id:
            continue
        if doubt.needs_adr:
            reasons.append(f"duda con `needs_adr` ({doubt.role}): {doubt.summary}")
        elif doubt.severity == "alta":
            reasons.append(f"duda de severidad alta ({doubt.role}): {doubt.summary}")
    for summary in collection.reports:
        if summary.ticket_id == ticket.id and summary.checks_failed:
            reasons.append(
                f"el cierre del {summary.role} deja {summary.checks_failed} comprobación(es) en rojo"
            )
    for error in errors:
        if ticket.id in error:
            reasons.append(f"cierre inválido: {error}")
    return reasons


# Rondas de corrección automática que pide un auditor: cabecera del *feedback* al Coder.
AUDIT_FIX_HEADER = (
    "El Blind Auditor ha rechazado el módulo de este ticket, que ya está en el target. Corrige SOLO "
    "lo que señala (sin tocar el texto legal fijado salvo para completarlo literalmente desde "
    "`sources/`, y con el redondeo único de ADR 003 §3.d); los tests del Oracle que ya están en el "
    "target deben seguir en verde. Hallazgos:\n\n"
)


def audit_findings(cwd: Path, ticket_id: str) -> tuple[list[str], list[str]]:
    """(dudas que piden ADR, hallazgos corregibles) del cierre del auditor en `cwd`.

    Corregible = duda de severidad `alta` sin `needs_adr`, o una comprobación en `fail`: vuelve al
    Coder en el acto (AGENTS.md §5.7). Lo que pide ADR lo decide Opus.
    """
    path = cwd / orchestrate_wave2.report_path(ticket_id, "auditor")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return [], []
    adr: list[str] = []
    fixable: list[str] = []
    for doubt in data.get("open_doubts") or []:
        if not isinstance(doubt, dict):
            continue
        line = f"- [{doubt.get('severity', '?')}] {doubt.get('article', '')}: {doubt.get('summary', '')}"
        if doubt.get("needs_adr"):
            adr.append(line)
        elif doubt.get("severity") == "alta":
            fixable.append(line)
    for check in data.get("checks_run") or []:
        if isinstance(check, dict) and check.get("status") == "fail":
            fixable.append(f"- [check en fail] {check.get('command', '')}: {check.get('detail', check.get('output', ''))}")
    return adr, fixable
