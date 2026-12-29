> Using Isd_canarias_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-CA-15 · Oracle · Donaciones · documento e histórico

BOC-j-2009-90008, arts. 26 sexies. ADR 083, §§ 1, 2 y 7.

El documento público se dispensa para el seguro que tributa como donación. Se prueba el trienio del mismo bien de fecha a fecha y la adquisición sucesoria intermedia. La cuota de 10,01 € repartida a un tercio produce 3,34 € de cuota, 3,33 € de bonificación y 0,00 € de neto tras redondear cada salida por separado.

## Acumulación de liquidables ya filtradas por el llamador

```catala
#[test]
declaration scope Test_W8_CA_15_NoHistory_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation
scope Test_W8_CA_15_NoHistory_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $1,000.00

#[test]
declaration scope Test_W8_CA_15_ZeroBase_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation
scope Test_W8_CA_15_ZeroBase_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00

#[test]
declaration scope Test_W8_CA_15_OneCent_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation
scope Test_W8_CA_15_OneCent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01

#[test]
declaration scope Test_W8_CA_15_HistoryOnly_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation
scope Test_W8_CA_15_HistoryOnly_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $2,000.00
  assertion result.theoretical_taxable_base = $2,000.00

#[test]
declaration scope Test_W8_CA_15_History_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation
scope Test_W8_CA_15_History_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $2,000.00
  assertion result.theoretical_taxable_base = $3,000.00

# A 30-06-2026 entran 100 € de 30-06-2023 y 250 € de 01-07-2023. Quedan fuera 400 € de 29-06-2023.
#[test]
declaration scope Test_W8_CA_15_TriennialHistory_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation
scope Test_W8_CA_15_TriennialHistory_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals ($100.00 + $250.00)
  assertion result.theoretical_taxable_base = $1,350.00

# Rectificación de −0,01 € en el agregado histórico.
#[test]
declaration scope Test_W8_CA_15_CorrectedHistory_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationAccumulation
scope Test_W8_CA_15_CorrectedHistory_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals ($2,000.00 + (-$0.01))
  assertion result.theoretical_taxable_base = $2,999.99
```

## Cuota actual, bonificación y saldo

```catala
#[test]
declaration scope Test_W8_CA_15_Group1_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Group1_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_W8_CA_15_Group2_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Group2_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_W8_CA_15_Group3_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Group3_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8_CA_15_Group4_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Group4_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8_CA_15_ZeroDivisor_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_ZeroDivisor_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8_CA_15_OnlyPriorBase_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_OnlyPriorBase_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8_CA_15_FractionalTax_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_FractionalTax_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $10.01
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $10.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $3.34
  assertion result.regional_bonus_amount = $3.33
  assertion result.net_tax = $0.00

# (200 × 1,5 − 20) × 1/4 = 70 €.
#[test]
declaration scope Test_W8_CA_15_Excess_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Excess_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $200.00
  definition result.multiplier_coefficient equals 1.5
  definition result.excess_reduction equals $20.00
  definition result.state_tax_liability equals $280.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $70.00
  assertion result.regional_bonus_amount = $69.93
  assertion result.net_tax = $0.07

#[test]
declaration scope Test_W8_CA_15_CappedAtBalance_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_CappedAtBalance_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $20.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8_CA_15_NoBalance_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_NoBalance_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8_CA_15_Private_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Private_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals false
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8_CA_15_Insurance_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Insurance_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals false
  definition result.insurance_taxed_as_gift equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Absent
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_W8_CA_15_Expired_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Expired_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-06-29|
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_W8_CA_15_Anniversary_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Anniversary_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-06-30|
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8_CA_15_Within_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Within_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-07-01|
  definition result.intervening_inheritance_date equals Absent
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8_CA_15_Inherited_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_Inherited_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals true
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-07-01|
  definition result.intervening_inheritance_date equals Present content |2024-02-29|
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_W8_CA_15_InheritanceNoDeed_Oracle:
  output result scope Isd_canarias_donation_bonus.IsdCanariasDonationSettlement
scope Test_W8_CA_15_InheritanceNoDeed_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.public_document equals false
  definition result.insurance_taxed_as_gift equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.previous_bonus_date equals Present content |2023-07-01|
  definition result.intervening_inheritance_date equals Present content |2024-02-29|
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```
