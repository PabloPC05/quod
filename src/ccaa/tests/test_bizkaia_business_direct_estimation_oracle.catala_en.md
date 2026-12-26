> Using Bizkaia_business_direct_estimation
> Using Fiscal_types

# Oracle W2-BI-06 — estimación directa simplificada y límites de gastos (arts. 27–28 NF 13/2013)

La diferencia del año anterior selecciona un porcentaje único sobre la diferencia del período: 20 % hasta 35.000 euros, 15 % por encima de 35.000 y hasta 85.000, y 10 % por encima de 85.000. El gasto de restauración y similares es el menor entre el 50 % del gasto y el 5 % del volumen de ingresos. Los regalos se admiten hasta 300 euros por destinatario.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI06_Simplified_Zero:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation
scope Test_Bizkaia_W2BI06_Simplified_Zero:
  definition result.previous_year_income_minus_expenses equals $0.00
  definition result.income_and_expenses_before_simplified_deduction equals $0.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_percentage = 0.20
  assertion result.simplified_net_income = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI06_35000_Minus_Cent:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation
scope Test_Bizkaia_W2BI06_35000_Minus_Cent:
  definition result.previous_year_income_minus_expenses equals $34,999.99
  definition result.income_and_expenses_before_simplified_deduction equals $10,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_percentage = 0.20
  assertion result.simplified_net_income = $8,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_35000:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation
scope Test_Bizkaia_W2BI06_35000:
  definition result.previous_year_income_minus_expenses equals $35,000.00
  definition result.income_and_expenses_before_simplified_deduction equals $10,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_percentage = 0.20
  assertion result.simplified_net_income = $8,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_35000_Plus_Cent:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation
scope Test_Bizkaia_W2BI06_35000_Plus_Cent:
  definition result.previous_year_income_minus_expenses equals $35,000.01
  definition result.income_and_expenses_before_simplified_deduction equals $10,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_percentage = 0.15
  assertion result.simplified_net_income = $8,500.00

#[test]
declaration scope Test_Bizkaia_W2BI06_85000_Minus_Cent:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation
scope Test_Bizkaia_W2BI06_85000_Minus_Cent:
  definition result.previous_year_income_minus_expenses equals $84,999.99
  definition result.income_and_expenses_before_simplified_deduction equals $10,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_percentage = 0.15
  assertion result.simplified_net_income = $8,500.00

#[test]
declaration scope Test_Bizkaia_W2BI06_85000:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation
scope Test_Bizkaia_W2BI06_85000:
  definition result.previous_year_income_minus_expenses equals $85,000.00
  definition result.income_and_expenses_before_simplified_deduction equals $10,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_percentage = 0.15
  assertion result.simplified_net_income = $8,500.00

#[test]
declaration scope Test_Bizkaia_W2BI06_85000_Plus_Cent:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation
scope Test_Bizkaia_W2BI06_85000_Plus_Cent:
  definition result.previous_year_income_minus_expenses equals $85,000.01
  definition result.income_and_expenses_before_simplified_deduction equals $10,000.00
  definition result.affected_assets_gains_and_losses equals $0.00
  assertion result.simplified_percentage = 0.10
  assertion result.simplified_net_income = $9,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Income_Gain_Loss_Arrangement:
  output result scope Bizkaia_business_direct_estimation.BizkaiaSimplifiedDirectEstimation
scope Test_Bizkaia_W2BI06_Income_Gain_Loss_Arrangement:
  definition result.previous_year_income_minus_expenses equals $35,000.00
  definition result.income_and_expenses_before_simplified_deduction equals $10,000.00
  definition result.affected_assets_gains_and_losses equals -$1,000.00
  assertion result.simplified_percentage = 0.20
  assertion result.simplified_net_income = $7,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Hospitality_50_Percent:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount
scope Test_Bizkaia_W2BI06_Hospitality_50_Percent:
  definition result.hospitality_expenses equals $1,000.00
  definition result.activity_volume_of_income equals $100,000.00
  definition result.gifts_per_recipient equals $0.00
  assertion result.hospitality_and_gifts_expense = $500.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Hospitality_5_Percent_Cap:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount
scope Test_Bizkaia_W2BI06_Hospitality_5_Percent_Cap:
  definition result.hospitality_expenses equals $20,000.00
  definition result.activity_volume_of_income equals $100,000.00
  definition result.gifts_per_recipient equals $0.00
  assertion result.hospitality_and_gifts_expense = $5,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Gift_300_Minus_Cent:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount
scope Test_Bizkaia_W2BI06_Gift_300_Minus_Cent:
  definition result.hospitality_expenses equals $0.00
  definition result.activity_volume_of_income equals $10,000.00
  definition result.gifts_per_recipient equals $299.99
  assertion result.hospitality_and_gifts_expense = $299.99

#[test]
declaration scope Test_Bizkaia_W2BI06_Gift_300:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount
scope Test_Bizkaia_W2BI06_Gift_300:
  definition result.hospitality_expenses equals $0.00
  definition result.activity_volume_of_income equals $10,000.00
  definition result.gifts_per_recipient equals $300.00
  assertion result.hospitality_and_gifts_expense = $300.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Gift_300_Plus_Cent:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount
scope Test_Bizkaia_W2BI06_Gift_300_Plus_Cent:
  definition result.hospitality_expenses equals $0.00
  definition result.activity_volume_of_income equals $10,000.00
  definition result.gifts_per_recipient equals $300.01
  assertion result.hospitality_and_gifts_expense = $300.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Vehicle_Exclusive_Ordinary:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits
scope Test_Bizkaia_W2BI06_Vehicle_Exclusive_Ordinary:
  definition result.vehicle_acquisition_cost equals $30,000.00
  definition result.amortization_percentage_applied equals 0.20
  definition result.exclusive_use_proven equals true
  definition result.electric_vehicle equals false
  definition result.months_of_use_in_the_year equals 12
  assertion result.deductible_vehicle_expense = $6,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Vehicle_Exclusive_Electric:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits
scope Test_Bizkaia_W2BI06_Vehicle_Exclusive_Electric:
  definition result.vehicle_acquisition_cost equals $40,000.00
  definition result.amortization_percentage_applied equals 0.20
  definition result.exclusive_use_proven equals true
  definition result.electric_vehicle equals true
  definition result.months_of_use_in_the_year equals 12
  assertion result.deductible_vehicle_expense = $8,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Vehicle_Relevant_Half_Deduction:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits
scope Test_Bizkaia_W2BI06_Vehicle_Relevant_Half_Deduction:
  definition result.vehicle_acquisition_cost equals $30,000.00
  definition result.amortization_percentage_applied equals 0.20
  definition result.exclusive_use_proven equals false
  definition result.electric_vehicle equals false
  definition result.months_of_use_in_the_year equals 12
  assertion result.deductible_vehicle_expense = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Vehicle_Time_Proration:
  output result scope Bizkaia_business_direct_estimation.BizkaiaVehicleExpenseLimits
scope Test_Bizkaia_W2BI06_Vehicle_Time_Proration:
  definition result.vehicle_acquisition_cost equals $30,000.00
  definition result.amortization_percentage_applied equals 0.20
  definition result.exclusive_use_proven equals true
  definition result.electric_vehicle equals false
  definition result.months_of_use_in_the_year equals 6
  assertion result.deductible_vehicle_expense = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI06_Negative_Money:
  output result scope Bizkaia_business_direct_estimation.BizkaiaDeductibleExpensesWithAmount
scope Test_Bizkaia_W2BI06_Negative_Money:
  definition result.hospitality_expenses equals -$100.00
  definition result.activity_volume_of_income equals $10,000.00
  definition result.gifts_per_recipient equals -$10.00
  assertion result.hospitality_and_gifts_expense = $0.00
```
