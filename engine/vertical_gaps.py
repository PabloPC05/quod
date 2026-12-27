"""Matriz de huecos concretos de la ruta vertical, con su fuente y su desbloqueo.

No es una lista de deseos: cada hueco dice **qué término deja sin cifra**, **qué estado tiene hoy su
fuente** (leído de `docs/COVERAGE.md`, no escrito a mano) y **qué hace la ruta mientras tanto**.
`docs/vertical/GAP_MATRIX.md` es la misma matriz renderizada, y el test comprueba que no divergen.

Un hueco no se cierra bajando una puerta: se cierra con el módulo auditado y su *golden*. Mientras
tanto pueden publicarse resultados parciales con su procedencia y sus límites.
"""

from __future__ import annotations

from dataclasses import dataclass

import vertical_coverage as coverage


@dataclass(frozen=True)
class Gap:
    id: str
    title: str
    tickets: tuple[str, ...]
    module: str
    blocks: tuple[str, ...]
    route_behaviour: str
    unlocks: str

    def source_status(self, entries: dict[str, coverage.CoverageEntry] | None = None) -> str:
        table = coverage.load() if entries is None else entries
        by_ticket = {row.ticket: row.state for row in table.values() if row.ticket}
        missing = "no declarado en docs/COVERAGE.md"
        # La primera fila del IRPF se indexa por ruta y no lleva el ticket en celda propia.
        if len(self.tickets) == 1 and self.module:
            return coverage.state_of(self.module, table) or missing
        states = {ticket: by_ticket.get(ticket, missing) for ticket in self.tickets}
        if len(set(states.values())) == 1:
            return next(iter(states.values()))
        return ", ".join(f"{ticket} {state}" for ticket, state in states.items())

    def as_json(self, entries: dict[str, coverage.CoverageEntry] | None = None) -> dict[str, object]:
        return {
            "id": self.id,
            "title": self.title,
            "tickets": list(self.tickets),
            "module": self.module,
            "source_status": self.source_status(entries),
            "blocks": list(self.blocks),
            "route_behaviour": self.route_behaviour,
            "unlocks": self.unlocks,
        }


GAPS: tuple[Gap, ...] = (
    Gap(
        id="G-01",
        title="Base imponible y cuota del Impuesto sobre Sociedades",
        tickets=tuple(f"W4-IS-{n:02}" for n in range(1, 12)),
        module="src/lis/2026/lis_taxable_base.catala_en.md",
        blocks=("impuesto_sociedades",),
        route_behaviour=(
            "con `company_tax_facts`, `CatalaCompanyTaxPort` publica la base del art. 10 y el régimen del art. 29 "
            "—tipo único cuando `single_tax_rate_applies`, escala real tramo a tramo cuando "
            "`scale_applies`, nunca el 25 % testigo—, la cuota íntegra del art. 30.1 y, cuando el "
            "llamador acredita el caso nulo de bonificaciones y deducciones y la no sujeción al "
            "art. 30 bis, la cuota líquida ordinaria del art. 30.2. Con `payments_on_account`, "
            "W4-IS-08 contrasta los pagos fraccionados del art. 40.2 o 40.3. El puerto resta los "
            "pagos acreditados y las retenciones anuales para publicar la diferencial aparte de la carga. "
            "Los adaptadores `Lis_gross_tax` y `Lis_net_tax` siguen en `pendiente`"
        ),
        unlocks=(
            "declarar los pagos completos y la modalidad. Quedan fuera la DA 14.ª, el art. 40.3 "
            "sin tipo único, los ajustes del art. 30.2 y la cuota mínima del art. 30 bis"
        ),
    ),
    Gap(
        id="G-02",
        title="Cuota del ISD de una donación genuina",
        tickets=tuple(f"W5-ISD-{n:02}" for n in range(1, 6)) + tuple(f"W5-ISD-GA-{n:02}" for n in range(1, 7)),
        module="src/isd/2026/isd_donation_taxpayer.catala_en.md",
        blocks=("isd",),
        route_behaviour=(
            "S5 exige un acto gratuito separable. Con `gift_tax_facts`, `CatalaGiftTaxPort` ejecuta "
            "la liquidación gallega ordinaria. Su adaptador sigue en `pendiente`. El sujeto pasivo y "
            "las reducciones aplicables se aportan como hechos"
        ),
        unlocks="acreditar el sujeto pasivo en la ruta y completar la cuota líquida y diferencial",
    ),
    Gap(
        id="G-03",
        title="Recargo e interés de demora de la regularización",
        tickets=("W6-LGT-01", "W6-LGT-02"),
        module="src/lgt/2026/lgt_late_payment_interest.catala_en.md",
        blocks=("regularizacion",),
        route_behaviour=(
            "S6 ejecuta `CatalaRegularisationPort` para la autoliquidación extemporánea ordinaria. "
            "Publica recargo tras reducción e interés hasta la presentación por separado de la deuda principal"
        ),
        unlocks="aportar fechas, deuda y tipo del tramo cuando proceda. Quedan fuera dispensas, vía ejecutiva y cambios de tipo",
    ),
    Gap(
        id="G-04",
        title="Reparto por períodos de la renta del art. 14.2.d)",
        tickets=("W1-01",),
        module="src/lirpf/2026/exemptions_and_accrual.catala_en.md",
        blocks=("irpf_estatal", "irpf_autonomico"),
        route_behaviour=(
            "con opción expresa y plazo superior a un año comprobado por `TemporalImputation`, "
            "la ruta contrasta el reparto declarado con la ganancia y los cobros. Catala liquida "
            "el IRPF por ejercicio. A partir de 2027 proyecta solo la venta con los módulos de 2026"
        ),
        unlocks=(
            "aportar `deferred_price_election` y `deferred_gain_schedule_cents`. Para liquidaciones "
            "definitivas posteriores hacen falta los hechos y la normativa de cada ejercicio"
        ),
    ),
    Gap(
        id="G-05",
        title="Cotizaciones sociales marginales (RETA y Régimen General)",
        tickets=("W4-SS-02", "W4-SS-03", "W4-SS-04", "W4-SS-07"),
        module="src/lgss/2026/ss_autonomo_societario.catala_en.md",
        blocks=("cotizaciones_ss",),
        route_behaviour=(
            "`CatalaCorporateRetaPort` verifica el control y calcula el incremento anual de RETA con "
            "y sin la retribución del administrador, a base mínima con las tablas de la Orden PJC/297/2026. "
            "Excluye la cotización ya contabilizada"
        ),
        unlocks="aportar `corporate_reta` y la retribución. Quedan fuera el Régimen General, las altas parciales y la regularización anual",
    ),
    Gap(
        id="G-06",
        title="Puerta de procedencia del contrato de carga total",
        tickets=("ADR-010",),
        module="",
        blocks=("carga_total",),
        route_behaviour=(
            "`total_burden` solo admite `catala` con `validado_aeat`; la ruta no rebaja la puerta: el "
            "adaptador se niega a publicar y lista lo que falta"
        ),
        unlocks=(
            "cerrar la Wave Gate 3 del IRPF (≥ 15 golden, fuzzing y diferencial) o un ADR que cambie "
            "la puerta, cosa que esta ruta no hace"
        ),
    ),
    Gap(
        id="G-07",
        title="IVA deducible y criterio de caja del canal factura",
        tickets=("W4-IVA-04", "W4-IVA-08"),
        module="src/iva/2026/iva_deduction_exercise.catala_en.md",
        blocks=("iva",),
        route_behaviour=(
            "el IVA repercutido recuperable se publica como flujo, nunca como coste; el canal factura "
            "queda condicionado a su módulo"
        ),
        unlocks="cerrar `iva_deduction_right` y `iva_cash_basis_accrual`",
    ),
    Gap(
        id="G-08",
        title="Golden oficial de Sociedades y de ISD",
        tickets=("W4-IS-06", "W5-ISD-05"),
        module="src/lis/2026/lis_tax_rate.catala_en.md",
        blocks=("impuesto_sociedades", "isd"),
        route_behaviour=(
            "sin golden del impuesto no hay `validado_aeat` y, por G-06, tampoco término `catala` en "
            "el informe de carga total"
        ),
        unlocks=(
            "localizar el manual o los casos publicados del impuesto, archivarlos con su SHA-256 y "
            "decidir si entran en `sources/MANIFEST.json`"
        ),
    ),
    Gap(
        id="G-09",
        title="Coste de caja del aplazamiento",
        tickets=("W6-LGT-01",),
        module="src/lgt/2026/lgt_late_payment_interest.catala_en.md",
        blocks=("orden",),
        route_behaviour=(
            "la comparación S1/S3 publica el punto `van` de cobros menos IRPF e IS común, "
            "descontados por ejercicio al año de la venta. Los demás huecos mantienen cerrado el orden global"
        ),
        unlocks="declarar el tipo anual `discount_rate` y determinar todas las cuotas de ambos escenarios",
    ),
    Gap(
        id="G-10",
        title="Carga de la sociedad en dividendos, reducción de capital y autocartera",
        tickets=("W4-LSC-02", "W4-LSC-03", "W4-LSC-04", "W4-LSC-07", "W4-LSC-08"),
        module="src/lsc/2026/lsc_dividend_distribution.catala_en.md",
        blocks=("irpf_estatal", "impuesto_sociedades"),
        route_behaviour=(
            "S7 controla dividendos ordinarios y a cuenta y autocartera de la SL con `corporate_action`. "
            "En reducción solo comprueba obligación y reserva posterior, sin presumir restitución"
        ),
        unlocks="acreditar la caja de la reducción, liquidar IRPF e IS por operación y verificar la equivalencia económica",
    ),
)


def matrix() -> tuple[Gap, ...]:
    return GAPS


def by_id(gap_id: str) -> Gap:
    for gap in GAPS:
        if gap.id == gap_id:
            return gap
    raise KeyError(f"hueco desconocido: {gap_id}")


def as_json() -> list[dict[str, object]]:
    entries = coverage.load()
    return [gap.as_json(entries) for gap in GAPS]


def render_markdown() -> str:
    """La matriz en Markdown: es lo que fija `docs/vertical/GAP_MATRIX.md`."""
    entries = coverage.load()
    lines = [
        "# Matriz de huecos de la ruta vertical (Pazos)",
        "",
        "Generado por `python3 engine/vertical_cli.py gaps --markdown`. No editar a mano: el test",
        "`tests/engine/test_vertical_contract.py` compara este texto con el fichero.",
        "",
        "| Hueco | Tema | Tickets | Estado de la fuente | Bloquea | Qué hace la ruta | Qué lo desbloquea |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for gap in GAPS:
        lines.append(
            "| {id} | {title} | {tickets} | `{status}` | {blocks} | {behaviour} | {unlocks} |".format(
                id=gap.id,
                title=gap.title,
                tickets=", ".join(gap.tickets),
                status=gap.source_status(entries),
                blocks=", ".join(gap.blocks),
                behaviour=gap.route_behaviour,
                unlocks=gap.unlocks,
            )
        )
    lines.append("")
    lines.append(
        "Los estados de los tickets se leen de `docs/COVERAGE.md` al generar la tabla. `auditado` es"
    )
    lines.append(
        "el techo actual y ninguna fila está en `validado_aeat`. Un hueco no se cierra bajando la"
    )
    lines.append("puerta de procedencia, sino con el módulo auditado y su *golden*.")
    lines.append("")
    return "\n".join(lines)
