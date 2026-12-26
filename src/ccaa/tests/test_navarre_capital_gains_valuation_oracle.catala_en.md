> Using Navarre_capital_gains_valuation

# Tests (Oracle) — W2-NA-18 · arts. 41 y 42

Los resultados se obtienen de los arts. 41 y 42 fijados en
`sources/ccaa/2026/navarra/BON-n-2008-90013.md`: el valor de adquisición suma precio, mejoras y
gastos/tributos y resta amortizaciones; el de transmisión resta los gastos/tributos del transmitente
y no puede quedar por debajo del valor normal de mercado; en adquisiciones lucrativas se toma el
valor de Sucesiones y Donaciones sin superar mercado.

```catala
#[test]
declaration scope Test_W2NA18_Navarre_Purchase_And_Sale_Values:
  output result scope Navarre_capital_gains_valuation.NavarreCapitalGainsValuation

scope Test_W2NA18_Navarre_Purchase_And_Sale_Values:
  definition result.real_acquisition_price equals $100,000.00
  definition result.improvements_cost equals $10,000.00
  definition result.acquisition_expenses_and_taxes equals $2,000.00
  definition result.accumulated_depreciation equals $5,000.00
  definition result.real_transmission_price equals $150,000.00
  definition result.transmission_expenses_and_taxes equals $3,000.00
  definition result.normal_market_value equals $140,000.00
  definition result.is_lucrative_acquisition equals false
  definition result.inheritance_tax_assessed_value equals $0.00
  definition result.pacto_sucesorio_with_present_effects equals false
  definition result.years_since_pact_or_death equals 6
  assertion result.acquisition_value = $107,000.00
  assertion result.transmission_value = $147,000.00

#[test]
declaration scope Test_W2NA18_Navarre_Transmission_Uses_Market_Floor:
  output result scope Navarre_capital_gains_valuation.NavarreCapitalGainsValuation

scope Test_W2NA18_Navarre_Transmission_Uses_Market_Floor:
  definition result.real_acquisition_price equals $20,000.00
  definition result.improvements_cost equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_price equals $90,000.00
  definition result.transmission_expenses_and_taxes equals $5,000.00
  definition result.normal_market_value equals $100,000.00
  definition result.is_lucrative_acquisition equals false
  definition result.inheritance_tax_assessed_value equals $0.00
  definition result.pacto_sucesorio_with_present_effects equals false
  definition result.years_since_pact_or_death equals 6
  assertion result.acquisition_value = $20,000.00
  assertion result.transmission_value = $95,000.00

#[test]
declaration scope Test_W2NA18_Navarre_Lucrative_Value_Capped_At_Market:
  output result scope Navarre_capital_gains_valuation.NavarreCapitalGainsValuation

scope Test_W2NA18_Navarre_Lucrative_Value_Capped_At_Market:
  definition result.real_acquisition_price equals $0.00
  definition result.improvements_cost equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_price equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $80,000.00
  definition result.is_lucrative_acquisition equals true
  definition result.inheritance_tax_assessed_value equals $100,000.00
  definition result.pacto_sucesorio_with_present_effects equals false
  definition result.years_since_pact_or_death equals 6
  assertion result.acquisition_value = $80,000.00
  assertion result.transmission_value = $80,000.00

#[test]
declaration scope Test_W2NA18_Navarre_Negative_Acquisition_Components:
  output result scope Navarre_capital_gains_valuation.NavarreCapitalGainsValuation

scope Test_W2NA18_Navarre_Negative_Acquisition_Components:
  definition result.real_acquisition_price equals $1,000.00
  definition result.improvements_cost equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.accumulated_depreciation equals $2,000.00
  definition result.real_transmission_price equals $1,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $1,000.00
  definition result.is_lucrative_acquisition equals false
  definition result.inheritance_tax_assessed_value equals $0.00
  definition result.pacto_sucesorio_with_present_effects equals false
  definition result.years_since_pact_or_death equals 6
  assertion result.acquisition_value = -$1,000.00
  assertion result.transmission_value = $1,000.00
```
