> Using Bizkaia_settlement
> Using Fiscal_types

# Oracle ciego — W2-BI-29

Esperados calculados a mano desde el art. 95 y la disposición adicional vigesimocuarta fijados en `sources/ccaa/2026/bizkaia/NF-13-2013.md`. La cuota diferencial resta pagos a cuenta y, cuando proceda, el IRNR; el gravamen especial es el 3 % y solo está disponible con opción expresa y transmisión conjunta inferior a 10.000 euros.

```catala
#[test]
declaration scope Test_W2BI29_Gravamen_0_00_Optado:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy

scope Test_W2BI29_Gravamen_0_00_Optado:
  definition result.transmission_value_of_listed_securities equals $0.00
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_W2BI29_Gravamen_9_999_99_Optado:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy

scope Test_W2BI29_Gravamen_9_999_99_Optado:
  definition result.transmission_value_of_listed_securities equals $9,999.99
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $300.00

#[test]
declaration scope Test_W2BI29_Gravamen_9_999_99_NoOptado:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy

scope Test_W2BI29_Gravamen_9_999_99_NoOptado:
  definition result.transmission_value_of_listed_securities equals $9,999.99
  definition result.option_for_the_special_levy equals false
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_W2BI29_Gravamen_10_000_00_Optado:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy

scope Test_W2BI29_Gravamen_10_000_00_Optado:
  definition result.transmission_value_of_listed_securities equals $10,000.00
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_W2BI29_Gravamen_10_000_01_Optado:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy

scope Test_W2BI29_Gravamen_10_000_01_Optado:
  definition result.transmission_value_of_listed_securities equals $10,000.01
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_W2BI29_Gravamen_1_00_Optado:
  output result scope Bizkaia_settlement.BizkaiaListedSecuritiesSpecialLevy

scope Test_W2BI29_Gravamen_1_00_Optado:
  definition result.transmission_value_of_listed_securities equals -$1.00
  definition result.option_for_the_special_levy equals true
  assertion result.listed_securities_special_levy = $0.00

#[test]
declaration scope Test_W2BI29_CuotaDiferencial_5_000_00_1_000_00:
  output result scope Bizkaia_settlement.BizkaiaSettlement

scope Test_W2BI29_CuotaDiferencial_5_000_00_1_000_00:
  definition result.net_tax equals $5,000.00
  definition result.withholdings_and_payments_on_account equals $1,000.00
  definition result.non_resident_tax_paid_on_residence_change equals $0.00
  definition result.territory equals Bizkaia
  assertion result.differential_tax = $4,000.00
  assertion result.residence_territory = Basque content Bizkaia

#[test]
declaration scope Test_W2BI29_CuotaDiferencial_1_000_00_1_500_00:
  output result scope Bizkaia_settlement.BizkaiaSettlement

scope Test_W2BI29_CuotaDiferencial_1_000_00_1_500_00:
  definition result.net_tax equals $1,000.00
  definition result.withholdings_and_payments_on_account equals $1,500.00
  definition result.non_resident_tax_paid_on_residence_change equals $0.00
  definition result.territory equals Bizkaia
  assertion result.differential_tax = -$500.00
  assertion result.residence_territory = Basque content Bizkaia

#[test]
declaration scope Test_W2BI29_CuotaDiferencial_5_000_00_1_000_00_Con_IRNR:
  output result scope Bizkaia_settlement.BizkaiaSettlement

scope Test_W2BI29_CuotaDiferencial_5_000_00_1_000_00_Con_IRNR:
  definition result.net_tax equals $5,000.00
  definition result.withholdings_and_payments_on_account equals $1,000.00
  definition result.non_resident_tax_paid_on_residence_change equals $500.00
  definition result.territory equals Bizkaia
  assertion result.differential_tax = $3,500.00
  assertion result.residence_territory = Basque content Bizkaia
```
