> Using Isd_madrid_cash_donation_reduction
> Using Isd_madrid_inter_vivos_business_reductions
> Using Isd_madrid_tariff_and_coefficient
> Using Isd_madrid_donation_bonification_and_liability
> Using Isd_state_tariff_and_tax

# Oracle ciego — Donaciones ISD Madrid (arts. 22, 22 bis, 23, 24 y 25.2)

Los importes esperados se calculan desde el texto fijado de Madrid y de la Ley 29/1987, conforme
a las decisiones congeladas en `docs/ADR/021-dudas-planner-isd-madrid.md`. No se usan casos de
Coder. En todos los casos no numéricos de los módulos de reducción y bonificación, los requisitos
del llamador se fijan en su valor favorable para aislar la frontera monetaria.

## Cuentas a mano

- Art. 22 bis: reducción = `min(donación, max(0, 250.000 − reducciones previas))`; el 100 % es
  el propio importe donado. Con reducciones previas cero, el máximo de 250.000 € produce
  250.000 €; a 250.000,01 € la reducción queda limitada a 250.000 €.
- Art. 22.Tres y Cuatro: reducción = 99 % del valor neto computable. El porcentaje se aplica una
  sola vez; con $10.000,01 el producto es $9.900,0099 y redondea a $9.900,01 (ADR 003 §3.d).
  El texto no establece suelo para el valor neto.
- Art. 23: en la primera fila, `8.313,19 × 7,65 % = 635,959035`, `8.313,20 × 7,65 % =
  635,9598` y `8.313,21 × 7,65 % = 635,960565`; cada resultado redondea una vez a $635,96.
- Art. 24: para grupo I, $1.000 × 1,00 = $1.000,00 hasta 403.000 €; justo por encima,
  $1.000 × 1,05 = $1.050,00. El exceso es $50,00 − $0,01 = $49,99 y la cuota tributaria
  resultante es $1.000,01.
- Art. 25.2: base imponible hasta 1.000 € inclusive da bonificación del 100 %; por encima,
  grupo I usa 99 % y grupo III 50 %. La bonificación se aplica a la cuota indicada, por la
  proporción declarada; estos casos usan proporción 1.

## Reducción dineraria (art. 22 bis)

```catala
#[test]
declaration scope Test_IsdMadridCashDonationZero_Oracle_2026:
  output res content Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope Test_IsdMadridCashDonationZero_Oracle_2026:
  definition res equals
    output of Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction with {
      -- donation_amount: $0.00
      -- relationship_group: GroupI
      -- donee_is_second_degree_collateral_by_consanguinity: false
      -- previous_reductions_to_same_donee_amount: $0.00
      -- donation_destined_to_eligible_purpose_within_one_year: true
      -- destination_manifested_in_donation_deed: true
      -- donation_formalized_in_public_deed: true
      -- public_deed_formalized_after_voluntary_period: false
    }
  assertion (res.cash_donation_reduction_applies = true)
  assertion (res.cash_donation_reduction = $0.00)

#[test]
declaration scope Test_IsdMadridCashDonationBelowLimit_Oracle_2026:
  output res content Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope Test_IsdMadridCashDonationBelowLimit_Oracle_2026:
  definition res equals
    output of Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction with {
      -- donation_amount: $249,999.99
      -- relationship_group: GroupI
      -- donee_is_second_degree_collateral_by_consanguinity: false
      -- previous_reductions_to_same_donee_amount: $0.00
      -- donation_destined_to_eligible_purpose_within_one_year: true
      -- destination_manifested_in_donation_deed: true
      -- donation_formalized_in_public_deed: true
      -- public_deed_formalized_after_voluntary_period: false
    }
  assertion (res.cash_donation_reduction = $249,999.99)

#[test]
declaration scope Test_IsdMadridCashDonationAtLimit_Oracle_2026:
  output res content Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope Test_IsdMadridCashDonationAtLimit_Oracle_2026:
  definition res equals
    output of Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction with {
      -- donation_amount: $250,000.00
      -- relationship_group: GroupI
      -- donee_is_second_degree_collateral_by_consanguinity: false
      -- previous_reductions_to_same_donee_amount: $0.00
      -- donation_destined_to_eligible_purpose_within_one_year: true
      -- destination_manifested_in_donation_deed: true
      -- donation_formalized_in_public_deed: true
      -- public_deed_formalized_after_voluntary_period: false
    }
  assertion (res.cash_donation_reduction = $250,000.00)

#[test]
declaration scope Test_IsdMadridCashDonationAboveLimit_Oracle_2026:
  output res content Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction

scope Test_IsdMadridCashDonationAboveLimit_Oracle_2026:
  definition res equals
    output of Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction with {
      -- donation_amount: $250,000.01
      -- relationship_group: GroupI
      -- donee_is_second_degree_collateral_by_consanguinity: false
      -- previous_reductions_to_same_donee_amount: $0.00
      -- donation_destined_to_eligible_purpose_within_one_year: true
      -- destination_manifested_in_donation_deed: true
      -- donation_formalized_in_public_deed: true
      -- public_deed_formalized_after_voluntary_period: false
    }
  assertion (res.cash_donation_reduction = $250,000.00)

## Reducción de empresa y participaciones familiares (art. 22.Tres y Cuatro)

#[test]
declaration scope Test_IsdMadridBusinessDonationZero_Oracle_2026:
  output res content Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope Test_IsdMadridBusinessDonationZero_Oracle_2026:
  definition res equals
    output of Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction with {
      -- business_net_value: $0.00
      -- relationship_group: GroupI
      -- donee_is_fourth_degree_collateral_by_consanguinity_or_affinity: false
      -- donor_exercised_activity_habitually_personally_and_directly: true
      -- donor_activity_income_exceeds_half_of_labour_and_economic_income: true
      -- donor_permanent_absolute_or_greater_disability: false
      -- requirements_met_by_person_in_letter_a: false
      -- donee_keeps_assets_and_affectation_five_years: true
      -- donee_has_labour_contract_with_ten_years_seniority: false
      -- donee_exercised_director_functions_four_years: false
      -- taxpayer_opted_for_regional_reduction: true
    }
  assertion (res.business_reduction_applies = true)
  assertion (res.business_reduction = $0.00)

#[test]
declaration scope Test_IsdMadridBusinessDonationBelowReference_Oracle_2026:
  output res content Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope Test_IsdMadridBusinessDonationBelowReference_Oracle_2026:
  definition res equals
    output of Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction with {
      -- business_net_value: $9,999.99
      -- relationship_group: GroupI
      -- donee_is_fourth_degree_collateral_by_consanguinity_or_affinity: false
      -- donor_exercised_activity_habitually_personally_and_directly: true
      -- donor_activity_income_exceeds_half_of_labour_and_economic_income: true
      -- donor_permanent_absolute_or_greater_disability: false
      -- requirements_met_by_person_in_letter_a: false
      -- donee_keeps_assets_and_affectation_five_years: true
      -- donee_has_labour_contract_with_ten_years_seniority: false
      -- donee_exercised_director_functions_four_years: false
      -- taxpayer_opted_for_regional_reduction: true
    }
  assertion (res.business_reduction = $9,899.99)

#[test]
declaration scope Test_IsdMadridBusinessDonationAtReference_Oracle_2026:
  output res content Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope Test_IsdMadridBusinessDonationAtReference_Oracle_2026:
  definition res equals
    output of Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction with {
      -- business_net_value: $10,000.00
      -- relationship_group: GroupI
      -- donee_is_fourth_degree_collateral_by_consanguinity_or_affinity: false
      -- donor_exercised_activity_habitually_personally_and_directly: true
      -- donor_activity_income_exceeds_half_of_labour_and_economic_income: true
      -- donor_permanent_absolute_or_greater_disability: false
      -- requirements_met_by_person_in_letter_a: false
      -- donee_keeps_assets_and_affectation_five_years: true
      -- donee_has_labour_contract_with_ten_years_seniority: false
      -- donee_exercised_director_functions_four_years: false
      -- taxpayer_opted_for_regional_reduction: true
    }
  assertion (res.business_reduction = $9,900.00)

#[test]
declaration scope Test_IsdMadridBusinessDonationAboveReference_Oracle_2026:
  output res content Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope Test_IsdMadridBusinessDonationAboveReference_Oracle_2026:
  definition res equals
    output of Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction with {
      -- business_net_value: $10,000.01
      -- relationship_group: GroupI
      -- donee_is_fourth_degree_collateral_by_consanguinity_or_affinity: false
      -- donor_exercised_activity_habitually_personally_and_directly: true
      -- donor_activity_income_exceeds_half_of_labour_and_economic_income: true
      -- donor_permanent_absolute_or_greater_disability: false
      -- requirements_met_by_person_in_letter_a: false
      -- donee_keeps_assets_and_affectation_five_years: true
      -- donee_has_labour_contract_with_ten_years_seniority: false
      -- donee_exercised_director_functions_four_years: false
      -- taxpayer_opted_for_regional_reduction: true
    }
  assertion (res.business_reduction = $9,900.01)

#[test]
declaration scope Test_IsdMadridShareholdingDonationAtReference_Oracle_2026:
  output res content Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosShareholdingReduction

scope Test_IsdMadridShareholdingDonationAtReference_Oracle_2026:
  definition res equals
    output of Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosShareholdingReduction with {
      -- shares_value_affected_to_business_activity: $10,000.00
      -- relationship_group: GroupII
      -- donee_is_fourth_degree_collateral_by_consanguinity_or_affinity: false
      -- donee_has_labour_contract_with_ten_years_seniority: false
      -- donee_exercised_director_functions_four_years: false
      -- donor_participation_at_least_five_percent_or_twenty_percent_with_family_group: true
      -- donor_or_family_member_exercises_director_functions_with_majority_income: true
      -- entity_main_activity_is_not_asset_management: true
      -- donee_keeps_shares_five_years_and_entity_keeps_economic_activity: true
      -- no_disposals_reducing_acquired_value_substantially: true
      -- taxpayer_opted_for_regional_reduction: true
    }
  assertion (res.shareholding_reduction_applies = true)
  assertion (res.shareholding_reduction = $9,900.00)

## Tarifa madrileña (art. 23)

#[test]
declaration scope Test_IsdMadridTariffZero_Oracle_2026:
  output res content Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Test_IsdMadridTariffZero_Oracle_2026:
  definition res equals
    output of Isd_madrid_tariff_and_coefficient.IsdMadridTariff with {
      -- taxable_base: $0.00
    }
  assertion (res.gross_tax = $0.00)

#[test]
declaration scope Test_IsdMadridTariffBelowFirstThreshold_Oracle_2026:
  output res content Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Test_IsdMadridTariffBelowFirstThreshold_Oracle_2026:
  definition res equals
    output of Isd_madrid_tariff_and_coefficient.IsdMadridTariff with {
      -- taxable_base: $8,313.19
    }
  assertion (res.gross_tax = $635.96)

#[test]
declaration scope Test_IsdMadridTariffAtFirstThreshold_Oracle_2026:
  output res content Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Test_IsdMadridTariffAtFirstThreshold_Oracle_2026:
  definition res equals
    output of Isd_madrid_tariff_and_coefficient.IsdMadridTariff with {
      -- taxable_base: $8,313.20
    }
  assertion (res.gross_tax = $635.96)

#[test]
declaration scope Test_IsdMadridTariffAboveFirstThreshold_Oracle_2026:
  output res content Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Test_IsdMadridTariffAboveFirstThreshold_Oracle_2026:
  definition res equals
    output of Isd_madrid_tariff_and_coefficient.IsdMadridTariff with {
      -- taxable_base: $8,313.21
    }
  assertion (res.gross_tax = $635.96)

## Coeficiente madrileño y reducción del exceso (art. 24)

#[test]
declaration scope Test_IsdMadridCoefficientZero_Oracle_2026:
  output res content Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Test_IsdMadridCoefficientZero_Oracle_2026:
  definition res equals
    output of Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient with {
      -- gross_tax: $1,000.00
      -- relationship_group: GroupI
      -- preexisting_wealth: $0.00
    }
  assertion (res.multiplier_coefficient = 1.0000)
  assertion (res.excess_reduction = $0.00)
  assertion (res.tax_liability = $1,000.00)

#[test]
declaration scope Test_IsdMadridCoefficientBelow403000_Oracle_2026:
  output res content Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Test_IsdMadridCoefficientBelow403000_Oracle_2026:
  definition res equals
    output of Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient with {
      -- gross_tax: $1,000.00
      -- relationship_group: GroupI
      -- preexisting_wealth: $402,999.99
    }
  assertion (res.multiplier_coefficient = 1.0000)
  assertion (res.tax_liability = $1,000.00)

#[test]
declaration scope Test_IsdMadridCoefficientAt403000_Oracle_2026:
  output res content Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Test_IsdMadridCoefficientAt403000_Oracle_2026:
  definition res equals
    output of Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient with {
      -- gross_tax: $1,000.00
      -- relationship_group: GroupI
      -- preexisting_wealth: $403,000.00
    }
  assertion (res.multiplier_coefficient = 1.0000)
  assertion (res.tax_liability = $1,000.00)

#[test]
declaration scope Test_IsdMadridCoefficientAbove403000_Oracle_2026:
  output res content Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Test_IsdMadridCoefficientAbove403000_Oracle_2026:
  definition res equals
    output of Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient with {
      -- gross_tax: $1,000.00
      -- relationship_group: GroupI
      -- preexisting_wealth: $403,000.01
    }
  assertion (res.multiplier_coefficient = 1.0500)
  assertion (res.excess_reduction = $49.99)
  assertion (res.tax_liability = $1,000.01)

## Bonificación de donaciones (art. 25.2)

#[test]
declaration scope Test_IsdMadridBonificationZeroBase_Oracle_2026:
  output res content Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope Test_IsdMadridBonificationZeroBase_Oracle_2026:
  definition res equals
    output of Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification with {
      -- taxable_base: $0.00
      -- tax_liability_before_bonification: $100.00
      -- relationship_group: GroupI
      -- transaction_in_cash_or_article_12_assets: false
      -- source_of_funds_justified_and_manifested_in_deed: false
      -- formalization_in_public_deed_required: false
      -- donation_formalized_in_public_deed: false
      -- public_deed_formalized_after_voluntary_period: false
      -- proportion_of_assets_declared_in_self_assessment: 1.0000
    }
  assertion (res.bonification_rate = 1.0000)
  assertion (res.bonification_amount = $100.00)

#[test]
declaration scope Test_IsdMadridBonificationZeroFloor_Oracle_2026:
  output res content Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope Test_IsdMadridBonificationZeroFloor_Oracle_2026:
  definition res equals
    output of Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification with {
      -- taxable_base: $1,000.01
      -- tax_liability_before_bonification: $0.00
      -- relationship_group: GroupI
      -- transaction_in_cash_or_article_12_assets: false
      -- source_of_funds_justified_and_manifested_in_deed: false
      -- formalization_in_public_deed_required: false
      -- donation_formalized_in_public_deed: false
      -- public_deed_formalized_after_voluntary_period: false
      -- proportion_of_assets_declared_in_self_assessment: 1.0000
    }
  assertion (res.bonification_rate = 0.99)
  assertion (res.bonification_amount = $0.00)

#[test]
declaration scope Test_IsdMadridBonificationAt1000_Oracle_2026:
  output res content Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope Test_IsdMadridBonificationAt1000_Oracle_2026:
  definition res equals
    output of Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification with {
      -- taxable_base: $1,000.00
      -- tax_liability_before_bonification: $100.00
      -- relationship_group: GroupIII
      -- transaction_in_cash_or_article_12_assets: false
      -- source_of_funds_justified_and_manifested_in_deed: false
      -- formalization_in_public_deed_required: false
      -- donation_formalized_in_public_deed: false
      -- public_deed_formalized_after_voluntary_period: false
      -- proportion_of_assets_declared_in_self_assessment: 1.0000
    }
  assertion (res.bonification_rate = 1.0000)
  assertion (res.bonification_amount = $100.00)
  assertion (res.self_assessment_exempt = true)

#[test]
declaration scope Test_IsdMadridBonificationBelow1000_Oracle_2026:
  output res content Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope Test_IsdMadridBonificationBelow1000_Oracle_2026:
  definition res equals
    output of Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification with {
      -- taxable_base: $999.99
      -- tax_liability_before_bonification: $100.00
      -- relationship_group: GroupIII
      -- transaction_in_cash_or_article_12_assets: false
      -- source_of_funds_justified_and_manifested_in_deed: false
      -- formalization_in_public_deed_required: false
      -- donation_formalized_in_public_deed: false
      -- public_deed_formalized_after_voluntary_period: false
      -- proportion_of_assets_declared_in_self_assessment: 1.0000
    }
  assertion (res.bonification_rate = 1.0000)
  assertion (res.bonification_amount = $100.00)
  assertion (res.self_assessment_exempt = true)

#[test]
declaration scope Test_IsdMadridBonificationAbove1000GroupI_Oracle_2026:
  output res content Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope Test_IsdMadridBonificationAbove1000GroupI_Oracle_2026:
  definition res equals
    output of Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification with {
      -- taxable_base: $1,000.01
      -- tax_liability_before_bonification: $100.00
      -- relationship_group: GroupI
      -- transaction_in_cash_or_article_12_assets: false
      -- source_of_funds_justified_and_manifested_in_deed: false
      -- formalization_in_public_deed_required: false
      -- donation_formalized_in_public_deed: false
      -- public_deed_formalized_after_voluntary_period: false
      -- proportion_of_assets_declared_in_self_assessment: 1.0000
    }
  assertion (res.bonification_rate = 0.99)
  assertion (res.bonification_amount = $99.00)

#[test]
declaration scope Test_IsdMadridBonificationAbove1000GroupIII_Oracle_2026:
  output res content Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification

scope Test_IsdMadridBonificationAbove1000GroupIII_Oracle_2026:
  definition res equals
    output of Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification with {
      -- taxable_base: $1,000.01
      -- tax_liability_before_bonification: $100.00
      -- relationship_group: GroupIII
      -- transaction_in_cash_or_article_12_assets: false
      -- source_of_funds_justified_and_manifested_in_deed: false
      -- formalization_in_public_deed_required: false
      -- donation_formalized_in_public_deed: false
      -- public_deed_formalized_after_voluntary_period: false
      -- proportion_of_assets_declared_in_self_assessment: 1.0000
    }
  assertion (res.bonification_rate = 0.50)
  assertion (res.bonification_amount = $50.00)

```

