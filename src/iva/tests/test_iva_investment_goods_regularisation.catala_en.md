> Using Iva_investment_goods_regularisation

# Tests (Coder) — W4-IVA-11

Fronteras de 10 puntos (9, 10 y 11), 5 y 10 años y umbral histórico de 500.000 pesetas; incluyen 2024-02-29 y entrada -$0.01.

```catala
#[test]
declaration scope Test_RegularisationFiveYears:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationYears
scope Test_RegularisationFiveYears:
  definition result.is_land_or_building equals false
  definition result.acquisition_year equals 2020
  definition result.effective_use_or_entry_into_service_year equals Absent
  assertion result.regularisation_years = 5
  assertion result.regularisation_first_year = 2020
  assertion result.regularisation_last_year = 2024

#[test]
declaration scope Test_RegularisationTenYears:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationYears
scope Test_RegularisationTenYears:
  definition result.is_land_or_building equals true
  definition result.acquisition_year equals 2020
  definition result.effective_use_or_entry_into_service_year equals Present content 2021
  assertion result.regularisation_years = 10
  assertion result.regularisation_first_year = 2021
  assertion result.regularisation_last_year = 2030

#[test]
declaration scope Test_TenPointThreshold:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TenPointThreshold:
  definition result.definitive_deduction_percentage equals 60
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_InvestmentGoodConcept:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodConcept
scope Test_InvestmentGoodConcept:
  definition result.asset_is_corporeal_movable_semoviente_or_immovable equals true
  definition result.normally_used_more_than_one_year_as_working_means equals true
  definition result.non_investment_good_class equals Absent
  definition result.other_good_value_below_the_applicable_threshold equals false
  assertion result.is_investment_good = true

#[test]
declaration scope Test_RegularisationAmount:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationAmount
scope Test_RegularisationAmount:
  definition result.investment_goods_quotas_amount equals $1,000.00
  definition result.definitive_deduction_percentage equals 60
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.is_land_or_building equals false
  definition result.quotas_supported_after_acquisition_or_entry_into_service equals false
  assertion result.regularisation_amount = $20.00
  assertion result.regularisation_amount_is_complementary_income = false
  assertion result.regularisation_period_of_liquidation = LastPeriodOfTheNaturalYear

#[test]
declaration scope Test_RegularisationExclusion:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationExclusion
scope Test_RegularisationExclusion:
  definition result.operation_under_article_7_one equals true
  definition result.definitive_loss_or_unusability_duly_justified equals false
  assertion result.regularisation_required = false
```


```catala
#[test]
declaration scope Test_TriggerZeroPoints:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TriggerZeroPoints:
  definition result.definitive_deduction_percentage equals 50
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_TriggerNinePoints:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TriggerNinePoints:
  definition result.definitive_deduction_percentage equals 59
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_TriggerExactlyTenPoints:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TriggerExactlyTenPoints:
  definition result.definitive_deduction_percentage equals 60
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_TriggerElevenPoints:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TriggerElevenPoints:
  definition result.definitive_deduction_percentage equals 61
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = true
  assertion result.regularisation_applies = true

#[test]
declaration scope Test_YearsOrdinaryFiveYears:
  output leap_day_boundary_marker content date
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationYears
scope Test_YearsOrdinaryFiveYears:
  definition leap_day_boundary_marker equals Date.of_year_month_day of (2024, 2, 29)
  definition result.is_land_or_building equals false
  definition result.acquisition_year equals 2024
  definition result.effective_use_or_entry_into_service_year equals Absent
  assertion result.regularisation_years = 5
  assertion result.regularisation_first_year = 2024
  assertion result.regularisation_last_year = 2028

  assertion leap_day_boundary_marker = Date.of_year_month_day of (2024, 2, 29)
#[test]
declaration scope Test_YearsLandTenYears:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationYears
scope Test_YearsLandTenYears:
  definition result.is_land_or_building equals true
  definition result.acquisition_year equals 2024
  definition result.effective_use_or_entry_into_service_year equals Absent
  assertion result.regularisation_years = 10
  assertion result.regularisation_first_year = 2024
  assertion result.regularisation_last_year = 2033

#[test]
declaration scope Test_ConceptBelowLegacyThreshold:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodConcept
scope Test_ConceptBelowLegacyThreshold:
  definition result.asset_is_corporeal_movable_semoviente_or_immovable equals true
  definition result.normally_used_more_than_one_year_as_working_means equals true
  definition result.non_investment_good_class equals Absent
  definition result.other_good_value_below_the_applicable_threshold equals true
  assertion result.is_investment_good = false

#[test]
declaration scope Test_ConceptAtOrAboveLegacyThreshold:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodConcept
scope Test_ConceptAtOrAboveLegacyThreshold:
  definition result.asset_is_corporeal_movable_semoviente_or_immovable equals true
  definition result.normally_used_more_than_one_year_as_working_means equals true
  definition result.non_investment_good_class equals Absent
  definition result.other_good_value_below_the_applicable_threshold equals false
  assertion result.is_investment_good = true

#[test]
declaration scope Test_RegularisationNegativeMoney:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationAmount
scope Test_RegularisationNegativeMoney:
  definition result.investment_goods_quotas_amount equals ($0.00 - $0.01)
  definition result.definitive_deduction_percentage equals 60
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.is_land_or_building equals false
  definition result.quotas_supported_after_acquisition_or_entry_into_service equals false
  assertion result.regularisation_amount = $0.00
  assertion result.regularisation_amount_is_complementary_income = true
```
