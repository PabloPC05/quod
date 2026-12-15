#!/usr/bin/env python3
"""Comprobador de los contratos de interfaz `produces` / `consumes` de los backlogs.

Lee **todo lo que declara tickets** —las fusiones de oleada (`docs/WAVE*_BACKLOG.json`), los
fragmentos del Planner de todas las oleadas (`docs/wave2_backlog/`, `docs/wave4_backlog/`,
`docs/wave5_backlog/`, `docs/wave6_backlog/`) y `docs/bloque0_backlog.json`, todo por
`backlog_fragments.py`— y el código real de `src/**/*.catala_en.md`. De los bloques
```catala-metadata``` extrae las declaraciones de cada `scope` (`input`, `internal` y `output`,
con tipo y línea) y los subscopes
(`nombre scope Modulo.Scope`); de los bloques ```catala``` extrae las aplicaciones en línea
(`output of Modulo.Scope`). Con eso verifica:

(a) cada `produces` de un ticket existe como `output` con ese tipo en el módulo del
    ticket;
(b) cada `consumes` existe en el scope consumidor y su origen `from_*` existe como
    `output` compatible en el módulo del ticket productor, que además tiene que
    listarlo en su propia lista `produces` (contrato declarado por las dos partes).
    El lado consumidor depende de `via`: `input` (por defecto) exige un `input` con
    ese nombre y tipo; `subscope` exige que el scope declare
    `name scope <Módulo del productor>.<from_scope>`; `inline` exige que `name` esté
    declarado en el scope (como `internal` o `input`), que el módulo tenga `> Using`
    del productor y que lo aplique con `output of <Módulo>.<from_scope>`;
(c) las entradas con `status` "mismatch" o "pending" se informan siempre, sin
    bloquear: son huecos de interfaz ya registrados a propósito en el backlog. La
    entrada se lista aunque no falle ninguna comprobación mecánica (por ejemplo,
    cuando el único desajuste es el nombre del input).

El productor de un `consumes` puede estar en **otro** backlog (un módulo autonómico que consume
la base liquidable general de la Oleada 1): los tickets de todos los ficheros se resuelven en un
solo índice. Un `id` repetido es un error **salvo** que las dos declaraciones sean el mismo
ticket —su fusión y su fragmento del Planner—, que es el caso normal desde que un ticket vive en
los dos sitios.

Un `consumes` con `from`, `from_scope` y `from_name` a null documenta un dato que
ningún ticket publica; se admite solo si la entrada está marcada.

Dos huecos son **pendientes**, no rotos, porque el backlog va por delante del código (`ADR 013`):

- el ticket cuyo `target_file` todavía no existe en `src/` (los fragmentos de las Oleadas 4, 5 y
  6, y los esqueletos que el cableado deja en la 2): su contrato se registra como pendiente;
- el `consumes` cuyo productor está congelado pero su módulo aún no se ha escrito.

Y un ticket que **solo** declara un fragmento de la Oleada 2, sin que su fusión
(`docs/WAVE2_BACKLOG.json`, que es el contrato de registro de la territorial) lo recoja todavía,
es un borrador del Planner: sus desajustes salen como aviso con su TODO en vez de bloquear, y el
mismo desajuste bloquea en cuanto el Integrador lo fusiona.

Los tipos se comparan tras quitar el calificador de módulo (`Joint_filing.X` y `X`
son el mismo tipo), porque Catala admite las dos formas.

Uso:
    python3 scripts/check_contracts.py            # informe legible
    python3 scripts/check_contracts.py --json     # informe en JSON

Código de salida: 1 solo si hay errores no registrados como `mismatch`/`pending`/aviso o si no
hay ningún fichero de tickets en `docs/`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (hermano del script, no un paquete)

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
BACKLOG_PATH = ROOT / "docs/WAVE1_BACKLOG.json"
BACKLOG_GLOB = "WAVE*_BACKLOG.json"

BLOCK_RE = re.compile(r"^```(catala-metadata|catala)\s*$", re.MULTILINE)
MODULE_RE = re.compile(r"^>\s*Module\s+([A-Za-z0-9_.]+)\s*$", re.MULTILINE)
USING_RE = re.compile(r"^>\s*Using\s+([A-Za-z0-9_.]+)\s*$", re.MULTILINE)
DECL_SCOPE_RE = re.compile(r"^\s*declaration\s+scope\s+([A-Za-z0-9_.]+)\s*:", re.MULTILINE)
DECL_MEMBER_RE = re.compile(
    r"^\s*(input|internal|output)\s+([A-Za-z0-9_]+)\s+content\s+(.+?)\s*$", re.MULTILINE
)
CODE_SCOPE_RE = re.compile(r"^\s*(?:declaration\s+)?scope\s+([A-Za-z0-9_.]+)\s*:")
SUB_SCOPE_RE = re.compile(r"^\s*([a-z][A-Za-z0-9_]*)\s+scope\s+([A-Za-z0-9_.]+)\s*$")
INLINE_RE = re.compile(r"output\s+of\s+([A-Za-z0-9_.]+)\s+with")

MARKED_STATUSES = ("mismatch", "pending")


def normalize_type(content: str) -> str:
    """Tipo sin comentarios ni calificador de módulo (`A.B` -> `B`), en una línea."""
    text = content.split("#", 1)[0]
    text = " ".join(text.split())
    return re.sub(r"\b[A-Z][A-Za-z0-9_]*\.", "", text)


class ScopeInfo:
    """Declaraciones de un scope, con la línea de cada nombre."""

    def __init__(self, name: str, line: int) -> None:
        self.name = name
        self.line = line
        self.members: dict[str, tuple[str, str, int]] = {}  # nombre -> (kind, tipo, línea)
        self.subscopes: dict[str, tuple[str, int]] = {}  # nombre -> (Módulo.Scope, línea)

    def add(self, kind: str, name: str, type_: str, line: int) -> None:
        self.members[name] = (kind, type_, line)


class ModuleInfo:
    """Un `.catala_en.md`: sus scopes, sus subscopes y sus `> Using`."""

    def __init__(self, name: str, path: Path, root: Path = ROOT) -> None:
        self.name = name
        self.path = path
        self.root = root
        self.scopes: dict[str, ScopeInfo] = {}
        self.using: set[str] = set()
        self.inline_calls: set[str] = set()  # "Módulo.Scope"

    def rel(self) -> str:
        return self.path.relative_to(self.root).as_posix()

    def location(self, line: int | None) -> str:
        return self.rel() if line is None else f"{self.rel()}:{line}"

    def member(self, scope: str, name: str) -> tuple[str, str, int] | None:
        """(kind, tipo, línea) del nombre dentro del scope, o None si no existe."""
        info = self.scopes.get(scope)
        if info is None:
            return None
        return info.members.get(name)


def _line_of(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def _iter_blocks(text: str):
    """Devuelve (lenguaje, cuerpo, línea de la primera línea del cuerpo)."""
    for match in BLOCK_RE.finditer(text):
        start = match.end()
        end = text.find("```", start)
        if end == -1:
            continue
        yield match.group(1), text[start:end], _line_of(text, start)


def parse_module(path: Path, root: Path = ROOT) -> ModuleInfo | None:
    text = path.read_text(encoding="utf-8")
    header = MODULE_RE.search(text)
    if header is None:
        return None
    module = ModuleInfo(header.group(1), path, root)
    module.using = set(USING_RE.findall(text))

    for language, body, body_line in _iter_blocks(text):
        current: ScopeInfo | None = None
        for offset, raw in enumerate(body.split("\n")):
            line = body_line + offset
            pattern = DECL_SCOPE_RE if language == "catala-metadata" else CODE_SCOPE_RE
            scope_match = pattern.match(raw)
            if scope_match is not None:
                name = scope_match.group(1)
                current = module.scopes.get(name)
                if current is None and language == "catala-metadata":
                    current = ScopeInfo(name, line)
                    module.scopes[current.name] = current
                continue
            if current is not None:
                sub_match = SUB_SCOPE_RE.match(raw)
                if sub_match is not None:
                    current.subscopes[sub_match.group(1)] = (sub_match.group(2), line)
                if language == "catala-metadata":
                    member_match = DECL_MEMBER_RE.match(raw)
                    if member_match is not None:
                        kind, name, content = member_match.groups()
                        current.add(kind, name, normalize_type(content), line)
            if language == "catala":
                for inline_match in INLINE_RE.finditer(raw):
                    module.inline_calls.add(inline_match.group(1))
    return module


def load_modules(root: Path = ROOT) -> dict[str, ModuleInfo]:
    """Todos los módulos de `src/` (incluidos los de `src/ccaa/`), sin los ficheros de tests."""
    modules: dict[str, ModuleInfo] = {}
    src = root / "src"
    if not src.is_dir():
        return modules
    for path in sorted(src.rglob("*.catala_en.md")):
        if "tests" in path.relative_to(src).parts:
            continue
        module = parse_module(path, root)
        if module is not None:
            modules[module.name] = module
    return modules


def backlog_paths(root: Path = ROOT) -> list[Path]:
    """Todo fichero que declara tickets: fusiones, fragmentos de todas las oleadas y bloque 0.

    Sin `backlog_fragments` los contratos de los fragmentos de las oleadas 4, 5 y 6 y los del
    bloque 0 quedaban sin comprobar (`ADR 013`).
    """
    return backlog_fragments.ticket_source_paths(root)


def load_backlogs(root: Path = ROOT) -> list[tuple[str, dict]]:
    """(nombre del fichero, contenido) de cada backlog de oleada, en orden estable."""
    loaded: list[tuple[str, dict]] = []
    for path in backlog_paths(root):
        loaded.append((path.relative_to(root).as_posix(), json.loads(path.read_text(encoding="utf-8"))))
    return loaded


def _describe(entry: dict) -> str:
    scope = entry.get("scope") or "?"
    name = entry.get("name") or "?"
    type_ = entry.get("type") or "?"
    return f"{scope}.{name} ({type_})"


def _origin(entry: dict) -> str:
    from_ticket = entry.get("from")
    if from_ticket is None:
        return "sin productor"
    scope = entry.get("from_scope")
    name = entry.get("from_name")
    if scope is None and name is None:
        return f"{from_ticket} (sin salida concreta)"
    return f"{from_ticket} {scope}.{name}"


def planner_fragment_ticket_ids(root: Path) -> frozenset[str]:
    """Ids de los tickets de los fragmentos del Planner de todas las oleadas."""
    ids: set[str] = set()
    for path in backlog_fragments.fragment_paths(root):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for ticket in data.get("tickets", []) if isinstance(data, dict) else []:
            if isinstance(ticket, dict) and ticket.get("id"):
                ids.add(str(ticket["id"]))
    return frozenset(ids)


def pending_ticket(root: Path, ticket: dict) -> bool:
    """El ticket declara su módulo y ese módulo todavía no está implementado en `src/`.

    Es el caso de los fragmentos de las oleadas 4, 5 y 6 —y de los esqueletos que el cableado
    deja en la 2—: el backlog va por delante del código, así que su contrato no se puede
    comprobar todavía y se registra como pendiente, no como roto.
    """
    target = ticket.get("target_file")
    if not isinstance(target, str) or not target.strip().startswith("src/"):
        return False
    return not (root / target.strip()).is_file()


def same_ticket(one: dict, other: dict) -> bool:
    """Las dos declaraciones describen el mismo ticket: su fusión y su fragmento del Planner."""
    keys = ("module_name", "target_file", "test_file", "oracle_test_file")
    return all(str(one.get(key) or "") == str(other.get(key) or "") for key in keys)


class Report:
    """Acumula errores y entradas registradas (mismatch/pending)."""

    root: Path = ROOT

    def __init__(self) -> None:
        self.errors: list[dict] = []
        self.warnings: list[dict] = []
        self.mismatches: list[dict] = []
        self.pending: list[dict] = []
        self.stats = {"modules": 0, "tickets": 0, "produces": 0, "consumes": 0}

    def error(
        self, ticket: str, message: str, location: str | None, *, soft: bool = False
    ) -> None:
        """Un problema del contrato: bloquea, salvo que la declaración sea un borrador.

        `soft` es para el ticket que solo vive en un fragmento de la Oleada 2 y que la fusión
        todavía no recoge: el contrato de la 2 que manda es el de `docs/WAVE2_BACKLOG.json`, así
        que el desajuste del fragmento se informa con su TODO y el día que el Integrador lo
        fusione el mismo desajuste bloquea.
        """
        record = {"ticket": ticket, "message": message, "location": location}
        if soft:
            self.warnings.append(record)
            return
        self.errors.append(record)

    def marked(
        self, status: str, ticket: str, headline: str, problems: list[str], location: str | None
    ) -> None:
        detail = "; ".join(problems) if problems else "sin desajuste mecánico más allá del registrado"
        record = {
            "ticket": ticket,
            "message": f"{headline} [{detail}]",
            "location": location,
        }
        if status == "mismatch":
            self.mismatches.append(record)
        else:
            self.pending.append(record)

    def settle(
        self,
        status: str | None,
        ticket: str,
        headline: str,
        problems: list[str],
        location: str | None,
        note: str | None,
        *,
        soft: bool = False,
    ) -> None:
        """Convierte los problemas de una entrada en error o en registro marcado."""
        if status in MARKED_STATUSES:
            problems = list(problems)
            if not problems:
                problems = ["sin desajuste mecánico: el hueco es de nombre o de magnitud agregada"]
            if note:
                problems.append(f"nota: {note}")
            self.marked(status, ticket, headline, problems, location)
            return
        if not problems:
            return
        for problem in problems:
            self.error(ticket, f"{headline}: {problem}", location, soft=soft)


def _entry_status(entry: dict) -> str | None:
    status = entry.get("status")
    return status if isinstance(status, str) and status in MARKED_STATUSES else None


def check_produces(report: Report, ticket: dict, module: ModuleInfo, *, soft: bool = False) -> None:
    ticket_id = ticket["id"]
    for entry in ticket.get("produces") or []:
        report.stats["produces"] += 1
        status = _entry_status(entry)
        note = entry.get("note")
        headline = f"produces {_describe(entry)}"
        problems: list[str] = []
        location: str | None = module.rel()
        scope = entry.get("scope")
        name = entry.get("name")
        expected = normalize_type(str(entry.get("type") or ""))
        if not scope or not name or not expected:
            problems.append("entrada incompleta: faltan scope, name o type")
        elif scope not in module.scopes:
            problems.append(f"el módulo no declara el scope `{scope}`")
        else:
            declared = module.member(str(scope), str(name))
            if declared is None:
                problems.append(f"`{scope}` no declara `{name}`")
            else:
                kind, actual, line = declared
                location = module.location(line)
                if kind != "output":
                    problems.append(f"`{name}` está declarado como `{kind}`, no como `output`")
                elif normalize_type(actual) != expected:
                    problems.append(
                        f"el código declara `{normalize_type(actual)}` y el contrato `{expected}`"
                    )
        report.settle(status, ticket_id, headline, problems, location, note, soft=soft)


def check_consumes(
    report: Report,
    backlog: dict,
    modules: dict[str, ModuleInfo],
    ticket: dict,
    module: ModuleInfo,
    *,
    soft: bool = False,
) -> None:
    ticket_id = ticket["id"]
    for entry in ticket.get("consumes") or []:
        report.stats["consumes"] += 1
        status = _entry_status(entry)
        note = entry.get("note")
        headline = f"consumes {_describe(entry)} ← {_origin(entry)}"
        problems: list[str] = []
        scope = entry.get("scope")
        name = entry.get("name")
        expected = normalize_type(str(entry.get("type") or ""))
        via = entry.get("via") or "input"
        consumer_location = module.rel()
        if not scope or not name or not expected:
            problems.append("entrada incompleta: faltan scope, name o type")
            report.settle(status, ticket_id, headline, problems, consumer_location, note, soft=soft)
            continue
        if via not in ("input", "subscope", "inline"):
            problems.append(f"`via` desconocida: `{via}`")
        scope_info = module.scopes.get(str(scope))
        if scope_info is None:
            problems.append(f"el módulo consumidor no declara el scope `{scope}`")
        else:
            consumer_location, via_problems = _check_consumer_side(
                module, scope_info, entry, expected, via
            )
            problems.extend(via_problems)
        producer = _resolve_producer(
            report, backlog, modules, ticket_id, module, entry, soft=soft
        )
        if producer is not None:
            problems.extend(_check_producer_side(producer[0], producer[1], entry, expected))
        elif entry.get("from") is None:
            problems.append("`from` es null: ningún ticket publica ese dato")
        report.settle(status, ticket_id, headline, problems, consumer_location, note, soft=soft)


def _resolve_producer(
    report: Report,
    backlog: dict,
    modules: dict[str, ModuleInfo],
    ticket_id: str,
    module: ModuleInfo,
    entry: dict,
    *,
    soft: bool = False,
) -> tuple[dict, ModuleInfo] | None:
    """(ticket, módulo) del productor citado en `from`, o None si no hay productor."""
    from_ticket = entry.get("from")
    if from_ticket is None:
        return None
    producer_ticket = next(
        (t for t in backlog.get("tickets", []) if t.get("id") == from_ticket), None
    )
    if producer_ticket is None:
        problem = f"`from` cita el ticket inexistente `{from_ticket}`"
        status = entry.get("status")
        if from_ticket in planner_fragment_ticket_ids(report.root):
            # El productor existe en un fragmento del Planner pero aún no se ha integrado en la
            # fusión (`docs/WAVE2_BACKLOG.json`): el contrato está pendiente, no roto.
            problem = f"el productor `{from_ticket}` está congelado pero aún no integrado"
            report.marked("pending", ticket_id, f"consumes {_describe(entry)}", [problem], module.rel())
        elif status in MARKED_STATUSES:
            # Productor aún no integrado (p. ej. un ticket de la Oleada 2 pendiente de fusión):
            # se registra, no bloquea.
            report.marked(status, ticket_id, f"consumes {_describe(entry)}", [problem], module.rel())
        else:
            report.error(
                ticket_id, f"consumes {_describe(entry)}: {problem}", module.rel(), soft=soft
            )
        return None
    if producer_ticket.get("id") == ticket_id:
        return producer_ticket, module
    producer_module = modules.get(str(producer_ticket.get("module_name") or ""))
    if producer_module is None:
        frozen = from_ticket in planner_fragment_ticket_ids(report.root)
        if frozen or pending_ticket(report.root, producer_ticket):
            # El productor está congelado en su fragmento (o su módulo aún no se ha escrito) pero
            # no está integrado: el contrato está pendiente, no roto.
            report.marked(
                "pending",
                ticket_id,
                f"consumes {_describe(entry)}",
                [f"el productor `{from_ticket}` está congelado pero aún no integrado"],
                module.rel(),
            )
            return None
        report.error(
            ticket_id,
            f"consumes {_describe(entry)}: el productor `{from_ticket}` no tiene módulo analizable",
            module.rel(),
            soft=soft,
        )
        return None
    return producer_ticket, producer_module


def _check_consumer_side(
    module: ModuleInfo, scope_info: ScopeInfo, entry: dict, expected: str, via: str
) -> tuple[str, list[str]]:
    """Comprueba el lado consumidor y devuelve (ubicación relevante, problemas)."""
    problems: list[str] = []
    location = module.location(scope_info.line)
    name = str(entry["name"])
    if via == "subscope":
        binding = scope_info.subscopes.get(name)
        if binding is None:
            problems.append(f"`{scope_info.name}` no declara el subscope `{name}`")
            return location, problems
        target, line = binding
        location = module.location(line)
        from_scope = entry.get("from_scope")
        from_module = _module_of_scope(module, str(from_scope)) if from_scope else None
        if from_scope and from_module and target != f"{from_module}.{from_scope}":
            problems.append(f"el subscope `{name}` apunta a `{target}`")
        return location, problems

    declared = scope_info.members.get(name)
    if declared is None:
        problems.append(f"`{scope_info.name}` no declara `{name}`")
        return location, problems
    kind, actual, line = declared
    location = module.location(line)
    if via == "inline":
        if kind == "input":
            problems.append(f"se declara `via: inline` pero `{name}` es un `input`")
        if normalize_type(actual) != expected:
            problems.append(
                f"el código declara `{name}` como `{normalize_type(actual)}` y el contrato `{expected}`"
            )
        from_scope = entry.get("from_scope")
        from_module = _module_of_scope(module, str(from_scope)) if from_scope else None
        if from_module is not None:
            if from_module not in module.using:
                problems.append(f"falta `> Using {from_module}`")
            if f"{from_module}.{from_scope}" not in module.inline_calls:
                problems.append(f"el módulo no aplica `output of {from_module}.{from_scope}`")
        return location, problems

    if kind != "input":
        problems.append(f"`{name}` está declarado como `{kind}`, no como `input`")
    if normalize_type(actual) != expected:
        problems.append(
            f"el código declara `{name}` como `{normalize_type(actual)}` y el contrato `{expected}`"
        )
    return location, problems


def _module_of_scope(module: ModuleInfo, scope: str) -> str | None:
    """Módulo al que pertenece `scope` según los subscopes y llamadas del propio módulo."""
    for info in module.scopes.values():
        for target, _line in info.subscopes.values():
            if target.endswith(f".{scope}"):
                return target[: -len(scope) - 1]
    for target in module.inline_calls:
        if target.endswith(f".{scope}"):
            return target[: -len(scope) - 1]
    return None


def _check_producer_side(
    producer_ticket: dict, producer_module: ModuleInfo, entry: dict, expected: str
) -> list[str]:
    from_scope = entry.get("from_scope")
    from_name = entry.get("from_name")
    if from_scope is None or from_name is None:
        return []
    problems: list[str] = []
    declared = producer_module.member(str(from_scope), str(from_name))
    if declared is None:
        problems.append(f"`{entry.get('from')}` no declara `{from_scope}.{from_name}`")
    else:
        kind, actual, _line = declared
        if kind != "output":
            problems.append(f"`{from_scope}.{from_name}` está declarado como `{kind}`, no como `output`")
        elif normalize_type(actual) != expected:
            problems.append(
                f"el productor publica `{normalize_type(actual)}` y el contrato espera `{expected}`"
            )
    produced = {
        (str(item.get("scope")), str(item.get("name")))
        for item in producer_ticket.get("produces") or []
    }
    if (str(from_scope), str(from_name)) not in produced:
        problems.append(
            f"`{producer_ticket.get('id')}` no lista `{from_scope}.{from_name}` en su `produces`"
        )
    blocked_scopes = {
        str(item.get("scope"))
        for item in producer_ticket.get("scope_states") or []
        if isinstance(item, dict) and item.get("state") == "bloqueado"
    }
    if producer_ticket.get("contract_state") == "bloqueado" or str(from_scope) in blocked_scopes:
        problems.append(
            f"`{producer_ticket.get('id')}` está bloqueado y no puede ser la fuente de "
            f"`{from_scope}.{from_name}`: un consumidor no puede colgar de un contrato bloqueado"
        )
    return problems


def run(root: Path = ROOT) -> Report:
    """Comprueba los contratos de todos los backlogs de oleada contra el código de `src/`."""
    report = Report()
    report.root = root
    modules = load_modules(root)
    report.stats["modules"] = len(modules)

    backlogs = load_backlogs(root)
    report.stats["backlogs"] = len(backlogs)
    if not backlogs:
        report.error(
            "<backlog>",
            f"no hay ningún docs/{BACKLOG_GLOB} en el repo: no hay contratos que comprobar",
            None,
        )
        return report

    # Un solo índice de tickets: el productor de un `consumes` puede vivir en otro backlog.
    tickets: dict[str, dict] = {}
    origin: dict[str, str] = {}
    for name, backlog in backlogs:
        for ticket in backlog.get("tickets", []):
            ticket_id = str(ticket.get("id"))
            if ticket_id in tickets:
                # El mismo ticket lo declaran su fusión y su fragmento del Planner: es una sola
                # declaración leída dos veces. Si no coinciden, uno de los dos está desfasado.
                if same_ticket(ticket, tickets[ticket_id]):
                    continue
                report.error(
                    ticket_id,
                    f"ticket duplicado: ya está en {origin[ticket_id]} y se repite en {name}",
                    None,
                )
                continue
            tickets[ticket_id] = ticket
            origin[ticket_id] = name

    # Un ticket que solo declara un fragmento de la Oleada 2 y que su fusión todavía no recoge es
    # un borrador del Planner: el contrato de la 2 que manda es `docs/WAVE2_BACKLOG.json`, así que
    # sus desajustes se informan con su TODO en vez de bloquear.
    fusion = {
        path.relative_to(root).as_posix() for path in backlog_fragments.backlog_paths(root)
    }
    draft = {
        path.relative_to(root).as_posix()
        for path in backlog_fragments.fragment_paths(root, waves={"2"})
    }
    integrated = {
        str(ticket.get("id"))
        for name, backlog in backlogs
        if name in fusion
        for ticket in backlog.get("tickets", [])
        if isinstance(ticket, dict)
    }

    merged = {"tickets": list(tickets.values())}
    for ticket_id, ticket in tickets.items():
        module, has_contract = _module_of(ticket, modules)
        if module is None:
            if not (ticket.get("produces") or ticket.get("consumes")):
                continue
            if pending_ticket(root, ticket):
                report.marked(
                    "pending",
                    ticket_id,
                    "contrato sin comprobar",
                    [
                        f"el módulo `{ticket.get('module_name')}` de {origin[ticket_id]} aún no "
                        "está implementado: el backlog va por delante del código"
                    ],
                    None,
                )
            else:
                report.error(
                    ticket_id, "declara contrato pero no tiene `module_name` analizable", None
                )
            continue
        report.stats["tickets"] += 1
        if not has_contract:
            report.error(ticket_id, f"sin listas `produces`/`consumes` en {origin[ticket_id]}", module.rel())
            continue
        soft = origin[ticket_id] in draft and ticket_id not in integrated
        check_produces(report, ticket, module, soft=soft)
        check_consumes(report, merged, modules, ticket, module, soft=soft)
    return report


def _module_of(ticket: dict, modules: dict[str, ModuleInfo]) -> tuple[ModuleInfo | None, bool]:
    """(módulo del ticket o None, si declara las claves de contrato)."""
    has_contract = "produces" in ticket or "consumes" in ticket
    module_name = ticket.get("module_name")
    module = modules.get(str(module_name)) if module_name else None
    return module, has_contract


def print_human(report: Report) -> None:
    stats = report.stats
    print("Contratos de interfaz (backlogs, fragmentos del Planner y bloque 0) — comprobación mecánica")
    print(
        f"  backlogs: {stats.get('backlogs', 0)} · módulos: {stats['modules']} · "
        f"tickets con módulo: {stats['tickets']} · "
        f"produces: {stats['produces']} · consumes: {stats['consumes']}"
    )
    print()

    def dump(title: str, records: list[dict]) -> None:
        print(f"{title} ({len(records)}):")
        if not records:
            print("  (ninguno)")
        for record in records:
            location = f" [{record['location']}]" if record["location"] else ""
            print(f"  - [{record['ticket']}] {record['message']}{location}")
        print()

    dump(
        "AVISOS con TODO (borradores: la fusión de la Oleada 2 no recoge el ticket; no bloquean "
        "hasta que el Integrador lo fusione)",
        report.warnings,
    )
    dump("ERRORES", report.errors)
    dump("MISMATCH registrados (no bloquean)", report.mismatches)
    dump("PENDING registrados (no bloquean)", report.pending)

    if report.errors:
        print(f"check_contracts.py FALLA: {len(report.errors)} error(es) sin registrar.")
    else:
        print(
            "check_contracts.py OK: contratos coherentes con el código "
            f"({len(report.mismatches)} mismatch, {len(report.pending)} pending y "
            f"{len(report.warnings)} avisos de fragmentos sin fusionar registrados)."
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Comprueba los contratos produces/consumes de los backlogs, los fragmentos "
        "del Planner y el bloque 0 contra src/."
    )
    parser.add_argument("--json", action="store_true", help="informe en JSON")
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    args = parser.parse_args(argv)

    if not backlog_paths(args.root):
        print(f"Falta {BACKLOG_GLOB} en {args.root / 'docs'}", file=sys.stderr)
        return 1
    report = run(args.root)

    if args.json:
        print(
            json.dumps(
                {
                    "ok": not report.errors,
                    "errors": report.errors,
                    "warnings": report.warnings,
                    "mismatches": report.mismatches,
                    "pending": report.pending,
                    "summary": report.stats,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print_human(report)
    return 1 if report.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
