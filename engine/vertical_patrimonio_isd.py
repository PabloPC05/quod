"""Cadenas verticales de IP, ITSGF e ISD basadas en los *scopes* Catala."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import vertical_catala as vc

IP = "ip_2026"
ISD = "isd_2026"
CCAA = "ccaa_2026"


def _backend_context(backend: object):
    if backend in (vc, "python", None):
        from contextlib import nullcontext
        return nullcontext()
    if backend == "c":
        import bridge
        return bridge.as_backend()
    if hasattr(backend, "as_backend"):
        return backend.as_backend()
    raise ValueError("backend debe ser vertical_catala, bridge o 'c'")


def _money(cents: int) -> Any:
    return vc.money(cents)


@dataclass(frozen=True)
class WealthCase:
    assets_cents: int
    debts_cents: int = 0
    real_charges_cents: int = 0
    attributed_share: str = "1"
    ip_exempt_minimum_cents: int = 70_000_000
    regional_ip_scale_approved: bool = False
    regional_ip_scale: tuple[Any, ...] = ()
    regional_ip_tax_bonus_cents: int = 0
    irpf_gross_tax_cents: int = 0
    irpf_general_base_cents: int = 0
    irpf_savings_base_cents: int = 0
    long_term_gains_cents: int = 0
    irpf_tax_on_long_term_gains_cents: int = 0
    assets_not_producing_irpf_cents: int = 0
    ip_tax_on_nonproducing_assets_cents: int = 0
    itsgf_tax_on_nonproducing_assets_cents: int = 0
    foreign_tax_paid_cents: int = 0
    foreign_taxed_base_cents: int = 0
    ceuta_assets_cents: int = 0
    total_computable_assets_cents: int | None = None
    joint_filing: bool = False
    family_ip_gross_tax_cents: tuple[int, ...] = ()
    family_itsgf_gross_tax_cents: tuple[int, ...] = ()
    ip_revenue_ceded: bool = True


@dataclass(frozen=True)
class WealthAssessment:
    ip_taxable_base_cents: int
    ip_liquidable_base_cents: int
    ip_gross_tax_cents: int
    ip_reduction_cents: int
    ip_tax_due_cents: int
    ip_filing_obligation: bool
    itsgf_taxable_base_cents: int
    itsgf_gross_tax_cents: int
    itsgf_reduction_cents: int
    itsgf_tax_due_cents: int


def evaluate_wealth_and_itsgf(case: WealthCase, backend: object = vc) -> WealthAssessment:
    """Evalúa IP e ITSGF; cada cifra procede de un *scope* de Catala."""
    with _backend_context(backend):
        itsgf_base = vc.run("Itsgf_taxable_base", "ItsgfNetTaxableBase", IP,
                            assets_and_rights_value=_money(case.assets_cents),
                            real_charges_value=_money(case.real_charges_cents),
                            deductible_debts_value=_money(case.debts_cents), attributed_share=vc.decimal(case.attributed_share))
        exempt = vc.run("Ip_liquidable_base", "IpExemptMinimum", IP,
                        regional_minimum_approved=vc.boolean(True),
                        regional_minimum_amount=_money(case.ip_exempt_minimum_cents),
                        taxes_under_real_obligation=vc.boolean(False))
        ip_base = vc.run("Ip_liquidable_base", "IpLiquidableBase", IP,
                         taxable_base=itsgf_base.taxable_base, exempt_minimum=exempt.exempt_minimum)
        scale = vc.run("Ip_gross_tax", "IpStateScale", IP,
                       regional_scale_approved=vc.boolean(case.regional_ip_scale_approved),
                       regional_scale_brackets=vc.array(list(case.regional_ip_scale)),
                       taxes_under_real_obligation=vc.boolean(False))
        ip_gross = vc.run("Ip_gross_tax", "IpGrossTax", IP,
                          liquidable_base=ip_base.liquidable_base, scale_brackets=scale.scale_brackets)
        ip_limit = vc.run("Ip_irpf_joint_limit", "IpIrpfJointLimit", IP,
                          ip_gross_tax=ip_gross.gross_tax, irpf_gross_tax=_money(case.irpf_gross_tax_cents),
                          irpf_general_taxable_base=_money(case.irpf_general_base_cents),
                          irpf_savings_taxable_base=_money(case.irpf_savings_base_cents),
                          long_term_gains_in_savings_base=_money(case.long_term_gains_cents),
                          irpf_gross_tax_on_long_term_gains=_money(case.irpf_tax_on_long_term_gains_cents),
                          assets_not_producing_irpf_income_value=_money(case.assets_not_producing_irpf_cents),
                          ip_gross_tax_on_assets_not_producing_irpf_income=_money(case.ip_tax_on_nonproducing_assets_cents),
                          joint_filing_in_family_unit=vc.boolean(case.joint_filing),
                          family_unit_ip_gross_tax=vc.array([_money(x) for x in case.family_ip_gross_tax_cents]))
        ip_foreign = vc.run("Ip_foreign_tax_and_ceuta_bonus", "IpForeignTaxDeduction", IP,
                            foreign_tax_paid=_money(case.foreign_tax_paid_cents), gross_tax=ip_limit.net_gross_tax,
                            liquidable_base=ip_base.liquidable_base,
                            foreign_taxed_liquidable_base=_money(case.foreign_taxed_base_cents),
                            international_treaty_provides_otherwise=vc.boolean(False))
        ip_ceuta = vc.run("Ip_foreign_tax_and_ceuta_bonus", "IpCeutaMelillaBonus", IP,
                          ceuta_melilla_assets_value=_money(case.ceuta_assets_cents),
                          total_computable_assets_value=_money(case.total_computable_assets_cents if case.total_computable_assets_cents is not None else case.assets_cents),
                          gross_tax=ip_limit.net_gross_tax, taxpayer_resides_in_city=vc.boolean(True),
                          shares_or_permanent_establishment_in_city=vc.boolean(False))
        ip_due = vc.run("Ip_filing_obligation", "IpFilingObligation", IP,
                        net_gross_tax=ip_limit.net_gross_tax,
                        deductions_and_bonuses_amount=_money(case.regional_ip_tax_bonus_cents + int(ip_foreign.deduction_amount) + int(ip_ceuta.bonus_amount)),
                        assets_and_rights_value=_money(case.assets_cents))

        ex = vc.run("Itsgf_gross_tax", "ItsgfLiquidableBase", IP, taxable_base=itsgf_base.taxable_base)
        itsgf_scale = vc.run("Itsgf_gross_tax", "ItsgfStateScale", IP)
        itsgf_gross = vc.run("Itsgf_gross_tax", "ItsgfGrossTax", IP,
                             liquidable_base=ex.liquidable_base, scale_brackets=itsgf_scale.scale_brackets)
        itsgf_limit = vc.run("Itsgf_joint_limit", "ItsgfJointLimit", IP,
                             itsgf_gross_tax=itsgf_gross.gross_tax, ip_gross_tax=ip_limit.net_gross_tax,
                             irpf_gross_tax=_money(case.irpf_gross_tax_cents),
                             irpf_general_taxable_base=_money(case.irpf_general_base_cents),
                             irpf_savings_taxable_base=_money(case.irpf_savings_base_cents),
                             long_term_gains_in_savings_base=_money(case.long_term_gains_cents),
                             irpf_gross_tax_on_long_term_gains=_money(case.irpf_tax_on_long_term_gains_cents),
                             itsgf_gross_tax_on_assets_not_producing_irpf_income=_money(case.itsgf_tax_on_nonproducing_assets_cents),
                             joint_filing_in_family_unit=vc.boolean(case.joint_filing),
                             family_unit_itsgf_gross_tax=vc.array([_money(x) for x in case.family_itsgf_gross_tax_cents]))
        foreign = vc.run("Itsgf_joint_limit", "ItsgfForeignTaxDeduction", IP,
                         foreign_tax_paid=_money(case.foreign_tax_paid_cents), gross_tax=itsgf_limit.net_gross_tax,
                         liquidable_base=ex.liquidable_base, foreign_taxed_liquidable_base=_money(case.foreign_taxed_base_cents))
        ceuta = vc.run("Itsgf_joint_limit", "ItsgfCeutaMelillaBonus", IP,
                       ceuta_melilla_assets_value=_money(case.ceuta_assets_cents),
                       total_computable_assets_value=_money(case.total_computable_assets_cents if case.total_computable_assets_cents is not None else case.assets_cents),
                       gross_tax=itsgf_limit.net_gross_tax)
        itsgf_due = vc.run("Itsgf_tax_due", "ItsgfTaxDue", IP,
                           net_gross_tax=itsgf_limit.net_gross_tax, foreign_tax_deduction=foreign.deduction_amount,
                           ceuta_melilla_bonus=ceuta.bonus_amount, ip_tax_actually_paid=ip_due.tax_due)
    return WealthAssessment(int(case.assets_cents-case.debts_cents-case.real_charges_cents), int(ip_base.liquidable_base),
                            int(ip_gross.gross_tax), int(ip_limit.reduction_amount), int(ip_due.tax_due), bool(ip_due.filing_obligation),
                            int(itsgf_base.taxable_base), int(itsgf_gross.gross_tax), int(itsgf_limit.reduction_amount), int(itsgf_due.tax_due))


@dataclass(frozen=True)
class DonationCase:
    amount_cents: int
    relationship_group: str = "GroupII"
    preexisting_wealth_cents: int = 0
    region: str = "state"
    formalized_in_public_deed: bool = True


@dataclass(frozen=True)
class DonationAssessment:
    region: str
    gross_tax_cents: int
    tax_due_cents: int
    bonification_cents: int = 0


def evaluate_donation_isd(case: DonationCase, backend: object = vc) -> DonationAssessment:
    """Calcula donación simple de efectivo sin reducciones especiales en el territorio indicado."""
    with _backend_context(backend):
        if case.region == "galicia":
            # Adaptador integral publicado por la propia cadena territorial.
            m = vc.module("Isd_state_tariff_and_tax", CCAA)
            zero = vc.boolean(False)
            out = vc.run("Galicia_isd_ordinary_liquidation", "GaliciaIsdOrdinaryLiquidation", CCAA,
                liberality_proven=vc.boolean(True), donee_acceptance_proven=vc.boolean(True),
                merit_or_service_rendered_to_donor=zero, service_constitutes_payable_debt=zero,
                donee_bears_charge_below_value=zero, onerous_consideration_paid=zero,
                title_is_succession_or_life_insurance=zero, assets_covered_by_article_20_6=zero,
                recipient_is_legal_person=zero, recipient_is_physical_person=vc.boolean(True),
                asset_value=_money(case.amount_cents), deductible_charges=_money(0), deductible_debts=_money(0),
                regional_reductions_regulated=zero, regional_regulation_applicable=vc.boolean(True),
                state_reductions=vc.array([]), regional_reductions=vc.array([]),
                relationship_group=vc.enum(m.IsdRelationshipGroup, case.relationship_group),
                preexisting_wealth=_money(case.preexisting_wealth_cents), regional_scale_approved=vc.boolean(True),
                regional_coefficients_approved=vc.boolean(True), real_obligation_to_contribute=zero,
                real_estate_located_abroad=zero, taxpayer_or_donor_not_resident=zero,
                donation_formalized_in_public_deed=vc.boolean(case.formalized_in_public_deed))
            return DonationAssessment(case.region, int(out.gross_tax.value or 0), int(out.tax_liability.value or 0))

        if case.region == "madrid":
            mod = vc.module("Isd_state_tariff_and_tax", CCAA)
            tariff = vc.run("Isd_madrid_tariff_and_coefficient", "IsdMadridTariff", CCAA,
                            taxable_base=_money(case.amount_cents))
            mult = vc.run("Isd_madrid_tariff_and_coefficient", "IsdMadridMultiplierCoefficient", CCAA,
                          gross_tax=tariff.gross_tax,
                          relationship_group=vc.enum(mod.IsdRelationshipGroup, case.relationship_group),
                          preexisting_wealth=_money(case.preexisting_wealth_cents))
        else:
            mod = vc.module("Isd_state_tariff_and_tax", ISD)
            tariff = vc.run("Isd_state_tariff_and_tax", "IsdStateTariff", ISD,
                taxable_base=_money(case.amount_cents), regional_scale_approved=vc.boolean(False),
                regional_regulation_applicable=vc.boolean(False), real_obligation_to_contribute=vc.boolean(False),
                real_estate_located_abroad=vc.boolean(False), taxpayer_or_donor_not_resident=vc.boolean(False))
            mult = vc.run("Isd_state_tariff_and_tax", "IsdMultiplierCoefficient", ISD,
                relationship_group=vc.enum(mod.IsdRelationshipGroup, case.relationship_group),
                preexisting_wealth=_money(case.preexisting_wealth_cents), regional_coefficients_approved=vc.boolean(False),
                regional_regulation_applicable=vc.boolean(False), gross_tax=tariff.gross_tax)
        due = int(mult.tax_liability)
        gross = int(tariff.gross_tax)
        bonus = 0
        if case.region == "madrid":
            mm = vc.run("Isd_madrid_donation_bonification_and_liability", "IsdMadridDonationTaxLiability", CCAA,
                tax_liability_before_bonification=_money(due), taxable_base=_money(case.amount_cents),
                relationship_group=vc.enum(vc.module("Isd_state_tariff_and_tax", CCAA).IsdRelationshipGroup, case.relationship_group),
                transaction_in_cash_or_article_12_assets=vc.boolean(True),
                source_of_funds_justified_and_manifested_in_deed=vc.boolean(True), formalization_in_public_deed_required=vc.boolean(True),
                donation_formalized_in_public_deed=vc.boolean(case.formalized_in_public_deed),
                public_deed_formalized_after_voluntary_period=vc.boolean(False), proportion_of_assets_declared_in_self_assessment=vc.decimal("1"))
            due = int(mm.tax_liability); bonus = int(mm.bonification_amount)
        elif case.region != "state":
            raise ValueError("region debe ser state, galicia o madrid")
        return DonationAssessment(case.region, gross, due, bonus)


def compare_donation_regions(case: DonationCase, backend: object = vc) -> dict[str, DonationAssessment]:
    return {region: evaluate_donation_isd(DonationCase(case.amount_cents, case.relationship_group,
                case.preexisting_wealth_cents, region, case.formalized_in_public_deed), backend)
            for region in ("state", "galicia", "madrid")}
