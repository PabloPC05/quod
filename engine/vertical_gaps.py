"""Matriz de huecos concretos de la ruta vertical, con su fuente y su desbloqueo.

No es una lista de deseos: cada hueco dice **qué término deja sin cifra**, **qué estado tiene hoy su
fuente** (leído de `docs/COVERAGE.md`, no escrito a mano) y **qué hace la ruta mientras tanto**.
`docs/vertical/GAP_MATRIX.md` es la misma matriz renderizada, y el test comprueba que no divergen.

Un hueco no se cierra bajando una puerta: se cierra con el módulo auditado y su *golden*. Mientras
tanto el término se publica `unavailable` y no se suma.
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
        state = coverage.state_of(self.module, entries) if self.module else None
        return state or "no declarado en docs/COVERAGE.md"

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
        tickets=("W4-IS-07",),
        module="src/lis/2026/lis_taxable_base.catala_en.md",
        blocks=("impuesto_sociedades",),
        route_behaviour=(
            "la ruta por defecto entra por `UnavailableCompanyTaxPort`; el smoke conjunto ejecuta "
            "`CatalaCompanyTaxPort`, que publica la base del art. 10, el régimen de tipos del art. 29 "
            "—tipo único cuando `single_tax_rate_applies`, escala real tramo a tramo cuando "
            "`scale_applies`, nunca el 25 % testigo—, la cuota íntegra del art. 30.1 y, cuando el "
            "llamador acredita el caso nulo de bonificaciones y deducciones y la no sujeción al "
            "art. 30 bis, la cuota líquida ordinaria del art. 30.2. Siguen fuera el resto del "
            "art. 30.2, la cuota líquida mínima del art. 30 bis y la cuota diferencial con los pagos "
            "a cuenta, así que la líquida publicada no es la cuota a ingresar"
        ),
        unlocks=(
            "un *scope* de la cuota diferencial y de los pagos a cuenta (arts. 17, 40 y 41) y, para "
            "el resto del art. 30.2, los módulos de bonificaciones y deducciones y el de la "
            "tributación mínima; la líquida ordinaria no se sustituye por la íntegra"
        ),
    ),
    Gap(
        id="G-02",
        title="Cuota del ISD de una donación genuina",
        tickets=("W5-ISD-01", "W5-ISD-02", "W5-ISD-03", "W5-ISD-04", "W5-ISD-GA-01"),
        # La fila de COVERAGE que mide el hueco es la del sujeto pasivo: las demás están
        # `auditado`, pero la cadena no se puede cerrar sin ella, y W5-ISD-04 sigue sin auditoría
        # independiente nueva (el cierre vigente es un rechazo anterior al ADR 031).
        module="src/isd/2026/isd_donation_taxpayer.catala_en.md",
        blocks=("isd",),
        route_behaviour=(
            "la donación se cae por admisibilidad si el acto no es separable; si lo es, la ruta por "
            "defecto entra por `UnavailableGiftTaxPort` y el smoke conjunto ejecuta "
            "`CatalaGiftTaxPort`, que liquida con el adaptador gallego y publica el sujeto pasivo del "
            "art. 5.b) como hecho, no como acreditación de W5-ISD-02"
        ),
        unlocks=(
            "cerrar W5-ISD-02 (sujeto pasivo) y una pasada de auditor independiente nueva sobre la "
            "cadena estatal 01-03"
        ),
    ),
    Gap(
        id="G-03",
        title="Interés de demora de la regularización",
        tickets=("W6-LGT-01", "W6-LGT-07"),
        module="src/lgt/2026/lgt_late_payment_interest.catala_en.md",
        blocks=("regularizacion",),
        route_behaviour=(
            "S6 se admite como escenario, pero su coste completo no se publica: sin interés no hay "
            "comparación con los demás"
        ),
        unlocks="W6-LGT-07 en verificación y después el cálculo del art. 26 LGT",
    ),
    Gap(
        id="G-04",
        title="Reparto por períodos de la renta del art. 14.2.d)",
        tickets=("W1-01",),
        module="src/lirpf/2026/exemptions_and_accrual.catala_en.md",
        blocks=("irpf_estatal", "irpf_autonomico"),
        route_behaviour=(
            "`TemporalImputation` publica la condición del aplazamiento y la fecha de imputación, "
            "pero no el importe de cada período: la ruta no prorratea por su cuenta"
        ),
        unlocks=(
            "una salida de renta imputable por período en el contrato del art. 14.2.d) o el reparto "
            "declarado como hecho con su prueba"
        ),
    ),
    Gap(
        id="G-05",
        title="Cotizaciones sociales marginales y RETA",
        tickets=("W4-SS-03", "W4-SS-04", "W4-SS-05", "W4-SS-07"),
        module="src/lgss/2026/ss_reta_contribution.catala_en.md",
        blocks=("cotizaciones_ss",),
        route_behaviour=(
            "el Régimen General sí se calcula: `Ss_general_regime_contribution_base` (W4-SS-01) da la "
            "base del art. 147 acotada por el art. 148 y `Ss_contribution_quota` (W4-SS-02) la cuota "
            "del art. 145 separada en aportación del trabajador —que entra como gasto del art. 19.2.a "
            "LIRPF dentro del rendimiento neto— y del empresario, las dos como flujo. Lo que no se "
            "calcula es la cuota marginal de una revisión de la base (G-05) ni el RETA: la base elegida "
            "y la cuota mensual del art. 308.1.b) son `ss_reta_contribution` (W4-SS-04), en esqueleto"
        ),
        unlocks=(
            "cerrar `ss_reta_contribution` (W4-SS-04), `ss_reta_annual_regularisation` (W4-SS-05) y "
            "`ss_autonomo_societario` (W4-SS-07), y fijar en `sources/` la tabla de bases y tipos del "
            "ejercicio (ADR 016 §1: hoy entra como parámetro declarado por el llamador)"
        ),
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
        title="IVA soportado deducible y criterio de caja del canal factura",
        tickets=("W4-IVA-05", "W4-IVA-08", "W4-IVR-09"),
        module="src/iva/2026/iva_deduction_right.catala_en.md",
        blocks=("iva",),
        route_behaviour=(
            "la cuota devengada sí se calcula: `Iva_taxable_base` (W4-IVA-01) da la base del art. 78 y "
            "`Iva_tax_rate` (W4-IVA-04) el tipo del art. 90 y la cuota, que se publica como flujo y "
            "nunca como coste. La deducción soportada no se publica: el derecho de los arts. 92 a 95 "
            "(`iva_deduction_right`, W4-IVA-05) y su ejercicio (arts. 98 a 100, `iva_deduction_exercise`, "
            "W4-IVA-08) siguen en esqueleto, así que la posición de IVA no se cierra y no se pone un cero"
        ),
        unlocks=(
            "cerrar `iva_deduction_right` (W4-IVA-05), `iva_deduction_exercise` (W4-IVA-08) y el "
            "criterio de caja (`iva_cash_basis_accrual`, W4-IVR-09)"
        ),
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
        module="",
        blocks=("orden",),
        route_behaviour=(
            "S1 y S3 tienen el mismo resultado económico con distinto reparto temporal: la ruta "
            "publica la diferencia y **no ordena** mientras el tiempo no cueste nada"
        ),
        unlocks="tipo de descuento declarado como hecho o interés de demora del art. 26 LGT",
    ),
    Gap(
        id="G-10",
        title="Carga de la sociedad en dividendos, reducción de capital y autocartera",
        tickets=("W4-LSC-03", "W4-LSC-04", "W4-LSC-07"),
        module="src/lsc/2026/lsc_dividend_distribution.catala_en.md",
        blocks=("irpf_estatal", "impuesto_sociedades"),
        route_behaviour=(
            "S7 no entra: sin hechos de caja por dividendos y sin la carga de la sociedad no hay "
            "resultado económico equivalente que comparar"
        ),
        unlocks="cerrar los módulos de LSC y la base del IS de G-01",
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
        "Los estados se leen de `docs/COVERAGE.md` en el momento de generar la tabla: `auditado` es"
    )
    lines.append(
        "el techo actual y ninguna fila está en `validado_aeat`. Un hueco no se cierra bajando la"
    )
    lines.append("puerta de procedencia, sino con el módulo auditado y su *golden*.")
    lines.append("")
    return "\n".join(lines)
