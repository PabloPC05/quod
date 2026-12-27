> Using Iva_investment_goods_regularisation

# Tests (Oracle) — W4-IVA-11

## Artículo 107.uno — la diferencia debe superar diez puntos

```catala
#[test]
declaration scope Test_W4IVA11_Difference_Zero_Points_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_W4IVA11_Difference_Zero_Points_Oracle:
  definition result.definitive_deduction_percentage equals 50
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false
```

```catala
#[test]
declaration scope Test_W4IVA11_Difference_Nine_Points_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_W4IVA11_Difference_Nine_Points_Oracle:
  definition result.definitive_deduction_percentage equals 59
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false
```

```catala
#[test]
declaration scope Test_W4IVA11_Difference_Exactly_Ten_Points_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_W4IVA11_Difference_Exactly_Ten_Points_Oracle:
  definition result.definitive_deduction_percentage equals 60
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false
```

```catala
#[test]
declaration scope Test_W4IVA11_Difference_Eleven_Points_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_W4IVA11_Difference_Eleven_Points_Oracle:
  definition result.definitive_deduction_percentage equals 61
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = true
  assertion result.regularisation_applies = true
```

## Artículo 107 — cinco años ordinarios y diez para terrenos o edificaciones

```catala
#[test]
declaration scope Test_W4IVA11_Ordinary_Good_Five_Years_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationYears
scope Test_W4IVA11_Ordinary_Good_Five_Years_Oracle:
  definition result.is_land_or_building equals false
  definition result.acquisition_year equals 2024
  definition result.effective_use_or_entry_into_service_year equals Absent
  assertion result.regularisation_years = 5
  assertion result.regularisation_first_year = 2024
  assertion result.regularisation_last_year = 2028
```

```catala
#[test]
declaration scope Test_W4IVA11_Land_Or_Building_Ten_Years_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationYears
scope Test_W4IVA11_Land_Or_Building_Ten_Years_Oracle:
  definition result.is_land_or_building equals true
  definition result.acquisition_year equals 2024
  definition result.effective_use_or_entry_into_service_year equals Absent
  assertion result.regularisation_years = 10
  assertion result.regularisation_first_year = 2024
  assertion result.regularisation_last_year = 2033
```

## Artículo 108 — concepto y exclusiones de bienes de inversión

```catala
#[test]
declaration scope Test_W4IVA11_Ordinary_Corporeal_Working_Asset_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodConcept
scope Test_W4IVA11_Ordinary_Corporeal_Working_Asset_Oracle:
  definition result.asset_is_corporeal_movable_semoviente_or_immovable equals true
  definition result.normally_used_more_than_one_year_as_working_means equals true
  definition result.non_investment_good_class equals Absent
  definition result.other_good_value_below_the_applicable_threshold equals false
  assertion result.is_investment_good = true
```

```catala
#[test]
declaration scope Test_W4IVA11_Legacy_Value_Exclusion_Below_Threshold_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodConcept
scope Test_W4IVA11_Legacy_Value_Exclusion_Below_Threshold_Oracle:
  definition result.asset_is_corporeal_movable_semoviente_or_immovable equals true
  definition result.normally_used_more_than_one_year_as_working_means equals true
  definition result.non_investment_good_class equals Present content OtherGoodUnderTheLegacyThreshold
  definition result.other_good_value_below_the_applicable_threshold equals true
  assertion result.is_investment_good = false
```

```catala
#[test]
declaration scope Test_W4IVA11_Article_7_One_Excludes_Regularisation_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationExclusion
scope Test_W4IVA11_Article_7_One_Excludes_Regularisation_Oracle:
  definition result.operation_under_article_7_one equals true
  definition result.definitive_loss_or_unusability_duly_justified equals false
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_W4IVA11_Justified_Definitive_Loss_Excludes_Regularisation_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationExclusion
scope Test_W4IVA11_Justified_Definitive_Loss_Excludes_Regularisation_Oracle:
  definition result.operation_under_article_7_one equals false
  definition result.definitive_loss_or_unusability_duly_justified equals true
  assertion result.regularisation_required = false
```


```catala
#[test]
declaration scope Test_TriggerZeroPoints_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TriggerZeroPoints_Oracle:
  definition result.definitive_deduction_percentage equals 50
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_TriggerNinePoints_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TriggerNinePoints_Oracle:
  definition result.definitive_deduction_percentage equals 59
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_TriggerExactlyTenPoints_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TriggerExactlyTenPoints_Oracle:
  definition result.definitive_deduction_percentage equals 60
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = false
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_TriggerElevenPoints_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationTrigger
scope Test_TriggerElevenPoints_Oracle:
  definition result.definitive_deduction_percentage equals 61
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.exclusively_granting_operations_in_acquisition_year equals false
  definition result.exclusively_non_granting_operations_in_acquisition_year equals false
  definition result.situation_modified_in_a_later_year equals false
  assertion result.difference_exceeds_ten_points = true
  assertion result.regularisation_applies = true

#[test]
declaration scope Test_YearsOrdinaryFiveYears_Oracle:
  output leap_day_boundary_marker content date
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationYears
scope Test_YearsOrdinaryFiveYears_Oracle:
  definition leap_day_boundary_marker equals Date.of_year_month_day of (2024, 2, 29)
  definition result.is_land_or_building equals false
  definition result.acquisition_year equals 2024
  definition result.effective_use_or_entry_into_service_year equals Absent
  assertion result.regularisation_years = 5
  assertion result.regularisation_first_year = 2024
  assertion result.regularisation_last_year = 2028

  assertion leap_day_boundary_marker = Date.of_year_month_day of (2024, 2, 29)
#[test]
declaration scope Test_YearsLandTenYears_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationYears
scope Test_YearsLandTenYears_Oracle:
  definition result.is_land_or_building equals true
  definition result.acquisition_year equals 2024
  definition result.effective_use_or_entry_into_service_year equals Absent
  assertion result.regularisation_years = 10
  assertion result.regularisation_first_year = 2024
  assertion result.regularisation_last_year = 2033

#[test]
declaration scope Test_ConceptBelowLegacyThreshold_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodConcept
scope Test_ConceptBelowLegacyThreshold_Oracle:
  definition result.asset_is_corporeal_movable_semoviente_or_immovable equals true
  definition result.normally_used_more_than_one_year_as_working_means equals true
  definition result.non_investment_good_class equals Absent
  definition result.other_good_value_below_the_applicable_threshold equals true
  assertion result.is_investment_good = false

#[test]
declaration scope Test_ConceptAtOrAboveLegacyThreshold_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodConcept
scope Test_ConceptAtOrAboveLegacyThreshold_Oracle:
  definition result.asset_is_corporeal_movable_semoviente_or_immovable equals true
  definition result.normally_used_more_than_one_year_as_working_means equals true
  definition result.non_investment_good_class equals Absent
  definition result.other_good_value_below_the_applicable_threshold equals false
  assertion result.is_investment_good = true

#[test]
declaration scope Test_RegularisationNegativeMoney_Oracle:
  output result scope Iva_investment_goods_regularisation.IvaInvestmentGoodsRegularisationAmount
scope Test_RegularisationNegativeMoney_Oracle:
  definition result.investment_goods_quotas_amount equals ($0.00 - $0.01)
  definition result.definitive_deduction_percentage equals 60
  definition result.percentage_applied_in_repurcusion_year equals 50
  definition result.is_land_or_building equals false
  definition result.quotas_supported_after_acquisition_or_entry_into_service equals false
  assertion result.regularisation_amount = $0.00
  assertion result.regularisation_amount_is_complementary_income = true
```
