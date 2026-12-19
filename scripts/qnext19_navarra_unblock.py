#!/usr/bin/env python3
"""Simulación del desbloqueo de los 45 tickets de Navarra (`W2-NA-01` … `W2-NA-45`).

El fragmento del Planner (`docs/wave2_backlog/navarra.json`) está congelado: este módulo **solo lo
lee**. La simulación responde a tres preguntas con el mismo dato de entrada:

- **Qué depende de qué.** Cierre transitivo de `depends_on`, profundidad de cada ticket y cuántos
  tickets arrastra cada uno si se retrasa (`dependents`).
- **Cuándo puede arrancar.** Rondas: un ticket entra en la ronda siguiente al último de sus
  dependencias y nunca antes del lote que le toca (`batch_order`: `W2-A` → `W2-B` → `W2-C`).
- **Qué está realmente desbloqueado.** Un ticket está *lanzable* si no le queda ninguna dependencia
  por fusionar y *cerrable* si ninguna duda de severidad `alta` lo alcanza sin decisión. La lista
  «realmente desbloqueable» es la intersección: arranca hoy y puede llegar a `auditado` sin esperar
  a un ADR.

La segunda entrada es `docs/reports/qnext19_navarra_decisiones_20261219.json`, que transcribe el
inventario del ADR-2C (clase de cada duda, tickets que declara y si la lectura obliga a recongelar)
y fija el SHA-256 del fragmento: si el Planner lo recongela, la simulación falla en vez de mentir.
El cruce duda → ticket se recalcula aquí por artículos (`article_covers`) y se contrasta con la
columna del ADR, de modo que las discrepancias se ven en vez de perderse.

Escenarios (`--scenario`), de más a menos conservador:

| Escenario | Dudas que cuenta como cerradas |
| :--- | :--- |
| `hoy` | ninguna (el estado real: el fragmento no se ha tocado) |
| `texto` | las de clase `texto`, que se cierran transcribiendo el texto fijado |
| `decision` | además, las de clase `decision` (decisión fechada en el ADR) |
| `ratificado` | todas, incluidas las de clase `fuente` (tope superior) |

Uso:

```bash
python3 scripts/qnext19_navarra_unblock.py                     # matriz y listas en markdown
python3 scripts/qnext19_navarra_unblock.py --json              # el mismo dato en JSON
python3 scripts/qnext19_navarra_unblock.py --scenario decision # cambia el escenario
python3 scripts/qnext19_navarra_unblock.py --check             # solo invariantes (código 1 si falla)
```
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[1]

FRAGMENT_PATH = Path("docs/wave2_backlog/navarra.json")
DECISIONS_PATH = Path("docs/reports/qnext19_navarra_decisiones_20261219.json")

# Variantes de un artículo que NO son el artículo base: `52` no cubre `52 ter`.
ARTICLE_VARIANTS = ("bis", "ter", "quater", "quinquies", "sexies", "septies", "octies")

ALTA = "alta"

CLASSES = ("texto", "decision", "fuente")

SCENARIOS = ("hoy", "texto", "decision", "ratificado")


# --------------------------------------------------------------------------------------------
# Artículos y dudas
# --------------------------------------------------------------------------------------------


def normalize_article(text: str) -> str:
    """Artículo comparable: sin comillas tipográficas ni espacios de más."""
    return re.sub(r"\s+", " ", text.replace("’", "'").replace("´", "'")).strip()


def article_covers(article: str, ticket_article: str) -> bool:
    """¿El artículo `article` de una duda cae dentro del artículo `ticket_article` de un ticket?

    El Planner escribe la duda con más detalle que el ticket (`62.9.b).b’).2.º` frente a `62.9`),
    así que la duda está cubierta cuando empieza por el artículo del ticket y lo que sigue es un
    separador. Un sufijo que empieza por una variante (`52 ter` frente a `52`) **no** cuenta: son
    preceptos distintos y el `52 ter` tiene su propio ticket.
    """
    outer = normalize_article(article)
    inner = normalize_article(ticket_article)
    if outer == inner:
        return True
    if not outer.startswith(inner):
        return False
    rest = outer[len(inner):]
    if not rest or rest[0] not in " .),":
        return False
    tail = rest.lstrip(" .),")
    if not tail:
        return True
    head = re.match(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", tail)
    return (head.group(0).lower() if head else "") not in ARTICLE_VARIANTS


def bind_by_articles(
    doubts: Sequence[Mapping[str, object]], tickets: Sequence["Ticket"]
) -> dict[str, list[str]]:
    """Duda → tickets cuyo articulado la toca, cruzando los artículos de las dos partes."""
    binding: dict[str, list[str]] = {}
    for doubt in doubts:
        doubt_id = str(doubt.get("id"))
        articles = [str(article) for article in doubt.get("articles") or []]
        binding[doubt_id] = [
            ticket.id
            for ticket in tickets
            if any(article_covers(article, own) for article in articles for own in ticket.articles)
        ]
    return binding


def doubt_short_id(alias: str) -> str:
    """`N-D-4` → `D-4`, que es como el fragmento numera la duda."""
    return alias.split("-", 1)[1] if "-" in alias else alias


# --------------------------------------------------------------------------------------------
# Carga
# --------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Ticket:
    """Un ticket del fragmento con lo que la simulación necesita."""

    id: str
    batch: str
    module_name: str
    target_file: str
    articles: tuple[str, ...]
    depends_on: tuple[str, ...]


@dataclass(frozen=True)
class Doubt:
    """Una duda del fragmento con su clasificación del ADR-2C."""

    id: str
    alias: str
    severity: str
    klass: str
    tickets_adr: tuple[str, ...]
    tickets_articles: tuple[str, ...]
    recongela: bool
    nota: str

    @property
    def is_alta(self) -> bool:
        return self.severity == ALTA


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_fragment(path: Path = FRAGMENT_PATH) -> dict:
    """Fragmento congelado del Planner, sin tocarlo."""
    return json.loads(path.read_text(encoding="utf-8"))


def load_decisions(path: Path = DECISIONS_PATH) -> dict:
    """Clasificación de dudas y huella del fragmento que la simulación espera."""
    return json.loads(path.read_text(encoding="utf-8"))


def tickets_of(fragment: Mapping[str, object]) -> list[Ticket]:
    """Tickets del fragmento, en orden de id (el del Planner)."""
    raw = fragment.get("tickets") or []
    tickets = [
        Ticket(
            id=str(ticket.get("id")),
            batch=str(ticket.get("batch") or ""),
            module_name=str(ticket.get("module_name") or ""),
            target_file=str(ticket.get("target_file") or ""),
            articles=tuple(str(article) for article in ticket.get("articles") or []),
            depends_on=tuple(str(dep) for dep in ticket.get("depends_on") or []),
        )
        for ticket in raw
    ]
    return sorted(tickets, key=lambda ticket: ticket.id)


def doubts_of(
    fragment: Mapping[str, object],
    decisions: Mapping[str, object],
    tickets: Sequence[Ticket],
) -> list[Doubt]:
    """Dudas del fragmento con la clase y la columna de tickets que declara el ADR-2C."""
    declared = {
        str(entry.get("id")): entry for entry in decisions.get("dudas") or [] if isinstance(entry, dict)
    }
    binding = bind_by_articles(fragment.get("open_doubts") or [], tickets)
    doubts: list[Doubt] = []
    for raw in fragment.get("open_doubts") or []:
        doubt_id = str(raw.get("id"))
        entry = declared.get(doubt_id, {})
        alias = str(entry.get("alias") or f"N-{doubt_id}")
        doubts.append(
            Doubt(
                id=doubt_id,
                alias=alias,
                severity=str(raw.get("severity") or ""),
                klass=str(entry.get("clase") or ""),
                tickets_adr=tuple(str(ticket) for ticket in entry.get("tickets_adr") or []),
                tickets_articles=tuple(binding.get(doubt_id) or ()),
                recongela=bool(entry.get("recongela")),
                nota=str(entry.get("nota") or ""),
            )
        )
    return doubts


# --------------------------------------------------------------------------------------------
# Grafo de tickets
# --------------------------------------------------------------------------------------------


@dataclass
class Simulation:
    """El fragmento, sus dudas y todo lo que se puede derivar de ellos."""

    fragment: dict
    decisions: dict
    tickets: list[Ticket]
    doubts: list[Doubt]
    fragment_sha256: str

    def __post_init__(self) -> None:
        self._by_id = {ticket.id: ticket for ticket in self.tickets}
        self._closure: dict[str, frozenset[str]] = {}
        self._depth: dict[str, int] = {}
        self._batch_rank = self._batch_ranks()
        self._schedule_error = ""
        try:
            self._rounds = self._schedule()
        except ValueError as error:
            self._rounds = {}
            self._schedule_error = str(error)

    # -- estructura ---------------------------------------------------------------------------

    @property
    def by_id(self) -> dict[str, Ticket]:
        return self._by_id

    def _batch_ranks(self) -> dict[str, int]:
        order = list((self.fragment.get("batch_order") or {}).keys())
        ranks = {batch: index for index, batch in enumerate(order)}
        for ticket in self.tickets:
            ranks.setdefault(ticket.batch, len(ranks))
        return ranks

    def batch_rank(self, ticket: Ticket) -> int:
        return self._batch_rank.get(ticket.batch, 0)

    # -- dependencias -------------------------------------------------------------------------

    def closure(self, ticket_id: str) -> frozenset[str]:
        """Cierre transitivo de `depends_on` (sin contar el propio ticket)."""
        if ticket_id in self._closure:
            return self._closure[ticket_id]
        seen: set[str] = set()
        stack = list(self._by_id[ticket_id].depends_on)
        while stack:
            current = stack.pop()
            if current in seen or current not in self._by_id:
                continue
            seen.add(current)
            stack.extend(self._by_id[current].depends_on)
        self._closure[ticket_id] = frozenset(seen)
        return self._closure[ticket_id]

    def depth(self, ticket_id: str, visiting: frozenset[str] = frozenset()) -> int:
        """Largo de la cadena más larga de dependencias que termina en este ticket.

        Un ciclo no cuelga la recursión: se corta en el ticket ya visitado y `checks()` lo denuncia.
        """
        if ticket_id in self._depth:
            return self._depth[ticket_id]
        if ticket_id in visiting:
            return 0
        deps = [dep for dep in self._by_id[ticket_id].depends_on if dep in self._by_id]
        outer = visiting | {ticket_id}
        self._depth[ticket_id] = 0 if not deps else 1 + max(self.depth(dep, outer) for dep in deps)
        return self._depth[ticket_id]

    def dependents(self, ticket_id: str) -> list[str]:
        """Tickets que se quedan esperando si este no se fusiona."""
        return [other.id for other in self.tickets if ticket_id in self.closure(other.id)]

    def _schedule(self) -> dict[str, int]:
        """Ronda de cada ticket: lote mínimo y, después, una más que su última dependencia."""
        rounds: dict[str, int] = {}
        floor = 0
        for batch in sorted({ticket.batch for ticket in self.tickets}, key=self._batch_rank.get):
            batch_tickets = [ticket for ticket in self.tickets if ticket.batch == batch]
            floor = max([floor] + [rounds[ticket.id] + 1 for ticket in self.tickets if ticket.id in rounds])
            in_batch = {ticket.id for ticket in batch_tickets}
            pending = {
                ticket.id: set(ticket.depends_on) & in_batch for ticket in batch_tickets
            }
            while pending:
                ready = sorted(ticket for ticket, deps in pending.items() if not deps)
                if not ready:
                    raise ValueError("ciclo en depends_on: " + ", ".join(sorted(pending)))
                for ticket_id in ready:
                    deps = self._by_id[ticket_id].depends_on
                    rounds[ticket_id] = max(floor, 1 + max((rounds[dep] for dep in deps if dep in rounds), default=-1))
                    del pending[ticket_id]
                for deps in pending.values():
                    deps.difference_update(ready)
        return rounds

    def round_of(self, ticket_id: str) -> int:
        return self._rounds[ticket_id]

    def rounds(self) -> list[list[str]]:
        """Tickets agrupados por ronda, en orden estable."""
        total = max(self._rounds.values(), default=-1) + 1
        return [sorted(ticket for ticket, value in self._rounds.items() if value == index) for index in range(total)]

    # -- dudas ---------------------------------------------------------------------------------

    def doubt_tickets(self, doubt: Doubt) -> list[str]:
        """Tickets que la duda alcanza: la columna del ADR unida al cruce por artículos."""
        return sorted(set(doubt.tickets_adr) | set(doubt.tickets_articles))

    def alta_doubts_of(self, ticket_id: str) -> list[Doubt]:
        return [doubt for doubt in self.doubts if doubt.is_alta and ticket_id in self.doubt_tickets(doubt)]

    def open_alta_doubts(self, scenario: str, ticket_id: str) -> list[Doubt]:
        """Dudas altas que siguen abiertas para el ticket en el escenario pedido."""
        closed = self._closed_classes(scenario)
        return [doubt for doubt in self.alta_doubts_of(ticket_id) if doubt.klass not in closed]

    @staticmethod
    def _closed_classes(scenario: str) -> frozenset[str]:
        if scenario == "hoy":
            return frozenset()
        if scenario == "texto":
            return frozenset({"texto"})
        if scenario == "decision":
            return frozenset({"texto", "decision"})
        if scenario == "ratificado":
            return frozenset(CLASSES)
        raise ValueError(f"escenario desconocido: {scenario}")

    # -- desbloqueo ---------------------------------------------------------------------------

    def launchable(self, ticket_id: str, merged: Iterable[str] = ()) -> bool:
        """¿Le queda alguna dependencia por fusionar?"""
        done = set(merged)
        return not (self.closure(ticket_id) - done)

    def closable(self, ticket_id: str, scenario: str) -> bool:
        return not self.open_alta_doubts(scenario, ticket_id)

    def unlockable(self, scenario: str, merged: Iterable[str] = ()) -> list[str]:
        """Arranca hoy y puede cerrarse sin esperar a una decisión (la lista estricta)."""
        return [
            ticket.id
            for ticket in self.tickets
            if self.launchable(ticket.id, merged) and self.closable(ticket.id, scenario)
        ]

    def recongelado(self) -> list[str]:
        """Tickets cuya `catala-metadata` cambia si se ratifica la lectura propuesta."""
        tickets: set[str] = set()
        for doubt in self.doubts:
            if doubt.recongela:
                tickets |= set(self.doubt_tickets(doubt))
        return sorted(tickets)

    # -- invariantes --------------------------------------------------------------------------

    def checks(self) -> list[str]:
        """Problemas del fragmento o del fichero de decisiones; vacío = todo en regla."""
        problems: list[str] = []
        ids = [ticket.id for ticket in self.tickets]
        if len(ids) != len(set(ids)):
            problems.append("ids de ticket repetidos")
        expected = [f"W2-NA-{number:02d}" for number in range(1, len(ids) + 1)]
        if ids != expected:
            problems.append("los ids no son W2-NA-01..45 consecutivos")
        for ticket in self.tickets:
            for dep in ticket.depends_on:
                if dep not in self._by_id:
                    problems.append(f"{ticket.id}: depende de {dep}, que no está en el fragmento")
                elif self.batch_rank(self._by_id[dep]) > self.batch_rank(ticket):
                    problems.append(
                        f"{ticket.id}: depende de {dep}, de un lote posterior ({ticket.batch} ← {self._by_id[dep].batch})"
                    )
        modules = [ticket.module_name for ticket in self.tickets]
        if len(modules) != len(set(modules)):
            problems.append("dos tickets comparten module_name")
        targets = [ticket.target_file for ticket in self.tickets]
        if len(targets) != len(set(targets)):
            problems.append("dos tickets comparten target_file")
        for ticket in self.tickets:
            if not ticket.target_file.startswith("src/ccaa/2026/navarra/"):
                problems.append(f"{ticket.id}: el módulo no vive en src/ccaa/2026/navarra/")
        closing = str((self.fragment.get("closing_interface") or {}).get("ticket") or "")
        if closing and closing not in self._by_id:
            problems.append(f"closing_interface apunta a {closing}, que no está en el fragmento")
        if closing and self.depth(closing) != max(self.depth(ticket.id) for ticket in self.tickets):
            problems.append(f"{closing} no es el ticket más profundo del DAG")
        if self._schedule_error:
            problems.append(self._schedule_error)
        problems.extend(self._decision_checks())
        return problems

    def _decision_checks(self) -> list[str]:
        problems: list[str] = []
        expected_sha = str(self.decisions.get("fragment_sha256") or "")
        if not expected_sha:
            problems.append("el fichero de decisiones no fija fragment_sha256")
        elif expected_sha != self.fragment_sha256:
            problems.append(
                "el fragmento cambió (SHA-256 distinto): la clasificación de dudas ya no vale y hay que rehacerla"
            )
        declared = {str(entry.get("id")) for entry in self.decisions.get("dudas") or []}
        fragment_ids = {doubt.id for doubt in self.doubts}
        for missing in sorted(fragment_ids - declared):
            problems.append(f"{missing}: duda del fragmento sin clasificar en las decisiones")
        for extra in sorted(declared - fragment_ids):
            problems.append(f"{extra}: duda clasificada que no está en el fragmento")
        for doubt in self.doubts:
            if doubt.klass not in CLASSES:
                problems.append(f"{doubt.alias}: clase desconocida ({doubt.klass or 'vacía'})")
            if doubt.alias and doubt_short_id(doubt.alias) != doubt.id:
                problems.append(f"{doubt.alias}: el alias no casa con {doubt.id}")
            for ticket_id in doubt.tickets_adr:
                if ticket_id not in self._by_id:
                    problems.append(f"{doubt.alias}: declara {ticket_id}, que no está en el fragmento")
        return problems

    # -- presentación -------------------------------------------------------------------------

    def matrix(self) -> list[dict[str, object]]:
        """Una fila por ticket, con lo que el informe tabula."""
        rows = []
        for ticket in self.tickets:
            closure = sorted(self.closure(ticket.id))
            rows.append(
                {
                    "ticket": ticket.id,
                    "lote": ticket.batch,
                    "modulo": ticket.module_name,
                    "depende_de": list(ticket.depends_on),
                    "cierre": closure,
                    "profundidad": self.depth(ticket.id),
                    "ronda": self.round_of(ticket.id),
                    "dudas_altas": [doubt.alias for doubt in self.alta_doubts_of(ticket.id)],
                    "lanzable_hoy": self.launchable(ticket.id),
                }
            )
        return rows

    def summary(self, scenario: str) -> dict[str, object]:
        rows = self.matrix()
        alta = [doubt for doubt in self.doubts if doubt.is_alta]
        return {
            "escenario": scenario,
            "tickets": len(self.tickets),
            "rondas": len(self.rounds()),
            "dudas": len(self.doubts),
            "dudas_altas": len(alta),
            "por_clase": {
                klass: sorted(doubt.alias for doubt in alta if doubt.klass == klass) for klass in CLASSES
            },
            "lanzables": [row["ticket"] for row in rows if row["lanzable_hoy"]],
            "cerrables": [ticket.id for ticket in self.tickets if self.closable(ticket.id, scenario)],
            "desbloqueables": self.unlockable(scenario),
            "bloqueados_por_dudas": [
                ticket.id for ticket in self.tickets if not self.closable(ticket.id, scenario)
            ],
            "recongelado": self.recongelado(),
            "discrepancias": self.binding_discrepancies(),
        }

    def binding_discrepancies(self) -> list[dict[str, object]]:
        """Dudas en las que la columna del ADR y el cruce por artículos no coinciden."""
        result = []
        for doubt in self.doubts:
            adr = set(doubt.tickets_adr)
            arts = set(doubt.tickets_articles)
            if adr != arts:
                result.append(
                    {
                        "duda": doubt.alias,
                        "adr": sorted(adr),
                        "articulos": sorted(arts),
                        "sobran_en_articulos": sorted(arts - adr),
                        "faltan_en_articulos": sorted(adr - arts),
                    }
                )
        return result


# --------------------------------------------------------------------------------------------
# Salida
# --------------------------------------------------------------------------------------------


def render_markdown(simulation: Simulation, scenario: str) -> str:
    """Matriz y listas en markdown, tal como las publica el informe."""
    summary = simulation.summary(scenario)
    lines: list[str] = []
    lines.append(f"Escenario `{scenario}`: {summary['tickets']} tickets, {summary['rondas']} rondas, "
                 f"{summary['dudas']} dudas ({summary['dudas_altas']} altas).")
    lines.append("")
    lines.append("| Ticket | Lote | Módulo | Depende de | Cierre transitivo | Prof. | Ronda | Dudas altas |")
    lines.append("| :--- | :--- | :--- | :--- | :--- | ---: | ---: | :--- |")
    for row in simulation.matrix():
        closure = ", ".join(item.rsplit("-", 1)[-1] for item in row["cierre"]) or "—"
        deps = ", ".join(item.rsplit("-", 1)[-1] for item in row["depende_de"]) or "—"
        doubts = ", ".join(row["dudas_altas"]) or "—"
        lines.append(
            f"| `{row['ticket']}` | {row['lote']} | `{row['modulo']}` | {deps} | {closure} "
            f"| {row['profundidad']} | {row['ronda']} | {doubts} |"
        )
    lines.append("")
    lines.append("### Rondas")
    lines.append("")
    for index, tickets in enumerate(simulation.rounds()):
        lines.append(f"- **Ronda {index}** ({len(tickets)}): " + ", ".join(f"`{ticket}`" for ticket in tickets))
    lines.append("")
    lines.append(f"### Desbloqueo ({scenario})")
    lines.append("")
    lines.append(f"- Lanzables hoy (sin dependencias pendientes): {len(summary['lanzables'])}")
    lines.append(f"- Cerrables (sin duda alta abierta): {len(summary['cerrables'])}")
    lines.append(f"- Realmente desbloqueables (las dos cosas): {len(summary['desbloqueables'])}")
    lines.append("")
    for ticket_id in summary["desbloqueables"]:
        lines.append(f"  - `{ticket_id}`")
    if summary["recongelado"]:
        lines.append("")
        lines.append("Recongelado necesario si se ratifica la lectura: " + ", ".join(
            f"`{ticket_id}`" for ticket_id in summary["recongelado"]))
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Simula el desbloqueo de los 45 tickets de Navarra.")
    parser.add_argument("--fragment", default=str(FRAGMENT_PATH), help="fragmento del Planner (solo lectura)")
    parser.add_argument("--decisions", default=str(DECISIONS_PATH), help="clasificación de dudas del ADR-2C")
    parser.add_argument("--scenario", default="hoy", choices=SCENARIOS)
    parser.add_argument("--json", action="store_true", help="salida JSON en vez de markdown")
    parser.add_argument("--check", action="store_true", help="solo invariantes; código 1 si algo falla")
    args = parser.parse_args(argv)

    fragment_path = Path(args.fragment)
    fragment = load_fragment(fragment_path)
    decisions = load_decisions(Path(args.decisions))
    tickets = tickets_of(fragment)
    simulation = Simulation(
        fragment=fragment,
        decisions=decisions,
        tickets=tickets,
        doubts=doubts_of(fragment, decisions, tickets),
        fragment_sha256=sha256_of(fragment_path),
    )

    problems = simulation.checks()
    if args.check:
        if problems:
            print("ERRORES DE SIMULACIÓN:", file=sys.stderr)
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
            return 1
        print(
            "qnext19_navarra_unblock.py OK: "
            f"{len(simulation.tickets)} tickets, {len(simulation.doubts)} dudas, "
            f"{len(simulation.rounds())} rondas, sin ciclos ni dudas sin clasificar."
        )
        return 0

    if problems:
        for problem in problems:
            print(f"AVISO - {problem}", file=sys.stderr)
    if args.json:
        print(json.dumps(
            {
                "resumen": simulation.summary(args.scenario),
                "matriz": simulation.matrix(),
                "rondas": simulation.rounds(),
                "problemas": problems,
            },
            ensure_ascii=False,
            indent=2,
        ))
    else:
        print(render_markdown(simulation, args.scenario))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
