> Using Bizkaia_exempt_income
> Using Fiscal_types

# Tests de frontera — `Bizkaia_exempt_income` (W2-BI-02)

Umbrales comprobados con 0, u−0,01, u y u+0,01 para cada importe.

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_150_0:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_150_0:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_150_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_150_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $149,999.99 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $149,999.99
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_150_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_150_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $150,000.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $150,000.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_150_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_150_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $150,000.01 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $150,000.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_severance_187272_0:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_severance_187272_0:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: SeveranceIndemnity -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_severance_187272_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_severance_187272_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: SeveranceIndemnity -- gross_amount: $187,271.99 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $187,271.99
```

```catala
#[test]
declaration scope Test_BI_Exempt_severance_187272_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_severance_187272_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: SeveranceIndemnity -- gross_amount: $187,272.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $187,272.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_severance_187272_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_severance_187272_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: SeveranceIndemnity -- gross_amount: $187,272.01 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $187,272.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_200_0:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_200_0:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_200_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_200_1:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $199,999.99 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $199,999.99
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_200_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_200_2:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $200,000.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $200,000.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_200_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_200_3:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $200,000.01 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $200,000.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_life_annuity_240_0:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_life_annuity_240_0:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: LifeAnnuityOver65 -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_life_annuity_240_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_life_annuity_240_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: LifeAnnuityOver65 -- gross_amount: $239,999.99 -- amount_destined_to_life_annuity: $239,999.99 }]
  assertion result.total_exempt_amount = $239,999.99
```

```catala
#[test]
declaration scope Test_BI_Exempt_life_annuity_240_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_life_annuity_240_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: LifeAnnuityOver65 -- gross_amount: $240,000.00 -- amount_destined_to_life_annuity: $240,000.00 }]
  assertion result.total_exempt_amount = $240,000.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_life_annuity_240_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_life_annuity_240_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: LifeAnnuityOver65 -- gross_amount: $240,000.01 -- amount_destined_to_life_annuity: $240,000.01 }]
  assertion result.total_exempt_amount = $240,000.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_300_0:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_300_0:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals true
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_300_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_300_1:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals true
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $299,999.99 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $299,999.99
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_300_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_300_2:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals true
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $300,000.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $300,000.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_insurance_300_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_insurance_300_3:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals true
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $300,000.01 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $300,000.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_foreign_work_60100_0:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_foreign_work_60100_0:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: WorkPerformedAbroad -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_foreign_work_60100_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_foreign_work_60100_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: WorkPerformedAbroad -- gross_amount: $60,099.99 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $60,099.99
```

```catala
#[test]
declaration scope Test_BI_Exempt_foreign_work_60100_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_foreign_work_60100_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: WorkPerformedAbroad -- gross_amount: $60,100.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $60,100.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_foreign_work_60100_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_foreign_work_60100_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: WorkPerformedAbroad -- gross_amount: $60,100.01 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $60,100.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_dividends_1500_0:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_dividends_1500_0:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DividendsAndProfitShares -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_dividends_1500_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_dividends_1500_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DividendsAndProfitShares -- gross_amount: $1,499.99 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $1,499.99
```

```catala
#[test]
declaration scope Test_BI_Exempt_dividends_1500_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_dividends_1500_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DividendsAndProfitShares -- gross_amount: $1,500.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $1,500.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_dividends_1500_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_dividends_1500_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DividendsAndProfitShares -- gross_amount: $1,500.01 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $1,500.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_Empty:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_Empty:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals []
  assertion result.total_exempt_amount = $0.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_Singleton:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_Singleton:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: OtherExemptIncome -- gross_amount: $1.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $1.00
```

```catala
#[test]
declaration scope Test_BI_Exempt_Negative:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_BI_Exempt_Negative:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: OtherExemptIncome -- gross_amount: -$1.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
```
