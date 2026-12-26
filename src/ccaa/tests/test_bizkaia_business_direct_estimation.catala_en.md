> Using Bizkaia_business_direct_estimation

# Tests (Coder) — W2-BI-06

```catala
#[test]
declaration scope Test_W2BI06_PercentageThreshold_34_999_99:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation

scope Test_W2BI06_PercentageThreshold_34_999_99:
  definition result.previous_year_income_minus_expenses equals $34,999.99
  definition result.income_and_expenses_before_simplified_deduction equals $1,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_net_income = $800.00
```

```catala
#[test]
declaration scope Test_W2BI06_PercentageThreshold_35_000_00:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation

scope Test_W2BI06_PercentageThreshold_35_000_00:
  definition result.previous_year_income_minus_expenses equals $35,000.00
  definition result.income_and_expenses_before_simplified_deduction equals $1,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_net_income = $800.00
```

```catala
#[test]
declaration scope Test_W2BI06_PercentageThreshold_35_000_01:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation

scope Test_W2BI06_PercentageThreshold_35_000_01:
  definition result.previous_year_income_minus_expenses equals $35,000.01
  definition result.income_and_expenses_before_simplified_deduction equals $1,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_net_income = $850.00
```

```catala
#[test]
declaration scope Test_W2BI06_PercentageThreshold_84_999_99:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation

scope Test_W2BI06_PercentageThreshold_84_999_99:
  definition result.previous_year_income_minus_expenses equals $84,999.99
  definition result.income_and_expenses_before_simplified_deduction equals $1,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_net_income = $850.00
```

```catala
#[test]
declaration scope Test_W2BI06_PercentageThreshold_85_000_00:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation

scope Test_W2BI06_PercentageThreshold_85_000_00:
  definition result.previous_year_income_minus_expenses equals $85,000.00
  definition result.income_and_expenses_before_simplified_deduction equals $1,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_net_income = $850.00
```

```catala
#[test]
declaration scope Test_W2BI06_PercentageThreshold_85_000_01:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation

scope Test_W2BI06_PercentageThreshold_85_000_01:
  definition result.previous_year_income_minus_expenses equals $85,000.01
  definition result.income_and_expenses_before_simplified_deduction equals $1,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_net_income = $900.00
```

```catala
#[test]
declaration scope Test_W2BI06_NegativeMoney:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation

scope Test_W2BI06_NegativeMoney:
  definition result.previous_year_income_minus_expenses equals -$1.00
  definition result.income_and_expenses_before_simplified_deduction equals -$2.00
  definition result.affected_assets_gains_and_losses equals -$3.00
  assertion result.simplified_percentage = 20%
  assertion result.simplified_net_income = -$3.00
```

```catala
#[test]
declaration scope Test_W2BI06_ExpenseCaps_99_99_10_000_00:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_ExpenseCaps_99_99_10_000_00:
  definition result.hospitality_expenses equals $99.99
  definition result.activity_volume_of_income equals $10,000.00
  definition result.gifts_per_recipient equals $0.00
  assertion result.hospitality_and_gifts_expense = $50.00
```

```catala
#[test]
declaration scope Test_W2BI06_ExpenseCaps_100_00_10_000_00:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_ExpenseCaps_100_00_10_000_00:
  definition result.hospitality_expenses equals $100.00
  definition result.activity_volume_of_income equals $10,000.00
  definition result.gifts_per_recipient equals $0.00
  assertion result.hospitality_and_gifts_expense = $50.00
```

```catala
#[test]
declaration scope Test_W2BI06_ExpenseCaps_100_01_10_000_00:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_ExpenseCaps_100_01_10_000_00:
  definition result.hospitality_expenses equals $100.01
  definition result.activity_volume_of_income equals $10,000.00
  definition result.gifts_per_recipient equals $0.00
  assertion result.hospitality_and_gifts_expense = $50.01
```

```catala
#[test]
declaration scope Test_W2BI06_ExpenseCaps_1_000_00_1_999_99:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_ExpenseCaps_1_000_00_1_999_99:
  definition result.hospitality_expenses equals $1,000.00
  definition result.activity_volume_of_income equals $1,999.99
  definition result.gifts_per_recipient equals $300.00
  assertion result.hospitality_and_gifts_expense = $400.00
```

```catala
#[test]
declaration scope Test_W2BI06_ExpenseCaps_1_000_00_2_000_00:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_ExpenseCaps_1_000_00_2_000_00:
  definition result.hospitality_expenses equals $1,000.00
  definition result.activity_volume_of_income equals $2,000.00
  definition result.gifts_per_recipient equals $300.00
  assertion result.hospitality_and_gifts_expense = $400.00
```

```catala
#[test]
declaration scope Test_W2BI06_ExpenseCaps_1_000_00_2_000_01:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_ExpenseCaps_1_000_00_2_000_01:
  definition result.hospitality_expenses equals $1,000.00
  definition result.activity_volume_of_income equals $2,000.01
  definition result.gifts_per_recipient equals $300.00
  assertion result.hospitality_and_gifts_expense = $400.00
```

```catala
#[test]
declaration scope Test_W2BI06_NegativeExpenseMoney:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_NegativeExpenseMoney:
  definition result.hospitality_expenses equals -$1.00
  definition result.activity_volume_of_income equals -$2.00
  definition result.gifts_per_recipient equals -$3.00
  assertion result.hospitality_and_gifts_expense = $0.00
```

```catala
#[test]
declaration scope Test_W2BI06_Vehicle_false_false_12:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits

scope Test_W2BI06_Vehicle_false_false_12:
  definition result.vehicle_acquisition_cost equals $30,000.00
  definition result.amortization_percentage_applied equals 20%
  definition result.exclusive_use_proven equals false
  definition result.electric_vehicle equals false
  definition result.months_of_use_in_the_year equals 12
  assertion result.deductible_vehicle_expense = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI06_Vehicle_false_true_12:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits

scope Test_W2BI06_Vehicle_false_true_12:
  definition result.vehicle_acquisition_cost equals $40,000.00
  definition result.amortization_percentage_applied equals 20%
  definition result.exclusive_use_proven equals false
  definition result.electric_vehicle equals true
  definition result.months_of_use_in_the_year equals 12
  assertion result.deductible_vehicle_expense = $4,000.00
```

```catala
#[test]
declaration scope Test_W2BI06_Vehicle_true_false_12:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits

scope Test_W2BI06_Vehicle_true_false_12:
  definition result.vehicle_acquisition_cost equals $30,000.00
  definition result.amortization_percentage_applied equals 20%
  definition result.exclusive_use_proven equals true
  definition result.electric_vehicle equals false
  definition result.months_of_use_in_the_year equals 12
  assertion result.deductible_vehicle_expense = $6,000.00
```

```catala
#[test]
declaration scope Test_W2BI06_Vehicle_true_true_12:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits

scope Test_W2BI06_Vehicle_true_true_12:
  definition result.vehicle_acquisition_cost equals $40,000.00
  definition result.amortization_percentage_applied equals 20%
  definition result.exclusive_use_proven equals true
  definition result.electric_vehicle equals true
  definition result.months_of_use_in_the_year equals 12
  assertion result.deductible_vehicle_expense = $8,000.00
```

```catala
#[test]
declaration scope Test_W2BI06_Vehicle_true_false_6:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits

scope Test_W2BI06_Vehicle_true_false_6:
  definition result.vehicle_acquisition_cost equals $30,000.00
  definition result.amortization_percentage_applied equals 20%
  definition result.exclusive_use_proven equals true
  definition result.electric_vehicle equals false
  definition result.months_of_use_in_the_year equals 6
  assertion result.deductible_vehicle_expense = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI06_VehicleNegative:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits

scope Test_W2BI06_VehicleNegative:
  definition result.vehicle_acquisition_cost equals -$1.00
  definition result.amortization_percentage_applied equals -5%
  definition result.exclusive_use_proven equals false
  definition result.electric_vehicle equals false
  definition result.months_of_use_in_the_year equals -1
  assertion result.deductible_vehicle_expense = $0.00
```


## Art. 27 regla 4.ª — límite de regalos por destinatario

```catala
#[test]
declaration scope Test_W2BI06_GiftLimit_299_99:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_GiftLimit_299_99:
  definition result.hospitality_expenses equals $0.00
  definition result.activity_volume_of_income equals $0.00
  definition result.gifts_per_recipient equals $299.99
  assertion result.hospitality_and_gifts_expense = $299.99
```

```catala
#[test]
declaration scope Test_W2BI06_GiftLimit_300_00:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_GiftLimit_300_00:
  definition result.hospitality_expenses equals $0.00
  definition result.activity_volume_of_income equals $0.00
  definition result.gifts_per_recipient equals $300.00
  assertion result.hospitality_and_gifts_expense = $300.00
```

```catala
#[test]
declaration scope Test_W2BI06_GiftLimit_300_01:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount

scope Test_W2BI06_GiftLimit_300_01:
  definition result.hospitality_expenses equals $0.00
  definition result.activity_volume_of_income equals $0.00
  definition result.gifts_per_recipient equals $300.01
  assertion result.hospitality_and_gifts_expense = $300.00
```
