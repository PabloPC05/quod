> Using Isd_madrid_inter_vivos_business_reductions
> Using Isd_state_tariff_and_tax

# Tests (Coder) — W5-ISD-MD-03

```catala
#[test]
declaration scope BusinessReduction99Percent:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope BusinessReduction99Percent:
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
declaration scope BusinessReductionNoOption:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope BusinessReductionNoOption:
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
declaration scope BusinessReductionDisabilityRequiresLetterA:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope BusinessReductionDisabilityRequiresLetterA:
  definition result.business_net_value equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_fourth_degree_collateral_by_consanguinity_or_affinity equals false
  definition result.donor_exercised_activity_habitually_personally_and_directly equals true
  definition result.donor_activity_income_exceeds_half_of_labour_and_economic_income equals true
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.requirements_met_by_person_in_letter_a equals false
  definition result.donee_keeps_assets_and_affectation_five_years equals true
  definition result.donee_has_labour_contract_with_ten_years_seniority equals false
  definition result.donee_exercised_director_functions_four_years equals false
  definition result.taxpayer_opted_for_regional_reduction equals true
  assertion result.business_reduction_applies = false
  assertion result.business_reduction = $0.00
```

```catala
#[test]
declaration scope ShareholdingReductionPreservesNegativeNetValue:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosShareholdingReduction

scope ShareholdingReductionPreservesNegativeNetValue:
  definition result.shares_value_affected_to_business_activity equals -$1.00
  definition result.relationship_group equals GroupI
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
  assertion result.shareholding_reduction = -$0.99
```

```catala
#[test]
declaration scope Shareholding99Percent:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosShareholdingReduction

scope Shareholding99Percent:
  definition result.shares_value_affected_to_business_activity equals $1,000.00
  definition result.relationship_group equals GroupIII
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
  assertion result.shareholding_reduction = $990.00
```

```catala
#[test]
declaration scope BusinessReductionOneCent:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope BusinessReductionOneCent:
  definition result.business_net_value equals $0.01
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
  assertion result.business_reduction >= $0.00
```

```catala
#[test]
declaration scope BusinessReductionNegativeAmount:
  output result scope Isd_madrid_inter_vivos_business_reductions.IsdMadridInterVivosBusinessReduction

scope BusinessReductionNegativeAmount:
  definition result.business_net_value equals -$1.00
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
  assertion result.business_reduction = -$0.99
```
