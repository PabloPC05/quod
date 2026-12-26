> Using Navarre_personal_scope
> Using Fiscal_types

# Tests (Coder) — W2-NA-04

Los casos fijan el régimen para Navarra y Bizkaia, el período del cambio (0), el cuarto y quinto ejercicio, la participación cero y una atribución negativa.

```catala
#[test]
declaration scope Test_W2NA04_Residence_Navarre:
  output result scope Navarre_personal_scope.NavarreResidenceCheck
scope Test_W2NA04_Residence_Navarre:
  definition result.taxpayer_foral_territory equals Navarre
  assertion result.navarra_regime_applies = true

#[test]
declaration scope Test_W2NA04_Residence_Bizkaia:
  output result scope Navarre_personal_scope.NavarreResidenceCheck
scope Test_W2NA04_Residence_Bizkaia:
  definition result.taxpayer_foral_territory equals Basque content Bizkaia
  assertion result.navarra_regime_applies = false

#[test]
declaration scope Test_W2NA04_Tax_Haven_Year_Zero:
  output result scope Navarre_personal_scope.NavarreTaxpayerStatus
scope Test_W2NA04_Tax_Haven_Year_Zero:
  definition result.spanish_nationality equals true
  definition result.new_residence_in_tax_haven equals true
  definition result.years_since_residence_change equals 0
  assertion result.is_taxpayer = true

#[test]
declaration scope Test_W2NA04_Tax_Haven_Year_Three:
  output result scope Navarre_personal_scope.NavarreTaxpayerStatus
scope Test_W2NA04_Tax_Haven_Year_Three:
  definition result.spanish_nationality equals true
  definition result.new_residence_in_tax_haven equals true
  definition result.years_since_residence_change equals 3
  assertion result.is_taxpayer = true

#[test]
declaration scope Test_W2NA04_Tax_Haven_Year_Four:
  output result scope Navarre_personal_scope.NavarreTaxpayerStatus
scope Test_W2NA04_Tax_Haven_Year_Four:
  definition result.spanish_nationality equals true
  definition result.new_residence_in_tax_haven equals true
  definition result.years_since_residence_change equals 4
  assertion result.is_taxpayer = true

#[test]
declaration scope Test_W2NA04_Tax_Haven_Year_Five:
  output result scope Navarre_personal_scope.NavarreTaxpayerStatus
scope Test_W2NA04_Tax_Haven_Year_Five:
  definition result.spanish_nationality equals true
  definition result.new_residence_in_tax_haven equals true
  definition result.years_since_residence_change equals 5
  assertion result.is_taxpayer = false

#[test]
declaration scope Test_W2NA04_Attribution_Zero_Share:
  output result scope Navarre_personal_scope.NavarreIncomeAttribution
scope Test_W2NA04_Attribution_Zero_Share:
  definition result.entity_income equals $1,000.00
  definition result.participation_share equals 0.0
  assertion result.attributed_income = $0.00

#[test]
declaration scope Test_W2NA04_Attribution_Negative_Income:
  output result scope Navarre_personal_scope.NavarreIncomeAttribution
scope Test_W2NA04_Attribution_Negative_Income:
  definition result.entity_income equals -$100.00
  definition result.participation_share equals 50%
  assertion result.attributed_income = -$50.00

```
