> Using Isd_illes_balears_donation_tariff
> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# W8-IB-25 · ISD 2026 · Illes Balears · Donaciones · escala y cuota corregida

Arts. 51 y 52. Los céntimos contiguos a cada corte conservan la cuota publicada al redondear. Sobre una íntegra de 6.800 €, el paso de 1 a 1,05 genera 340 € de diferencia. A un céntimo del corte se corrigen 339,99 €.

La matriz separa las dos columnas de III. Se excluyen del patrimonio los bienes acumulados ya gravados y se corrige el salto antes de imputar la cuota a la base actual.

```catala
#[test]
declaration scope Test_IB25_Base0Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base0Below_Oracle:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_IB25_Base0At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base0At_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_IB25_Base0Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base0Above_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_IB25_Base8000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base8000Below_Oracle:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.theoretical_taxable_base equals $7,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00
```

```catala
#[test]
declaration scope Test_IB25_Base8000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base8000At_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00
```

```catala
#[test]
declaration scope Test_IB25_Base8000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base8000Above_Oracle:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.theoretical_taxable_base equals $8,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00
```

```catala
#[test]
declaration scope Test_IB25_Base16000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base16000Below_Oracle:
  definition result.reduced_taxable_base equals $15,999.99
  definition result.theoretical_taxable_base equals $15,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,292.00
```

```catala
#[test]
declaration scope Test_IB25_Base16000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base16000At_Oracle:
  definition result.reduced_taxable_base equals $16,000.00
  definition result.theoretical_taxable_base equals $16,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,292.00
```

```catala
#[test]
declaration scope Test_IB25_Base16000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base16000Above_Oracle:
  definition result.reduced_taxable_base equals $16,000.01
  definition result.theoretical_taxable_base equals $16,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,292.00
```

```catala
#[test]
declaration scope Test_IB25_Base24000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base24000Below_Oracle:
  definition result.reduced_taxable_base equals $23,999.99
  definition result.theoretical_taxable_base equals $23,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,040.00
```

```catala
#[test]
declaration scope Test_IB25_Base24000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base24000At_Oracle:
  definition result.reduced_taxable_base equals $24,000.00
  definition result.theoretical_taxable_base equals $24,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,040.00
```

```catala
#[test]
declaration scope Test_IB25_Base24000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base24000Above_Oracle:
  definition result.reduced_taxable_base equals $24,000.01
  definition result.theoretical_taxable_base equals $24,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,040.00
```

```catala
#[test]
declaration scope Test_IB25_Base32000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base32000Below_Oracle:
  definition result.reduced_taxable_base equals $31,999.99
  definition result.theoretical_taxable_base equals $31,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,856.00
```

```catala
#[test]
declaration scope Test_IB25_Base32000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base32000At_Oracle:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.theoretical_taxable_base equals $32,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,856.00
```

```catala
#[test]
declaration scope Test_IB25_Base32000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base32000Above_Oracle:
  definition result.reduced_taxable_base equals $32,000.01
  definition result.theoretical_taxable_base equals $32,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,856.00
```

```catala
#[test]
declaration scope Test_IB25_Base40000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base40000Below_Oracle:
  definition result.reduced_taxable_base equals $39,999.99
  definition result.theoretical_taxable_base equals $39,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,740.00
```

```catala
#[test]
declaration scope Test_IB25_Base40000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base40000At_Oracle:
  definition result.reduced_taxable_base equals $40,000.00
  definition result.theoretical_taxable_base equals $40,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,740.00
```

```catala
#[test]
declaration scope Test_IB25_Base40000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base40000Above_Oracle:
  definition result.reduced_taxable_base equals $40,000.01
  definition result.theoretical_taxable_base equals $40,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,740.00
```

```catala
#[test]
declaration scope Test_IB25_Base48000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base48000Below_Oracle:
  definition result.reduced_taxable_base equals $47,999.99
  definition result.theoretical_taxable_base equals $47,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,692.00
```

```catala
#[test]
declaration scope Test_IB25_Base48000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base48000At_Oracle:
  definition result.reduced_taxable_base equals $48,000.00
  definition result.theoretical_taxable_base equals $48,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,692.00
```

```catala
#[test]
declaration scope Test_IB25_Base48000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base48000Above_Oracle:
  definition result.reduced_taxable_base equals $48,000.01
  definition result.theoretical_taxable_base equals $48,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,692.00
```

```catala
#[test]
declaration scope Test_IB25_Base56000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base56000Below_Oracle:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.theoretical_taxable_base equals $55,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $5,712.00
```

```catala
#[test]
declaration scope Test_IB25_Base56000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base56000At_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $5,712.00
```

```catala
#[test]
declaration scope Test_IB25_Base56000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base56000Above_Oracle:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.theoretical_taxable_base equals $56,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $5,712.00
```

```catala
#[test]
declaration scope Test_IB25_Base64000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base64000Below_Oracle:
  definition result.reduced_taxable_base equals $63,999.99
  definition result.theoretical_taxable_base equals $63,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00
```

```catala
#[test]
declaration scope Test_IB25_Base64000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base64000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $0.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $8,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $16,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $24,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $32,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $40,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $48,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $56,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $64,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $72,000.00
      -- bracket_width: Present content $8,000.00
      -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $80,000.00
      -- bracket_width: Present content $40,000.00
      -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $120,000.00
      -- bracket_width: Present content $40,000.00
      -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $160,000.00
      -- bracket_width: Present content $80,000.00
      -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $240,000.00
      -- bracket_width: Present content $160,000.00
      -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $400,000.00
      -- bracket_width: Present content $400,000.00
      -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $800,000.00
      -- bracket_width: Absent
      -- applicable_rate: 34.00% }
  ]
```

```catala
#[test]
declaration scope Test_IB25_Base64000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base64000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.01
  definition result.theoretical_taxable_base equals $64,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00
```

```catala
#[test]
declaration scope Test_IB25_Base72000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base72000Below_Oracle:
  definition result.reduced_taxable_base equals $71,999.99
  definition result.theoretical_taxable_base equals $71,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,956.00
```

```catala
#[test]
declaration scope Test_IB25_Base72000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base72000At_Oracle:
  definition result.reduced_taxable_base equals $72,000.00
  definition result.theoretical_taxable_base equals $72,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,956.00
```

```catala
#[test]
declaration scope Test_IB25_Base72000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base72000Above_Oracle:
  definition result.reduced_taxable_base equals $72,000.01
  definition result.theoretical_taxable_base equals $72,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,956.00
```

```catala
#[test]
declaration scope Test_IB25_Base80000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base80000Below_Oracle:
  definition result.reduced_taxable_base equals $79,999.99
  definition result.theoretical_taxable_base equals $79,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,180.00
```

```catala
#[test]
declaration scope Test_IB25_Base80000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base80000At_Oracle:
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,180.00
```

```catala
#[test]
declaration scope Test_IB25_Base80000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base80000Above_Oracle:
  definition result.reduced_taxable_base equals $80,000.01
  definition result.theoretical_taxable_base equals $80,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,180.00
```

```catala
#[test]
declaration scope Test_IB25_Base120000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base120000Below_Oracle:
  definition result.reduced_taxable_base equals $119,999.99
  definition result.theoretical_taxable_base equals $119,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,640.00
```

```catala
#[test]
declaration scope Test_IB25_Base120000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base120000At_Oracle:
  definition result.reduced_taxable_base equals $120,000.00
  definition result.theoretical_taxable_base equals $120,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,640.00
```

```catala
#[test]
declaration scope Test_IB25_Base120000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base120000Above_Oracle:
  definition result.reduced_taxable_base equals $120,000.01
  definition result.theoretical_taxable_base equals $120,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,640.00
```

```catala
#[test]
declaration scope Test_IB25_Base160000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base160000Below_Oracle:
  definition result.reduced_taxable_base equals $159,999.99
  definition result.theoretical_taxable_base equals $159,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $23,120.00
```

```catala
#[test]
declaration scope Test_IB25_Base160000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base160000At_Oracle:
  definition result.reduced_taxable_base equals $160,000.00
  definition result.theoretical_taxable_base equals $160,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $23,120.00
```

```catala
#[test]
declaration scope Test_IB25_Base160000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base160000Above_Oracle:
  definition result.reduced_taxable_base equals $160,000.01
  definition result.theoretical_taxable_base equals $160,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $23,120.00
```

```catala
#[test]
declaration scope Test_IB25_Base240000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base240000Below_Oracle:
  definition result.reduced_taxable_base equals $239,999.99
  definition result.theoretical_taxable_base equals $239,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $40,120.00
```

```catala
#[test]
declaration scope Test_IB25_Base240000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base240000At_Oracle:
  definition result.reduced_taxable_base equals $240,000.00
  definition result.theoretical_taxable_base equals $240,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $40,120.00
```

```catala
#[test]
declaration scope Test_IB25_Base240000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base240000Above_Oracle:
  definition result.reduced_taxable_base equals $240,000.01
  definition result.theoretical_taxable_base equals $240,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $40,120.00
```

```catala
#[test]
declaration scope Test_IB25_Base400000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base400000Below_Oracle:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.theoretical_taxable_base equals $399,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $80,920.00
```

```catala
#[test]
declaration scope Test_IB25_Base400000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base400000At_Oracle:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $80,920.00
```

```catala
#[test]
declaration scope Test_IB25_Base400000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base400000Above_Oracle:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.theoretical_taxable_base equals $400,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $80,920.00
```

```catala
#[test]
declaration scope Test_IB25_Base800000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base800000Below_Oracle:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.theoretical_taxable_base equals $799,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $199,920.00
```

```catala
#[test]
declaration scope Test_IB25_Base800000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base800000At_Oracle:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $199,920.00
```

```catala
#[test]
declaration scope Test_IB25_Base800000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Base800000Above_Oracle:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.theoretical_taxable_base equals $800,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $199,920.00
```

```catala
#[test]
declaration scope Test_IB25_OpenBracket_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_OpenBracket_Oracle:
  definition result.reduced_taxable_base equals $801,000.00
  definition result.theoretical_taxable_base equals $801,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $200,260.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $200,260.00
```

```catala
#[test]
declaration scope Test_IB25_NoCurrentBase_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_NoCurrentBase_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_IB25_NoTheoreticalBase_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_NoTheoreticalBase_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_IB25_Wealth400000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth400000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00
```

```catala
#[test]
declaration scope Test_IB25_Wealth400000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth400000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00
```

```catala
#[test]
declaration scope Test_IB25_Wealth400000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth400000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $339.99
  assertion result.tax_liability = $6,800.01
```

```catala
#[test]
declaration scope Test_IB25_Wealth2000000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth2000000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,140.00
```

```catala
#[test]
declaration scope Test_IB25_Wealth2000000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth2000000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,140.00
```

```catala
#[test]
declaration scope Test_IB25_Wealth2000000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth2000000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.10
  assertion result.excess_reduction = $339.99
  assertion result.tax_liability = $7,140.01
```

```catala
#[test]
declaration scope Test_IB25_Wealth4000000Below_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth4000000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.10
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,480.00
```

```catala
#[test]
declaration scope Test_IB25_Wealth4000000At_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth4000000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.10
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,480.00
```

```catala
#[test]
declaration scope Test_IB25_Wealth4000000Above_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Wealth4000000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.20
  assertion result.excess_reduction = $679.99
  assertion result.tax_liability = $7,480.01
```

```catala
#[test]
declaration scope Test_IB25_Row1GroupII_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row1GroupII_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00
```

```catala
#[test]
declaration scope Test_IB25_Row1GroupIII_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row1GroupIII_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $10,799.76
```

```catala
#[test]
declaration scope Test_IB25_Row1GroupIIIAffinity_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row1GroupIIIAffinity_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.9500
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $13,260.00
```

```catala
#[test]
declaration scope Test_IB25_Row1GroupIV_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row1GroupIV_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $13,600.00
```

```catala
#[test]
declaration scope Test_IB25_Row2GroupII_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row2GroupII_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $500,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,140.00
```

```catala
#[test]
declaration scope Test_IB25_Row2GroupIII_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row2GroupIII_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $500,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $11,339.68
```

```catala
#[test]
declaration scope Test_IB25_Row2GroupIIIAffinity_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row2GroupIIIAffinity_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $500,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $13,600.00
```

```catala
#[test]
declaration scope Test_IB25_Row2GroupIV_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row2GroupIV_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $500,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.10
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $14,280.00
```

```catala
#[test]
declaration scope Test_IB25_Row3GroupII_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row3GroupII_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.10
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,480.00
```

```catala
#[test]
declaration scope Test_IB25_Row3GroupIII_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row3GroupIII_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $11,880.28
```

```catala
#[test]
declaration scope Test_IB25_Row3GroupIIIAffinity_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row3GroupIIIAffinity_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.1000
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $14,280.00
```

```catala
#[test]
declaration scope Test_IB25_Row3GroupIV_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row3GroupIV_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.20
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $14,960.00
```

```catala
#[test]
declaration scope Test_IB25_Row4GroupII_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row4GroupII_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.20
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $8,160.00
```

```catala
#[test]
declaration scope Test_IB25_Row4GroupIII_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row4GroupIII_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $12,960.12
```

```catala
#[test]
declaration scope Test_IB25_Row4GroupIIIAffinity_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row4GroupIIIAffinity_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.3000
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,640.00
```

```catala
#[test]
declaration scope Test_IB25_Row4GroupIV_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_Row4GroupIV_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.40
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $16,320.00
```

```catala
#[test]
declaration scope Test_IB25_PriorGifts_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_PriorGifts_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $500,000.00
  definition result.prior_taxed_gifts equals $100,000.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00
```

```catala
#[test]
declaration scope Test_IB25_JumpBelow_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_JumpBelow_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $400,339.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.01
  assertion result.tax_liability = $7,139.99
```

```catala
#[test]
declaration scope Test_IB25_JumpAt_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_JumpAt_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $400,340.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,140.00
```

```catala
#[test]
declaration scope Test_IB25_JumpAbove_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_JumpAbove_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $400,340.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,140.00
```

```catala
#[test]
declaration scope Test_IB25_BloodJump_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_BloodJump_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.excess_reduction = $539.91
  assertion result.tax_liability = $10,799.77
```

```catala
#[test]
declaration scope Test_IB25_AffinityJump_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_AffinityJump_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.10
  assertion result.excess_reduction = $679.99
  assertion result.tax_liability = $13,600.01
```

```catala
#[test]
declaration scope Test_IB25_GroupIVJump_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_GroupIVJump_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 2.40
  assertion result.excess_reduction = $1,359.99
  assertion result.tax_liability = $14,960.01
```

```catala
#[test]
declaration scope Test_IB25_HalfCurrent_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_HalfCurrent_Oracle:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,400.00
```

```catala
#[test]
declaration scope Test_IB25_JumpBeforeAllocation_Oracle:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_IB25_JumpBeforeAllocation_Oracle:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $400,100.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $240.00
  assertion result.tax_liability = $3,450.00
```
