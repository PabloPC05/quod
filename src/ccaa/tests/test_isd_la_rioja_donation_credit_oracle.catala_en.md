> Using Isd_la_rioja_donation_credit
> Using Isd_state_tariff_and_tax

# W8-LR-08 · ISD 2026 · La Rioja · Donaciones · parentesco y convivencia

Se comprueban la vía notarial y las dispensas por seguro o transferencia en plazo. La convivencia da acceso a la deducción sin alterar el coeficiente estatal.

## Artículo 30 LISD · Acumulación de bases liquidables

Para el devengo de 30 de junio de 2026 el expediente aporta el agregado computable. La operación del 29 de junio de 2023 queda fuera, la del 30 de junio y la del 1 de julio entran.

```catala
#[test]
declaration scope Test_W8LR08_AccumulationZero_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationAccumulation
scope Test_W8LR08_AccumulationZero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8LR08_AccumulationCent_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationAccumulation
scope Test_W8LR08_AccumulationCent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8LR08_AccumulationPreviousOnly_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationAccumulation
scope Test_W8LR08_AccumulationPreviousOnly_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $3,000.00
  assertion result.theoretical_taxable_base = $3,000.00
```

```catala
#[test]
declaration scope Test_W8LR08_AccumulationBeforeWindow_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationAccumulation
scope Test_W8LR08_AccumulationBeforeWindow_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W8LR08_AccumulationAnniversary_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationAccumulation
scope Test_W8LR08_AccumulationAnniversary_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $3,000.00
  assertion result.theoretical_taxable_base = $4,000.00
```

```catala
#[test]
declaration scope Test_W8LR08_AccumulationInsideWindow_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationAccumulation
scope Test_W8LR08_AccumulationInsideWindow_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $2,999.99
  assertion result.theoretical_taxable_base = $3,999.99
```

```catala
#[test]
declaration scope Test_W8LR08_AccumulationFractional_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationAccumulation
scope Test_W8LR08_AccumulationFractional_Oracle:
  definition result.reduced_taxable_base equals $1,001.00
  definition result.accumulated_previous_taxable_bases equals $2,999.00
  assertion result.theoretical_taxable_base = $4,000.00
```

## Liquidación · Tarifa estatal del 7,65 % en el primer tramo

Con 4.000 € teóricos, la íntegra es 306 €. En el prorrateo de 1.001 € con coeficiente 1,05, la cuota exacta de 80,405325 € deja un beneficio de 79,60 €.

```catala
#[test]
declaration scope Test_W8LR08_Zero_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Zero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8LR08_PreviousOnly_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_PreviousOnly_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8LR08_Cent_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Cent_Oracle:
  definition result.reduced_taxable_base equals $0.13
  definition result.theoretical_taxable_base equals $0.13
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $0.01
  assertion result.regional_deduction_amount = $0.01
  assertion result.net_tax = $0.00
  assertion result.net_tax - result.tax_liability = -$0.01
```

```catala
#[test]
declaration scope Test_W8LR08_GroupI_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_GroupI_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR08_GroupII_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_GroupII_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR08_GroupIII_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_GroupIII_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.5882
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $485.99
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $485.99
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $485.99
```

```catala
#[test]
declaration scope Test_W8LR08_GroupIV_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_GroupIV_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8LR08_Prorated_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Prorated_Oracle:
  definition result.reduced_taxable_base equals $1,001.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $321.30
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $80.41
  assertion result.regional_deduction_amount = $79.60
  assertion result.net_tax = $0.80
```

```catala
#[test]
declaration scope Test_W8LR08_Excess_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Excess_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $10.30
  definition result.state_tax_liability equals $311.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $77.75
  assertion result.regional_deduction_amount = $76.97
  assertion result.net_tax = $0.78
```

```catala
#[test]
declaration scope Test_W8LR08_StateFirst_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_StateFirst_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $1.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $2.06
```

```catala
#[test]
declaration scope Test_W8LR08_BalanceLimit_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BalanceLimit_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $296.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8LR08_Exhausted_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Exhausted_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $306.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $0.00
```

## Convivencia acreditada dentro de los quince años anteriores

```catala
#[test]
declaration scope Test_W8LR08_Care9_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Care9_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 9
  definition result.necessary_care_transfer equals true
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8LR08_Care10_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Care10_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 10
  definition result.necessary_care_transfer equals true
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $605.88
  assertion result.net_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8LR08_Care11_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Care11_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 11
  definition result.necessary_care_transfer equals true
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $605.88
  assertion result.net_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8LR08_Cohabitation10_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Cohabitation10_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 10
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8LR08_Cohabitation14_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Cohabitation14_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 14
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8LR08_Cohabitation15_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Cohabitation15_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 15
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $605.88
  assertion result.net_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8LR08_Care15_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_Care15_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 15
  definition result.necessary_care_transfer equals true
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $605.88
  assertion result.net_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8LR08_OverlapRelationshipAndCohabitation_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_OverlapRelationshipAndCohabitation_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 15
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

## Artículo 41 · Seguro y transferencia documentada sin escritura

```catala
#[test]
declaration scope Test_W8LR08_NotarialAbsent_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_NotarialAbsent_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_NotarialInsurance_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_NotarialInsurance_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals true
  definition result.cash_gift equals false
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR08_NotarialArticle12ProofMissing_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_NotarialArticle12ProofMissing_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals true
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_NotarialArticle12StatementMissing_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_NotarialArticle12StatementMissing_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals true
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_NotarialArticle12Both_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_NotarialArticle12Both_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals true
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR08_NotarialCashBoth_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_NotarialCashBoth_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR08_NotarialCashNeither_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_NotarialCashNeither_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals true
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_BankDayZero_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankDayZero_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 0
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR08_BankDay29_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankDay29_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 29
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR08_BankDay30_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankDay30_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 30
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR08_BankDay31_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankDay31_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 31
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_BankNoTransfer_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankNoTransfer_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals false
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 30
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_BankMissingReceiptOrDocument_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankMissingReceiptOrDocument_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals false
  definition result.business_days_to_filing equals 30
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_BankNoProof_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankNoProof_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 30
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_BankNoStatement_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankNoStatement_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 30
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_BankNotCash_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankNotCash_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals false
  definition result.article_12_assets equals true
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 30
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8LR08_BankCare_Oracle:
  output result scope Isd_la_rioja_donation_credit.IsdLaRiojaDonationSettlement
scope Test_W8LR08_BankCare_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 10
  definition result.necessary_care_transfer equals true
  definition result.notarial_document equals false
  definition result.insurance_with_distinct_beneficiary equals false
  definition result.cash_gift equals true
  definition result.article_12_assets equals false
  definition result.bank_transfer equals true
  definition result.receipt_and_private_document equals true
  definition result.business_days_to_filing equals 30
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $612.00
  assertion result.regional_deduction_amount = $605.88
  assertion result.net_tax = $6.12
```
