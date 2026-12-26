> Using Navarre_capital_gains_valuation
> Using Fiscal_types

# Tests — W2-NA-18

```catala
#[test]
declaration scope Test_Navarre_Valuation_Sums_And_Deductions:
  output result scope Navarre_capital_gains_valuation.NavarreCapitalGainsValuation

scope Test_Navarre_Valuation_Sums_And_Deductions:
  definition result.real_acquisition_price equals $100.00
  definition result.improvements_cost equals $20.00
  definition result.acquisition_expenses_and_taxes equals $5.00
  definition result.accumulated_depreciation equals $10.00
  definition result.real_transmission_price equals $200.00
  definition result.transmission_expenses_and_taxes equals $5.00
  definition result.normal_market_value equals $210.00
  definition result.is_lucrative_acquisition equals false
  definition result.inheritance_tax_assessed_value equals $150.00
  definition result.pacto_sucesorio_with_present_effects equals false
  definition result.years_since_pact_or_death equals 5
  assertion result.acquisition_value = $115.00
  assertion result.transmission_value = $205.00

#[test]
declaration scope Test_Navarre_Negative_Acquisition_Preserved:
  output result scope Navarre_capital_gains_valuation.NavarreCapitalGainsValuation

scope Test_Navarre_Negative_Acquisition_Preserved:
  definition result.real_acquisition_price equals -$100.00
  definition result.improvements_cost equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_price equals $200.00
  definition result.transmission_expenses_and_taxes equals $5.00
  definition result.normal_market_value equals $210.00
  definition result.is_lucrative_acquisition equals false
  definition result.inheritance_tax_assessed_value equals $150.00
  definition result.pacto_sucesorio_with_present_effects equals false
  definition result.years_since_pact_or_death equals 5
  assertion result.acquisition_value = -$100.00

#[test]
declaration scope Test_Navarre_Lucrative_Value_Capped_At_Market:
  output result scope Navarre_capital_gains_valuation.NavarreCapitalGainsValuation

scope Test_Navarre_Lucrative_Value_Capped_At_Market:
  definition result.real_acquisition_price equals $100.00
  definition result.improvements_cost equals $20.00
  definition result.acquisition_expenses_and_taxes equals $5.00
  definition result.accumulated_depreciation equals $10.00
  definition result.real_transmission_price equals $200.00
  definition result.transmission_expenses_and_taxes equals $5.00
  definition result.normal_market_value equals $210.00
  definition result.is_lucrative_acquisition equals true
  definition result.inheritance_tax_assessed_value equals $300.00
  definition result.pacto_sucesorio_with_present_effects equals false
  definition result.years_since_pact_or_death equals 5
  assertion result.acquisition_value = $225.00
```
