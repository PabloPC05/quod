> Using Isd_castilla_y_leon_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-CL-09 · ISD 2026 · Castilla y León · Donaciones · bonificación y procedencia

La bonificación del 99 % exige documento público para I y II. En dinero o bienes del artículo 12 IP se requieren tanto la prueba del origen como su manifestación.

## Artículo 30 LISD · Acumulación de bases liquidables

Para el devengo de 30 de junio de 2026 el expediente aporta el agregado computable. La operación del 29 de junio de 2023 queda fuera, la del 30 de junio y la del 1 de julio entran.

```catala
#[test]
declaration scope Test_W8CL09_AccumulationZero_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation
scope Test_W8CL09_AccumulationZero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8CL09_AccumulationCent_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation
scope Test_W8CL09_AccumulationCent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8CL09_AccumulationPreviousOnly_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation
scope Test_W8CL09_AccumulationPreviousOnly_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $3,000.00
  assertion result.theoretical_taxable_base = $3,000.00
```

```catala
#[test]
declaration scope Test_W8CL09_AccumulationBeforeWindow_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation
scope Test_W8CL09_AccumulationBeforeWindow_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W8CL09_AccumulationAnniversary_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation
scope Test_W8CL09_AccumulationAnniversary_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $3,000.00
  assertion result.theoretical_taxable_base = $4,000.00
```

```catala
#[test]
declaration scope Test_W8CL09_AccumulationInsideWindow_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation
scope Test_W8CL09_AccumulationInsideWindow_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $2,999.99
  assertion result.theoretical_taxable_base = $3,999.99
```

```catala
#[test]
declaration scope Test_W8CL09_AccumulationFractional_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation
scope Test_W8CL09_AccumulationFractional_Oracle:
  definition result.reduced_taxable_base equals $1,001.00
  definition result.accumulated_previous_taxable_bases equals $2,999.00
  assertion result.theoretical_taxable_base = $4,000.00
```

## Liquidación · Tarifa estatal del 7,65 % en el primer tramo

Con 4.000 € teóricos, la íntegra es 306 €. En el prorrateo de 1.001 € con coeficiente 1,05, la cuota exacta de 80,405325 € deja un beneficio de 79,60 €.

```catala
#[test]
declaration scope Test_W8CL09_Zero_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_Zero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8CL09_PreviousOnly_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_PreviousOnly_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8CL09_Cent_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_Cent_Oracle:
  definition result.reduced_taxable_base equals $0.13
  definition result.theoretical_taxable_base equals $0.13
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $0.01
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
  assertion result.net_tax - result.tax_liability = -$0.01
```

```catala
#[test]
declaration scope Test_W8CL09_GroupI_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_GroupI_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8CL09_GroupII_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_GroupII_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8CL09_GroupIII_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_GroupIII_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.5882
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $485.99
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $485.99
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $485.99
```

```catala
#[test]
declaration scope Test_W8CL09_GroupIV_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_GroupIV_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $612.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8CL09_Prorated_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_Prorated_Oracle:
  definition result.reduced_taxable_base equals $1,001.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $321.30
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $80.41
  assertion result.regional_bonus_amount = $79.60
  assertion result.net_tax = $0.80
```

```catala
#[test]
declaration scope Test_W8CL09_Excess_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_Excess_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $10.30
  definition result.state_tax_liability equals $311.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $77.75
  assertion result.regional_bonus_amount = $76.97
  assertion result.net_tax = $0.78
```

```catala
#[test]
declaration scope Test_W8CL09_StateFirst_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_StateFirst_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $1.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $2.06
```

```catala
#[test]
declaration scope Test_W8CL09_BalanceLimit_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_BalanceLimit_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $296.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8CL09_Exhausted_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_Exhausted_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $306.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

## Artículo 20 bis · Forma y origen de fondos

```catala
#[test]
declaration scope Test_W8CL09_DocumentPrivate_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_DocumentPrivate_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8CL09_DocumentCashPrivate_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_DocumentCashPrivate_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8CL09_DocumentCashNoProof_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_DocumentCashNoProof_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8CL09_DocumentCashNoStatement_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_DocumentCashNoStatement_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8CL09_DocumentCashNeither_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_DocumentCashNeither_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W8CL09_DocumentCashBoth_Oracle:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement
scope Test_W8CL09_DocumentCashBoth_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
```
