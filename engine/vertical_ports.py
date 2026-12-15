"""Puertos de los impuestos que la ruta todavía no puede calcular: IS (W4-IS-07) e ISD.

Un **puerto** es la frontera explícita entre la ruta vertical y un módulo que aún no está: recibe
hechos y devuelve, o una cifra con evidencia, o el hueco con su ticket. Lo que no puede pasar es
que un puerto invente un tipo fijo para «parecer» completo:

- `UnavailableCompanyTaxPort` y `UnavailableGiftTaxPort` devuelven `unavailable` con los tickets que
  bloquean la pieza. Son las implementaciones por defecto de la ruta.
- Una implementación nueva (cuando IS-07 se recongele, o cuando ISD cierre su auditoría) tiene que
  devolver `determined` **con evidencia de un *scope*** o `conditional` con la condición; nunca un
  importe sin procedencia.

Los contratos `IS07_CONTRACT` y `ISD_CONTRACT` de este módulo no son documentación suelta: son la
lista de entradas y salidas que la ruta necesita, y `vertical_gaps` los publica tal cual en
`docs/vertical/IS07_PORT_CONTRACT.md` y `docs/vertical/ISD_PORT_CONTRACT.md` (el test comprueba que
los tres digan lo mismo).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, Sequence

import vertical_states as states


@dataclass(frozen=True)
class PortRequest:
    """Lo que un puerto recibe: hechos ya calificados, sin propuestas de calificación."""

    actor: str
    exercise: int
    facts: tuple[tuple[str, str], ...] = ()

    def get(self, name: str) -> str | None:
        return dict(self.facts).get(name)


@dataclass(frozen=True)
class PortResult:
    """Lo que un puerto devuelve: cifra con evidencia, condición, o hueco."""

    state: states.State
    amount_cents: int | None = None
    reason: str = ""
    condition: str = ""
    blocked_by: tuple[str, ...] = ()
    evidence: tuple[states.Evidence, ...] = ()

    def as_term(self, tax: str, actor: str, exercise: int, label: str = "") -> states.Term:
        return states.Term(
            tax=tax,
            actor=actor,
            exercise=exercise,
            state=self.state,
            amount_cents=self.amount_cents,
            evidence=self.evidence,
            blocked_by=self.blocked_by,
            reason=self.reason,
            condition=self.condition,
            label=label,
        )


class CompanyTaxPort(Protocol):
    """Cuota del Impuesto sobre Sociedades del ejercicio, por actor y período."""

    def company_tax(self, request: PortRequest) -> PortResult: ...


class GiftTaxPort(Protocol):
    """Cuota del ISD de una donación genuina, por actor y período."""

    def gift_tax(self, request: PortRequest) -> PortResult: ...


# --------------------------------------------------------------------------- #
# Implementaciones por defecto: el hueco, con nombre y ticket
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class UnavailableCompanyTaxPort:
    """IS: sin base del art. 10 ni imputación del art. 11 no hay cuota que publicar."""

    blocked_by: tuple[str, ...] = ("W4-IS-07",)

    def company_tax(self, request: PortRequest) -> PortResult:
        return PortResult(
            state=states.State.UNAVAILABLE,
            reason=(
                "sin W4-IS-07 no hay base imponible del art. 10 LIS ni renta imputable por período "
                "del art. 11: la cuota del IS no es un tipo fijo y no se estima"
            ),
            blocked_by=self.blocked_by,
            evidence=(
                states.Evidence(
                    kind="contrato",
                    reference="IS07_CONTRACT",
                    detail=(
                        "el contrato congelado de `LisDeferredPriceOperation` publica "
                        "`total_consideration * collected_share`, que es la suma de cobros exigibles "
                        "y no la renta fiscal proporcional"
                    ),
                ),
            ),
        )


@dataclass(frozen=True)
class UnavailableGiftTaxPort:
    """ISD: la donación genuina no tiene cadena estatal cerrada ni auditoría independiente."""

    blocked_by: tuple[str, ...] = ("W5-ISD-01", "W5-ISD-02", "W5-ISD-03", "W5-ISD-04")

    def gift_tax(self, request: PortRequest) -> PortResult:
        return PortResult(
            state=states.State.UNAVAILABLE,
            reason=(
                "la donación solo entra con acto gratuito separable y la cadena estatal del ISD "
                "(arts. 9, 16, 17, 20, 21 y 22) sigue pendiente; W5-ISD-04 está fusionado pero sin "
                "auditoría independiente nueva"
            ),
            blocked_by=self.blocked_by,
            evidence=(
                states.Evidence(
                    kind="contrato",
                    reference="ISD_CONTRACT",
                    detail="parentesco del art. 20.6 como supuesto, no como cálculo",
                ),
            ),
        )


# --------------------------------------------------------------------------- #
# Contratos (los mismos que publican los documentos de `docs/vertical/`)
# --------------------------------------------------------------------------- #

IS07_CONTRACT: dict[str, object] = {
    "document": "docs/vertical/IS07_PORT_CONTRACT.md",
    "title": "Contrato del puerto del Impuesto sobre Sociedades (W4-IS-07)",
    "ticket": "W4-IS-07",
    "module": "src/lis/2026/lis_taxable_base.catala_en.md",
    "scopes": ("LisTaxableBase", "LisDeferredPriceOperation", "LisAccountingImputation"),
    "status": "contrato congelado bloqueado: no expresa renta por período",
    "required_inputs": (
        "contraprestación total y coste de los elementos transmitidos",
        "cobros exigibles por período (fecha e importe), no un porcentaje acumulado",
        "gastos y ajustes extracontables del período",
        "base imponible negativa pendiente y su año de generación (art. 26)",
        "cifra de negocios del período anterior y régimen del art. 29 con la DT 44.ª",
    ),
    "required_outputs": (
        "renta fiscal del período (no acumulada)",
        "base imponible previa y tras compensar BIN",
        "tipo aplicable del ejercicio, con su tramo",
        "cuota íntegra y cuota diferencial del IS",
    ),
    "current_gap": (
        "`LisDeferredPriceOperation` publica `total_consideration * collected_share`: con coste "
        "distinto de cero eso no es la renta fiscal proporcional y, al ser acumulado, se duplica si "
        "se suma ejercicio a ejercicio"
    ),
    "unlocked_by": (
        "ADR del Planner con una base de renta separada y una entrada por período, recongelado de "
        "la `catala-metadata` y Oracle nuevo ciego",
    ),
}

ISD_CONTRACT: dict[str, object] = {
    "document": "docs/vertical/ISD_PORT_CONTRACT.md",
    "title": "Contrato del puerto del ISD de una donación genuina (W5-ISD-04)",
    "ticket": "W5-ISD-04",
    "module": "src/isd/2026/isd_donation_reductions.catala_en.md",
    "scopes": (
        "Isd_transfer_and_taxable_event",
        "Isd_donation_taxpayer",
        "Isd_donation_taxable_base",
        "IsdDonationTaxableBaseReductions",
        "Isd_state_tariff_and_tax",
        "Galicia_isd_tariff",
        "Galicia_isd_multiplier_coefficient",
        "Galicia_isd_donation_reduction_rules",
    ),
    "status": "fusionado en `main` y sin auditoría independiente nueva",
    "required_inputs": (
        "empobrecimiento y ánimo de liberalidad separables del negocio (arts. 618 y 619 CC)",
        "parentesco y edad del donante (arts. 20 y 21 ISD)",
        "valor de los bienes donados y cargas deducibles",
        "reducciones estatales y gallegas aplicables y su competencia (art. 48 Ley 22/2009)",
    ),
    "required_outputs": (
        "base imponible y base liquidable",
        "tarifa estatal y tarifa gallega",
        "coeficiente multiplicador autonómico",
        "cuota íntegra, líquida y diferencial del ISD",
    ),
    "current_gap": (
        "el parentesco del art. 20.6 entra como supuesto (`donee_relationship_within_allowed_degrees`) "
        "y el cierre de auditor vigente es un rechazo anterior al ADR 031"
    ),
    "unlocked_by": "pasada de auditor independiente nueva sobre W5-ISD-04 y la cadena estatal 01-03",
}


def contracts() -> Sequence[dict[str, object]]:
    return (IS07_CONTRACT, ISD_CONTRACT)


def render_contract(contract: dict[str, object]) -> str:
    """El contrato en Markdown: es lo que fija su documento y lo que compara el test."""
    lines = [
        f"# {contract['title']}",
        "",
        "Puerto de `engine/vertical_ports.py`. Un puerto recibe **hechos ya calificados** y devuelve o",
        "una cifra con evidencia, o el hueco con su ticket. Nunca un tipo fijo ni un importe sin",
        "procedencia: mientras el módulo no esté auditado, el término se publica `unavailable` y no se",
        "suma.",
        "",
        f"- Ticket de referencia: `{contract['ticket']}`",
        f"- Módulo: `{contract['module']}`",
        f"- Estado de la fuente: {contract['status']}",
        "- *Scopes* implicados: "
        + ", ".join(f"`{scope}`" for scope in contract["scopes"]),  # type: ignore[union-attr]
        "",
        "## 1. Entradas que la ruta necesita",
        "",
    ]
    lines += [f"- {item}" for item in contract["required_inputs"]]  # type: ignore[union-attr]
    lines += ["", "## 2. Salidas exigidas al puerto", ""]
    lines += [f"- {item}" for item in contract["required_outputs"]]  # type: ignore[union-attr]
    lines += [
        "",
        "## 3. Hueco actual",
        "",
        str(contract["current_gap"]),
        "",
        "## 4. Qué lo desbloquea",
        "",
        str(contract["unlocked_by"]),
        "",
        "## 5. Cómo se comporta la ruta mientras tanto",
        "",
        "El término se publica `unavailable` con el ticket en `blocked_by`, sin importe, y el orden de",
        "escenarios se rechaza (`Ordering.allowed` es `False`). El adaptador de "
        "`engine/vertical_total_burden.py` **no** convierte ese término en `parametrico` ni sube su",
        "estado de cobertura: si el módulo está en `auditado`, la puerta de ADR 010 §6 sigue cerrada.",
        "",
    ]
    return "\n".join(lines)


def documents() -> Sequence[tuple[str, str]]:
    """(ruta, contenido) de cada contrato, para generar y comprobar los documentos."""
    return tuple((str(c["document"]), render_contract(c)) for c in contracts())
