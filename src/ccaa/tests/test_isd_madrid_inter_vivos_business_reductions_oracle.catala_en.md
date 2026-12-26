> Using Isd_madrid_inter_vivos_business_reductions
> Using Isd_state_tariff_and_tax

# Tests (Oracle) — W5-ISD-MD-03 Reducciones madrileñas inter vivos de empresa y participaciones del art. 22

```catala
#[test]
declaration scope Test_IsdMadridInterVivosBusinessReduction_001_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction
scope Test_IsdMadridInterVivosBusinessReduction_001_Oracle:
  # Grupo I y requisitos de actividad, mantenimiento y opción satisfechos: 99 % de 100.000.
  definition result.business_net_value equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donor_exercised_activity_habitually_personally_and_directly equals true
  definition result.donor_activity_income_exceeds_half_of_labour_and_economic_income equals true
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.requirements_met_by_person_in_letter_a equals false
  definition result.donee_keeps_assets_and_affectation_five_years equals true
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.business_reduction_applies = true
  assertion result.business_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosBusinessReduction_002_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction
scope Test_IsdMadridInterVivosBusinessReduction_002_Oracle:
  # Grupo IV no colateral de cuarto grado: cumple además contrato de diez años y dirección durante cuatro.
  definition result.business_net_value equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donor_exercised_activity_habitually_personally_and_directly equals true
  definition result.donor_activity_income_exceeds_half_of_labour_and_economic_income equals true
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.requirements_met_by_person_in_letter_a equals false
  definition result.donee_keeps_assets_and_affectation_five_years equals true
  definition result.donee_has_labour_contract_with_ten_years_seniority equals true
  definition result.donee_exercised_director_functions_four_years equals true
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.business_reduction_applies = true
  assertion result.business_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosBusinessReduction_003_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction
scope Test_IsdMadridInterVivosBusinessReduction_003_Oracle:
  # Colateral de cuarto grado admitido por parentesco, aunque esté en grupo IV.
  definition result.business_net_value equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals true
  definition result.donor_exercised_activity_habitually_personally_and_directly equals true
  definition result.donor_activity_income_exceeds_half_of_labour_and_economic_income equals true
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.requirements_met_by_person_in_letter_a equals false
  definition result.donee_keeps_assets_and_affectation_five_years equals true
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.business_reduction_applies = true
  assertion result.business_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosBusinessReduction_004_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction
scope Test_IsdMadridInterVivosBusinessReduction_004_Oracle:
  # Sin opción por la reducción madrileña no se aplica esta alternativa.
  definition result.business_net_value equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donor_exercised_activity_habitually_personally_and_directly equals true
  definition result.donor_activity_income_exceeds_half_of_labour_and_economic_income equals true
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.requirements_met_by_person_in_letter_a equals false
  definition result.donee_keeps_assets_and_affectation_five_years equals true
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.taxpayer_opted_for_regional_reduction equals false
  assertion result.business_reduction_applies = false
  assertion result.business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosBusinessReduction_005_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction
scope Test_IsdMadridInterVivosBusinessReduction_005_Oracle:
  # No se cumple el mantenimiento durante cinco años.
  definition result.business_net_value equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donor_exercised_activity_habitually_personally_and_directly equals true
  definition result.donor_activity_income_exceeds_half_of_labour_and_economic_income equals true
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.requirements_met_by_person_in_letter_a equals false
  definition result.donee_keeps_assets_and_affectation_five_years equals false
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.business_reduction_applies = false
  assertion result.business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosBusinessReduction_006_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction
scope Test_IsdMadridInterVivosBusinessReduction_006_Oracle:
  # Con incapacidad absoluta, los requisitos de actividad pueden cumplirlos personas de la letra a).
  definition result.business_net_value equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donor_exercised_activity_habitually_personally_and_directly equals false
  definition result.donor_activity_income_exceeds_half_of_labour_and_economic_income equals true
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.requirements_met_by_person_in_letter_a equals true
  definition result.donee_keeps_assets_and_affectation_five_years equals true
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.business_reduction_applies = true
  assertion result.business_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosShareholdingReduction_007_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosShareholdingReduction
scope Test_IsdMadridInterVivosShareholdingReduction_007_Oracle:
  # El 99 % de 1.234,56 es 1.222,2144, redondeado una vez a 1.222,21.
  definition result.shares_value_affected_to_business_activity equals $1,234.56
  definition result.relationship_group equals GroupII
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.donor_participation_at_least_five_percent_or_twenty_percent_with_family_group equals true
  definition result.donor_or_family_member_exercises_director_functions_with_majority_income equals true
  definition result.entity_main_activity_is_not_asset_management equals true
  definition result.donee_keeps_shares_five_years_and_entity_keeps_economic_activity equals true
  definition result.no_disposals_reducing_acquired_value_substantially equals true
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.shareholding_reduction_applies = true
  assertion result.shareholding_reduction = $1,222.21
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosShareholdingReduction_008_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosShareholdingReduction
scope Test_IsdMadridInterVivosShareholdingReduction_008_Oracle:
  # Falta el mínimo de participación individual o familiar.
  definition result.shares_value_affected_to_business_activity equals $1,234.56
  definition result.relationship_group equals GroupII
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.donor_participation_at_least_five_percent_or_twenty_percent_with_family_group equals false
  definition result.donor_or_family_member_exercises_director_functions_with_majority_income equals true
  definition result.entity_main_activity_is_not_asset_management equals true
  definition result.donee_keeps_shares_five_years_and_entity_keeps_economic_activity equals true
  definition result.no_disposals_reducing_acquired_value_substantially equals true
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.shareholding_reduction_applies = false
  assertion result.shareholding_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosShareholdingReduction_009_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosShareholdingReduction
scope Test_IsdMadridInterVivosShareholdingReduction_009_Oracle:
  # La entidad tiene como actividad principal gestión patrimonial.
  definition result.shares_value_affected_to_business_activity equals $1,234.56
  definition result.relationship_group equals GroupII
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.donor_participation_at_least_five_percent_or_twenty_percent_with_family_group equals true
  definition result.donor_or_family_member_exercises_director_functions_with_majority_income equals true
  definition result.entity_main_activity_is_not_asset_management equals false
  definition result.donee_keeps_shares_five_years_and_entity_keeps_economic_activity equals true
  definition result.no_disposals_reducing_acquired_value_substantially equals true
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.shareholding_reduction_applies = false
  assertion result.shareholding_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosShareholdingReduction_010_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosShareholdingReduction
scope Test_IsdMadridInterVivosShareholdingReduction_010_Oracle:
  # El colateral de cuarto grado está incluido expresamente.
  definition result.shares_value_affected_to_business_activity equals $1,234.56
  definition result.relationship_group equals GroupIV
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals true
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.donor_participation_at_least_five_percent_or_twenty_percent_with_family_group equals true
  definition result.donor_or_family_member_exercises_director_functions_with_majority_income equals true
  definition result.entity_main_activity_is_not_asset_management equals true
  definition result.donee_keeps_shares_five_years_and_entity_keeps_economic_activity equals true
  definition result.no_disposals_reducing_acquired_value_substantially equals true
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.shareholding_reduction_applies = true
  assertion result.shareholding_reduction = $1,222.21
```

```catala
#[test]
declaration scope Test_IsdMadridBusinessReduction_Negative_Oracle:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction
scope Test_IsdMadridBusinessReduction_Negative_Oracle:
  # 99 % de una entrada monetaria literal negativa es -99,00; este scope no fija un suelo legal en cero.
  definition result.business_net_value equals -$100.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donor_exercised_activity_habitually_personally_and_directly equals true
  definition result.donor_activity_income_exceeds_half_of_labour_and_economic_income equals true
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.requirements_met_by_person_in_letter_a equals false
  definition result.donee_keeps_assets_and_affectation_five_years equals true
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.business_reduction = -$99.00
```
