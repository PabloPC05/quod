> Using Isd_cantabria_inheritance_reductions
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CB-02 · Pruebas del Coder

```catala
#[test]
declaration scope CB2_BaseNegative0_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_BaseNegative0_01:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals -$0.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Base0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Base0:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $0.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Base0_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Base0_01:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $0.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $10.01
```

```catala
#[test]
declaration scope CB2_Age0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Age0:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $155,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $845,000.00
  assertion result.theoretical_taxable_base = $845,010.00
```

```catala
#[test]
declaration scope CB2_Age20:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Age20:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $945,000.00
  assertion result.theoretical_taxable_base = $945,010.00
```

```catala
#[test]
declaration scope CB2_Age21:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Age21:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $950,000.00
  assertion result.theoretical_taxable_base = $950,010.00
```

```catala
#[test]
declaration scope CB2_Age22:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Age22:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 22
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $950,000.00
  assertion result.theoretical_taxable_base = $950,010.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_CB2_GroupIAge:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Reject_CB2_GroupIAge:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $0.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_CB2_WrongYear:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Reject_CB2_WrongYear:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2025-12-31|
  definition result.taxable_base equals $0.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
```

```catala
#[test]
declaration scope CB2_Limit5000At0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit5000At0:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $50,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit5000At4999_99:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit5000At4999_99:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $54,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $4,999.99
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit5000At5000:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit5000At5000:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $55,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $5,000.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit5000At5000_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit5000At5000_01:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $55,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $5,000.01
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $10.01
```

```catala
#[test]
declaration scope CB2_Limit8000At0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit8000At0:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $0.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit8000At7999_99:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit8000At7999_99:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $7,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit8000At8000:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit8000At8000:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $8,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit8000At8000_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit8000At8000_01:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $8,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $10.01
```

```catala
#[test]
declaration scope CB2_Limit25000At0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit25000At0:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $0.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit25000At24999_99:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit25000At24999_99:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $24,999.99
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit25000At25000:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit25000At25000:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $25,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit25000At25000_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit25000At25000_01:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $25,000.01
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $10.01
```

```catala
#[test]
declaration scope CB2_Limit50000At0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit50000At0:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $0.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $50,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit50000At49999_99:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit50000At49999_99:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $49,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $50,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit50000At50000:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit50000At50000:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $50,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $50,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit50000At50000_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit50000At50000_01:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $50,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $50,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $10.01
```

```catala
#[test]
declaration scope CB2_Limit125000At0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit125000At0:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $950,000.00
  assertion result.theoretical_taxable_base = $950,010.00
```

```catala
#[test]
declaration scope CB2_Limit125000At124999_99:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit125000At124999_99:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $124,999.99
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $118,749.99
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $831,250.01
  assertion result.theoretical_taxable_base = $831,260.01
```

```catala
#[test]
declaration scope CB2_Limit125000At125000:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit125000At125000:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $125,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $118,750.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $831,250.00
  assertion result.theoretical_taxable_base = $831,260.00
```

```catala
#[test]
declaration scope CB2_Limit125000At125000_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit125000At125000_01:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $125,000.01
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $118,750.01
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $831,249.99
  assertion result.theoretical_taxable_base = $831,259.99
```

```catala
#[test]
declaration scope CB2_Limit200000At0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit200000At0:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $0.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $200,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit200000At199999_99:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit200000At199999_99:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $199,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $200,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit200000At200000:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit200000At200000:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $200,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $200,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $10.00
```

```catala
#[test]
declaration scope CB2_Limit200000At200000_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Limit200000At200000_01:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $200,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $200,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $10.01
```

```catala
#[test]
declaration scope CB2_Insurance0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Insurance0:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $100.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $100.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $949,900.00
  assertion result.theoretical_taxable_base = $949,910.00
```

```catala
#[test]
declaration scope CB2_Insurance49999_99:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Insurance49999_99:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $49,999.99
  definition result.exceptional_life_insurance equals $100.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $50,099.99
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $899,900.01
  assertion result.theoretical_taxable_base = $899,910.01
```

```catala
#[test]
declaration scope CB2_Insurance50000:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Insurance50000:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $50,000.00
  definition result.exceptional_life_insurance equals $100.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $50,100.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $899,900.00
  assertion result.theoretical_taxable_base = $899,910.00
```

```catala
#[test]
declaration scope CB2_Insurance50000_01:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Insurance50000_01:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $50,000.01
  definition result.exceptional_life_insurance equals $100.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $50,100.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $899,900.00
  assertion result.theoretical_taxable_base = $899,910.00
```

```catala
#[test]
declaration scope CB2_Transition:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Transition:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $100,000.00
  definition result.exceptional_life_insurance equals $100.00
  definition result.transitional_insurance_relief_applies equals true
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $100.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $949,900.00
  assertion result.theoretical_taxable_base = $949,910.00
```

```catala
#[test]
declaration scope CB2_Exceptional:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Exceptional:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $100,000.00
  definition result.exceptional_life_insurance equals $60,000.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $60,000.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $940,000.00
  assertion result.theoretical_taxable_base = $940,010.00
```

```catala
#[test]
declaration scope CB2_Change20260430:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Change20260430:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-04-30|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $992,000.00
  assertion result.theoretical_taxable_base = $992,010.00
```

```catala
#[test]
declaration scope CB2_Change20260501:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Change20260501:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $991,905.00
  assertion result.theoretical_taxable_base = $991,915.00
```

```catala
#[test]
declaration scope CB2_Change20260502:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Change20260502:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-02|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $991,905.00
  assertion result.theoretical_taxable_base = $991,915.00
```

```catala
#[test]
declaration scope CB2_CollateralAge0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_CollateralAge0:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $992,000.00
  assertion result.theoretical_taxable_base = $992,010.00
```

```catala
#[test]
declaration scope CB2_CollateralAge64:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_CollateralAge64:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 64
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $992,000.00
  assertion result.theoretical_taxable_base = $992,010.00
```

```catala
#[test]
declaration scope CB2_CollateralAge65:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_CollateralAge65:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $992,000.00
  assertion result.theoretical_taxable_base = $992,010.00
```

```catala
#[test]
declaration scope CB2_CollateralAge66:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_CollateralAge66:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $991,905.00
  assertion result.theoretical_taxable_base = $991,915.00
```

```catala
#[test]
declaration scope CB2_Years0:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Years0:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $992,000.00
  assertion result.theoretical_taxable_base = $992,010.00
```

```catala
#[test]
declaration scope CB2_Years1:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Years1:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 1
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $992,000.00
  assertion result.theoretical_taxable_base = $992,010.00
```

```catala
#[test]
declaration scope CB2_Years2:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Years2:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $991,905.00
  assertion result.theoretical_taxable_base = $991,915.00
```

```catala
#[test]
declaration scope CB2_Years3:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Years3:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 3
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $991,905.00
  assertion result.theoretical_taxable_base = $991,915.00
```

```catala
#[test]
declaration scope CB2_BeforeReform:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_BeforeReform:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-04-30|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $991,905.00
  assertion result.theoretical_taxable_base = $991,915.00
```

```catala
#[test]
declaration scope CB2_Assimilated:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Assimilated:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $949,905.00
  assertion result.theoretical_taxable_base = $949,915.00
```

```catala
#[test]
declaration scope CB2_HomeExcluded:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_HomeExcluded:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00
  assertion result.theoretical_taxable_base = $1,000,010.00
```

```catala
#[test]
declaration scope CB2_HomeCap:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_HomeCap:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $200,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $125,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $825,000.00
  assertion result.theoretical_taxable_base = $825,010.00
```

```catala
#[test]
declaration scope CB2_CapCrossing131578_94:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_CapCrossing131578_94:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $131,578.94
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $124,999.99
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $825,000.01
  assertion result.theoretical_taxable_base = $825,010.01
```

```catala
#[test]
declaration scope CB2_CapCrossing131578_95:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_CapCrossing131578_95:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $131,578.95
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $125,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $825,000.00
  assertion result.theoretical_taxable_base = $825,010.00
```

```catala
#[test]
declaration scope CB2_CapCrossing131578_96:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_CapCrossing131578_96:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $131,578.96
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $125,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $825,000.00
  assertion result.theoretical_taxable_base = $825,010.00
```

```catala
#[test]
declaration scope CB2_Family:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Family:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $100.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $100.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $99.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $95.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $949,806.00
  assertion result.theoretical_taxable_base = $949,816.00
```

```catala
#[test]
declaration scope CB2_FourthDegree:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_FourthDegree:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $100.00
  definition result.no_group_one_or_two_acquirers equals true
  definition result.relative_through_fourth_degree equals true
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $100.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $99.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $999,901.00
  assertion result.theoretical_taxable_base = $999,911.00
```

```catala
#[test]
declaration scope CB2_CloserRelative:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_CloserRelative:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $100.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals true
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $100.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00
  assertion result.theoretical_taxable_base = $1,000,010.00
```

```catala
#[test]
declaration scope CB2_NoFamily:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_NoFamily:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $100.00
  definition result.no_group_one_or_two_acquirers equals true
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $100.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $1,000,000.00
  assertion result.theoretical_taxable_base = $1,000,010.00
```

```catala
#[test]
declaration scope CB2_Retention:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Retention:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $100.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $100.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $950,000.00
  assertion result.theoretical_taxable_base = $950,010.00
```

```catala
#[test]
declaration scope CB2_Reversion:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_Reversion:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $50.00
  definition result.prior_tax_on_repeated_transfers equals $10.00
  definition result.qualifying_repeated_transfer equals true
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $50.00
  assertion result.repeated_transfer_reduction = $10.00
  assertion result.reduced_taxable_base = $949,940.00
  assertion result.theoretical_taxable_base = $949,950.00
```

```catala
#[test]
declaration scope CB2_SubrogationUnproven:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_SubrogationUnproven:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $10.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $950,000.00
  assertion result.theoretical_taxable_base = $950,010.00
```

```catala
#[test]
declaration scope CB2_ExactBalance:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_ExactBalance:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.26
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.05
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.26
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.05
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $949,999.70
  assertion result.theoretical_taxable_base = $950,009.70
```

```catala
#[test]
declaration scope CB2_HomeWithStorageAndTwoSpaces:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_HomeWithStorageAndTwoSpaces:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $120,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $114,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $836,000.00
  assertion result.theoretical_taxable_base = $836,010.00
```

```catala
#[test]
declaration scope CB2_HomeWithoutAnnexes:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_HomeWithoutAnnexes:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $10.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $855,000.00
  assertion result.theoretical_taxable_base = $855,010.00
```

```catala
#[test]
declaration scope CB2_OutsideFourYears:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope CB2_OutsideFourYears:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-12-31|
  definition result.taxable_base equals $1,000,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $950,000.00
  assertion result.theoretical_taxable_base = $950,000.00
```
