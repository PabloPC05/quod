> Using Isd_cantabria_inheritance_reductions
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W8-CB-02 · Oracle ciego · ISD 2026 · Cantabria · sucesiones · mejoras y reversiones

Fuentes fijadas en `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:601-639`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

Se comprueban por separado los ocho conceptos y el cierre. La exclusión de la estancia final en residencia se contrasta el 30 de abril y los días 1 y 2 de mayo.

Para el 30 de abril se aplica la versión anterior identificada por ADR 082 §1 (instantánea cb265807, línea 555). Los hechos de conservación incluyen la ausencia de minoración sustancial durante cinco años. La base anterior se recibe tras filtrar el plazo de cuatro años.

## Parentesco y discapacidad

Para el grupo I, a los 20 años falta uno para los 21 y la reducción es de 55.000 €. Al nacer faltan 21 y resulta 155.000 €.

```catala
#[test]
declaration scope Test_W8CB02_DescendantAge0_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_DescendantAge0_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $155,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $345,000.00
  assertion result.theoretical_taxable_base = $345,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_DescendantAge19_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_DescendantAge19_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 19
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $60,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $440,000.00
  assertion result.theoretical_taxable_base = $440,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_DescendantAge20_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_DescendantAge20_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $445,000.00
  assertion result.theoretical_taxable_base = $445,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_DescendantAge21_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_DescendantAge21_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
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
  assertion result.reduced_taxable_base = $450,000.00
  assertion result.theoretical_taxable_base = $450,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_DescendantAge22_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_DescendantAge22_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 22
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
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
  assertion result.reduced_taxable_base = $450,000.00
  assertion result.theoretical_taxable_base = $450,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_NoRelationshipBelow_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_NoRelationshipBelow_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals -$0.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_NoRelationshipAt_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_NoRelationshipAt_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $0.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_NoRelationshipAbove_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_NoRelationshipAbove_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $0.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CB02_SecondDegreeBelow_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_SecondDegreeBelow_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $24,999.99
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_SecondDegreeAt_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_SecondDegreeAt_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $25,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_SecondDegreeAbove_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_SecondDegreeAbove_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $25,000.01
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CB02_OtherThirdBelow_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_OtherThirdBelow_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $7,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_OtherThirdAt_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_OtherThirdAt_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $8,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_OtherThirdAbove_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_OtherThirdAbove_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $8,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CB02_AdultBelow_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_AdultBelow_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $49,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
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
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_AdultAt_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_AdultAt_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $50,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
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
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_AdultAbove_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_AdultAbove_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $50,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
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
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CB02_ChildBelow_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_ChildBelow_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $54,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_ChildAt_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_ChildAt_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $55,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_ChildAbove_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_ChildAbove_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $55,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CB02_Disability33Below_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Disability33Below_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $49,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $50,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_Disability33At_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Disability33At_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $50,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $50,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_Disability33Above_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Disability33Above_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $50,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $50,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CB02_Disability65Below_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Disability65Below_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $199,999.99
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $200,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_Disability65At_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Disability65At_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $200,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $200,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CB02_Disability65Above_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Disability65Above_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $200,000.01
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $200,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CB02_CumulativeDisability_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CumulativeDisability_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $200,000.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $250,000.00
  assertion result.theoretical_taxable_base = $250,000.00
```

## Seguro ordinario, seguro excepcional y DT 4

```catala
#[test]
declaration scope Test_W8CB02_InsuranceBelow_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_InsuranceBelow_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $49,999.99
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $49,999.99
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $400,000.01
  assertion result.theoretical_taxable_base = $400,000.01
```

```catala
#[test]
declaration scope Test_W8CB02_InsuranceAt_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_InsuranceAt_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $50,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $50,000.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $400,000.00
  assertion result.theoretical_taxable_base = $400,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_InsuranceAbove_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_InsuranceAbove_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $50,000.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $50,000.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $400,000.00
  assertion result.theoretical_taxable_base = $400,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_ExceptionalOutsideLimit_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_ExceptionalOutsideLimit_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $70,000.00
  definition result.exceptional_life_insurance equals $60,000.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $110,000.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $340,000.00
  assertion result.theoretical_taxable_base = $340,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_OrdinaryThird_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_OrdinaryThird_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $50,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $492,000.00
  assertion result.theoretical_taxable_base = $492,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_Transitional_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Transitional_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $30,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals true
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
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
  assertion result.reduced_taxable_base = $450,000.00
  assertion result.theoretical_taxable_base = $450,000.00
```

## Empresa, usufructo y patrimonio histórico

```catala
#[test]
declaration scope Test_W8CB02_UsufructAndHeritage_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_UsufructAndHeritage_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $20,000.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $19,000.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $421,100.00
  assertion result.theoretical_taxable_base = $421,100.00
```

```catala
#[test]
declaration scope Test_W8CB02_FailedBusinessRetention_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_FailedBusinessRetention_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals false
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $20,000.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $19,000.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $431,000.00
  assertion result.theoretical_taxable_base = $431,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_SubstantialHeritageLoss_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_SubstantialHeritageLoss_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $20,000.00
  definition result.heritage_retention_met equals false
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $440,100.00
  assertion result.theoretical_taxable_base = $440,100.00
```

```catala
#[test]
declaration scope Test_W8CB02_FourthDegreeAlone_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_FourthDegreeAlone_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.no_group_one_or_two_acquirers equals true
  definition result.relative_through_fourth_degree equals true
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $20,000.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $490,100.00
  assertion result.theoretical_taxable_base = $490,100.00
```

```catala
#[test]
declaration scope Test_W8CB02_CloserAcquirers_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CloserAcquirers_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals true
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $20,000.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $8,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $492,000.00
  assertion result.theoretical_taxable_base = $492,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_Unrelated_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Unrelated_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.no_group_one_or_two_acquirers equals true
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $20,000.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```

## Vivienda y convivencia

Los anexos se reciben dentro del valor elegible. El supuesto de 125.000 € suma vivienda de 100.000, un trastero de 5.000 y dos plazas de 10.000 cada una. El límite de 125.000 recae en la reducción. Se alcanza al superar 125.000 / 0,95.

```catala
#[test]
declaration scope Test_W8CB02_HomeHouseOnly_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeHouseOnly_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $355,000.00
  assertion result.theoretical_taxable_base = $355,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_HomeStorage_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeStorage_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $105,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $99,750.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $350,250.00
  assertion result.theoretical_taxable_base = $350,250.00
```

```catala
#[test]
declaration scope Test_W8CB02_HomeOneSpace_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeOneSpace_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $115,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $109,250.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $340,750.00
  assertion result.theoretical_taxable_base = $340,750.00
```

```catala
#[test]
declaration scope Test_W8CB02_HomeBelow_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeBelow_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $124,999.99
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $118,749.99
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $331,250.01
  assertion result.theoretical_taxable_base = $331,250.01
```

```catala
#[test]
declaration scope Test_W8CB02_HomeBothSpaces_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeBothSpaces_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $125,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $118,750.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $331,250.00
  assertion result.theoretical_taxable_base = $331,250.00
```

```catala
#[test]
declaration scope Test_W8CB02_HomeAbove_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeAbove_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $125,000.01
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $118,750.01
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $331,249.99
  assertion result.theoretical_taxable_base = $331,249.99
```

```catala
#[test]
declaration scope Test_W8CB02_HomeBeforeCap_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeBeforeCap_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $131,578.94
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $124,999.99
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $325,000.01
  assertion result.theoretical_taxable_base = $325,000.01
```

```catala
#[test]
declaration scope Test_W8CB02_HomeAtCap_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeAtCap_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $131,578.95
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $125,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $325,000.00
  assertion result.theoretical_taxable_base = $325,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_HomeOverCap_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeOverCap_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $131,578.96
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $125,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $325,000.00
  assertion result.theoretical_taxable_base = $325,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_HomeLost_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeLost_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $125,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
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
  assertion result.reduced_taxable_base = $450,000.00
  assertion result.theoretical_taxable_base = $450,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_HomeFourth_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_HomeFourth_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $125,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $500,000.00
  assertion result.theoretical_taxable_base = $500,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralAge64_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralAge64_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 64
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $475,000.00
  assertion result.theoretical_taxable_base = $475,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralAge65_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralAge65_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $475,000.00
  assertion result.theoretical_taxable_base = $475,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralAge66_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralAge66_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $380,000.00
  assertion result.theoretical_taxable_base = $380,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralYears0_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralYears0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $475,000.00
  assertion result.theoretical_taxable_base = $475,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralYears1_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralYears1_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 1
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $475,000.00
  assertion result.theoretical_taxable_base = $475,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralYears2_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralYears2_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $380,000.00
  assertion result.theoretical_taxable_base = $380,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralYears3_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralYears3_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 3
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $380,000.00
  assertion result.theoretical_taxable_base = $380,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralApril_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralApril_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-04-30|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $475,000.00
  assertion result.theoretical_taxable_base = $475,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralMay_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralMay_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $380,000.00
  assertion result.theoretical_taxable_base = $380,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralMaySecond_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralMaySecond_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-02|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $380,000.00
  assertion result.theoretical_taxable_base = $380,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_CollateralAprilFull_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_CollateralAprilFull_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-04-30|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals true
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $100,000.00
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 2
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $380,000.00
  assertion result.theoretical_taxable_base = $380,000.00
```

## Reversión y transmisiones sucesivas

La subrogación probada a los diez años permite deducir el impuesto previo. Se ensayan los vecinos del módulo anual de 5.000 € con el tributo anterior junto a la reducción de 55.000 € del descendiente de 20 años.

```catala
#[test]
declaration scope Test_W8CB02_SubrogationBelow_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_SubrogationBelow_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $4,999.99
  definition result.qualifying_repeated_transfer equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $4,999.99
  assertion result.reduced_taxable_base = $440,000.01
  assertion result.theoretical_taxable_base = $440,000.01
```

```catala
#[test]
declaration scope Test_W8CB02_SubrogationExact_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_SubrogationExact_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $5,000.00
  definition result.qualifying_repeated_transfer equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $5,000.00
  assertion result.reduced_taxable_base = $440,000.00
  assertion result.theoretical_taxable_base = $440,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_SubrogationAbove_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_SubrogationAbove_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $5,000.01
  definition result.qualifying_repeated_transfer equals true
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $55,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $5,000.01
  assertion result.reduced_taxable_base = $439,999.99
  assertion result.theoretical_taxable_base = $439,999.99
```

```catala
#[test]
declaration scope Test_W8CB02_UnprovenOrLate_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_UnprovenOrLate_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $5,000.00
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
  assertion result.reduced_taxable_base = $450,000.00
  assertion result.theoretical_taxable_base = $450,000.00
```

```catala
#[test]
declaration scope Test_W8CB02_Reversion_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Reversion_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $500,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $10,000.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $10,000.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $490,000.00
  assertion result.theoretical_taxable_base = $490,000.00
```

Los ocho conceptos suman 221.400 € y la base previa es de 20.000 €.

```catala
#[test]
declaration scope Test_W8CB02_Combined_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_Combined_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $475,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $30,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $10,000.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $50,000.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $20,000.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $10,000.00
  definition result.prior_tax_on_repeated_transfers equals $5,000.00
  definition result.qualifying_repeated_transfer equals true
  definition result.accumulated_previous_taxable_bases equals $20,000.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $50,000.00
  assertion result.life_insurance_reduction = $30,000.00
  assertion result.family_business_reduction = $9,900.00
  assertion result.habitual_home_reduction = $47,500.00
  assertion result.historical_heritage_reduction = $19,000.00
  assertion result.reversion_reduction = $10,000.00
  assertion result.repeated_transfer_reduction = $5,000.00
  assertion result.reduced_taxable_base = $253,600.00
  assertion result.theoretical_taxable_base = $273,600.00
```

```catala
#[test]
declaration scope Test_W8CB02_PriorAfterFloor_Oracle:
  output result scope Isd_cantabria_inheritance_reductions.IsdCantabriaInheritanceReductions

scope Test_W8CB02_PriorAfterFloor_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.accrual_date equals |2026-05-01|
  definition result.taxable_base equals $10,000.00
  definition result.second_degree_blood_collateral equals false
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.exempt_business_value equals $0.00
  definition result.no_group_one_or_two_acquirers equals false
  definition result.relative_through_fourth_degree equals false
  definition result.business_retention_met equals true
  definition result.habitual_home_value equals $0.00
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.cohabitation_years_excluding_care_home equals 0
  definition result.historical_heritage_value equals $0.00
  definition result.heritage_retention_met equals true
  definition result.protected_assets_reversion equals $0.00
  definition result.prior_tax_on_repeated_transfers equals $0.00
  definition result.qualifying_repeated_transfer equals false
  definition result.accumulated_previous_taxable_bases equals $5,000.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.historical_heritage_reduction = $0.00
  assertion result.reversion_reduction = $0.00
  assertion result.repeated_transfer_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $5,000.00
```
