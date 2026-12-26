> Using Bizkaia_real_estate_income

# Oracle — W2-BI-07

Casos calculados desde los arts. 30, 31 y 32 de la NF 13/2013 de Bizkaia.

```catala
#[test]
declaration scope Test_W2BI07_Bizkaia_Empty_List:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Empty_List:
  definition result.real_estate_items equals []
  assertion result.net_real_estate_income = $0.00
  assertion result.real_estate_bonification = $0.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Percentage_Boundaries:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Percentage_Boundaries:
  definition result.real_estate_items equals [
    Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingNotInProgrammes -- gross_income: $100.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false };
    Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $100.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false };
    Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingInPublicProgrammes -- gross_income: $100.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false };
    Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingInTensionedMarketArea -- gross_income: $100.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }
  ]
  assertion result.real_estate_bonification = $190.00
  assertion result.net_real_estate_income = $210.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Insurance_Cap_300_Euros:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Insurance_Cap_300_Euros:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $1,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $300.01 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $300.00
  assertion result.net_real_estate_income = $400.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Integration_Cap_300000:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Integration_Cap_300000:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $300,000.01 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.net_real_estate_income = $150,000.01
  assertion result.real_estate_bonification = $0.00

#[test]
declaration scope Test_W2BI07_Bizkaia_20_Zero:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_20_Zero:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingNotInProgrammes -- gross_income: $0.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $0.00

#[test]
declaration scope Test_W2BI07_Bizkaia_20_Below:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_20_Below:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingNotInProgrammes -- gross_income: $19.99 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $4.00
  assertion result.net_real_estate_income = $15.99

#[test]
declaration scope Test_W2BI07_Bizkaia_20_At:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_20_At:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingNotInProgrammes -- gross_income: $20.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $4.00
  assertion result.net_real_estate_income = $16.00

#[test]
declaration scope Test_W2BI07_Bizkaia_20_Above:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_20_Above:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingNotInProgrammes -- gross_income: $20.01 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $4.00
  assertion result.net_real_estate_income = $16.01

#[test]
declaration scope Test_W2BI07_Bizkaia_30_Zero:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_30_Zero:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $0.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $0.00

#[test]
declaration scope Test_W2BI07_Bizkaia_30_Below:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_30_Below:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $29.99 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $9.00
  assertion result.net_real_estate_income = $20.99

#[test]
declaration scope Test_W2BI07_Bizkaia_30_At:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_30_At:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $30.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $9.00
  assertion result.net_real_estate_income = $21.00

#[test]
declaration scope Test_W2BI07_Bizkaia_30_Above:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_30_Above:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $30.01 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $9.00
  assertion result.net_real_estate_income = $21.01

#[test]
declaration scope Test_W2BI07_Bizkaia_70_Zero:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_70_Zero:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingInPublicProgrammes -- gross_income: $0.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $0.00

#[test]
declaration scope Test_W2BI07_Bizkaia_70_Below:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_70_Below:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingInPublicProgrammes -- gross_income: $69.99 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $48.99
  assertion result.net_real_estate_income = $21.00

#[test]
declaration scope Test_W2BI07_Bizkaia_70_At:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_70_At:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingInPublicProgrammes -- gross_income: $70.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $49.00
  assertion result.net_real_estate_income = $21.00

#[test]
declaration scope Test_W2BI07_Bizkaia_70_Above:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_70_Above:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingInPublicProgrammes -- gross_income: $70.01 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $49.01
  assertion result.net_real_estate_income = $21.00

#[test]
declaration scope Test_W2BI07_Bizkaia_60_Zero:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_60_Zero:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $0.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $0.00

#[test]
declaration scope Test_W2BI07_Bizkaia_60_Below:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_60_Below:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $59.99 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $35.99

#[test]
declaration scope Test_W2BI07_Bizkaia_60_At:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_60_At:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $60.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $36.00

#[test]
declaration scope Test_W2BI07_Bizkaia_60_Above:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_60_Above:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $60.01 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $36.01

#[test]
declaration scope Test_W2BI07_Bizkaia_50_Zero:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_50_Zero:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $0.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $0.00

#[test]
declaration scope Test_W2BI07_Bizkaia_50_Below:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_50_Below:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $49.99 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $25.00

#[test]
declaration scope Test_W2BI07_Bizkaia_50_At:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_50_At:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $50.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $25.00

#[test]
declaration scope Test_W2BI07_Bizkaia_50_Above:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_50_Above:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $50.01 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $25.01

#[test]
declaration scope Test_W2BI07_Bizkaia_Insurance_Zero:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Insurance_Zero:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $1,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $300.00
  assertion result.net_real_estate_income = $700.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Insurance_Below:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Insurance_Below:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $1,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $299.99 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $300.00
  assertion result.net_real_estate_income = $400.01

#[test]
declaration scope Test_W2BI07_Bizkaia_Insurance_At:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Insurance_At:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $1,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $300.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $300.00
  assertion result.net_real_estate_income = $400.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Insurance_Above:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Insurance_Above:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: HousingUnderUrbanLeaseAct -- gross_income: $1,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $300.01 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $300.00
  assertion result.net_real_estate_income = $400.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Annual_Cap_Zero:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Annual_Cap_Zero:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $0.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $0.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Annual_Cap_Below:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Annual_Cap_Below:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $299,999.99 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $150,000.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Annual_Cap_At:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Annual_Cap_At:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $300,000.00 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $150,000.00

#[test]
declaration scope Test_W2BI07_Bizkaia_Annual_Cap_Above:
  output result scope Bizkaia_real_estate_income.BizkaiaRealEstateIncome

scope Test_W2BI07_Bizkaia_Annual_Cap_Above:
  definition result.real_estate_items equals [Bizkaia_real_estate_income.BizkaiaRealEstateItem { -- use: OtherRealEstate -- gross_income: $300,000.01 -- financing_expenses: $0.00 -- exempt_subsidies: $0.00 -- credit_insurance_premiums: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- real_right_of_use: false }]
  assertion result.real_estate_bonification = $0.00
  assertion result.net_real_estate_income = $150,000.01
```
