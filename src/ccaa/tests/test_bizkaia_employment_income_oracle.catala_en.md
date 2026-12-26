> Using Bizkaia_employment_income

# Oracle ciego — W2-BI-03 (arts. 19 y 20 de la NF 13/2013)

Casos calculados a mano desde `sources/ccaa/2026/bizkaia/NF-13-2013.md` y la spec congelada. La integración ordinaria se calcula según el porcentaje legal; sobre el tope anual integrado a porcentaje inferior al 100 %, el exceso se integra íntegramente.

## Tope anual de 300.000 € (art. 19.2.a)

La renta es notoriamente irregular, por lo que corresponde el 50 %. El art. 19.2 limita a 300.000 € anuales la cuantía del rendimiento a la que se aplican porcentajes inferiores al 100 %; el exceso del rendimiento bruto se integra al 100 %. El producto del caso de 299.999,99 € es 149.999,995 € y, conforme a ADR 003 §3.d, se redondea una sola vez al final a 150.000,00 €.
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_TopeAnual_1:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_TopeAnual_1:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $0.00 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 0.00
  assertion result.gross_employment_income = $0.00
  assertion result.reduced_integration_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_TopeAnual_2:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_TopeAnual_2:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $299,999.99 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 149999.995
  assertion result.gross_employment_income = $150,000.00
  assertion result.reduced_integration_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_TopeAnual_3:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_TopeAnual_3:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $300,000.00 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 150000.00
  assertion result.gross_employment_income = $150,000.00
  assertion result.reduced_integration_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_TopeAnual_4:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_TopeAnual_4:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $300,000.01 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 150000.01
  assertion result.gross_employment_income = $150,000.01
  assertion result.reduced_integration_excess = $0.01
```
## Porcentajes legales de integración (art. 19.2)

Se prueba cada tasa con una prestación positiva de 100 €, escogiendo las condiciones textuales que activan la tasa.
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_Integracion50:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_Integracion50:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $100.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 50.00
  assertion result.gross_employment_income = $50.00
  assertion result.reduced_integration_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_Integracion60:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_Integracion60:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $100.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 60.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_Integracion70:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_Integracion70:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $100.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 70.00
  assertion result.gross_employment_income = $70.00
  assertion result.reduced_integration_excess = $0.00
```
## Lista vacía

Sin prestaciones, los importes integrados son cero.
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_ListaVacia:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_ListaVacia:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 0.00
  assertion result.gross_employment_income = $0.00
  assertion result.reduced_integration_excess = $0.00
```
## Importe negativo

El artículo define porcentajes de integración de rendimientos percibidos; una entrada negativa no produce rendimiento integrado positivo.
```catala
#[test]
declaration scope Test_W2BI03_Bizkaia_ImporteNegativo:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_W2BI03_Bizkaia_ImporteNegativo:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: -$1.00 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 0.00
  assertion result.gross_employment_income = $0.00
  assertion result.reduced_integration_excess = $0.00
```

```catala

#[test]
declaration scope Test_BI03_Stock_Option_Generation_Limit_Oracle:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome
scope Test_BI03_Stock_Option_Generation_Limit_Oracle:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: StockOptionExercise -- gross_amount: $100,000.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: true }]
  assertion result.integrating_amount = 70000.000
  assertion result.gross_employment_income = $70,000.00
```
