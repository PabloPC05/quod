> Using Bizkaia_exempt_income

# Oracle ciego — W2-BI-02 (art. 9 de la NF 13/2013)

Casos calculados manualmente desde `sources/ccaa/2026/bizkaia/NF-13-2013.md` y la spec congelada. Para cada límite, la renta pertinente se toma como íntegramente elegible; la exención es el menor entre el importe y el límite y el exceso gravable es el remanente.

## Límite $1,500.00 (DividendsAndProfitShares)
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DividendsAndProfitShares_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DividendsAndProfitShares_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DividendsAndProfitShares -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DividendsAndProfitShares_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DividendsAndProfitShares_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DividendsAndProfitShares -- gross_amount: $1,499.99 -- amount_destined_to_life_annuity: $1,499.99 }]
  assertion result.total_exempt_amount = $1,499.99
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DividendsAndProfitShares_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DividendsAndProfitShares_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DividendsAndProfitShares -- gross_amount: $1,500.00 -- amount_destined_to_life_annuity: $1,500.00 }]
  assertion result.total_exempt_amount = $1,500.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DividendsAndProfitShares_4:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DividendsAndProfitShares_4:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DividendsAndProfitShares -- gross_amount: $1,500.01 -- amount_destined_to_life_annuity: $1,500.01 }]
  assertion result.total_exempt_amount = $1,500.00
  assertion result.taxable_excess = $0.01
```
## Límite $60,100.00 (WorkPerformedAbroad)
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_WorkPerformedAbroad_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_WorkPerformedAbroad_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: WorkPerformedAbroad -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_WorkPerformedAbroad_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_WorkPerformedAbroad_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: WorkPerformedAbroad -- gross_amount: $60,099.99 -- amount_destined_to_life_annuity: $60,099.99 }]
  assertion result.total_exempt_amount = $60,099.99
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_WorkPerformedAbroad_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_WorkPerformedAbroad_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: WorkPerformedAbroad -- gross_amount: $60,100.00 -- amount_destined_to_life_annuity: $60,100.00 }]
  assertion result.total_exempt_amount = $60,100.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_WorkPerformedAbroad_4:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_WorkPerformedAbroad_4:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: WorkPerformedAbroad -- gross_amount: $60,100.01 -- amount_destined_to_life_annuity: $60,100.01 }]
  assertion result.total_exempt_amount = $60,100.00
  assertion result.taxable_excess = $0.01
```
## Límite $150,000.00 (DamagesIndemnityInsurance)
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $149,999.99 -- amount_destined_to_life_annuity: $149,999.99 }]
  assertion result.total_exempt_amount = $149,999.99
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $150,000.00 -- amount_destined_to_life_annuity: $150,000.00 }]
  assertion result.total_exempt_amount = $150,000.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_4:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_4:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $150,000.01 -- amount_destined_to_life_annuity: $150,000.01 }]
  assertion result.total_exempt_amount = $150,000.00
  assertion result.taxable_excess = $0.01
```
## Límite $187,272.00 (SeveranceIndemnity)
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_SeveranceIndemnity_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_SeveranceIndemnity_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: SeveranceIndemnity -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_SeveranceIndemnity_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_SeveranceIndemnity_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: SeveranceIndemnity -- gross_amount: $187,271.99 -- amount_destined_to_life_annuity: $187,271.99 }]
  assertion result.total_exempt_amount = $187,271.99
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_SeveranceIndemnity_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_SeveranceIndemnity_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: SeveranceIndemnity -- gross_amount: $187,272.00 -- amount_destined_to_life_annuity: $187,272.00 }]
  assertion result.total_exempt_amount = $187,272.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_SeveranceIndemnity_4:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_SeveranceIndemnity_4:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: SeveranceIndemnity -- gross_amount: $187,272.01 -- amount_destined_to_life_annuity: $187,272.01 }]
  assertion result.total_exempt_amount = $187,272.00
  assertion result.taxable_excess = $0.01
```
## Límite $200,000.00 (DamagesIndemnityInsurance)
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_200k_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_200k_1:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_200k_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_200k_2:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $199,999.99 -- amount_destined_to_life_annuity: $199,999.99 }]
  assertion result.total_exempt_amount = $199,999.99
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_200k_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_200k_3:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $200,000.00 -- amount_destined_to_life_annuity: $200,000.00 }]
  assertion result.total_exempt_amount = $200,000.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_200k_4:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_200k_4:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $200,000.01 -- amount_destined_to_life_annuity: $200,000.01 }]
  assertion result.total_exempt_amount = $200,000.00
  assertion result.taxable_excess = $0.01
```
## Límite $240,000.00 (LifeAnnuityOver65)
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_LifeAnnuityOver65_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_LifeAnnuityOver65_1:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: LifeAnnuityOver65 -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_LifeAnnuityOver65_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_LifeAnnuityOver65_2:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: LifeAnnuityOver65 -- gross_amount: $239,999.99 -- amount_destined_to_life_annuity: $239,999.99 }]
  assertion result.total_exempt_amount = $239,999.99
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_LifeAnnuityOver65_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_LifeAnnuityOver65_3:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: LifeAnnuityOver65 -- gross_amount: $240,000.00 -- amount_destined_to_life_annuity: $240,000.00 }]
  assertion result.total_exempt_amount = $240,000.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_LifeAnnuityOver65_4:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_LifeAnnuityOver65_4:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: LifeAnnuityOver65 -- gross_amount: $240,000.01 -- amount_destined_to_life_annuity: $240,000.01 }]
  assertion result.total_exempt_amount = $240,000.00
  assertion result.taxable_excess = $0.01
```
## Límite $300,000.00 (DamagesIndemnityInsurance)
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_300k_1:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_300k_1:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals true
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $0.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_300k_2:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_300k_2:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals true
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $299,999.99 -- amount_destined_to_life_annuity: $299,999.99 }]
  assertion result.total_exempt_amount = $299,999.99
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_300k_3:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_300k_3:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals true
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $300,000.00 -- amount_destined_to_life_annuity: $300,000.00 }]
  assertion result.total_exempt_amount = $300,000.00
  assertion result.taxable_excess = $0.00
```
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_300k_4:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_DamagesIndemnityInsurance_300k_4:
  definition result.permanently_unable_for_any_occupation equals true
  definition result.needs_assistance_of_another_person equals true
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: DamagesIndemnityInsurance -- gross_amount: $300,000.01 -- amount_destined_to_life_annuity: $300,000.01 }]
  assertion result.total_exempt_amount = $300,000.00
  assertion result.taxable_excess = $0.01
```
## Lista vacía

Sin percepciones de las clases enumeradas, no existe renta exenta ni exceso gravable.
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_ListaVacia:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_ListaVacia:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals []
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
## Importe negativo

Una magnitud negativa no constituye una renta percibida que el artículo 9 pueda eximir; el conjunto elegible queda en cero.
```catala
#[test]
declaration scope Test_W2BI02_Bizkaia_ImporteNegativo:
  output result scope Bizkaia_exempt_income.BizkaiaExemptIncome

scope Test_W2BI02_Bizkaia_ImporteNegativo:
  definition result.permanently_unable_for_any_occupation equals false
  definition result.needs_assistance_of_another_person equals false
  definition result.exempt_income_items equals [Bizkaia_exempt_income.BizkaiaExemptIncomeItem { -- kind: OtherExemptIncome -- gross_amount: -$1.00 -- amount_destined_to_life_annuity: $0.00 }]
  assertion result.total_exempt_amount = $0.00
  assertion result.taxable_excess = $0.00
```
