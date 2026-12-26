> Using Navarre_personal_scope
> Using Fiscal_types

# Tests (Oracle) — W2-NA-04 Ámbito, sujetos pasivos y atribución

Casos calculados desde los arts. 4, 10 y 11 de la fuente oficial fijada de Navarra. El territorio de Navarra hace aplicable el régimen; la extensión del paraíso fiscal comprende el período del cambio y los cuatro siguientes; la atribución es el importe de la renta multiplicado por la participación.

```catala
#[test]
declaration scope Test_Navarre_W2NA04_Residence:
  output result scope Navarre_personal_scope.NavarreResidenceCheck

scope Test_Navarre_W2NA04_Residence:
  definition result.taxpayer_foral_territory equals Navarre
  assertion result.navarra_regime_applies = true

#[test]
declaration scope Test_Navarre_W2NA04_Tax_Haven_Five_Periods:
  output result scope Navarre_personal_scope.NavarreTaxpayerStatus

scope Test_Navarre_W2NA04_Tax_Haven_Five_Periods:
  definition result.spanish_nationality equals true
  definition result.new_residence_in_tax_haven equals true
  definition result.years_since_residence_change equals 4
  assertion result.is_taxpayer = true

#[test]
declaration scope Test_Navarre_W2NA04_Tax_Haven_Outside_Five_Periods:
  output result scope Navarre_personal_scope.NavarreTaxpayerStatus

scope Test_Navarre_W2NA04_Tax_Haven_Outside_Five_Periods:
  definition result.spanish_nationality equals true
  definition result.new_residence_in_tax_haven equals true
  definition result.years_since_residence_change equals 5
  assertion result.is_taxpayer = false

#[test]
declaration scope Test_Navarre_W2NA04_Attribution_Half:
  output result scope Navarre_personal_scope.NavarreIncomeAttribution

scope Test_Navarre_W2NA04_Attribution_Half:
  definition result.entity_income equals $1,000.00
  definition result.participation_share equals 0.5
  assertion result.attributed_income = $500.00

#[test]
declaration scope Test_Navarre_W2NA04_Attribution_Zero_Divisor_Edge:
  output result scope Navarre_personal_scope.NavarreIncomeAttribution

scope Test_Navarre_W2NA04_Attribution_Zero_Divisor_Edge:
  definition result.entity_income equals $1,000.00
  definition result.participation_share equals 0.0
  assertion result.attributed_income = $0.00

#[test]
declaration scope Test_Navarre_W2NA04_Attribution_Negative_Money:
  output result scope Navarre_personal_scope.NavarreIncomeAttribution

scope Test_Navarre_W2NA04_Attribution_Negative_Money:
  definition result.entity_income equals -$1,000.00
  definition result.participation_share equals 0.25
  assertion result.attributed_income = -$250.00
```
