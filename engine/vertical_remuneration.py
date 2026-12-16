"""Caso ordinario de remuneración: trabajo, administrador y profesional (WORK-A).

Tres canales de pago del mismo perfil sintético —un contrato laboral, la retribución de una
administradora y una factura de actividad profesional— ejecutados contra los *scope* de Catala que ya
existen. El módulo **no escribe ninguna regla de impuesto**: ni un tipo, ni un tramo, ni un umbral, ni
un redondeo. Pone en orden los *scope*, les pasa hechos ya calificados y publica lo que devuelven, con
su estado.

Qué conecta, y con qué:

| Pieza del caso | *Scope* ejecutado | Módulo (ticket) |
| :--- | :--- | :--- |
| Retribución íntegra y neta del trabajo | `GrossEmploymentIncome`, `DeductibleEmploymentExpenses`, `EmploymentIncomeReduction`, `NetEmploymentIncome` | `Employment_gross`, `Employment_net` |
| Retención del trabajo con el procedimiento general | `Withholdings.EmploymentWithholdingRate` | W1-18 |
| Retención de la administradora (art. 101.2) | `Withholdings.FixedWithholdings` (`EmploymentBoardMembership`) | W1-18 |
| Retención de la actividad profesional (art. 95.1) | `Withholdings.FixedWithholdings` → `PfProfessionalActivityWithholding` | W1-18 y W4-PF-03 |
| Gratuidad del cargo, tope del art. 217.3 y contrato del art. 249 | `LscDirectorRemunerationRegime`, `LscDirectorRemunerationMaximum`, `LscExecutiveDirectorContract` | W4-LSC-05 |
| Participación en beneficios de la administradora | `LscDirectorProfitSharingPercentage`, `LscDirectorProfitSharingAmount` | W4-LSC-06 |
| Deducción del gasto en la sociedad (arts. 15.a y 15.e LIS) | `LisNonDeductibleExpenses` | W4-IS-04 |
| Cotización del Régimen General (arts. 147, 145 y 146 LGSS) | `SsGeneralRegimeComputableRemuneration`, `SsGeneralRegimeMinimumContributionBase`, `SsGeneralRegimeContributionBase`, `SsGeneralRegimeContributionQuota` | W4-SS-01 y W4-SS-02 |
| RETA de la autónoma societaria (art. 305.2.b) y renta computable | `SsCorporateAutonomoControlTest`, `SsCorporateAutonomoComputableIncome`, `SsCorporateAutonomoContributionFloor`, `SsRetaComputableIncome`, `SsRetaGenericExpenseDeduction`, `SsRetaMonthlyAverageIncome` | W4-SS-07 y W4-SS-03 |
| Base y cuota del IVA de la factura | `IvaTaxableBase`, `IvaTaxAmount` | W4-IVA-01 y W4-IVA-04 |
| Deducción del IVA soportado por el pagador | `IvaDeductionRight` | W4-IVA-05 |
| Cuota del IRPF y marginal real | `vertical_irpf.assess` (estatal y gallega) y `marginal` (dos ejecuciones) | IRPF estatal y de Galicia |

Cuatro decisiones que el código hace visibles:

1. **Sin ceros falsos.** Un importe que ningún *scope* puede producir —la cuota de RETA, porque
   `Ss_reta_contribution` y `Ss_reta_annual_regularisation` son esqueletos sin código; el importe de la
   retención del art. 101.2, porque `Withholdings.FixedWithholdings` publica el tipo y ningún *scope* lo
   aplica sobre la base— se publica como `unavailable` con su motivo y el ticket que lo bloquea. No se
   sustituye por `$0.00` ni por el producto que este módulo podría escribir.
2. **Retención, cotización e IVA son flujos, no carga.** Van como `states.Flow` con
   `counted_in_burden=False`: la retención minora la cuota diferencial, la cotización es gasto de la
   renta (art. 19.2.a LIRPF) o caja de la autónoma, y el IVA repercutido recuperable no es coste.
3. **Lo que la LSC publica no se reinterpreta.** El exceso sobre el máximo aprobado por la junta
   (art. 217.3) y la parte no contractual del art. 249.4 salen del módulo tal cual. Su calificación
   fiscal no la da ningún módulo fijado y por eso quedan como hueco declarado: no se presentan como
   retribución del trabajo ni como liberalidad.
4. **El marginal se mide, no se escribe.** `marginal()` re-ejecuta la misma cadena con un hecho
   incrementado y resta las dos cuotas; `bracket_boundary()` mide cuatro puntos alrededor del umbral de
   la escala estatal (12.450,00) y publica lo medido junto a los tramos que el propio *scope* declara.

Los parámetros de cotización y las bases de la tabla de RETA **no están en `sources/`** (ADR 016 §1) y
entran como datos sintéticos declarados: `SsParameters` los nombra uno a uno, con valores redondos y
ficticios que no son la tabla de 2026.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field, replace
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Any

import vertical_catala as vc
import vertical_facts as facts
import vertical_irpf as irpf
import vertical_states as states

REPO_ROOT = Path(__file__).resolve().parents[1]
DOC_PATH = REPO_ROOT / "docs" / "vertical" / "REMUNERATION_ORDINARY.md"

LIRPF = "lirpf_2026"
LSC = "lsc_2026"
LGSS = "lgss_2026"
LIVA = "iva_2026"
LIS = "lis_2026"

EUR = 100

CHANNELS = ("laboral", "administrador", "profesional")


class FactsIncomplete(RuntimeError):
    """Falta un hecho sin el cual el canal no se puede ejecutar sin inventar una cifra."""


def _enum(module_name: str, cls_name: str, label: str, package: str) -> Any:
    return vc.enum(getattr(vc.module(module_name, package), cls_name), label)


def _money(cents: int) -> Any:
    return vc.money(int(cents))


def _coverage(module_name: str) -> str:
    return vc.coverage.state_of(vc.relative_module_path(module_name)) or ""


def eur(cents: int | None) -> str:
    """Importe en euros con coma decimal y punto de millares (estilo del repositorio)."""
    if cents is None:
        return "—"
    sign = "-" if cents < 0 else ""
    value = abs(cents) / 100
    return f"{sign}{value:,.2f}".replace(",", "@").replace(".", ",").replace("@", ".")


def rate_label(text: str) -> str:
    """Tipo publicado por un *scope* (`103/500`) en fracción decimal legible (0,2060)."""
    try:
        return f"{float(Fraction(text)):.4f}".replace(".", ",")
    except (ValueError, ZeroDivisionError):
        return text


# --------------------------------------------------------------------------- #
# Magnitudes: el importe solo existe cuando el estado lo dice
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Magnitude:
    """Una magnitud del caso con su estado, su evidencia y su motivo.

    Las reglas son las de `states.Term` y se comprueban aquí porque una magnitud no es un tributo del
    perímetro: `unavailable` y `not_applicable` no llevan importe, `determined` lo lleva y cita
    evidencia, y `conditional` nombra la condición que lo activa.
    """

    concept: str
    channel: str
    actor: str
    exercise: int
    state: states.State
    amount_cents: int | None = None
    evidence: tuple[states.Evidence, ...] = ()
    reason: str = ""
    condition: str = ""
    blocked_by: tuple[str, ...] = ()
    label: str = ""

    def __post_init__(self) -> None:
        if self.state in (states.State.UNAVAILABLE, states.State.NOT_APPLICABLE) and self.amount_cents is not None:
            raise ValueError(f"{self.channel}/{self.concept}: `{self.state.value}` no lleva importe")
        if self.state is states.State.DETERMINED and self.amount_cents is None:
            raise ValueError(f"{self.channel}/{self.concept}: `determined` exige importe")
        if self.state in (states.State.UNAVAILABLE, states.State.NOT_APPLICABLE) and not self.reason.strip():
            raise ValueError(f"{self.channel}/{self.concept}: `{self.state.value}` sin motivo")
        if self.state is states.State.CONDITIONAL and not self.condition.strip():
            raise ValueError(f"{self.channel}/{self.concept}: `conditional` sin condición")
        if self.state is not states.State.UNAVAILABLE and not self.evidence:
            raise ValueError(f"{self.channel}/{self.concept}: `{self.state.value}` sin evidencia")

    def as_json(self) -> dict[str, object]:
        return {
            "concept": self.concept,
            "channel": self.channel,
            "actor": self.actor,
            "exercise": self.exercise,
            "state": self.state.value,
            "amount_cents": self.amount_cents,
            "label": self.label,
            "reason": self.reason,
            "condition": self.condition,
            "blocked_by": list(self.blocked_by),
            "evidence": [e.as_json() for e in self.evidence],
        }


# --------------------------------------------------------------------------- #
# Parámetros de cotización: datos sintéticos declarados (ADR 016 §1)
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class SsParameters:
    """Bases y tipos de cotización que `sources/` no fija: datos de prueba declarados.

    La Ley de Presupuestos Generales del Estado y la tabla de tramos de RETA no están en
    `sources/MANIFEST.json`, así que no se copian: entran como parámetros del llamador (ADR 016 §1).
    Los valores de esta clase son **ficticios y redondos** a propósito —5 % y 20 % no son los tipos de
    2026— para que nadie los lea como la tabla vigente.
    """

    minimum_interprofessional_wage_cents: int = 1_200 * EUR
    maximum_contribution_base_cents: int = 4_000 * EUR
    general_regime_group_7_minimum_base_cents: int = 1_200 * EUR
    monthly_payments: int = 12

    def contingency_rates(self) -> tuple[tuple[str, str, str, bool], ...]:
        """(contingencia, tipo de la empresa, tipo del trabajador, horas extra)."""
        return (
            ("CommonContingencies", "0.20", "0.05", False),
            ("Unemployment", "0.05", "0.01", False),
            ("VocationalTraining", "0.005", "0.001", False),
        )

    def as_json(self) -> dict[str, object]:
        return {
            "minimum_interprofessional_wage_cents": self.minimum_interprofessional_wage_cents,
            "maximum_contribution_base_cents": self.maximum_contribution_base_cents,
            "general_regime_group_7_minimum_base_cents": self.general_regime_group_7_minimum_base_cents,
            "monthly_payments": self.monthly_payments,
            "contingency_rates": [
                {"contingency": label, "employer_rate": employer, "employee_rate": employee}
                for label, employer, employee, _ in self.contingency_rates()
            ],
            "nature": "parámetros sintéticos declarados: no son la tabla de 2026 (ADR 016 §1)",
        }


# --------------------------------------------------------------------------- #
# Hechos ya calificados por el llamador
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class DirectorFacts:
    """Hechos mercantiles de la administradora, ya calificados por el llamador.

    Ninguno se presume: la previsión estatutaria, el máximo aprobado por la junta, el carácter
    ejecutivo del cargo, la aprobación del contrato por el consejo, su conformidad con la política de
    retribuciones y el importe de los conceptos no previstos son hechos acreditados (ADR 045 y 049).
    """

    remuneration_system_set_in_bylaws: bool
    approved_annual_maximum_cents: int
    statutory_concepts: tuple[tuple[str, int], ...]
    is_executive_director: bool
    contract_approved_by_board: bool
    contract_conforms_to_policy: bool
    executive_functions_remuneration_cents: int
    contractual_amount_cents: int
    unforeseeable_concepts_cents: int
    is_limited_liability_company: bool = True
    statutory_profit_sharing_maximum: str = "0.10"
    agreed_profit_sharing_percentage: str = "0.12"
    # art. 305.2.b) LGSS: hechos del test de control efectivo.
    capital_share: str = "0.40"
    performs_direction_and_management_functions: bool = True
    family_holds_at_least_half_of_the_capital: bool = False
    presumptions_rebutted: bool = False
    administration_proves_effective_control: bool = False
    # Cotización de RETA efectivamente satisfecha: hecho declarado, no un cero por defecto. La cuota
    # marginal de RETA la bloquea el esqueleto de W4-SS-04, no este importe.
    reta_contribution_paid_cents: int = 0
    chosen_reta_base_cents: int = 3_500 * EUR
    # Art. 308.1.a) regla 4.ª, párrafo segundo, y art. 305.2.b) LGSS: días en alta en el régimen
    # especial durante el período a regularizar, que son el requisito de la base mínima del grupo 7.
    # Es un hecho del alta, no una constante: entra declarado.
    days_registered_in_special_regime: int = 365


@dataclass(frozen=True)
class WithholdingFacts:
    """Hechos del procedimiento general del art. 82 RIRPF que el llamador aporta.

    La base para calcular el tipo (art. 83 RIRPF) y el mínimo personal y familiar a efectos de
    retención (art. 84 RIRPF) no los calcula ningún *scope* del repositorio: llegan declarados. El
    importe de la retención lo publica el módulo del art. 86, no un producto de este fichero.
    """

    withholding_rate_base_cents: int
    personal_and_family_allowance_cents: int


@dataclass(frozen=True)
class RetaFacts:
    """Hechos del alta en el RETA que el llamador acredita (arts. 305.2 y 308.1.c) LGSS).

    Ni la letra del art. 305.2 al amparo de la cual se hizo el alta ni los días en alta durante el
    período a regularizar los presume este fichero: en las letras b) y e) el hecho es una
    calificación jurídica —control efectivo de la sociedad de capital, o socio trabajador de una
    sociedad laboral con el 50 por ciento junto a cónyuge y parientes convivientes— que admite
    prueba en contrario y que solo el llamador puede acreditar. De ese hecho depende el tipo del 3
    o del 7 por ciento de la deducción por gastos genéricos (LGSS 308.1.c) regla 2.ª).
    """

    under_article_305_2_b_or_e: bool
    days_registered_in_special_regime: int


# --------------------------------------------------------------------------- #
# Canales
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Channel:
    """Un canal de pago: su caso de IRPF, sus hechos y los parámetros de cotización."""

    name: str  # "laboral" | "administrador" | "profesional"
    case: facts.Case
    parameters: SsParameters = field(default_factory=SsParameters)
    director: DirectorFacts | None = None
    withholding_facts: WithholdingFacts | None = None
    reta: RetaFacts | None = None
    iva_rate_class: str = "GeneralRate"
    iva_qualification: str = "SubjectAndNotExempt"
    # Art. 88.Uno y Dos LIVA: la repercusión expresa es obligatoria en una entrega o prestación
    # sujeta y no exenta a otro empresario, y se hace en factura con la cuota separada. Es un hecho
    # del llamador —la Ley exceptúa supuestos que fija el Reglamento (art. 88.Dos, párrafo tercero)
    # y el art. 84.1.2.º—, no una constante del motor.
    iva_express_repercussion_is_mandatory: bool = True
    # Art. 78.Cuatro LIVA: cuota de este Impuesto que grava la operación y no se repercutió
    # expresamente en factura. Hecho declarado; cero significa que no queda cuota pendiente.
    iva_not_expressly_charged_cents: int = 0
    # Art. 78.Cuatro, excepción 2.ª: la operación es uno de los supuestos del art. 78.Dos.5.º, en los
    # que el obligado a efectuar la prestación retiene percepciones con arreglo a derecho.
    iva_transaction_is_resolved_with_retained_perceptions: bool = False


def _person() -> facts.Person:
    return facts.Person(
        "socio_a", date(1981, 3, 10), "GA", "certificado sintético de residencia fiscal", 2026
    )


def _company() -> facts.Company:
    return facts.Company("sociedad_x", True, "comun", 900_000 * EUR)


def employment_channel() -> Channel:
    """Canal laboral: asalariada sin cargo, con cotización del Régimen General calculada."""
    compensation = facts.Compensation(
        contract_kind="laboral",
        functions="jefatura de operaciones, jornada completa",
        exclusive=True,
        work_performed=True,
        accrual_date=date(2026, 6, 30),
        exigibility_date=date(2026, 6, 30),
        payment_date=date(2026, 6, 30),
        gross_cents=36_000 * EUR,
        withholding_cents=0,
        social_security_cents=0,
    )
    case = facts.Case(
        exercise=2026,
        accrual_date=date(2026, 12, 31),
        person=_person(),
        company=_company(),
        compensation=compensation,
        notes=("perfil sintético: no corresponde a ninguna persona ni sociedad real",),
    )
    return Channel(
        name="laboral",
        case=case,
        withholding_facts=WithholdingFacts(
            withholding_rate_base_cents=34_000 * EUR,
            personal_and_family_allowance_cents=5_000 * EUR,
        ),
    )


def director_channel() -> Channel:
    """Canal administradora: retribución estatutaria, contrato ejecutivo y RETA societaria."""
    director = DirectorFacts(
        remuneration_system_set_in_bylaws=True,
        approved_annual_maximum_cents=60_000 * EUR,
        statutory_concepts=(("FixedAllowance", 24_000 * EUR), ("AttendanceFees", 6_000 * EUR)),
        is_executive_director=True,
        contract_approved_by_board=True,
        contract_conforms_to_policy=True,
        executive_functions_remuneration_cents=20_000 * EUR,
        contractual_amount_cents=18_000 * EUR,
        unforeseeable_concepts_cents=2_000 * EUR,
        reta_contribution_paid_cents=3_600 * EUR,
        days_registered_in_special_regime=365,
    )
    # El bruto del hecho es cero: la retribución que entra en la cadena la componen los dos *scope* de
    # la LSC (ver `effective_case`), no un importe tecleado aquí.
    compensation = facts.Compensation(
        contract_kind="administrador",
        functions="consejera delegada, funciones ejecutivas de dirección general",
        exclusive=True,
        work_performed=True,
        accrual_date=date(2026, 12, 31),
        exigibility_date=date(2026, 12, 31),
        payment_date=date(2026, 12, 31),
        gross_cents=0,
        withholding_cents=0,
        social_security_cents=director.reta_contribution_paid_cents,
    )
    case = facts.Case(
        exercise=2026,
        accrual_date=date(2026, 12, 31),
        person=_person(),
        company=_company(),
        compensation=compensation,
        notes=("perfil sintético: administradora de una sociedad no cotizada en territorio común",),
    )
    return Channel(name="administrador", case=case, director=director)


def professional_channel() -> Channel:
    """Canal factura: actividad profesional con retención del art. 95.1 e IVA repercutido."""
    compensation = facts.Compensation(
        contract_kind="factura",
        functions="servicios profesionales de dirección, facturados",
        exclusive=False,
        work_performed=True,
        accrual_date=date(2026, 12, 31),
        exigibility_date=date(2026, 12, 31),
        payment_date=date(2026, 12, 31),
        gross_cents=13_000 * EUR,
        withholding_cents=0,
        social_security_cents=3_600 * EUR,
        professional_withholding=facts.ProfessionalWithholdingFacts(
            start_up_tax_period_index=5,
            activity_exercised_in_year_before_start=True,
            start_up_conditions_communicated_to_payer=False,
            ceuta_or_melilla_deduction=False,
            four_supports_seven_percent=False,
        ),
    )
    case = facts.Case(
        exercise=2026,
        accrual_date=date(2026, 12, 31),
        person=_person(),
        company=_company(),
        compensation=compensation,
        business_income_cents=12_000 * EUR,
        notes=("perfil sintético: la renta de actividad entra declarada como neta (arts. 27-32 LIRPF)",),
    )
    # Hechos declarados, no constantes del motor: el alta al amparo de las letras b) y e) del art.
    # 305.2 es una calificación jurídica que este fichero no presume (LGSS 305.2.b y e); con ella y
    # con los 365 días en alta, la regla 2.ª del art. 308.1.c) aplica el 3 por ciento. Y la
    # repercusión expresa del IVA es obligatoria (LIVA 88.Uno) sin cuota pendiente de repercutir
    # (LIVA 78.Cuatro) en una prestación sujeta y no exenta a otro empresario.
    return Channel(
        name="profesional",
        case=case,
        reta=RetaFacts(under_article_305_2_b_or_e=True, days_registered_in_special_regime=365),
        iva_express_repercussion_is_mandatory=True,
        iva_not_expressly_charged_cents=0,
        iva_transaction_is_resolved_with_retained_perceptions=False,
    )


# --------------------------------------------------------------------------- #
# W4-LSC-05 y W4-LSC-06: calificación mercantil de la administradora
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class DirectorQualification:
    """Lo que publican la LSC y el art. 15 LIS sobre la retribución de la administradora."""

    runs: dict[str, vc.ScopeRun]
    office_is_gratuitous: bool
    total_annual_remuneration_cents: int
    excess_cents: int
    within_approved_maximum: bool
    remuneration_status: str
    payable_executive_cents: int | None
    non_contractual_cents: int | None
    profit_sharing_percentage: str | None
    profit_sharing_exceeded: bool | None
    profit_sharing_amount_cents: int | None
    notes: tuple[str, ...] = ()


def _reading_boolean(module_name: str, scope: str, output: str) -> vc.ScopeRun:
    """Salida booleana de un *scope*, con el estado de cobertura del módulo."""
    return vc.ScopeRun(
        module=module_name,
        scope=scope,
        output=output,
        value=None,
        is_money=False,
        coverage_state=_coverage(module_name),
    )


def _reading_optional(module_name: str, scope: str, output: str, option: Any) -> vc.ScopeRun:
    """Salida `optional of money`: el importe solo existe si el módulo lo publica."""
    inner = getattr(option, "value", None)
    return vc.ScopeRun(
        module=module_name,
        scope=scope,
        output=output,
        value=None if inner is None else int(inner),
        coverage_state=_coverage(module_name),
    )


def director_qualification(channel: Channel) -> DirectorQualification:
    """Ejecuta W4-LSC-05 y W4-LSC-06 con los hechos del administrador, sin añadir reglas."""
    director = channel.director
    if director is None:
        raise FactsIncomplete("el canal administrador necesita sus hechos mercantiles (LSC 217 y 249)")
    module_name = "Lsc_director_remuneration"
    module = vc.module(module_name, LSC)
    items = vc.array(
        [
            module.LscDirectorRemunerationItem(
                concept=_enum(module_name, "LscDirectorRemunerationConcept", label, LSC),
                amount=_money(amount_cents),
            )
            for label, amount_cents in director.statutory_concepts
        ]
    )
    regime = vc.run(
        module_name,
        "LscDirectorRemunerationRegime",
        LSC,
        remuneration_system_set_in_bylaws=vc.boolean(director.remuneration_system_set_in_bylaws),
    )
    maximum = vc.run(
        module_name,
        "LscDirectorRemunerationMaximum",
        LSC,
        annual_maximum_approved_by_general_meeting=_money(director.approved_annual_maximum_cents),
        directors_remuneration=items,
    )
    contract = vc.run(
        module_name,
        "LscExecutiveDirectorContract",
        LSC,
        contract_approved_by_the_board=vc.boolean(director.contract_approved_by_board),
        contract_conforms_to_remuneration_policy=vc.boolean(director.contract_conforms_to_policy),
        executive_functions_remuneration=_money(director.executive_functions_remuneration_cents),
        amount_provided_in_contract=_money(director.contractual_amount_cents),
        unforeseeable_concepts_remuneration=_money(director.unforeseeable_concepts_cents),
    )
    runs = {
        "office_is_gratuitous": _reading_boolean(
            module_name, "LscDirectorRemunerationRegime", "office_is_gratuitous"
        ),
        "total_annual_remuneration": vc.reading(
            module_name, "LscDirectorRemunerationMaximum", maximum, "total_annual_remuneration"
        ),
        "excess_remuneration": vc.reading(
            module_name, "LscDirectorRemunerationMaximum", maximum, "excess_remuneration"
        ),
        "remuneration_within_approved_maximum": _reading_boolean(
            module_name, "LscDirectorRemunerationMaximum", "remuneration_within_approved_maximum"
        ),
        "payable_executive_remuneration": _reading_optional(
            module_name, "LscExecutiveDirectorContract", "payable_executive_remuneration", contract.payable_executive_remuneration
        ),
        "non_contractual_remuneration": _reading_optional(
            module_name, "LscExecutiveDirectorContract", "non_contractual_remuneration", contract.non_contractual_remuneration
        ),
    }

    # W4-LSC-06 (arts. 218.2 y 218.3): porcentaje estatutario y participación en beneficios.
    sharing = "Lsc_profit_sharing_remuneration"
    percentage = vc.run(
        sharing,
        "LscDirectorProfitSharingPercentage",
        LSC,
        is_limited_liability_company=vc.boolean(director.is_limited_liability_company),
        statutory_maximum_percentage=vc.decimal(director.statutory_profit_sharing_maximum),
        general_meeting_percentage=vc.decimal(director.agreed_profit_sharing_percentage),
    )
    runs["profit_sharing_percentage"] = vc.reading_decimal(
        sharing, "LscDirectorProfitSharingPercentage", percentage, "percentage_applicable"
    )
    amount = vc.run(
        sharing,
        "LscDirectorProfitSharingAmount",
        LSC,
        is_limited_liability_company=vc.boolean(director.is_limited_liability_company),
        distributable_profit=_money(50_000 * EUR),
        profit_for_the_year=_money(100_000 * EUR),
        percentage_applicable=percentage.percentage_applicable,
        legal_reserve_endowment=_money(0),
        statutory_reserve_endowment=_money(0),
        nominal_share_value=_money(10 * EUR),
        statutory_preferential_dividend_percentage=vc.decimal("0.04"),
    )
    runs["profit_sharing_amount"] = vc.reading(
        sharing, "LscDirectorProfitSharingAmount", amount, "profit_sharing_amount"
    )
    status = str(contract.remuneration_status)
    payable = None if contract.payable_executive_remuneration.value is None else int(contract.payable_executive_remuneration.value)
    non_contractual = (
        None if contract.non_contractual_remuneration.value is None else int(contract.non_contractual_remuneration.value)
    )
    notes = [
        "art. 217.1 LSC: la gratuidad del cargo y el sistema estatutario los publica el módulo, no se presumen",
        "art. 217.3 LSC: el exceso se mide sobre el agregado del consejo, no administrador a administrador",
        "art. 218.2 LSC: el porcentaje estatutario y el acordado por la junta entran declarados y el módulo "
        f"publica el aplicable ({rate_label(runs['profit_sharing_percentage'].rate_text)}); W4-LSC-06 sigue `pendiente`",
    ]
    if status != "RemunerationDetermined":
        notes.append(
            "art. 249.4 LSC: el reparto del devengado ejecutivo queda `InputOutOfDomain` y las dos cuantías "
            "en `Absent`; no se acotan a cero"
        )
    return DirectorQualification(
        runs=runs,
        office_is_gratuitous=bool(regime.office_is_gratuitous),
        total_annual_remuneration_cents=int(maximum.total_annual_remuneration),
        excess_cents=int(maximum.excess_remuneration),
        within_approved_maximum=bool(maximum.remuneration_within_approved_maximum),
        remuneration_status=status,
        payable_executive_cents=payable,
        non_contractual_cents=non_contractual,
        profit_sharing_percentage=runs["profit_sharing_percentage"].rate_text,
        profit_sharing_exceeded=bool(percentage.statutory_maximum_exceeded),
        profit_sharing_amount_cents=int(amount.profit_sharing_amount),
        notes=tuple(notes),
    )


# --------------------------------------------------------------------------- #
# W4-SS-01, W4-SS-02, W4-SS-03 y W4-SS-07: cotizaciones
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Contribution:
    """Cotización del Régimen General de un mes y su equivalente anual declarado."""

    base_cents: int
    employee_monthly_cents: int
    employer_monthly_cents: int
    employee_annual_cents: int
    employer_annual_cents: int
    minimum_cap_applied: bool
    maximum_cap_applied: bool
    runs: dict[str, vc.ScopeRun]
    detail: str


def _contingency_rates(parameters: SsParameters) -> Any:
    module_name = "Ss_contribution_quota"
    module = vc.module(module_name, LGSS)
    return vc.array(
        [
            module.SsContingencyRate(
                contingency=_enum(module_name, "SsSocialSecurityContingency", label, LGSS),
                employer_rate=vc.decimal(employer),
                employee_rate=vc.decimal(employee),
                applies_to_overtime_remuneration=vc.boolean(overtime),
            )
            for label, employer, employee, overtime in parameters.contingency_rates()
        ]
    )


def general_regime_contribution(monthly_remuneration_cents: int, parameters: SsParameters) -> Contribution:
    """Arts. 147 y 148 → 145 y 146 LGSS: base de cotización y cuota, con el suelo y el techo del módulo."""
    base_module = "Ss_general_regime_contribution_base"
    computable = vc.run(
        base_module,
        "SsGeneralRegimeComputableRemuneration",
        LGSS,
        entitled_monthly_remuneration=_money(monthly_remuneration_cents),
        actually_received_monthly_remuneration=_money(monthly_remuneration_cents),
        non_monthly_remunerations=vc.array([]),
        excluded_remunerations=vc.array([]),
    )
    minimum = vc.run(
        base_module,
        "SsGeneralRegimeMinimumContributionBase",
        LGSS,
        minimum_interprofessional_wage=_money(parameters.minimum_interprofessional_wage_cents),
        minimum_base_fixed_by_the_budget_law=vc.option(None),
    )
    base = vc.run(
        base_module,
        "SsGeneralRegimeContributionBase",
        LGSS,
        monthly_computable_remuneration=computable.monthly_computable_remuneration,
        minimum_contribution_base=minimum.minimum_contribution_base,
        maximum_contribution_base=_money(parameters.maximum_contribution_base_cents),
    )
    quota = vc.run(
        "Ss_contribution_quota",
        "SsGeneralRegimeContributionQuota",
        LGSS,
        contribution_base=base.contribution_base,
        overtime_remuneration=computable.overtime_remuneration,
        contingency_rates=_contingency_rates(parameters),
    )
    employee_monthly = int(quota.employee_contribution)
    employer_monthly = int(quota.employer_contribution)
    months = parameters.monthly_payments
    return Contribution(
        base_cents=int(base.contribution_base),
        employee_monthly_cents=employee_monthly,
        employer_monthly_cents=employer_monthly,
        employee_annual_cents=employee_monthly * months,
        employer_annual_cents=employer_monthly * months,
        minimum_cap_applied=bool(base.minimum_cap_applied),
        maximum_cap_applied=bool(base.maximum_cap_applied),
        runs={
            "monthly_computable_remuneration": vc.reading(
                base_module, "SsGeneralRegimeComputableRemuneration", computable, "monthly_computable_remuneration"
            ),
            "minimum_contribution_base": vc.reading(
                base_module, "SsGeneralRegimeMinimumContributionBase", minimum, "minimum_contribution_base"
            ),
            "contribution_base": vc.reading(base_module, "SsGeneralRegimeContributionBase", base, "contribution_base"),
            "employee_contribution": vc.reading(
                "Ss_contribution_quota", "SsGeneralRegimeContributionQuota", quota, "employee_contribution"
            ),
            "employer_contribution": vc.reading(
                "Ss_contribution_quota", "SsGeneralRegimeContributionQuota", quota, "employer_contribution"
            ),
        },
        detail=(
            f"arts. 147, 145 y 146 LGSS: base de {eur(int(base.contribution_base))} y cuota del "
            f"trabajador de {eur(employee_monthly)} al mes, con {months} mensualidades declaradas; "
            "tipos y bases son parámetros sintéticos (ADR 016 §1)"
        ),
    )


@dataclass(frozen=True)
class RetaPosition:
    """Posición de la administradora en el RETA y renta computable, con la cuota bloqueada."""

    compulsorily_in_reta: bool
    computable_income_cents: int | None
    definitive_base_cents: int | None
    definitive_base_status: str
    runs: dict[str, vc.ScopeRun]
    blocked_by: tuple[str, ...]
    reason: str


def corporate_autonomo_position(channel: Channel, work_income_cents: int) -> RetaPosition:
    """Art. 305.2.b) LGSS y art. 308.1.c) regla 1.ª: RETA societaria y renta computable."""
    director = channel.director
    if director is None:
        raise FactsIncomplete("la RETA societaria necesita los hechos del administrador (art. 305.2.b LGSS)")
    module_name = "Ss_autonomo_societario"
    control = vc.run(
        module_name,
        "SsCorporateAutonomoControlTest",
        LGSS,
        capital_share=vc.decimal(director.capital_share),
        performs_direction_and_management_functions=vc.boolean(director.performs_direction_and_management_functions),
        family_holds_at_least_half_of_the_capital=vc.boolean(director.family_holds_at_least_half_of_the_capital),
        presumptions_rebutted=vc.boolean(director.presumptions_rebutted),
        administration_proves_effective_control=vc.boolean(director.administration_proves_effective_control),
    )
    income = vc.run(
        module_name,
        "SsCorporateAutonomoComputableIncome",
        LGSS,
        capital_share=vc.decimal(director.capital_share),
        is_director=vc.boolean(director.performs_direction_and_management_functions),
        equity_profit_distributions=_money(0),
        work_income_from_the_entity=_money(work_income_cents),
    )
    floor = vc.run(
        module_name,
        "SsCorporateAutonomoContributionFloor",
        LGSS,
        general_regime_group_7_minimum_base=_money(channel.parameters.general_regime_group_7_minimum_base_cents),
        days_registered_in_special_regime=vc.integer(director.days_registered_in_special_regime),
        chosen_contribution_base=_money(director.chosen_reta_base_cents),
    )
    status = str(floor.definitive_base_status)
    definitive = None if floor.definitive_base.value is None else int(floor.definitive_base.value)
    runs = {
        "compulsorily_included_in_reta": _reading_boolean(
            module_name, "SsCorporateAutonomoControlTest", "compulsorily_included_in_reta"
        ),
        "computable_income": vc.reading(
            module_name, "SsCorporateAutonomoComputableIncome", income, "computable_income"
        ),
        "minimum_contribution_base": _reading_optional(
            module_name, "SsCorporateAutonomoContributionFloor", "minimum_contribution_base", floor.minimum_contribution_base
        ),
        "definitive_base": _reading_optional(
            module_name, "SsCorporateAutonomoContributionFloor", "definitive_base", floor.definitive_base
        ),
    }
    return RetaPosition(
        compulsorily_in_reta=bool(control.compulsorily_included_in_reta),
        computable_income_cents=int(income.computable_income),
        definitive_base_cents=definitive,
        definitive_base_status=status,
        runs=runs,
        blocked_by=("W4-SS-04", "W4-SS-05"),
        reason=(
            "la cuota mensual de RETA (art. 308.1.b LGSS) no se publica: `Ss_reta_contribution` y "
            "`Ss_reta_annual_regularisation` son esqueletos con la `catala-metadata` congelada y sin código "
            "(W4-SS-04 y W4-SS-05), así que la tabla de tramos no se aplica y este módulo no escribe el "
            "producto base × tipo"
        ),
    )


@dataclass(frozen=True)
class RetaIncome:
    """Art. 308.1.c) regla 1.ª: renta computable de la actividad profesional de la autónoma."""

    computable_income_cents: int
    net_computable_income_cents: int
    monthly_average_cents: int
    runs: dict[str, vc.ScopeRun]


def reta_computable_income(
    annual_net_income_cents: int,
    contributions_cents: int,
    months: int,
    *,
    under_article_305_2_b_or_e: bool,
    days_registered_in_special_regime: int,
) -> RetaIncome:
    """Art. 308.1.c) reglas 1.ª a 3.ª: computable, gastos genéricos y promedio mensual.

    La letra del art. 305.2 al amparo de la cual se hizo el alta y los días en alta no se suponen:
    entran como argumentos obligatorios (`RetaFacts`), porque el tipo del 3 por ciento de la regla
    2.ª depende de una calificación jurídica que este fichero no puede presumir.
    """
    module_name = "Ss_reta_computable_income"
    computable = vc.run(
        module_name,
        "SsRetaComputableIncome",
        LGSS,
        net_income=_money(annual_net_income_cents),
        social_security_and_mutual_fund_contributions=_money(contributions_cents),
        estimation_method=_enum(module_name, "SsIncomeEstimationMethod", "DirectEstimation", LGSS),
        objective_estimation_prior_net_income=_money(0),
        agricultural_forestry_or_livestock_minimisation=_money(0),
        agricultural_forestry_or_livestock_activity=vc.boolean(False),
        income_imputed_by_entity_in_income_attribution=vc.boolean(False),
    )
    generic = vc.run(
        module_name,
        "SsRetaGenericExpenseDeduction",
        LGSS,
        computable_income=computable.computable_income,
        autonomous_worker_under_article_305_2_b_or_e=vc.boolean(under_article_305_2_b_or_e),
        days_registered_in_special_regime=vc.integer(days_registered_in_special_regime),
    )
    monthly = vc.run(
        module_name,
        "SsRetaMonthlyAverageIncome",
        LGSS,
        annual_net_computable_income=generic.net_computable_income,
        months_of_the_regularised_period=vc.integer(months),
    )
    return RetaIncome(
        computable_income_cents=int(computable.computable_income),
        net_computable_income_cents=int(generic.net_computable_income),
        monthly_average_cents=int(monthly.monthly_average_net_income),
        runs={
            "computable_income": vc.reading(module_name, "SsRetaComputableIncome", computable, "computable_income"),
            "deductible_generic_expenses": vc.reading(
                module_name, "SsRetaGenericExpenseDeduction", generic, "deductible_generic_expenses"
            ),
            "monthly_average_net_income": vc.reading(
                module_name, "SsRetaMonthlyAverageIncome", monthly, "monthly_average_net_income"
            ),
        },
    )


# --------------------------------------------------------------------------- #
# Retenciones: arts. 82 a 86 RIRPF, art. 101.2 LIRPF y art. 95.1 RIRPF
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Withholding:
    """Retención publicada por un *scope*: tipo, importe o el hueco que la impide."""

    rate_run: vc.ScopeRun
    amount_run: vc.ScopeRun | None
    amount_cents: int | None
    detail: str
    blocked_by: tuple[str, ...] = ()


def employment_withholding(gross_cents: int, facts_: WithholdingFacts) -> Withholding:
    """Art. 101.1 LIRPF y arts. 82 a 86 RIRPF: procedimiento general de la retención del trabajo."""
    module_name = "Withholdings"
    result = vc.run(
        module_name,
        "EmploymentWithholdingRate",
        LIRPF,
        withholding_rate_base=_money(facts_.withholding_rate_base_cents),
        total_remuneration=_money(gross_cents),
        personal_and_family_allowance_for_withholding_rate=_money(facts_.personal_and_family_allowance_cents),
        judicial_food_annuities_for_children=_money(0),
        children_entitled_to_descendants_allowance=vc.boolean(False),
        housing_investment_deduction_communicated=vc.boolean(False),
        employment_relation_kind=_enum(module_name, "MinimumWithholdingRateCase", "NoMinimumRate", LIRPF),
        income_obtained_in_ceuta_or_melilla_with_deduction=vc.boolean(False),
        penitentiary_institution_income=vc.boolean(False),
        special_employment_relation_with_disability=vc.boolean(False),
        withholding_exclusion_limit=vc.option(None),
    )
    rate = vc.reading_decimal(module_name, "EmploymentWithholdingRate", result, "withholding_rate")
    amount = vc.reading(module_name, "EmploymentWithholdingRate", result, "withholding_amount")
    return Withholding(
        rate_run=rate,
        amount_run=amount,
        amount_cents=int(amount.value or 0),
        detail=(
            f"art. 101.1 LIRPF y arts. 82 a 86 RIRPF: tipo {rate_label(rate.rate_text)} sobre {eur(gross_cents)}, con "
            "la base del art. 83 y el mínimo del art. 84 declarados (no hay módulo que los calcule)"
        ),
    )


def board_membership_withholding_rate(net_turnover_cents: int) -> Withholding:
    """Art. 101.2 LIRPF: el 35 por ciento del cargo, o el 19 si la cifra de negocios no llega a 100.000."""
    module_name = "Withholdings"
    result = vc.run(
        module_name,
        "FixedWithholdings",
        LIRPF,
        income_class=_enum(module_name, "WithholdingIncomeClass", "EmploymentBoardMembership", LIRPF),
        payer_net_turnover=_money(net_turnover_cents),
        prior_year_arts_works_gross_income=_money(0),
        prior_year_economic_and_employment_gross_income=_money(0),
        seven_percent_intellectual_property_rate_applies=vc.boolean(False),
        professional_seven_percent_rate_applies=vc.boolean(False),
        pork_or_poultry_fattening_livestock=vc.boolean(False),
        capital_gain_not_computed_under_art_94_1_a=vc.boolean(False),
        income_obtained_in_ceuta_or_melilla_with_deduction=vc.boolean(False),
        payment_on_account_art_92_8=vc.boolean(False),
    )
    rate = vc.reading_decimal(module_name, "FixedWithholdings", result, "withholding_rate")
    return Withholding(
        rate_run=rate,
        amount_run=None,
        amount_cents=None,
        detail=(
            f"art. 101.2 LIRPF: tipo {rate_label(rate.rate_text)} para la retribución del cargo con una cifra de "
            f"negocios de {eur(net_turnover_cents)}; el importe no lo publica ningún *scope*"
        ),
        blocked_by=("W1-18",),
    )


# --------------------------------------------------------------------------- #
# IVA de la factura: base, cuota y deducción del pagador
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class InvoiceVat:
    """IVA de una factura de servicios profesionales: base, cuota y techo formal del pagador."""

    base_cents: int
    rate_text: str
    quota_cents: int
    formal_limit_cents: int
    formal_deduction_exercisable: bool
    runs: dict[str, vc.ScopeRun]
    detail: str


def invoice_vat(channel: Channel, gross_cents: int) -> InvoiceVat:
    """Arts. 78, 88, 90 y 97 LIVA: base imponible, cuota devengada y techo formal de la deducción."""
    base_module = "Iva_taxable_base"
    rate_module = "Iva_tax_rate"
    deduction_module = "Iva_deduction_right"
    accrual = channel.case.compensation.payment_date or channel.case.accrual_date  # type: ignore[union-attr]
    base = vc.run(
        base_module,
        "IvaTaxableBase",
        LIVA,
        consideration_amount=_money(gross_cents),
        commissions_freight_transport_and_insurance_amount=_money(0),
        price_deferral_interest_amount=_money(0),
        interest_excess_over_usual_market_amount=_money(0),
        subsidies_linked_to_price_amount=_money(0),
        taxes_and_levies_amount=_money(0),
        retained_perceptions_amount=_money(0),
        packaging_and_containers_amount=_money(0),
        debts_assumed_by_recipient_amount=_money(0),
        indemnities_amount=_money(0),
        prior_or_simultaneous_discounts_amount=_money(0),
        sums_paid_in_name_and_on_behalf_of_client_amount=_money(0),
        vat_quota_not_expressly_charged_amount=_money(channel.iva_not_expressly_charged_cents),
        # Art. 88.Uno LIVA: «los sujetos pasivos deberán repercutir íntegramente el importe del
        # impuesto sobre aquel para quien se realice la operación gravada», y el art. 88.Dos lo
        # exige en factura con la cuota separada. Con la repercusión expresa obligatoria no
        # concurre la excepción 1.ª del art. 78.Cuatro y una cuota pendiente de repercutir no se
        # aparta de la base. El hecho entra declarado por el canal, no tecleado aquí.
        express_vat_repercussion_is_mandatory=vc.boolean(channel.iva_express_repercussion_is_mandatory),
        transaction_is_resolved_with_retained_perceptions=vc.boolean(
            channel.iva_transaction_is_resolved_with_retained_perceptions
        ),
    )
    qualification = _enum(rate_module, "IvaOperationQualification", channel.iva_qualification, LIVA)
    rate_class = _enum(rate_module, "IvaTaxRateClass", channel.iva_rate_class, LIVA)
    rate_run = vc.reading_decimal(
        rate_module,
        "IvaTaxRate",
        vc.run(
            rate_module,
            "IvaTaxRate",
            LIVA,
            operation_qualification=qualification,
            operation_rate_class=rate_class,
            accrual_date=vc.date(accrual.year, accrual.month, accrual.day),
        ),
        "applicable_tax_rate",
    )
    quota = vc.run(
        rate_module,
        "IvaTaxAmount",
        LIVA,
        taxable_base=base.taxable_base,
        operation_qualification=qualification,
        operation_rate_class=rate_class,
        accrual_date=vc.date(accrual.year, accrual.month, accrual.day),
    )
    # Art. 97 LIVA: techo formal de la cuota deducible del pagador. El derecho sustantivo de los
    # arts. 92 a 94 no se ejecuta porque W4-IVA-05 (`IvaDeductionRight`) es un esqueleto sin código.
    requirements_module = "Iva_deduction_requirements"
    formal = vc.run(
        requirements_module,
        "IvaDeductionFormalRequirements",
        LIVA,
        supporting_document_class=_enum(
            requirements_module, "IvaDeductionSupportingDocumentClass", "OriginalInvoice", LIVA
        ),
        document_meets_legal_and_regulatory_requirements=vc.boolean(True),
        document_is_rectified=vc.boolean(False),
        quota_expressly_and_separately_stated=quota.accrued_vat_amount,
        requested_deduction_amount=quota.accrued_vat_amount,
        goods_acquired_in_common_by_several_persons=vc.boolean(False),
        share_of_base_and_quota_stated_in_invoice=vc.decimal("1.0"),
        deduction_period_is_open=vc.boolean(True),
    )
    return InvoiceVat(
        base_cents=int(base.taxable_base),
        rate_text=rate_run.rate_text,
        quota_cents=int(quota.accrued_vat_amount),
        formal_limit_cents=int(formal.deductible_amount),
        formal_deduction_exercisable=bool(formal.deduction_exercisable),
        runs={
            "taxable_base": vc.reading(base_module, "IvaTaxableBase", base, "taxable_base"),
            "accrued_vat_amount": vc.reading(rate_module, "IvaTaxAmount", quota, "accrued_vat_amount"),
            "deductible_amount": vc.reading(
                requirements_module, "IvaDeductionFormalRequirements", formal, "deductible_amount"
            ),
            "applicable_tax_rate": rate_run,
        },
        detail=(
            f"arts. 78, 88 y 90 LIVA: base {eur(int(base.taxable_base))} y cuota "
            f"{eur(int(quota.accrued_vat_amount))} al tipo publicado por el módulo; art. 97 LIVA: el "
            f"techo formal de la cuota deducible del pagador es {eur(int(formal.deductible_amount))} "
            f"y el derecho {'se ejerce' if bool(formal.deduction_exercisable) else 'no se ejerce'}"
        ),
    )


# --------------------------------------------------------------------------- #
# Art. 15 LIS: qué parte del gasto es deducible en la sociedad
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class CompanyExpense:
    """Clasificación del gasto de la sociedad con el art. 15 LIS, sin calificarlo aquí."""

    deductible_cents: int | None
    non_deductible_cents: int | None
    runs: dict[str, vc.ScopeRun]
    detail: str
    blocked_by: tuple[str, ...] = ()


def company_expense(own_funds_cents: int, high_management_cents: int, net_turnover_cents: int) -> CompanyExpense:
    """Art. 15.a) y 15.e), párrafo cuarto, LIS: fondos propios frente a alta dirección."""
    module_name = "Lis_non_deductible_expenses"
    generated = vc.module(module_name, LIS)

    def item(amount_cents: int, expense_class: str, high_management: bool) -> Any:
        return generated.LisExpenseItem(
            expense_amount=_money(amount_cents),
            expense_class=_enum(module_name, "LisNonDeductibleExpenseClass", expense_class, LIS),
            effective_transaction_proven=vc.boolean(True),
            valid_economic_reasons_proven=vc.boolean(True),
            is_customer_or_supplier_entertainment=vc.boolean(False),
            is_customary_personnel_expense=vc.boolean(False),
            is_sales_promotion_expense=vc.boolean(False),
            is_correlated_with_income=vc.boolean(False),
            is_high_management_director_remuneration=vc.boolean(high_management),
            prior_increase_in_taxable_base=_money(0),
        )

    items = [item(own_funds_cents, "OwnFundsRemuneration", False)]
    if high_management_cents:
        items.append(item(high_management_cents, "GiftsAndLiberalities", True))
    result = vc.run(
        module_name,
        "LisNonDeductibleExpenses",
        LIS,
        expenses=vc.array(items),
        net_turnover_amount=_money(net_turnover_cents),
    )
    return CompanyExpense(
        deductible_cents=int(result.deductible_expenses),
        non_deductible_cents=int(result.non_deductible_expenses),
        runs={
            "deductible_expenses": vc.reading(module_name, "LisNonDeductibleExpenses", result, "deductible_expenses"),
            "non_deductible_expenses": vc.reading(
                module_name, "LisNonDeductibleExpenses", result, "non_deductible_expenses"
            ),
        },
        detail=(
            "art. 15.a) LIS: la retribución de los fondos propios no es deducible; art. 15.e), párrafo "
            "cuarto: la retribución por funciones de alta dirección bajo contrato no es liberalidad y por "
            "eso es deducible"
        ),
        blocked_by=("W4-IS-04",),
    )


# --------------------------------------------------------------------------- #
# Hechos derivados: lo que completa el caso antes de ejecutar la cadena
# --------------------------------------------------------------------------- #


def effective_case(channel: Channel) -> facts.Case:
    """Caso del canal con los hechos que la ejecución completa, sin escribir ninguna regla.

    Tres derivaciones, y ninguna es una regla de impuesto: la cotización del Régimen General que
    publican W4-SS-01 y W4-SS-02 se pasa como cotización del art. 19.2.a) LIRPF; la retribución de la
    administradora se compone con lo que publica la LSC (dentro del tope del art. 217.3 más lo
    percibible del art. 249.4); y la retención que el módulo calcula entra en el caso para que la cuota
    diferencial de la cadena sea la de ese canal.
    """
    case = channel.case
    compensation = case.compensation
    if compensation is None:
        raise FactsIncomplete("el canal no tiene hecho de remuneración")
    if channel.name == "laboral":
        if compensation.gross_cents is None or channel.withholding_facts is None:
            raise FactsIncomplete("el canal laboral necesita retribución íntegra y los hechos del art. 83 RIRPF")
        contribution = general_regime_contribution(compensation.gross_cents // 12, channel.parameters)
        withholding = employment_withholding(compensation.gross_cents, channel.withholding_facts)
        return replace(
            case,
            compensation=replace(
                compensation,
                social_security_cents=contribution.employee_annual_cents,
                withholding_cents=withholding.amount_cents or 0,
            ),
        )
    if channel.name == "administrador":
        qualification = director_qualification(channel)
        work_income = (qualification.total_annual_remuneration_cents - qualification.excess_cents) + (
            qualification.payable_executive_cents or 0
        )
        # La retención del art. 101.2 no tiene importe publicado: el caso conserva el cero declarado y la
        # cuota diferencial de este canal no se publica (ver `assess`).
        return replace(case, compensation=replace(compensation, gross_cents=work_income))
    if channel.name == "profesional":
        withholding = irpf.professional_withholding(case)
        return replace(case, compensation=replace(compensation, withholding_cents=withholding.amount_cents))
    raise ValueError(f"canal desconocido: {channel.name}")


def _with_increment(channel: Channel, cents: int) -> Channel:
    """Variante del canal con la renta general incrementada en `cents`.

    En el canal laboral se incrementa el bruto del contrato —y con él la cotización y la retención,
    que se recalculan—; en el canal factura se incrementa la renta neta declarada de la actividad; y
    en el de la administradora se incrementa el primer concepto estatutario, porque su bruto lo
    compone la LSC y no se puede tocar sin tocar los hechos que la LSC califica.
    """
    case = channel.case
    compensation = case.compensation
    if compensation is None:
        raise FactsIncomplete("sin hecho de remuneración no hay incremento que medir")
    if channel.name == "profesional":
        if case.business_income_cents is None:
            raise FactsIncomplete("el canal factura necesita la renta neta declarada para incrementarla")
        return replace(channel, case=replace(case, business_income_cents=case.business_income_cents + cents))
    if channel.name == "administrador":
        director = channel.director
        if director is None or not director.statutory_concepts:
            raise FactsIncomplete("el canal administrador necesita los conceptos estatutarios (art. 217.2 LSC)")
        label, amount_cents = director.statutory_concepts[0]
        concepts = ((label, amount_cents + cents),) + tuple(director.statutory_concepts[1:])
        return replace(channel, director=replace(director, statutory_concepts=concepts))
    if compensation.gross_cents is None:
        raise FactsIncomplete("sin retribución íntegra no hay incremento que medir")
    return replace(
        channel,
        case=replace(case, compensation=replace(compensation, gross_cents=compensation.gross_cents + cents)),
    )


# --------------------------------------------------------------------------- #
# Informe de un canal
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class ChannelReport:
    """Lo que un canal publica: magnitudes, flujos, cuotas y huecos."""

    channel: str
    actor: str
    exercise: int
    magnitudes: tuple[Magnitude, ...]
    flows: tuple[states.Flow, ...] = ()
    notes: tuple[str, ...] = ()
    blocked_by: tuple[tuple[str, str], ...] = ()
    parameters: SsParameters | None = None

    def magnitude(self, concept: str) -> Magnitude | None:
        for item in self.magnitudes:
            if item.concept == concept:
                return item
        return None

    def as_json(self) -> dict[str, object]:
        return {
            "channel": self.channel,
            "actor": self.actor,
            "exercise": self.exercise,
            "magnitudes": [m.as_json() for m in self.magnitudes],
            "flows": [f.as_json() for f in self.flows],
            "notes": list(self.notes),
            "blocked_by": [{"ticket": t, "reason": r} for t, r in self.blocked_by],
            "parameters": None if self.parameters is None else self.parameters.as_json(),
        }


def _determined(
    concept: str,
    channel: str,
    run: vc.ScopeRun,
    actor: str,
    exercise: int,
    label: str,
    detail: str = "",
) -> Magnitude:
    if run.value is None:
        raise FactsIncomplete(f"{channel}/{concept}: el *scope* no publicó importe y no se rellena a cero")
    return Magnitude(
        concept=concept,
        channel=channel,
        actor=actor,
        exercise=exercise,
        state=states.State.DETERMINED,
        amount_cents=run.value,
        evidence=(run.evidence(detail or label),),
        label=label,
    )


def _unavailable(
    concept: str,
    channel: str,
    actor: str,
    exercise: int,
    label: str,
    reason: str,
    blocked_by: tuple[str, ...],
) -> Magnitude:
    return Magnitude(
        concept=concept,
        channel=channel,
        actor=actor,
        exercise=exercise,
        state=states.State.UNAVAILABLE,
        reason=reason,
        blocked_by=blocked_by,
        label=label,
    )


def _not_applicable(
    concept: str,
    channel: str,
    actor: str,
    exercise: int,
    label: str,
    reason: str,
    fact: str = "compensation.contract_kind",
) -> Magnitude:
    """Magnitud que no existe en el perímetro: lleva el hecho que la excluye, no un cero."""
    return Magnitude(
        concept=concept,
        channel=channel,
        actor=actor,
        exercise=exercise,
        state=states.State.NOT_APPLICABLE,
        evidence=(states.Evidence(kind="hecho", reference=fact, detail=reason),),
        reason=reason,
        label=label,
    )


def assess(channel: Channel) -> ChannelReport:
    """Ejecuta el canal completo: LSC, LIS, cotizaciones, IVA y la cadena del IRPF."""
    case = effective_case(channel)
    person = case.person
    exercise = case.exercise
    magnitudes: list[Magnitude] = []
    flows: list[states.Flow] = []
    notes: list[str] = list(case.notes)
    blocked: list[tuple[str, str]] = []

    if channel.name == "laboral":
        _assess_laboral(channel, case, magnitudes, flows, notes, blocked)
    elif channel.name == "administrador":
        _assess_director(channel, case, magnitudes, flows, notes, blocked)
    elif channel.name == "profesional":
        _assess_professional(channel, case, magnitudes, flows, notes, blocked)
    else:  # pragma: no cover - el catálogo es cerrado
        raise ValueError(f"canal desconocido: {channel.name}")

    # ---------------------------------------------------------------- #
    # Cadena del IRPF: cuota estatal y gallega con los hechos del canal
    # ---------------------------------------------------------------- #
    assessment = irpf.assess(case)
    if channel.name != "profesional":
        for name, label in (
            ("gross_employment_income", "retribución íntegra del trabajo (arts. 17 y 18 LIRPF)"),
            ("net_employment_income", "rendimiento neto del trabajo (arts. 19 y 20 LIRPF)"),
        ):
            run = assessment.values.get(name)
            if run is not None:
                magnitudes.append(_determined(f"irpf_{name}", channel.name, run, person.id, exercise, label))
    for name, concept, label in (
        ("general_taxable_base", "irpf_base_liquidable_general", "base liquidable general (arts. 50-55 LIRPF)"),
        ("savings_taxable_base", "irpf_base_liquidable_ahorro", "base liquidable del ahorro (arts. 50-55 LIRPF)"),
        ("state_gross_tax", "irpf_cuota_integra_estatal", "cuota íntegra estatal (art. 62 LIRPF)"),
        (
            "state_net_tax_liability",
            "irpf_cuota_liquida_estatal",
            "cuota líquida estatal (art. 67 LIRPF, con las deducciones de los arts. 68 y 69)",
        ),
        (
            "regional_net_tax_liability",
            "irpf_cuota_liquida_autonomica",
            "cuota líquida autonómica de Galicia (art. 77 LIRPF)",
        ),
    ):
        run = assessment.values.get(name)
        if run is not None:
            magnitudes.append(_determined(concept, channel.name, run, person.id, exercise, label))
    notes.extend(assessment.notes)

    # Cuota diferencial: solo cuando la retención está determinada (arts. 79 y 99 LIRPF) y las dos
    # cuotas líquidas lo están. Una cuota que ningún *scope* determina no suma 0,00.
    withholding = next((m for m in magnitudes if m.concept == "retencion_irpf"), None)
    state_net = assessment.values["state_net_tax_liability"].value
    regional_net = assessment.values["regional_net_tax_liability"].value
    total_net = None if state_net is None or regional_net is None else int(state_net) + int(regional_net)
    if (
        withholding is not None
        and withholding.state is states.State.DETERMINED
        and withholding.amount_cents is not None
        and total_net is not None
    ):
        magnitudes.append(
            Magnitude(
                concept="irpf_cuota_diferencial",
                channel=channel.name,
                actor=person.id,
                exercise=exercise,
                state=states.State.DETERMINED,
                amount_cents=total_net - withholding.amount_cents,
                evidence=(
                    assessment.values["state_net_tax_liability"].evidence("art. 79 LIRPF: cuota líquida estatal"),
                    assessment.values["regional_net_tax_liability"].evidence(
                        "art. 77 LIRPF: cuota líquida autonómica gallega"
                    ),
                    withholding.evidence[0],
                ),
                label="cuota diferencial (arts. 79 y 99 LIRPF): cuota líquida menos retenciones",
            )
        )
    else:
        magnitudes.append(
            _unavailable(
                "irpf_cuota_diferencial",
                channel.name,
                person.id,
                exercise,
                "cuota diferencial (arts. 79 y 99 LIRPF)",
                (
                    "la cuota diferencial no se publica porque falta un término determinado —la retención "
                    "del canal o una de las dos cuotas líquidas—: el hueco no se rellena con 0,00 ni se "
                    "presenta la cuota líquida como cuota a ingresar"
                ),
                ("W1-18",),
            )
        )

    # Las notas se publican una vez: los tres canales comparten hechos y no se repiten.
    unique_notes = tuple(dict.fromkeys(note for note in notes if note.strip()))
    return ChannelReport(
        channel=channel.name,
        actor=person.id,
        exercise=exercise,
        magnitudes=tuple(magnitudes),
        flows=tuple(flows),
        notes=unique_notes,
        blocked_by=tuple(dict.fromkeys(blocked)),
        parameters=channel.parameters,
    )


def _assess_laboral(
    channel: Channel,
    case: facts.Case,
    magnitudes: list[Magnitude],
    flows: list[states.Flow],
    notes: list[str],
    blocked: list[tuple[str, str]],
) -> None:
    """Canal laboral: cotización calculada, retención del procedimiento general e IVA no aplicable."""
    compensation = case.compensation
    if compensation is None or compensation.gross_cents is None or channel.withholding_facts is None:
        raise FactsIncomplete("el canal laboral necesita retribución íntegra y los hechos del art. 83 RIRPF")
    contribution = general_regime_contribution(compensation.gross_cents // 12, channel.parameters)
    magnitudes.append(
        _determined(
            "ss_base_cotizacion_mensual",
            channel.name,
            contribution.runs["contribution_base"],
            case.person.id,
            case.exercise,
            "base de cotización mensual del Régimen General (arts. 147 y 148 LGSS)",
            contribution.detail,
        )
    )
    magnitudes.append(
        _determined(
            "ss_cotizacion_trabajador_mensual",
            channel.name,
            contribution.runs["employee_contribution"],
            case.person.id,
            case.exercise,
            "cuota del trabajador de un mes (art. 145 LGSS)",
            contribution.detail,
        )
    )
    flows.append(
        states.Flow(
            actor=case.person.id,
            exercise=case.exercise,
            concept="cotizacion_ss",
            amount_cents=contribution.employee_annual_cents,
            counted_in_burden=False,
            detail=(
                f"{contribution.detail}. Es gasto deducible del art. 19.2.a) LIRPF y, a la vez, caja del "
                "trabajador: se publica una vez y no se suma a la carga"
            ),
        )
    )
    withholding = employment_withholding(compensation.gross_cents, channel.withholding_facts)
    if withholding.amount_cents is not None and withholding.amount_run is not None:
        magnitudes.append(
            _determined(
                "retencion_irpf",
                channel.name,
                withholding.amount_run,
                case.person.id,
                case.exercise,
                "retención del trabajo a cuenta del IRPF (art. 101.1 LIRPF)",
                withholding.detail,
            )
        )
        flows.append(
            states.Flow(
                actor=case.person.id,
                exercise=case.exercise,
                concept="retencion",
                amount_cents=withholding.amount_cents,
                counted_in_burden=False,
                detail=f"{withholding.detail}. Art. 99 LIRPF: minora la cuota diferencial",
            )
        )
    magnitudes.append(
        _not_applicable(
            "iva_repercutido",
            channel.name,
            case.person.id,
            case.exercise,
            "IVA de la remuneración",
            (
                "el canal es un contrato laboral: no hay entrega de bienes ni prestación de servicios de la "
                "trabajadora al pagador, así que no hay IVA que repercutir ni que deducir"
            ),
        )
    )
    notes.append(
        "la cotización del Régimen General la calculan W4-SS-01 y W4-SS-02 y se pasa al art. 19.2.a) LIRPF: "
        f"{eur(contribution.employee_annual_cents)} al año, no el cero que declaraba el hecho"
    )


def _assess_professional(
    channel: Channel,
    case: facts.Case,
    magnitudes: list[Magnitude],
    flows: list[states.Flow],
    notes: list[str],
    blocked: list[tuple[str, str]],
) -> None:
    """Canal factura: retención del art. 95.1, IVA de la factura y renta computable del RETA."""
    compensation = case.compensation
    if compensation is None or compensation.gross_cents is None or case.business_income_cents is None:
        raise FactsIncomplete("el canal factura necesita ingresos íntegros y renta neta declarada")
    withholding = irpf.professional_withholding(case)
    magnitudes.append(
        _determined(
            "retencion_irpf",
            channel.name,
            withholding.amount_run,
            case.person.id,
            case.exercise,
            "retención de la actividad profesional (art. 95.1 RIRPF)",
            withholding.detail,
        )
    )
    flows.append(
        states.Flow(
            actor=case.person.id,
            exercise=case.exercise,
            concept="retencion",
            amount_cents=withholding.amount_cents,
            counted_in_burden=False,
            detail=f"{withholding.detail}. Art. 99 LIRPF: minora la cuota diferencial",
        )
    )
    vat = invoice_vat(channel, compensation.gross_cents)
    magnitudes.append(
        _determined(
            "iva_base_imponible",
            channel.name,
            vat.runs["taxable_base"],
            case.person.id,
            case.exercise,
            "base imponible del IVA de la factura (art. 78 LIVA)",
            vat.detail,
        )
    )
    magnitudes.append(
        _determined(
            "iva_repercutido",
            channel.name,
            vat.runs["accrued_vat_amount"],
            case.person.id,
            case.exercise,
            "cuota de IVA devengada y repercutida (arts. 88 y 90 LIVA)",
            vat.detail,
        )
    )
    magnitudes.append(
        _determined(
            "iva_soportado_techo_formal",
            channel.name,
            vat.runs["deductible_amount"],
            case.company.id,
            case.exercise,
            "techo formal de la cuota de IVA deducible del pagador (art. 97 LIVA)",
            vat.detail,
        )
    )
    magnitudes.append(
        _unavailable(
            "iva_soportado_deducible",
            channel.name,
            case.company.id,
            case.exercise,
            "cuota de IVA soportada deducible por el pagador (arts. 92 a 94 LIVA)",
            (
                "el derecho sustantivo a deducir y su cuantía no se publican: `IvaDeductionRight` "
                "(W4-IVA-05) es un esqueleto con la `catala-metadata` congelada y sin código. Lo que sí "
                "publica un módulo es el techo formal del art. 97, que no acredita el derecho"
            ),
            ("W4-IVA-05",),
        )
    )
    flows.append(
        states.Flow(
            actor=case.person.id,
            exercise=case.exercise,
            concept="iva_repercutido_recuperable",
            amount_cents=vat.quota_cents,
            counted_in_burden=False,
            detail=(
                "art. 78 LIVA: el IVA repercutido es caja que la profesional ingresa en Hacienda, no ingreso "
                "de la actividad; la renta neta entra como hecho declarado (arts. 27-32 LIRPF)"
            ),
        )
    )
    blocked.append(
        ("W4-IVA-05", "sin `IvaDeductionRight` no hay cuota deducible del pagador, solo el techo del art. 97")
    )
    reta_facts = channel.reta
    if reta_facts is None:
        raise FactsIncomplete(
            "el canal factura necesita el hecho del alta en el RETA (art. 305.2 LGSS) y sus días: la "
            "letra del art. 305.2 la acredita el llamador y este fichero no la presume"
        )
    reta = reta_computable_income(
        case.business_income_cents,
        compensation.social_security_cents,
        channel.parameters.monthly_payments,
        under_article_305_2_b_or_e=reta_facts.under_article_305_2_b_or_e,
        days_registered_in_special_regime=reta_facts.days_registered_in_special_regime,
    )
    magnitudes.append(
        _determined(
            "ss_reta_renta_computable",
            channel.name,
            reta.runs["computable_income"],
            case.person.id,
            case.exercise,
            "renta computable de la actividad para el RETA (art. 308.1.c) regla 1.ª LGSS)",
            (
                "art. 308.1.c) regla 1.ª LGSS: el rendimiento neto se incrementa en las cuotas satisfechas en "
                "estimación directa"
            ),
        )
    )
    magnitudes.append(
        _determined(
            "ss_reta_renta_computable_neta",
            channel.name,
            reta.runs["monthly_average_net_income"],
            case.person.id,
            case.exercise,
            "promedio mensual de la renta computable neta (art. 308.1.a) regla 1.ª y 308.1.c) regla 3.ª LGSS)",
            (
                "art. 308.1.c) reglas 2.ª y 3.ª LGSS: gastos genéricos deducidos al tipo que fija el hecho "
                f"declarado —alta al amparo de las letras b) y e) del art. 305.2: "
                f"{'sí' if reta_facts.under_article_305_2_b_or_e else 'no'}, con "
                f"{reta_facts.days_registered_in_special_regime} días en alta— y reparto entre las "
                "mensualidades declaradas"
            ),
        )
    )
    magnitudes.append(
        _unavailable(
            "ss_reta_cuota",
            channel.name,
            case.person.id,
            case.exercise,
            "cuota de RETA de la autónoma (art. 308.1.b LGSS)",
            (
                "la cuota de RETA no se publica: `Ss_reta_contribution` (W4-SS-04) es un esqueleto con la "
                "`catala-metadata` congelada y sin código, así que la tabla de tramos y los tipos no se aplican "
                "y aquí no se escribe base × tipo"
            ),
            ("W4-SS-04", "W4-SS-05"),
        )
    )
    flows.append(
        states.Flow(
            actor=case.person.id,
            exercise=case.exercise,
            concept="cotizacion_ss",
            amount_cents=compensation.social_security_cents,
            counted_in_burden=False,
            detail=(
                "cotización de RETA satisfecha según los hechos (dato declarado, no un cero): es gasto de la "
                "actividad y caja de la actora; la cuota marginal sigue bloqueada por W4-SS-04"
            ),
        )
    )
    blocked.append(
        ("W4-SS-04", "sin `Ss_reta_contribution` no hay cuota de RETA: solo base y renta computable")
    )
    notes.append(
        "la renta de actividad entra declarada como neta (arts. 27-32 LIRPF) y la retención del art. 95.1 la "
        "calcula la cadena W1-18 → W4-PF-03; el IVA repercutido es flujo, no ingreso"
    )
    notes.append(
        "art. 308.1.c) regla 2.ª LGSS: el tipo de la deducción por gastos genéricos sale del hecho declarado "
        f"—alta al amparo de las letras b) y e) del art. 305.2: "
        f"{'sí' if reta_facts.under_article_305_2_b_or_e else 'no'}— y no de una constante del motor; la "
        "letra del art. 305.2 es una calificación jurídica sobre el control efectivo que esta ejecución no "
        "presume"
    )


def _assess_director(
    channel: Channel,
    case: facts.Case,
    magnitudes: list[Magnitude],
    flows: list[states.Flow],
    notes: list[str],
    blocked: list[tuple[str, str]],
) -> None:
    """Canal administradora: LSC-05, LSC-06, art. 15 LIS, RETA societaria y art. 101.2 LIRPF."""
    director = channel.director
    if director is None:
        raise FactsIncomplete("el canal administrador necesita sus hechos mercantiles")
    qualification = director_qualification(channel)
    magnitudes.append(
        _determined(
            "lsc_retribucion_devengada",
            channel.name,
            qualification.runs["total_annual_remuneration"],
            case.person.id,
            case.exercise,
            "retribución devengada por el cargo (art. 217.2 LSC)",
            "art. 217.2 LSC: suma de los conceptos del sistema estatutario, tal como los declara el llamador",
        )
    )
    magnitudes.append(
        _determined(
            "lsc_exceso_sobre_tope",
            channel.name,
            qualification.runs["excess_remuneration"],
            case.person.id,
            case.exercise,
            "exceso sobre el máximo aprobado por la junta (art. 217.3 LSC)",
            "art. 217.3 LSC: el máximo es del conjunto de los administradores y el módulo mide el exceso",
        )
    )
    magnitudes.append(
        _determined(
            "lsc_participacion_en_beneficios_maxima",
            channel.name,
            qualification.runs["profit_sharing_amount"],
            case.person.id,
            case.exercise,
            "participación en beneficios máxima que permite el art. 218 LSC (tope, no devengo)",
            (
                "art. 218.1 y 218.2 LSC: porcentaje estatutario y acuerdo de la junta aplicados al beneficio "
                f"declarado; W4-LSC-06 sigue `pendiente` y el tope "
                f"{'se supera' if qualification.profit_sharing_exceeded else 'no se supera'}"
            ),
        )
    )
    if qualification.payable_executive_cents is not None and qualification.runs[
        "payable_executive_remuneration"
    ].value is not None:
        magnitudes.append(
            _determined(
                "lsc_retribucion_ejecutiva_percibible",
                channel.name,
                qualification.runs["payable_executive_remuneration"],
                case.person.id,
                case.exercise,
                "retribución ejecutiva percibible (art. 249.4 LSC)",
                "art. 249.4 LSC: lo devengado por los conceptos previstos, dentro de la cuantía del contrato",
            )
        )
    outside = qualification.excess_cents + (qualification.non_contractual_cents or 0)
    if outside:
        magnitudes.append(
            _unavailable(
                "lsc_cuantia_fuera_de_cobertura",
                channel.name,
                case.person.id,
                case.exercise,
                "cuantías que la LSC deja fuera de la retribución",
                (
                    f"{eur(outside)} entre el exceso del art. 217.3 y la parte no contractual del "
                    "art. 249.4: no tienen calificación fiscal en los módulos fijados, así que no se "
                    "presentan como retribución del trabajo ni como liberalidad; falta un ADR que lo decida"
                ),
                ("W4-LSC-05", "ADR-020"),
            )
        )
    within_cap = qualification.total_annual_remuneration_cents - qualification.excess_cents
    expense = company_expense(
        own_funds_cents=within_cap,
        high_management_cents=qualification.payable_executive_cents or 0,
        net_turnover_cents=case.company.prior_year_net_turnover_cents or 0,
    )
    magnitudes.append(
        _determined(
            "is_gasto_no_deducible",
            channel.name,
            expense.runs["non_deductible_expenses"],
            case.company.id,
            case.exercise,
            "gasto no deducible en la sociedad (art. 15.a) LIS)",
            expense.detail,
        )
    )
    magnitudes.append(
        _determined(
            "is_gasto_deducible",
            channel.name,
            expense.runs["deductible_expenses"],
            case.company.id,
            case.exercise,
            "gasto deducible en la sociedad (art. 15.e), párrafo cuarto, LIS)",
            expense.detail,
        )
    )
    work_income = within_cap + (qualification.payable_executive_cents or 0)
    reta = corporate_autonomo_position(channel, work_income)
    magnitudes.append(
        _determined(
            "ss_reta_renta_computable",
            channel.name,
            reta.runs["computable_income"],
            case.person.id,
            case.exercise,
            "renta computable de la autónoma societaria (art. 308.1.c) regla 1.ª LGSS)",
            "art. 305.2.b) y art. 308.1.c) regla 1.ª LGSS: retribución de la entidad más reparto de beneficios",
        )
    )
    if reta.definitive_base_cents is not None:
        magnitudes.append(
            _determined(
                "ss_reta_base_definitiva",
                channel.name,
                reta.runs["definitive_base"],
                case.person.id,
                case.exercise,
                "base de cotización definitiva del RETA (art. 308.1.c) regla 3.ª LGSS)",
                f"estado publicado por el módulo: {reta.definitive_base_status}",
            )
        )
    else:
        magnitudes.append(
            _unavailable(
                "ss_reta_base_definitiva",
                channel.name,
                case.person.id,
                case.exercise,
                "base de cotización definitiva del RETA (art. 308.1.c) regla 3.ª LGSS)",
                f"el módulo publica `{reta.definitive_base_status}` y deja la base definitiva en `Absent`",
                ("W4-SS-07",),
            )
        )
    magnitudes.append(
        _unavailable(
            "ss_reta_cuota",
            channel.name,
            case.person.id,
            case.exercise,
            "cuota de RETA de la autónoma societaria (art. 308.1.b LGSS)",
            reta.reason,
            reta.blocked_by,
        )
    )
    flows.append(
        states.Flow(
            actor=case.person.id,
            exercise=case.exercise,
            concept="cotizacion_ss",
            amount_cents=director.reta_contribution_paid_cents,
            counted_in_burden=False,
            detail=(
                "cotización de RETA satisfecha según los hechos (dato declarado, no un cero): es gasto de la "
                "renta y caja de la actora; la cuota marginal sigue bloqueada por W4-SS-04"
            ),
        )
    )
    rate_run = board_membership_withholding_rate(case.company.prior_year_net_turnover_cents or 0).rate_run
    magnitudes.append(
        _unavailable(
            "retencion_irpf",
            channel.name,
            case.person.id,
            case.exercise,
            "retención del cargo (art. 101.2 LIRPF)",
            (
                "el tipo lo publica `Withholdings.FixedWithholdings` "
                f"({rate_label(rate_run.rate_text)}) pero ningún *scope* lo aplica sobre la base: el importe sería un "
                "producto escrito en este módulo"
            ),
            ("W1-18",),
        )
    )
    magnitudes.append(
        _not_applicable(
            "iva_repercutido",
            channel.name,
            case.person.id,
            case.exercise,
            "IVA de la retribución de la administradora",
            (
                "la retribución del cargo no es una entrega de bienes ni una prestación de servicios sujeta a "
                "IVA: no hay cuota que repercutir"
            ),
        )
    )
    notes.extend(qualification.notes)
    notes.append(
        "la retribución entra en el IRPF como rendimiento del trabajo (art. 17.2.e) LIRPF, ADR 020 §1) y el "
        "gasto de la sociedad se separa en fondos propios (art. 15.a) LIS) y alta dirección (art. 15.e) LIS)"
    )
    notes.append(
        "art. 305.2.b) LGSS: la inclusión en el RETA del administrador societario que publica el módulo es "
        f"{'obligatoria' if reta.compulsorily_in_reta else 'no obligatoria'} con los hechos declarados"
    )
    notes.append(
        "la renta computable del RETA (art. 308.1.c) regla 1.ª) se compone con la retribución que la LSC "
        "califica: la cuantía fuera de cobertura no entra porque su calificación fiscal está en unknown, y "
        "la participación en beneficios se publica como tope estatutario, no como devengo"
    )
    notes.append(
        "el 2.000,00 del art. 19.2.f) LIRPF entra con el hecho `active_worker = renta del trabajo > 0` que "
        "usa el resto de la ruta; que la retribución del cargo sea trabajo en activo a ese efecto es una "
        "calificación previa que esta ejecución no decide"
    )
    blocked.extend(
        [
            ("W4-SS-04", "la cuota de RETA de la autónoma societaria no tiene módulo con código"),
            ("W1-18", "el importe de la retención del art. 101.2 no tiene *scope* que lo aplique"),
        ]
    )


# --------------------------------------------------------------------------- #
# Marginal real: dos ejecuciones y una resta
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class MarginalMeasurement:
    """Δcuota por Δrenta de un canal, con los dos extremos y su tasa exacta."""

    channel: str
    component: str
    increment_cents: int
    points: tuple[dict[str, object], ...]
    baseline_base_cents: int | None = None
    candidate_base_cents: int | None = None
    notes: tuple[str, ...] = ()

    @property
    def total_cents(self) -> int | None:
        """Δcuota total: solo existe si los dos términos están determinados.

        Un término en `unavailable` no vale cero: si falta uno, el total no se publica, porque sumar
        un hueco como 0,00 afirmaría una cuota que ningún *scope* ha calculado.
        """
        deltas = [
            int(point["delta_cents"])
            for point in self.points
            if point["state"] == states.State.DETERMINED.value and point["delta_cents"] is not None
        ]
        return None if len(deltas) != len(self.points) else sum(deltas)

    @property
    def base_increment_cents(self) -> int | None:
        """Cuánto creció la base liquidable general: no siempre es el incremento de renta."""
        if self.baseline_base_cents is None or self.candidate_base_cents is None:
            return None
        return self.candidate_base_cents - self.baseline_base_cents

    def rate_on_base(self, tax: str) -> Fraction | None:
        """Δcuota / Δbase liquidable: la tasa del tramo cuando el incremento llega entero."""
        increment = self.base_increment_cents
        if not increment:
            return None
        delta = self.delta_cents(tax)
        if delta is None:
            return None
        return Fraction(delta, increment)

    def rate(self, tax: str) -> Fraction | None:
        for point in self.points:
            if point["tax"] != tax:
                continue
            if point["state"] != states.State.DETERMINED.value or point["delta_cents"] is None:
                return None
            return Fraction(int(point["delta_cents"]), self.increment_cents)
        return None

    def total_rate(self) -> Fraction | None:
        parts = [self.rate("irpf_estatal"), self.rate("irpf_autonomico")]
        if any(part is None for part in parts):
            return None
        return sum(parts, Fraction(0))

    def delta_cents(self, tax: str) -> int | None:
        for point in self.points:
            if point["tax"] == tax:
                return None if point["delta_cents"] is None else int(point["delta_cents"])
        return None

    def as_json(self) -> dict[str, object]:
        return {
            "channel": self.channel,
            "component": self.component,
            "increment_cents": self.increment_cents,
            "points": list(self.points),
            "baseline_base_cents": self.baseline_base_cents,
            "candidate_base_cents": self.candidate_base_cents,
            "base_increment_cents": self.base_increment_cents,
            "total_cents": self.total_cents,
            "rate_estatal": _rate_text(self.rate("irpf_estatal")),
            "rate_autonomico": _rate_text(self.rate("irpf_autonomico")),
            "rate_total": _rate_text(self.total_rate()),
            "rate_estatal_on_base": _rate_text(self.rate_on_base("irpf_estatal")),
            "rate_autonomico_on_base": _rate_text(self.rate_on_base("irpf_autonomico")),
            "notes": list(self.notes),
        }


def _rate_text(rate: Fraction | None) -> str | None:
    return None if rate is None else f"{float(rate):.6f}"


def marginal(channel: Channel, increment_cents: int = 1_000 * EUR) -> MarginalMeasurement:
    """Δcuota del IRPF por Δrenta general: dos ejecuciones de la misma cadena, ninguna tabla aquí."""
    baseline = irpf.assess(effective_case(channel))
    candidate = irpf.assess(effective_case(_with_increment(channel, increment_cents)))
    base_by_tax = {t.tax: t.amount_cents for t in baseline.terms}
    cand_by_tax = {t.tax: t.amount_cents for t in candidate.terms}
    points: list[dict[str, object]] = []
    for tax in ("irpf_estatal", "irpf_autonomico"):
        before = base_by_tax.get(tax)
        after = cand_by_tax.get(tax)
        determined = before is not None and after is not None
        points.append(
            {
                "tax": tax,
                "state": (states.State.DETERMINED if determined else states.State.UNAVAILABLE).value,
                "baseline_cents": before,
                "candidate_cents": after,
                "delta_cents": (after - before) if determined else None,
            }
        )
    base_run = baseline.values.get("general_taxable_base")
    cand_run = candidate.values.get("general_taxable_base")
    baseline_base = None if base_run is None else base_run.value
    candidate_base = None if cand_run is None else cand_run.value
    measurement = MarginalMeasurement(
        channel=channel.name,
        component="renta_general",
        increment_cents=increment_cents,
        points=tuple(points),
        baseline_base_cents=baseline_base,
        candidate_base_cents=candidate_base,
    )
    total = measurement.total_cents
    if total is None:
        missing = [str(point["tax"]) for point in points if point["delta_cents"] is None]
        notes = [
            "Δcuota total no computable: "
            f"{', '.join(missing)} queda en `unavailable` y un hueco no se suma como 0,00 "
            f"(Δrenta {eur(increment_cents)})",
            "la retención no se suma: está dentro de la cuota líquida y solo minora la cuota diferencial",
        ]
    else:
        notes = [
            f"Δcuota total {eur(total)} por Δrenta {eur(increment_cents)} sobre la misma cadena",
            "la retención no se suma: está dentro de la cuota líquida y solo minora la cuota diferencial",
        ]
    if baseline_base is not None and candidate_base is not None:
        growth = candidate_base - baseline_base
        if growth != increment_cents:
            notes.append(
                f"la base liquidable general crece {eur(growth)} y no {eur(increment_cents)}: el "
                "incremento mueve también la cotización del art. 19.2.a) LIRPF, así que la tasa sobre la "
                "renta no es la del tramo; la de la base se acerca a la del tramo, con el céntimo que "
                "redondea la cotización anual"
            )
    return replace(measurement, notes=tuple(notes))


# --------------------------------------------------------------------------- #
# Frontera del umbral de la escala estatal
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class BoundaryPoint:
    """Un punto de la frontera: base declarada, base liquidable y tasa marginal medida."""

    declared_base_cents: int
    general_taxable_base_cents: int | None
    state_delta_cents: int | None
    regional_delta_cents: int | None
    state_rate: str | None
    regional_rate: str | None
    total_rate: str | None

    def as_json(self) -> dict[str, object]:
        return {
            "declared_base_cents": self.declared_base_cents,
            "general_taxable_base_cents": self.general_taxable_base_cents,
            "state_delta_cents": self.state_delta_cents,
            "regional_delta_cents": self.regional_delta_cents,
            "state_rate": self.state_rate,
            "regional_rate": self.regional_rate,
            "total_rate": self.total_rate,
        }


def state_scale_brackets() -> tuple[tuple[int, int, str], ...]:
    """Los tramos que el propio *scope* declara: (suelo, anchura, tipo), leídos de su salida."""
    result = vc.run(
        "State_gross_tax",
        "StateGeneralScale",
        LIRPF,
        general_taxable_base=_money(0),
        state_personal_and_family_allowance=_money(0),
        minimum_in_general_base=_money(0),
        food_annuities_to_children=_money(0),
        children_entitled_to_descendants_allowance=vc.boolean(False),
    )
    out: list[tuple[int, int, str]] = []
    for bracket in result.state_general_scale:
        width_raw = getattr(bracket.bracket_width, "value", None)
        out.append(
            (
                int(bracket.bracket_floor),
                0 if width_raw is None else int(width_raw),
                str(bracket.applicable_rate.to_json()).strip('"'),
            )
        )
    return tuple(out)


def bracket_boundary(
    threshold_cents: int = 12_450 * EUR, increment_cents: int = 1_000 * EUR
) -> tuple[BoundaryPoint, ...]:
    """Cuatro puntos alrededor del suelo del segundo tramo de la escala estatal.

    El umbral no se escribe: se recibe, y el test lo contrasta con el tramo que publica
    `StateGeneralScale`. Los cuatro puntos son `u − Δ` (el incremento termina justo en el umbral),
    `u − 0,01`, `u` y `u + 0,01`, y en cada uno se mide la tasa marginal con dos ejecuciones. En el
    canal factura la base liquidable general es la renta declarada, así que la frontera se puede
    situar en el céntimo sin tocar ninguna regla.
    """
    channel = professional_channel()
    points: list[BoundaryPoint] = []
    for declared in (
        threshold_cents - increment_cents,
        threshold_cents - 1,
        threshold_cents,
        threshold_cents + 1,
    ):
        variant = replace(channel, case=replace(channel.case, business_income_cents=declared))
        measurement = marginal(variant, increment_cents=increment_cents)
        baseline = irpf.assess(effective_case(variant))
        base_run = baseline.values.get("general_taxable_base")
        points.append(
            BoundaryPoint(
                declared_base_cents=declared,
                general_taxable_base_cents=None if base_run is None else base_run.value,
                state_delta_cents=measurement.delta_cents("irpf_estatal"),
                regional_delta_cents=measurement.delta_cents("irpf_autonomico"),
                state_rate=_rate_text(measurement.rate("irpf_estatal")),
                regional_rate=_rate_text(measurement.rate("irpf_autonomico")),
                total_rate=_rate_text(measurement.total_rate()),
            )
        )
    return tuple(points)


# --------------------------------------------------------------------------- #
# Informe completo
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Report:
    """Los tres canales, su marginal y la frontera del umbral, en un solo objeto."""

    channels: tuple[ChannelReport, ...]
    marginal: tuple[MarginalMeasurement, ...]
    boundary: tuple[BoundaryPoint, ...]
    scale: tuple[tuple[int, int, str], ...]
    parameters: SsParameters

    def channel(self, name: str) -> ChannelReport:
        for report in self.channels:
            if report.channel == name:
                return report
        raise KeyError(name)

    def as_json(self) -> dict[str, object]:
        return {
            "case": "remuneración ordinaria: trabajo, administrador y profesional",
            "synthetic": True,
            "channels": [c.as_json() for c in self.channels],
            "marginal": [m.as_json() for m in self.marginal],
            "boundary": [p.as_json() for p in self.boundary],
            "state_scale": [
                {"bracket_floor_cents": floor, "bracket_width_cents": width, "rate": rate}
                for floor, width, rate in self.scale
            ],
            "parameters": self.parameters.as_json(),
        }


def report() -> Report:
    """Ejecuta los tres canales y mide el marginal y la frontera."""
    channels = (employment_channel(), director_channel(), professional_channel())
    return Report(
        channels=tuple(assess(channel) for channel in channels),
        marginal=tuple(marginal(channel) for channel in channels),
        boundary=bracket_boundary(),
        scale=state_scale_brackets(),
        parameters=SsParameters(),
    )




def render_markdown(rep: Report) -> str:
    """Informe en Markdown, con los importes que la ejecución produjo y sus estados."""
    lines: list[str] = []
    add = lines.append
    add("# Caso ordinario de remuneración: trabajo, administrador y profesional")
    add("")
    add("Generado por `python3 engine/vertical_remuneration.py docs --write`. No editar a mano: el test")
    add("`tests/engine/test_vertical_remuneration.py` compara este texto con el fichero.")
    add("")
    add("Perfil **sintético**: `socio_a` (persona física residente en Galicia) y `sociedad_x` (no cotizada,")
    add("territorio común). Ninguna cifra es un dato real ni una recomendación; ningún módulo está")
    add("`validado_aeat` y esta ejecución **no** acredita exactitud frente a la AEAT.")
    add("")
    add("## 1. Qué hay en cada canal")
    add("")
    add("| Canal | Base liquidable general | Retención | Cotización | IVA |")
    add("| :--- | ---: | :--- | :--- | :--- |")

    def cell(channel: ChannelReport, concept: str) -> str:
        item = channel.magnitude(concept)
        if item is None:
            return "—"
        if item.state is states.State.DETERMINED:
            return f"`determined` {eur(item.amount_cents)}"
        if item.state is states.State.NOT_APPLICABLE:
            return "`not_applicable`"
        return f"`{item.state.value}`"

    for channel in rep.channels:
        contribution = (
            cell(channel, "ss_cotizacion_trabajador_mensual")
            if channel.channel == "laboral"
            else cell(channel, "ss_reta_cuota")
        )
        add(
            f"| `{channel.channel}` | {cell(channel, 'irpf_base_liquidable_general')} | "
            f"{cell(channel, 'retencion_irpf')} | {contribution} | {cell(channel, 'iva_repercutido')} |"
        )
    add("")
    for index, channel in enumerate(rep.channels, start=1):
        add(f"## 2.{index}. Canal `{channel.channel}`")
        add("")
        add("| Concepto | Actor | Estado | Importe | Evidencia |")
        add("| :--- | :--- | :--- | ---: | :--- |")
        for item in channel.magnitudes:
            evidence = item.evidence[0].reference if item.evidence else "—"
            state = item.state.value
            if item.state is states.State.UNAVAILABLE:
                state = f"`unavailable` ({', '.join(item.blocked_by) or 'sin ticket'})"
            add(
                f"| {item.label or item.concept} | `{item.actor}` | {state} | "
                f"{eur(item.amount_cents)} | `{evidence}` |"
            )
        add("")
        if channel.flows:
            add("Flujos (no se suman a la carga):")
            add("")
            for flow in channel.flows:
                add(f"- `{flow.concept}` de `{flow.actor}`: {eur(flow.amount_cents)} — {flow.detail}")
            add("")
        for note in channel.notes:
            add(f"- {note}")
        add("")
    add("## 3. Marginal real (Δcuota por Δrenta, dos ejecuciones)")
    add("")
    add(
        "| Canal | Δrenta | Δbase liquidable general | Δcuota estatal | Δcuota autonómica | "
        "Tasa estatal sobre la base | Tasa autonómica sobre la base |"
    )
    add("| :--- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for measurement in rep.marginal:
        add(
            f"| `{measurement.channel}` | {eur(measurement.increment_cents)} | "
            f"{eur(measurement.base_increment_cents)} | "
            f"{eur(measurement.delta_cents('irpf_estatal'))} | {eur(measurement.delta_cents('irpf_autonomico'))} | "
            f"{_rate_text(measurement.rate_on_base('irpf_estatal')) or '—'} | "
            f"{_rate_text(measurement.rate_on_base('irpf_autonomico')) or '—'} |"
        )
    add("")
    add("Las tasas son Δcuota/Δbase en fracción exacta; no hay ninguna tabla de tipos escrita en el motor.")
    add("Δcuota/Δrenta no coincide con la del tramo cuando el incremento mueve también la cotización.")
    add("")
    add("## 4. Frontera del umbral de la escala estatal")
    add("")
    add("Tramos que publica `State_gross_tax.StateGeneralScale` (suelo, anchura, tipo):")
    add("")
    add("| Suelo | Anchura | Tipo |")
    add("| ---: | ---: | ---: |")
    for floor, width, rate in rep.scale:
        add(f"| {eur(floor)} | {eur(width) if width else 'en adelante'} | {rate_label(rate)} |")
    add("")
    add("| Base declarada | Base liquidable general | Δcuota estatal | Δcuota autonómica | Tasa estatal | Tasa autonómica | Tasa total |")
    add("| ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for point in rep.boundary:
        add(
            f"| {eur(point.declared_base_cents)} | {eur(point.general_taxable_base_cents)} | "
            f"{eur(point.state_delta_cents)} | {eur(point.regional_delta_cents)} | "
            f"{point.state_rate or '—'} | {point.regional_rate or '—'} | {point.total_rate or '—'} |"
        )
    add("")
    add("`u − Δ` es el incremento que **termina** exactamente en el umbral y por eso paga el tramo bajo;")
    add("`u − 0,01` es el mismo incremento cruzando el umbral por un céntimo y paga ya el tramo alto: la")
    add("frontera está en el último céntimo, y el céntimo de diferencia lo pone el test, no este informe.")
    add("")
    add("## 5. Lo que queda en unknown")
    add("")
    seen: dict[str, str] = {}
    for channel in rep.channels:
        for ticket, reason in channel.blocked_by:
            seen.setdefault(ticket, reason)
    for ticket, reason in sorted(seen.items()):
        add(f"- **{ticket}**: {reason}")
    add("- **Calificación fiscal de las cuantías fuera de la LSC**: sin ADR; no se presentan como")
    add("  retribución del trabajo ni como liberalidad.")
    add("- **Validación AEAT**: ninguna. No hay golden ni casilla del Manual que recorra estos canales; el")
    add("  techo de cada módulo es el que declara `docs/COVERAGE.md`.")
    add("")
    add("## 6. Parámetros sintéticos de cotización")
    add("")
    add("No están en `sources/` (ADR 016 §1) y **no son la tabla de 2026**:")
    add("")
    add(f"- Base mínima (salario mínimo de prueba): {eur(rep.parameters.minimum_interprofessional_wage_cents)} al mes.")
    add(f"- Base máxima: {eur(rep.parameters.maximum_contribution_base_cents)} al mes.")
    add(
        "- Base mínima del grupo 7 del Régimen General: "
        f"{eur(rep.parameters.general_regime_group_7_minimum_base_cents)}."
    )
    add(f"- Mensualidades declaradas: {rep.parameters.monthly_payments}.")
    add("")
    add("| Contingencia | Empresa | Trabajadora |")
    add("| :--- | ---: | ---: |")
    for label, employer, employee, _ in rep.parameters.contingency_rates():
        add(f"| `{label}` | {employer} | {employee} |")
    add("")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    """CLI mínima: `run` (JSON), `summary` (Markdown) y `docs --write`."""
    import sys

    args = list(sys.argv[1:] if argv is None else argv)
    command = args[0] if args else "summary"
    if command not in {"run", "summary", "docs"}:
        print(f"comando desconocido: {command}", file=sys.stderr)
        return 2
    rep = report()
    if command == "run":
        print(json.dumps(rep.as_json(), ensure_ascii=False, indent=2, sort_keys=False))
        return 0
    if command == "docs" and "--write" in args:
        DOC_PATH.write_text(render_markdown(rep), encoding="utf-8")
        print(f"escrito {DOC_PATH.relative_to(REPO_ROOT)}")
        return 0
    print(render_markdown(rep))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
