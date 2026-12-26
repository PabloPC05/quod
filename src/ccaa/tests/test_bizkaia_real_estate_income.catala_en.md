> Using Bizkaia_real_estate_income

# Tests Coder W2-BI-07. Valores calculados a mano desde los arts. 30, 31 y 32 de NF 13/2013.
# Se incluyen los límites monetarios u−0,01, u y u+0,01; los porcentajes se ejercitan en cada uso.

```catala
#[test]
declaration scope Test_BI07_Vivienda_20:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome
scope Test_BI07_Vivienda_20:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem {
    -- use: HousingNotInProgrammes -- gross_income: $100.00 -- financing_expenses: $0.00
    -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false
    -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $20.00
  assertion result.net_real_estate_income = $80.00

#[test]
declaration scope Test_BI07_Umbral_Seguro_300:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome
scope Test_BI07_Umbral_Seguro_300:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem {
    -- use: HousingUnderUrbanLeaseAct -- gross_income: $1,000.00 -- financing_expenses: $0.00
    -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $300.01 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false
    -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.net_real_estate_income = $400.00

#[test]
declaration scope Test_BI07_Lista_Vacia:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome
scope Test_BI07_Lista_Vacia:
  definition result.real_estate_items equals []
  assertion result.net_real_estate_income = $0.00

#[test]
declaration scope Test_BI07_Bonificacion_70:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome
scope Test_BI07_Bonificacion_70:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem {
    -- use: HousingInPublicProgrammes -- gross_income: $100.00 -- financing_expenses: $0.00
    -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false
    -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $70.00
  assertion result.net_real_estate_income = $30.00

#[test]
declaration scope Test_BI07_Integracion_300000:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome
scope Test_BI07_Integracion_300000:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem {
    -- use: OtherRealEstate -- gross_income: $300,000.01 -- financing_expenses: $0.00
    -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false
    -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.net_real_estate_income = $150,000.01

#[test]
declaration scope Test_BI07_Umbral_Integracion_299999_99:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome
scope Test_BI07_Umbral_Integracion_299999_99:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem {
    -- use: OtherRealEstate -- gross_income: $299,999.99 -- financing_expenses: $0.00
    -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false
    -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.net_real_estate_income = $150,000.00

#[test]
declaration scope Test_BI07_Umbral_Integracion_300000_00:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome
scope Test_BI07_Umbral_Integracion_300000_00:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem {
    -- use: OtherRealEstate -- gross_income: $300,000.00 -- financing_expenses: $0.00
    -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false
    -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.net_real_estate_income = $150,000.00

#[test]
declaration scope Test_BI07_Seguros_Frontera:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome
scope Test_BI07_Seguros_Frontera:
  definition result.real_estate_items equals [
    Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct
      -- gross_income: $1,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00
      -- credit_insurance_premiums: $299.99 -- necessary_expenses: $0.00 -- deterioration: $0.00
      -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false
      -- real_right_of_use: false };
    Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct
      -- gross_income: $1,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00
      -- credit_insurance_premiums: $300.00 -- necessary_expenses: $0.00 -- deterioration: $0.00
      -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false
      -- real_right_of_use: false };
    Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct
      -- gross_income: $1,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00
      -- credit_insurance_premiums: $300.01 -- necessary_expenses: $0.00 -- deterioration: $0.00
      -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false
      -- real_right_of_use: false }]
  assertion result.net_real_estate_income = $1,200.01

```
