"""Cadena vertical del IRPF 2025 sobre los targets Catala de 2025.

Este adaptador solo transforma hechos en valores de los runtimes y conecta scopes. No contiene
tramos, tipos, importes de mínimos ni operaciones de liquidación fiscal. Los importes públicos
están en céntimos enteros.
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from fractions import Fraction
from typing import Any

import vertical_catala as vc

LIRPF = "lirpf_2025"
CCAA = "ccaa_2025"
_REGIONS = {
    "GA": ("Galicia_scale_2025", "GaliciaGeneralScale2025", "Galicia_minimum_2025", "GaliciaTaxpayerAllowance2025"),
    "MD": ("Madrid_scale_2025", "MadridGeneralScale2025", "Madrid_minimum_2025", "MadridTaxpayerPersonalAllowance2025"),
    "AN": ("Andalucia_scale_2025", "AndaluciaGeneralScale2025", "Andalucia_minimum_2025", "AndaluciaTaxpayerAllowance2025"),
    "CT": ("Catalonia_scale_2025", "CataloniaGeneralScale2025", "Catalonia_minimum_2025", "CataloniaTaxpayerAllowance2025"),
    "VC": ("Valencia_scale_2025", "ValenciaGeneralScale2025", "Valencia_minimum_2025", "ValenciaTaxpayerAllowance2025"),
}


def _money(cents: int) -> Any:
    return vc.money(int(cents))


def _value(value: Any) -> int:
    return int(getattr(value, "value", value))


def _box_cents(value: Any) -> int:
    return int(Decimal(str(value)) * 100)


def _age(birth: date, accrual: date) -> int:
    return accrual.year - birth.year - ((accrual.month, accrual.day) < (birth.month, birth.day))


def _enum(backend: Any, module: str, class_name: str, label: str) -> Any:
    return backend.enum(getattr(backend.module(module, LIRPF), class_name), label)


def _inputs(case_or_input: Any) -> dict[str, Any]:
    """Normalize a Renta WEB Open capture or the concise input mapping used by callers."""
    if not isinstance(case_or_input, dict):
        raise TypeError("IRPF 2025 espera un objeto de captura RWO o un mapping de hechos")
    if "input" in case_or_input:
        case_or_input = case_or_input["input"]
    if "casillas" in case_or_input:
        boxes = case_or_input["casillas"]
        taxpayer = case_or_input.get("declarante", {})
        raw_birth = taxpayer.get("fnac", "01/01/1990")
        day, month, year = (int(part) for part in raw_birth.split("/"))
        birth = date(year, month, day)
        return {
            **{key: case_or_input[key] for key in (
                "properties", "descendants", "ascendants", "contributor_disability_level",
                "contributor_requires_assistance_or_reduced_mobility", "active_worker",
            ) if key in case_or_input},
            "region": {
                "GALICIA": "GA", "MADRID": "MD", "ANDALUCÍA": "AN", "ANDALUCIA": "AN",
                "CATALUÑA": "CT", "CATALUNA": "CT", "COMUNITAT VALENCIANA": "VC",
            }.get(taxpayer.get("ccaa", "").upper(), taxpayer.get("ccaa", "")),
            "birth_date": birth,
            "gross_employment_cents": _box_cents(boxes.get("0003", 0)),
            "social_security_cents": _box_cents(boxes.get("0013", 0)),
            "withholdings_cents": _box_cents(boxes.get("0596", 0)) + _box_cents(
                case_or_input.get("casilla_componentes", {}).get("0027", {}).get("retenciones", 0)
            ),
            "filing_mode": "Joint" if not case_or_input.get("individual", True) else "Individual",
            "family_unit_modality": case_or_input.get("family_unit_modality", "SpousesModality"),
            "lives_with_parent_of_a_member_child": case_or_input.get("lives_with_parent_of_a_member_child", False),
            "savings_income_cents": _box_cents(boxes.get("0027", 0)),
            "pension_reduction_cents": 0,
            "pension_contribution_cents": _box_cents(
                boxes.get("0465", case_or_input.get("aportacion_plan_pensiones", 0))
            ),
        }
    out = dict(case_or_input)
    out.setdefault("region", out.pop("ccaa", "MD"))
    out.setdefault("gross_employment_cents", 0)
    out.setdefault("social_security_cents", 0)
    out.setdefault("savings_income_cents", 0)
    out.setdefault("pension_reduction_cents", 0)
    out.setdefault("withholdings_cents", 0)
    out.setdefault("filing_mode", "Individual")
    out.setdefault("family_unit_modality", "SpousesModality" if out["filing_mode"] == "Joint" else "NotInFamilyUnit")
    out.setdefault("lives_with_parent_of_a_member_child", False)
    out.setdefault("birth_date", date(1990, 1, 1))
    out.setdefault("accrual_date", date(2025, 12, 31))
    return out


def _employment_expenses(chosen: Any, data: dict[str, Any]) -> Any:
    money = chosen.money
    zero = money(0)
    return chosen.run(
        "Employment_net_2025", "DeductibleEmploymentExpenses2025", LIRPF,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        social_security_contributions=money(data["social_security_cents"]), passive_rights_deductions=zero,
        orphan_school_contributions=zero, union_fees=zero, professional_college_fees=zero,
        legal_defence_expenses=zero,
        disability_level=_enum(chosen, "Fiscal_types", "DisabilityLevel", data.get("contributor_disability_level", "None")),
        active_worker=chosen.boolean(data.get("active_worker", data["gross_employment_cents"] > 0)),
        requires_assistance_or_reduced_mobility=chosen.boolean(
            data.get("contributor_requires_assistance_or_reduced_mobility", False)
        ),
        unemployed_registered_at_employment_office=chosen.boolean(False),
        relocation_requires_change_of_residence=chosen.boolean(False), relocation_period_offset=chosen.option(None),
    )


def _net_work(chosen: Any, data: dict[str, Any], expenses: Any) -> Any:
    # Art. 52.1.a, rendimiento neto antes de la reducción del art. 20.
    return chosen.run(
        "Employment_net_2025", "NetEmploymentIncome2025", LIRPF,
        gross_employment_income=chosen.money(data["gross_employment_cents"]),
        irregular_work_reduction=chosen.money(0),
        deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=chosen.money(0),
    ).net_employment_income


def _pension_reduction(chosen: Any, data: dict[str, Any], expenses: Any) -> int:
    """La 0465 es una aportación individual. La reducción ya calculada sigue siendo admisible."""
    contribution = data.get("pension_contribution_cents", 0)
    if not contribution:
        return data["pension_reduction_cents"]
    if data["pension_reduction_cents"]:
        raise ValueError("indique la aportación o la reducción ya calculada")
    zero = chosen.money(0)
    return _value(chosen.run(
        "Tax_base_reductions_2025", "PensionPlanReductionLimit2025", LIRPF,
        net_employment_and_business_income=_net_work(chosen, data, expenses),
        pension_plan_contributions=chosen.money(contribution),
        business_contributions=zero, employee_contributions_to_same_instrument=zero,
        gross_employment_income_from_contributing_employer=zero,
        sectoral_and_own_business_plan_contributions=zero, carried_forward_contributions=zero,
        dependency_insurance_premiums=zero, company_collective_dependency_premiums=zero,
        spouse_prevision_social_contributions=zero, spouse_net_employment_and_business_income=zero,
        disability_plan_contributions_by_taxpayer=zero, disability_plan_contributions_by_related_persons=zero,
        other_declarants_disability_plan_reductions=zero, protected_patrimony_contributions=zero,
        other_declarants_protected_patrimony_reductions=zero,
    ).prevision_social_reduction)


def _structure(chosen, module, name, package, **fields):
    if chosen is vc:
        return getattr(vc.module(module, package), name)(**fields)
    return chosen.structure(module, name, package, **fields)


def _family_allowances(chosen, data, region, accrual, personal, regional):
    def day(d):
        return chosen.date(d.year, d.month, d.day)

    def level(package, label):
        return chosen.enum(chosen.module("Fiscal_types", package).DisabilityLevel, label)

    start = date(2025, 1, 1)
    module = "Minimo_personal_2025"
    children = data.get("descendants", ())
    parents = data.get("ascendants", ())
    if birth := data.get("sole_minor_birth_date"):
        if children or not 0 <= _age(birth, accrual) < 18:
            raise ValueError("sole_minor_birth_date requiere un único menor a cargo")
        children = [{"birth_date": birth}]
    parts = {"0511": _value(personal), "0512": _value(regional),
             "0513": 0, "0514": 0, "0515": 0, "0516": 0, "0517": 0, "0518": 0}
    # rectification_auditor ya liquida el campo histórico disability_level
    # después de esta cadena. El dato de la declaración usa el nombre del art. 60.
    contributor = data.get("contributor_disability_level", "None")
    if not children and not parents and contributor == "None":
        return {**parts, "0519": parts["0511"], "0520": parts["0512"]}
    if region not in ("MD", "GA"):
        raise ValueError("mínimos familiares de 2025 solo disponibles en Madrid y Galicia")

    def relative(person, kind, package):
        if not isinstance(person.get("birth_date"), date):
            raise ValueError("falta la fecha de nacimiento del familiar")
        sharing = person.get("taxpayers_sharing_minimum", 1)
        if type(sharing) is not int or sharing < 1:
            raise ValueError("taxpayers_sharing_minimum debe ser un entero positivo")
        death = person.get("death_date")
        fields = dict(
            disability_level=level(package, person.get("disability_level", "None")),
            requires_assistance_or_reduced_mobility=chosen.boolean(
                person.get("requires_assistance_or_reduced_mobility", False)),
            non_exempt_annual_income=chosen.money(person.get("non_exempt_annual_income_cents", 0)),
            files_declaration=chosen.boolean(person.get("files_declaration", False)),
            declaration_income=chosen.money(person.get("declaration_income_cents", 0)),
            death_date=chosen.option(day(death) if death else None),
            taxpayers_sharing_minimum=chosen.integer(sharing),
        )
        if kind == "Descendant":
            fields.update(
                descendant_birth_date=day(person["birth_date"]),
                lives_with_taxpayer=chosen.boolean(person.get("lives_with_taxpayer", True)),
                adoption_or_foster_care_increase_period=chosen.boolean(
                    person.get("adoption_or_foster_care_increase_period", False)),
            )
        else:
            fields.update(
                ascendant_birth_date=day(person["birth_date"]),
                cohabitation_period=_structure(
                    chosen, "Period_en", "Period", package if chosen is vc else "libcatala",
                    begin=day(person.get("cohabitation_period_start") or start),
                    end=day(person.get("cohabitation_period_end") or accrual)),
            )
        if package == LIRPF:
            return _structure(chosen, module, kind + "2025", package, **fields)
        return _structure(chosen, "Minimo_personal", kind, package, **fields)

    community = "Madrid" if region == "MD" else "Galicia"
    regional_module = _REGIONS[region][2]
    dates = {"accrual_date": day(accrual), "period_start": day(start)}
    state_lists, regional_lists = {}, {}
    for kind, people, state_box, regional_box in (
        ("Descendant", children, "0513", "0514"), ("Ascendant", parents, "0515", "0516"),
    ):
        plural = kind + "s"
        key = plural.lower()
        eligible_key = "allowance_generating_" + key
        inputs = dates if kind == "Ascendant" else {"accrual_date": dates["accrual_date"]}
        # Cada paquete genera sus propias clases y enumeraciones. Filtrar en el
        # estatal y reconstruir solo los familiares con derecho, en el mismo orden.
        members, eligible = [], []
        for person in people:
            member = relative(person, kind, LIRPF)
            members.append(member)
            selected = chosen.run(module, "AllowanceGenerating" + plural + "2025", LIRPF,
                                  **inputs, **{key: chosen.array([member])})
            if getattr(selected, eligible_key):
                eligible.append(relative(person, kind, CCAA))
        state_lists[key] = chosen.array(members)
        regional_lists[eligible_key] = chosen.array(eligible)
        state = chosen.run(module, plural + "Allowance2025", LIRPF, **inputs, **{key: state_lists[key]})
        local = chosen.run(regional_module, community + plural + "Allowance2025", CCAA,
                           accrual_date=dates["accrual_date"], **{eligible_key: regional_lists[eligible_key]})
        parts[state_box] = _value(getattr(state, key + "_allowance"))
        parts[regional_box] = _value(getattr(local, "regional_" + key + "_allowance"))

    assistance = chosen.boolean(data.get("contributor_requires_assistance_or_reduced_mobility", False))
    parts["0517"] = _value(chosen.run(
        module, "DisabilityAllowance2025", LIRPF, **dates, **state_lists,
        contributor_disability_level=level(LIRPF, contributor),
        contributor_requires_assistance_or_reduced_mobility=assistance,
    ).disability_allowance)
    prefix = "taxpayer" if region == "MD" else "contributor"
    parts["0518"] = _value(chosen.run(
        regional_module, community + "DisabilityAllowance2025", CCAA, **regional_lists,
        **{prefix + "_disability_level": level(CCAA, contributor),
           prefix + "_requires_assistance_or_reduced_mobility": assistance},
    ).regional_disability_allowance)

    def total(personal_box, children_box, parents_box, disability_box):
        return _value(chosen.run(
            module, "TotalPersonalAndFamilyAllowance2025", LIRPF,
            taxpayer_personal_allowance=chosen.money(parts[personal_box]),
            descendants_allowance=chosen.money(parts[children_box]),
            ascendants_allowance=chosen.money(parts[parents_box]),
            disability_allowance=chosen.money(parts[disability_box]), regional_allowance_adjustment=chosen.money(0),
        ).total_personal_and_family_allowance)

    parts["0519"] = total("0511", "0513", "0515", "0517")
    if region == "GA":
        parts["0520"] = _value(chosen.run(
            regional_module, "GaliciaPersonalAndFamilyAllowance2025", CCAA,
            regional_taxpayer_personal_allowance=regional,
            regional_descendants_allowance=chosen.money(parts["0514"]),
            regional_ascendants_allowance=chosen.money(parts["0516"]),
            regional_disability_allowance=chosen.money(parts["0518"]),
        ).regional_personal_and_family_allowance)
    else:
        parts["0520"] = total("0512", "0514", "0516", "0518")
    return parts


_EXPENSE_FIELDS = (
    "non_state_taxes_and_charges", "doubtful_balances", "third_party_personal_services",
    "other_necessary_expenses", "claimed_amortization", "acquisition_cost_satisfied",
    "cadastral_value_excluding_land",
)


def _properties(data: dict) -> list[dict]:
    """Un contrato por inmueble. Los importes del alquiler ya corresponden al titular."""
    rent_keys = ("residential_rent_cents", "commercial_rent_cents", "rent_cents", "amount_paid_for_all_concepts_cents")
    if "properties" in data:
        if any(k in data for k in (*rent_keys, "imputed_days")):
            raise ValueError("indique properties o los datos de un único inmueble")
        rows = data["properties"]
    elif any(k in data for k in (*rent_keys, "imputed_days")):
        rows = [data]
    else:
        return []
    if not isinstance(rows, (list, tuple)):
        raise ValueError("properties requiere una lista de inmuebles")
    properties = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("cada inmueble debe ser un objeto")
        rents = [k for k in rent_keys if k in row]
        if len(rents) > 1:
            raise ValueError("indique un único alquiler por inmueble")
        for key in (*rent_keys, "financing_and_repair_expenses_cents", "financing_expenses_cents",
                    "repair_expenses_cents", "value_added_tax_or_igic_cents", "cadastral_value_cents",
                    *(field + "_cents" for field in _EXPENSE_FIELDS)):
            if key in row and (type(row[key]) is not int or row[key] < 0):
                raise ValueError(f"{key} debe expresarse en céntimos enteros no negativos")
        rent = row[rents[0]] if rents else 0
        if row.get("value_added_tax_or_igic_cents", 0) > rent:
            raise ValueError("IVA o IGIC superior al importe del alquiler")
        days = row.get("imputed_days", 0)
        rented = row.get("rented_days", 365 if rents else 0)
        if (type(days) is not int or type(rented) is not int or days < 0 or rented < 0
                or days + rented > 365 or bool(rents) != bool(rented)):
            raise ValueError("días arrendados y a disposición incompatibles en 2025")
        share = Fraction(str(row.get("ownership_share", 1)))
        if not 0 < share <= 1:
            raise ValueError("ownership_share debe estar en (0, 1]")
        if (days or row.get("tenant_is_relative_up_to_third_degree")) and not row.get("cadastral_value_cents"):
            raise ValueError("falta valor catastral para la imputación")
        if "financing_and_repair_expenses_cents" in row and (
                "financing_expenses_cents" in row or "repair_expenses_cents" in row):
            raise ValueError("indique los gastos financieros y de reparación juntos o desglosados")
        properties.append({
            **row, "imputed_days": days, "rented_days": rented, "ownership_share": share,
            "rent_cents": rent,
            "dwelling_lease": row.get("dwelling_lease", "commercial_rent_cents" not in row),
        })
    return properties


def _imputed(chosen, row, days):
    # El scope solo consume la razón entre dos enteros. Expresar los días en
    # unidades de participación conserva la fracción exacta hasta su único
    # producto en Catala, incluso si el valor catastral tiene céntimos impares.
    share = row["ownership_share"]
    zero = chosen.money(0)
    no = chosen.boolean(False)
    return chosen.run(
        "Imputed_income_2025", "ImputedRealEstateIncome2025", LIRPF,
        is_urban_estate=chosen.boolean(True), is_rustic_estate_with_non_essential_constructions=no,
        affected_to_economic_activity=no, generates_capital_income=no,
        is_habitual_dwelling=no, is_non_built_land=no, under_construction_or_not_susceptible_of_use=no,
        cadastral_value=chosen.option(chosen.money(row["cadastral_value_cents"])),
        cadastral_value_notified=chosen.boolean(True), value_verified_by_administration=zero,
        acquisition_or_consideration_value=zero,
        periods_since_collective_valuation_in_force=chosen.option(
            chosen.integer(0) if row.get("cadastral_value_revised") else None),
        imputed_days=chosen.integer(days * share.numerator),
        tax_period_days=chosen.integer(365 * share.denominator),
        is_shared_use_right=no, shared_use_right_annual_days=chosen.integer(0),
        shared_use_right_acquisition_price=zero,
    ).imputed_real_estate_income


def _estate_scope(chosen, scope, **fields):
    module = "Real_estate_income_2025"
    if chosen is not vc:
        return chosen.run(module, scope + "_2025", LIRPF, **fields)
    # El generador Python conserva el guion bajo del sufijo en la función
    # pero lo elimina en la clase de entrada.
    generated = vc.module(module, LIRPF)
    struct = getattr(generated, scope + "2025In")
    function = getattr(generated, vc._snake(scope) + "_2025")
    return function(struct(**{name + "_in": value for name, value in fields.items()}))


def _lease_reduction(chosen, row, net):
    return _estate_scope(
        chosen, "ResidentialLeaseReduction", net_income_before_reduction=net,
        dwelling_lease=chosen.boolean(row["dwelling_lease"]),
        net_income_self_assessed_before_verification=chosen.boolean(
            row.get("net_income_self_assessed_before_verification", True)),
        rent_reduction_percentage=chosen.decimal(str(row.get("rent_reduction_percentage", 0))),
        **{key: chosen.boolean(row.get(key, False)) for key in (
            "contract_signed_before_2023_05_26", "new_contract_by_same_lessor",
            "first_lease_in_tensioned_zone_with_young_tenant", "qualifying_social_housing_arrangement",
            "rehabilitated_in_previous_two_years",
        )},
    ).residential_lease_reduction


_PROPERTY_BOXES = ("0089", "0102", "0107", "0108", "0116", "0131", "0149", "0150", "0152", "0154")


def _property_boxes(chosen, row):
    boxes = dict.fromkeys(_PROPERTY_BOXES, 0)
    if row["imputed_days"]:
        boxes["0089"] = _value(_imputed(chosen, row, row["imputed_days"]))
    if not row["rented_days"]:
        return boxes

    zero = chosen.money(0)
    relative = row.get("tenant_is_relative_up_to_third_degree", False)
    floor = _imputed(chosen, row, row["rented_days"]) if relative else zero

    def income(expenses=zero, reduction=zero, apply_floor=False):
        return _estate_scope(
            chosen, "NetRealEstateIncome", amount_paid_for_all_concepts=chosen.money(row["rent_cents"]),
            value_added_tax_or_igic=chosen.money(row.get("value_added_tax_or_igic_cents", 0)),
            total_deductible_expenses=expenses, residential_lease_reduction=reduction,
            imputed_income=floor, tenant_is_relative_up_to_third_degree=chosen.boolean(apply_floor),
        )

    gross = income().gross_real_estate_income
    costs = row.get("financing_and_repair_expenses_cents",
                    row.get("financing_expenses_cents", 0) + row.get("repair_expenses_cents", 0))
    expense_inputs = dict(
        gross_real_estate_income=gross,
        financing_and_repair_expenses=chosen.money(costs),
        doubtful_balances_meet_requirements=chosen.boolean(row.get("doubtful_balances_meet_requirements", False)),
        **{key: chosen.money(row.get(key + "_cents", 0)) for key in _EXPENSE_FIELDS},
    )
    if row.get("claimed_amortization_cents", 0) > 0:
        # El generador interpreta la línea 99 del módulo anual como un producto
        # posterior al mínimo. El target lirpf_2025 también incluye el scope
        # común, que calcula primero amortization_ceiling (art. 23.1.b idéntico
        # en la fuente fijada de 2025) y después lo compara con lo solicitado.
        expenses = chosen.run(
            "Real_estate_income", "RealEstateDeductibleExpenses", LIRPF, **expense_inputs,
            asset=_enum(chosen, "Real_estate_income", "RealEstateIncomeAsset", "Property"),
            simplified_amortization_coefficient=chosen.decimal("0"), use_right_term_years=chosen.integer(1),
            use_right_is_lifelong=chosen.boolean(False),
        )
    else:
        expenses = _estate_scope(chosen, "RealEstateDeductibleExpenses", **expense_inputs)
    net = income(expenses.total_deductible_expenses).net_real_estate_income
    reduction = _lease_reduction(chosen, row, net)
    final = income(expenses.total_deductible_expenses, reduction, relative)
    return {
        "0089": boxes["0089"], "0102": _value(gross),
        "0107": _value(expenses.deductible_financing_and_repair_expenses),
        "0108": _value(expenses.financing_and_repair_carryforward),
        "0116": _value(expenses.deductible_doubtful_balances),
        "0131": _value(expenses.deductible_amortization), "0149": _value(net),
        "0150": _value(reduction), "0152": _value(floor) if relative else 0, "0154": _value(final.net_real_estate_income),
    }


def fund_gain_2025(chosen: Any, acquisition: int, disposal: int) -> int:
    """Reembolso ordinario con los valores fiscales netos certificados por la entidad."""
    zero = chosen.money(0)
    gain = chosen.run(
        "Capital_gains_rules_2025", "CapitalGainOrLoss2025", LIRPF,
        asset_kind=_enum(chosen, "Capital_gains_rules_2025", "CapitalAssetKind2025", "OtherAsset"),
        is_transmission=chosen.boolean(True),
        acquisition_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        transmission_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        acquisition_amount=chosen.money(acquisition), isd_acquisition_value=zero, acquisition_market_value=zero,
        investment_and_improvement_costs=zero, acquisition_expenses_and_taxes=zero, amortizations=zero,
        transmission_amount=chosen.money(disposal), isd_transmission_value=zero, normal_market_value=chosen.money(disposal),
        transmission_expenses_and_taxes=zero, quotation_value=zero, net_equity_value=zero,
        three_year_average_results=zero, independent_parties_price_evidence=chosen.boolean(False),
    )
    return _value(gain.capital_gain_or_loss)


def evaluate_irpf_2025(case_or_input: Any, *, backend: str = "c") -> dict[str, int | str]:
    """Evaluate IRPF 2025 with Catala, returning Modelo 100 amounts in integer cents.

    `case_or_input` accepts a manifest case/capture or an input mapping with `region` (`GA`/`MD`),
    `gross_employment_cents`, `social_security_cents`, optional `savings_income_cents`,
    `dividend_cents`, `custody_expenses_cents`, `fund_values` (net acquisition and disposal pairs),
    `pension_contribution_cents` (individual plan) or `pension_reduction_cents` (already computed),
    `withholdings_cents`, and joint-filing facts. The extended profiles cover a full-year
    commercial lease without expenses (`commercial_rent_cents`), a listed share sold at
    quotation (`listed_share_sale_cents`, `listed_share_cost_cents`), a donation outside Ley 49/2002
    (`donations_to_foundations_cents`) in Madrid or Galicia, and in Madrid a sole
    qualifying minor (`sole_minor_birth_date`).

    MD and GA accept `descendants` and `ascendants` as ordered lists of mappings
    following DescendantFacts / AscendantFacts, plus taxpayer `contributor_disability_level`
    and `contributor_requires_assistance_or_reduced_mobility`. Joint returns take
    the family modality and aggregate income, with one employment earner.

    Each entry in `properties` represents an urban property with one lease
    (`rent_cents`, `rented_days`, residential by default) and/or `imputed_days`.
    Lease amounts, expenses and claimed amortization are the taxpayer's for
    the rental period. Use Catala input names with a _cents suffix for money.
    Imputation takes the whole `cadastral_value_cents`, `cadastral_value_revised`
    and `ownership_share` (0 to 1). Percentages are fractions. For one property
    the same facts can be passed directly with `residential_rent_cents`.
    Per-property boxes are summed after calculation, never before applying limits.
    """
    if backend not in {"c", "python"}:
        raise ValueError("backend debe ser 'c' o 'python'")
    data = _inputs(case_or_input)
    if backend == "python":
        return _evaluate(data, vc, backend)
    import bridge

    bridge.runtime_library()
    try:
        return _evaluate(data, bridge, backend)
    finally:
        bridge.free()


def _evaluate(data: dict, chosen: Any, backend: str) -> dict[str, int | str]:
    region = str(data["region"]).strip().upper()
    if region not in _REGIONS:
        raise ValueError(f"territorio 2025 no soportado por esta cadena: {region!r}")
    birth = data["birth_date"]
    accrual = data.get("accrual_date", date(2025, 12, 31))
    money = chosen.money
    zero = money(0)

    expenses = _employment_expenses(chosen, data)
    savings_gross = chosen.run(
        "Movable_capital_income_2025", "SavingsMovableCapital2025", LIRPF,
        profit_participation_income=money(data.get("dividend_cents", 0)), share_premium_distribution_amount=zero,
        share_acquisition_value=zero, share_premium_from_unlisted_securities=chosen.boolean(False),
        equity_value_of_last_closed_year=zero, benefits_distributed_from_equity_reserves=zero,
        unavailable_reserves_generated_after_acquisition=zero, interest_income=money(data["savings_income_cents"]),
        price_deferral_consideration=zero, deferred_price_in_habitual_economic_activity=chosen.boolean(False),
        debt_securities_transfer_value=zero, debt_securities_acquisition_value=zero,
        debt_securities_accessory_expenses=zero, transmission_by_reason_of_death=chosen.boolean(False),
        gratuitous_inter_vivos_transmission=chosen.boolean(False), capitalization_insurance_and_annuity_income=zero,
    )
    savings_net = chosen.run(
        "Movable_capital_income_2025", "NetMovableCapitalIncome2025", LIRPF,
        gross_movable_capital_income=savings_gross.gross_savings_movable_capital_income,
        gross_general_movable_capital_income=zero,
        administration_and_deposit_expenses=money(data.get("custody_expenses_cents", 0)),
        assistance_technical_and_lease_expenses=zero, generation_period_exceeds_two_years=chosen.boolean(False),
        irregularly_obtained_in_time=chosen.boolean(False), accrued_in_single_tax_period=chosen.boolean(False),
    )
    fund_gains = [fund_gain_2025(chosen, cost, proceeds) for cost, proceeds in data.get("fund_values", ())]
    net_income = _value(savings_net.net_movable_capital_income)
    rows = [_property_boxes(chosen, row) for row in _properties(data)]
    estate = {key: sum(row[key] for row in rows) for key in _PROPERTY_BOXES}
    sale = data.get("listed_share_sale_cents")
    gain = chosen.run(
        "Capital_gains_rules_2025", "CapitalGainOrLoss2025", LIRPF,
        asset_kind=_enum(chosen, "Capital_gains_rules_2025", "CapitalAssetKind2025", "ListedSecurity"),
        is_transmission=chosen.boolean(sale is not None),
        acquisition_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        transmission_title=_enum(chosen, "Capital_gains_rules_2025", "TransferTitle2025", "Onerous"),
        acquisition_amount=money(data["listed_share_cost_cents"]) if sale is not None else zero,
        isd_acquisition_value=zero, acquisition_market_value=zero,
        investment_and_improvement_costs=zero, acquisition_expenses_and_taxes=zero, amortizations=zero,
        transmission_amount=money(sale or 0), isd_transmission_value=zero, normal_market_value=zero,
        transmission_expenses_and_taxes=zero, quotation_value=money(sale or 0), net_equity_value=zero,
        three_year_average_results=zero, independent_parties_price_evidence=chosen.boolean(False),
    )
    exempted_gain = chosen.run(
        "Capital_gains_exemptions_2025", "NetCapitalGainsAndLosses2025", LIRPF,
        computed_capital_gain_or_loss=money(_value(gain.capital_gain_or_loss) + sum(fund_gains)),
        unjustified_capital_gain=zero,
        primary_residence_exemption=zero, primary_residence_reinvestment_exemption=zero,
        startup_reinvestment_exemption=zero, over65_annuity_reinvestment_exemption=zero, abatement_amount=zero,
    )
    employment_reduction = chosen.run(
        "Employment_net_2025", "EmploymentIncomeReduction2025", LIRPF,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        expenses_excluding_other_expenses=expenses.expenses_excluding_other_expenses,
        non_employment_income_excluding_exempt=money(
            net_income + estate["0154"] + estate["0089"]
            + _value(exempted_gain.savings_capital_gain_or_loss)
        ),
    )
    employment = chosen.run(
        "Employment_net_2025", "NetEmploymentIncome2025", LIRPF,
        gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
        deductible_employment_expenses=expenses.deductible_employment_expenses,
        employment_income_reduction=employment_reduction.employment_income_reduction,
    )

    general = chosen.run(
        "Tax_bases_integration_2025", "GeneralTaxBase2025", LIRPF,
        net_employment_income=employment.net_employment_income, net_real_estate_income=money(estate["0154"]),
        net_general_movable_capital_income=zero, business_net_income_after_reductions=zero,
        imputed_real_estate_income=money(estate["0089"]), cfc_imputed_income=zero, image_rights_imputed_income=zero,
        tax_haven_iic_imputed_income=zero, corporate_transparency_imputed_income=zero,
        excess_related_party_income=zero, general_capital_gain_or_loss=exempted_gain.general_capital_gain_or_loss,
        pending_capital_losses_from_prior_years=zero,
    )
    savings = chosen.run(
        "Tax_bases_integration_2025", "SavingsTaxBase2025", LIRPF,
        net_movable_capital_income=savings_net.net_movable_capital_income, excess_related_party_income=zero,
        savings_capital_gain_or_loss=exempted_gain.savings_capital_gain_or_loss,
        pending_movable_capital_income_loss_from_prior_years=zero,
        pending_savings_capital_loss_from_prior_years=zero,
    )
    taxpayer = chosen.run(
        "Minimo_personal_2025", "TaxpayerPersonalAllowance2025", LIRPF,
        taxpayer_birth_date=chosen.date(birth.year, birth.month, birth.day),
        accrual_date=chosen.date(accrual.year, accrual.month, accrual.day),
    )
    joint = chosen.run(
        "Joint_filing_2025", "JointFilingReduction2025", LIRPF,
        filing_mode=_enum(chosen, "Fiscal_types", "FilingMode", data["filing_mode"]),
        family_unit_modality=_enum(chosen, "Joint_filing_2025", "FamilyUnitModality2025", data["family_unit_modality"]),
        general_tax_base=general.general_tax_base, savings_tax_base=savings.savings_tax_base,
        lives_with_parent_of_a_member_child=chosen.boolean(data["lives_with_parent_of_a_member_child"]),
    )
    pension = _pension_reduction(chosen, data, expenses)
    taxable = chosen.run(
        "Tax_base_reductions_2025", "TaxableBases2025", LIRPF,
        # El art. 84 ya se ha aplicado en el módulo anual. La llamada interna
        # a Joint_filing de TaxableBases2025 debe quedar neutra.
        general_tax_base=joint.general_tax_base_after_joint_filing_reduction,
        savings_tax_base=joint.savings_tax_base_after_joint_filing_reduction,
        filing_mode=_enum(chosen, "Fiscal_types", "FilingMode", "Individual"),
        family_unit_modality=_enum(chosen, "Joint_filing", "FamilyUnitModality", "NotInFamilyUnit"),
        lives_with_parent_of_a_member_child=chosen.boolean(False),
        prevision_social_reduction=money(pension), disability_plan_reduction=zero,
        protected_patrimony_reduction=zero, compensatory_pension_and_alimony_reduction=zero,
        professional_athletes_mutuality_reduction=zero,
    )
    scale_mod, scale_scope, min_mod, min_scope = _REGIONS[region]
    minimum_inputs = {} if region == "CT" else {
        "taxpayer_birth_date": chosen.date(birth.year, birth.month, birth.day),
        "accrual_date": chosen.date(accrual.year, accrual.month, accrual.day),
    }
    # Catalonia's 2025 taxpayer-minimum scope is a no-input constant. The C bridge only exposes
    # scopes with generated input structs, so read this one scope through the Python target in C
    # parity runs, then compare its plain integer output in the shared vertical calculation.
    minimum_backend = vc if region == "CT" and backend == "c" else chosen
    regional_minimum = minimum_backend.run(min_mod, min_scope, CCAA, **minimum_inputs)
    allowances = _family_allowances(
        chosen, data, region, accrual, taxpayer.taxpayer_personal_allowance,
        regional_minimum.regional_taxpayer_personal_allowance,
    )
    state_allowance, region_allowance = allowances["0519"], allowances["0520"]
    state_gross = chosen.run(
        "State_gross_tax_2025", "StateGrossTax2025", LIRPF,
        general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=money(state_allowance), food_annuities_to_children=zero,
        children_entitled_to_descendants_allowance=chosen.boolean(bool(allowances["0513"])),
    )
    regional_split = chosen.run(
        "State_gross_tax_2025", "StateGrossTax2025", LIRPF,
        general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
        state_personal_and_family_allowance=money(region_allowance), food_annuities_to_children=zero,
        children_entitled_to_descendants_allowance=chosen.boolean(bool(allowances["0513"])),
    )
    regional_general = chosen.run(
        scale_mod, scale_scope, CCAA, general_taxable_base=taxable.general_taxable_base,
        minimum_in_general_base=regional_split.minimum_in_general_base,
    )
    # La norma estatal y autonómica del ahorro comparten la escala del art. 66; el módulo 2025 la
    # publica en Catala estatal y no existe otro scope autonómico del ahorro en `ccaa_2025`.
    regional_gross_cents = _value(regional_general.regional_general_gross_tax) + _value(regional_split.savings_base_gross_tax)
    regional_net_cents = regional_gross_cents
    donations = zero
    donation_base = donation_total = donation_part = 0
    if donated := data.get("donations_to_foundations_cents"):
        settlements = {
            "MD": ("Madrid_regional_settlement_2025", "MadridRegionalSettlement2025"),
            "GA": ("Galicia_tax_liability_2025", "GaliciaTaxLiability2025"),
        }
        if region not in settlements:
            raise ValueError("donativos de 2025 solo disponibles en Madrid y Galicia")
        deduction = chosen.run(
            "State_deductions_2025", "DonationsDeduction2025", LIRPF,
            ley_49_2002_deduction_base=zero, ley_49_2002_effective_rate=chosen.decimal("0"),
            donations_to_foundations_and_public_utility_associations=money(donated),
            political_party_dues_and_contributions=zero,
            general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
        )
        donations = deduction.donations_deduction
        donation_base = _value(deduction.applied_deduction_base)
        donation_total = _value(donations)
        # El suelo de la cuota líquida puede ocultar parte de la deducción.
        # Aislar el reparto del art. 67 en Catala con cuota suficiente para observarlo.
        after_deduction = chosen.run(
            "State_deductions_2025", "StateNetTaxLiability2025", LIRPF,
            state_gross_tax=donations, article_68_1_deduction=zero, article_68_2_to_68_5_deductions=donations,
        )
        donation_part = donation_total - _value(after_deduction.state_net_tax_liability)
        settlement = chosen.run(
            *settlements[region], CCAA,
            general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
            regional_personal_and_family_allowance=money(region_allowance),
            article_68_2_to_68_5_deductions=donations, regional_deductions=chosen.array([]),
        )
        regional_net_cents = _value(settlement.regional_net_tax_liability)
    state_net = chosen.run(
        "State_deductions_2025", "StateNetTaxLiability2025", LIRPF,
        state_gross_tax=state_gross.state_gross_tax, article_68_1_deduction=zero,
        article_68_2_to_68_5_deductions=donations,
    )
    model = chosen.run(
        "Filing_obligation_and_modelo100_2025", "Modelo100StateReturn2025", LIRPF,
        state_net_tax_liability=state_net.state_net_tax_liability, regional_net_tax_liability=money(regional_net_cents),
        international_double_taxation_deduction=zero, other_differential_deductions=zero,
        withholdings=money(data["withholdings_cents"]), payments_on_account=zero,
    )
    result = {
        "0019": _value(expenses.other_deductible_expenses),
        "0023": _value(employment_reduction.employment_income_reduction),
        "0040": net_income,
        "0324": sum(max(0, gain) for gain in fund_gains),
        "0325": sum(max(0, -gain) for gain in fund_gains),
        "pending_savings_loss": _value(savings.pending_savings_capital_loss_carried_forward),
        "0521": _value(state_gross.minimum_in_general_base),
        "0522": _value(state_gross.minimum_in_savings_base),
        "0523": _value(regional_split.minimum_in_general_base),
        "0524": _value(regional_split.minimum_in_savings_base),
        "0540": _value(state_gross.savings_base_gross_tax),
        "0541": _value(regional_split.savings_base_gross_tax),
        "0025": _value(employment.net_employment_income),
        **estate,
        "0153": estate["0154"],  # Clave histórica de Quod para el neto reducido.
        "0155": estate["0089"],
        "0156": estate["0154"],
        "0336": max(0, _value(gain.capital_gain_or_loss)),
        "0465": data.get("pension_contribution_cents", 0),
        "donation_base": donation_base,
        "0724": donation_total,
        "0552": donation_part,
        # La liquidación autonómica redondea la cuota tras restar la mitad en decimal.
        "0553": donation_total - donation_part,
        "0435": _value(general.general_tax_base),
        "0460": _value(savings.savings_tax_base),
        "0468": pension,
        "0505": _value(taxable.general_taxable_base),
        "0510": _value(taxable.savings_taxable_base),
        "0461": _value(joint.joint_filing_reduction),
        "0491": _value(joint.reduction_applied_to_general_base),
        "0506": _value(joint.reduction_applied_to_savings_base),
        **allowances,
        "0545": _value(state_gross.state_gross_tax),
        "0546": regional_gross_cents,
        "0570": _value(state_net.state_net_tax_liability),
        "0571": regional_net_cents,
        "0585": _value(model.total_liquid_tax),
        "0595": _value(model.total_liquid_tax),
        "0609": data["withholdings_cents"],
        "0610": _value(model.differential_tax),
        "0670": _value(model.amount_due) if _value(model.refund_amount) == 0 else -_value(model.refund_amount),
        "resultado": _value(model.amount_due) if _value(model.refund_amount) == 0 else -_value(model.refund_amount),
        "joint_reduction_2025": _value(joint.joint_filing_reduction),
        "backend": backend,
    }
    return result
