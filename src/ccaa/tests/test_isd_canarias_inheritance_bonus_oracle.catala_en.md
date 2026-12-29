> Using Isd_canarias_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-CA-09 · Oracle · Sucesiones · bonificación de la cuota

BOC-j-2009-90008, arts. 24 ter. ADR 083, §§ 1, 2 y 7.

El grupo III participa en la bonificación y el IV queda fuera. La fracción elegible distingue los seguros acumulados. El historial de cuatro años llega agregado. La cuota de 10,01 € repartida a un tercio produce 3,34 € de cuota, 3,33 € de bonificación y 0,00 € de neto tras redondear cada salida por separado.

## Acumulación de liquidables ya filtradas por el llamador

```catala
#[test]
declaration scope Test_W8_CA_09_NoHistory_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation
scope Test_W8_CA_09_NoHistory_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $1,000.00

#[test]
declaration scope Test_W8_CA_09_ZeroBase_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation
scope Test_W8_CA_09_ZeroBase_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00

#[test]
declaration scope Test_W8_CA_09_OneCent_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation
scope Test_W8_CA_09_OneCent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01

#[test]
declaration scope Test_W8_CA_09_HistoryOnly_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation
scope Test_W8_CA_09_HistoryOnly_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $2,000.00
  assertion result.theoretical_taxable_base = $2,000.00

#[test]
declaration scope Test_W8_CA_09_History_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation
scope Test_W8_CA_09_History_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $2,000.00
  assertion result.theoretical_taxable_base = $3,000.00

# A 30-06-2026 entran 100 € de 30-06-2022 y 250 € de 01-07-2022. Quedan fuera 400 € de 29-06-2022.
#[test]
declaration scope Test_W8_CA_09_FourYearHistory_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation
scope Test_W8_CA_09_FourYearHistory_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals ($100.00 + $250.00)
  assertion result.theoretical_taxable_base = $1,350.00

# Rectificación de −0,01 € en el agregado histórico.
#[test]
declaration scope Test_W8_CA_09_CorrectedHistory_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceAccumulation
scope Test_W8_CA_09_CorrectedHistory_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals ($2,000.00 + (-$0.01))
  assertion result.theoretical_taxable_base = $2,999.99
```

## Cuota actual, bonificación y saldo

```catala
#[test]
declaration scope Test_W8_CA_09_Group1_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_Group1_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_W8_CA_09_Group2_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_Group2_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_W8_CA_09_Group3_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_Group3_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.90
  assertion result.net_tax = $0.10

#[test]
declaration scope Test_W8_CA_09_Group4_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_Group4_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8_CA_09_ZeroDivisor_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_ZeroDivisor_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8_CA_09_OnlyPriorBase_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_OnlyPriorBase_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8_CA_09_FractionalTax_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_FractionalTax_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $10.01
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $10.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $3.34
  assertion result.regional_bonus_amount = $3.33
  assertion result.net_tax = $0.00

# (200 × 1,5 − 20) × 1/4 = 70 €.
#[test]
declaration scope Test_W8_CA_09_Excess_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_Excess_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $200.00
  definition result.multiplier_coefficient equals 1.5
  definition result.excess_reduction equals $20.00
  definition result.state_tax_liability equals $280.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $70.00
  assertion result.regional_bonus_amount = $69.93
  assertion result.net_tax = $0.07

#[test]
declaration scope Test_W8_CA_09_CappedAtBalance_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_CappedAtBalance_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $20.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8_CA_09_NoBalance_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_NoBalance_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 1.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8_CA_09_PartialInsurance_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_PartialInsurance_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $20.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 0.5
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $49.95
  assertion result.net_tax = $30.05

#[test]
declaration scope Test_W8_CA_09_NoEligiblePart_Oracle:
  output result scope Isd_canarias_inheritance_bonus.IsdCanariasInheritanceSettlement
scope Test_W8_CA_09_NoEligiblePart_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.eligible_inheritance_share equals 0.0
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```
