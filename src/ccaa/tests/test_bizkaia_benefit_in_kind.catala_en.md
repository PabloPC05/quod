> Using Bizkaia_benefit_in_kind

# Fronteras W2-BI-11 — arts. 58 y 60

Se comprueban los porcentajes 5 %, 8 %, 10 %, 20 %, 30 %, 50 %, el límite de descuento 15 %, mil euros y valores negativos.

```catala
#[test]
declaration scope Test_BI11_Estimated_5pct:
  output result scope Bizkaia_benefit_in_kind.BizkaiaEstimatedIncomeValuation
scope Test_BI11_Estimated_5pct:
  definition result.normal_market_value equals $0
  definition result.loan_principal equals $0
  definition result.legal_interest_rate equals 0.0
  definition result.property_value_for_property_tax equals $1,000.00
  definition result.family_transfer_to_close_relatives equals false
  assertion result.estimated_income_value = $50.00

#[test]
declaration scope Test_BI11_Close_Relative_Exception:
  output result scope Bizkaia_benefit_in_kind.BizkaiaEstimatedIncomeValuation
scope Test_BI11_Close_Relative_Exception:
  definition result.normal_market_value equals $0
  definition result.loan_principal equals $0
  definition result.legal_interest_rate equals 0.0
  definition result.property_value_for_property_tax equals $1,000.00
  definition result.family_transfer_to_close_relatives equals true
  assertion result.estimated_income_value = $0

#[test]
declaration scope Test_BI11_Housing_8pct:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation
scope Test_BI11_Housing_8pct:
  definition result.kind equals HousingProvidedByPayer
  definition result.normal_market_value equals $1,000.00
  definition result.cost_for_the_payer equals $0
  definition result.property_tax_value equals $1,000.00
  definition result.other_gross_employment_income equals $10,000.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0
  definition result.housing_consumption_costs equals $0
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $1,000.00
  definition result.loan_paid_interest equals $100.00
  definition result.legal_interest_rate equals 0.10
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0
  definition result.ordinary_discounts equals $0
  definition result.withholding_payment_not_passed_on equals $0
  assertion result.benefit_in_kind_value = $80.00

#[test]
declaration scope Test_BI11_Electric_Vehicle_20pct_less_30pct:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation
scope Test_BI11_Electric_Vehicle_20pct_less_30pct:
  definition result.kind equals VehicleForUse
  definition result.normal_market_value equals $0
  definition result.cost_for_the_payer equals $1,000.00
  definition result.property_tax_value equals $0
  definition result.other_gross_employment_income equals $0
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0
  definition result.housing_consumption_costs equals $0
  definition result.electric_or_fuel_cell_vehicle equals true
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $1,000.00
  definition result.loan_paid_interest equals $0
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0
  definition result.ordinary_discounts equals $0
  definition result.withholding_payment_not_passed_on equals $0
  assertion result.benefit_in_kind_value = $140.00

#[test]
declaration scope Test_BI11_Negative_Cost_Soil:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation
scope Test_BI11_Negative_Cost_Soil:
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0
  definition result.cost_for_the_payer equals $0 - $1.00
  definition result.property_tax_value equals $0
  definition result.other_gross_employment_income equals $0
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0
  definition result.housing_consumption_costs equals $0
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $1,000.00
  definition result.loan_paid_interest equals $0
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0
  definition result.ordinary_discounts equals $0
  definition result.withholding_payment_not_passed_on equals $0
  assertion result.benefit_in_kind_value = $0
```

```catala
#[test]
declaration scope Test_BI11_Vehicle_Compound_Fractional_Cents:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_BI11_Vehicle_Compound_Fractional_Cents:
  # Art. 60.2.b): coste × porcentaje anual × meses / 12 × 50 % para uso particular y laboral;
  # conservar la precisión decimal y redondear el resultado final una sola vez.
  definition result.kind equals VehicleForUse
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 7
  definition result.particular_and_business_use equals true
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $583.33

#[test]
declaration scope Test_Bizkaia_W2BInd_Vehicle_Use_Then_Delivery_Accounts_For_Prior_Use:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Vehicle_Use_Then_Delivery_Accounts_For_Prior_Use:
  # Art. 60.2.b), párrafo cuarto: la entrega tiene en cuenta la valoración acumulada del uso previo.
  definition result.kind equals VehicleDelivered
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.prior_vehicle_use_valuation equals $2,000.00
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $8,000.00

```
