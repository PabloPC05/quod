> Using Isd_illes_balears_inheritance_tariff
> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# W8-IB-13 · ISD 2026 · Illes Balears · Sucesiones · escala y cuota corregida

ADR 084 · CCAA_ILLES_BALEARS 33 · CCAA_ILLES_BALEARS 34

Se contrastan ambas escalas y las cuatro columnas de coeficientes. El límite patrimonial
pertenece al tramo inferior y el exceso se resta antes de imputar la cuota según la base
actual.

Los puntos de arranque proceden de las cuotas publicadas en el artículo 33. Al variar la base
un céntimo, la íntegra legal conserva su valor al céntimo. Para aislar los saltos del artículo
34 se fija una íntegra común de 6.800 €.

```catala
#[test]
declaration scope Test_W8IB13_General0Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General0Below_Oracle:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8IB13_General0At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General0At_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $8,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $16,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $32,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $40,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $56,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $64,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $72,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $80,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $160,000.00 -- bracket_width: Present content $80,000.00 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $240,000.00 -- bracket_width: Present content $160,000.00 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $400,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Absent -- applicable_rate: 34.00% }
  ])
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8IB13_General0Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General0Above_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8IB13_General8000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General8000Below_Oracle:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.theoretical_taxable_base equals $7,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $612.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $1,040.40)

#[test]
declaration scope Test_W8IB13_General8000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General8000At_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $612.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $1,040.40)

#[test]
declaration scope Test_W8IB13_General8000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General8000Above_Oracle:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.theoretical_taxable_base equals $8,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $612.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $1,040.40)

#[test]
declaration scope Test_W8IB13_General16000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General16000Below_Oracle:
  definition result.reduced_taxable_base equals $15,999.99
  definition result.theoretical_taxable_base equals $15,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $1,292.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $2,196.40)

#[test]
declaration scope Test_W8IB13_General16000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General16000At_Oracle:
  definition result.reduced_taxable_base equals $16,000.00
  definition result.theoretical_taxable_base equals $16,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $1,292.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $2,196.40)

#[test]
declaration scope Test_W8IB13_General16000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General16000Above_Oracle:
  definition result.reduced_taxable_base equals $16,000.01
  definition result.theoretical_taxable_base equals $16,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $1,292.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $2,196.40)

#[test]
declaration scope Test_W8IB13_General24000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General24000Below_Oracle:
  definition result.reduced_taxable_base equals $23,999.99
  definition result.theoretical_taxable_base equals $23,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $2,040.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $3,468.00)

#[test]
declaration scope Test_W8IB13_General24000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General24000At_Oracle:
  definition result.reduced_taxable_base equals $24,000.00
  definition result.theoretical_taxable_base equals $24,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $2,040.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $3,468.00)

#[test]
declaration scope Test_W8IB13_General24000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General24000Above_Oracle:
  definition result.reduced_taxable_base equals $24,000.01
  definition result.theoretical_taxable_base equals $24,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $2,040.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $3,468.00)

#[test]
declaration scope Test_W8IB13_General32000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General32000Below_Oracle:
  definition result.reduced_taxable_base equals $31,999.99
  definition result.theoretical_taxable_base equals $31,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $2,856.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $4,855.20)

#[test]
declaration scope Test_W8IB13_General32000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General32000At_Oracle:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.theoretical_taxable_base equals $32,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $2,856.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $4,855.20)

#[test]
declaration scope Test_W8IB13_General32000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General32000Above_Oracle:
  definition result.reduced_taxable_base equals $32,000.01
  definition result.theoretical_taxable_base equals $32,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $2,856.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $4,855.20)

#[test]
declaration scope Test_W8IB13_General40000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General40000Below_Oracle:
  definition result.reduced_taxable_base equals $39,999.99
  definition result.theoretical_taxable_base equals $39,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $3,740.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $6,358.00)

#[test]
declaration scope Test_W8IB13_General40000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General40000At_Oracle:
  definition result.reduced_taxable_base equals $40,000.00
  definition result.theoretical_taxable_base equals $40,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $3,740.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $6,358.00)

#[test]
declaration scope Test_W8IB13_General40000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General40000Above_Oracle:
  definition result.reduced_taxable_base equals $40,000.01
  definition result.theoretical_taxable_base equals $40,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $3,740.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $6,358.00)

#[test]
declaration scope Test_W8IB13_General48000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General48000Below_Oracle:
  definition result.reduced_taxable_base equals $47,999.99
  definition result.theoretical_taxable_base equals $47,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $4,692.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,976.40)

#[test]
declaration scope Test_W8IB13_General48000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General48000At_Oracle:
  definition result.reduced_taxable_base equals $48,000.00
  definition result.theoretical_taxable_base equals $48,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $4,692.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,976.40)

#[test]
declaration scope Test_W8IB13_General48000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General48000Above_Oracle:
  definition result.reduced_taxable_base equals $48,000.01
  definition result.theoretical_taxable_base equals $48,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $4,692.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,976.40)

#[test]
declaration scope Test_W8IB13_General56000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General56000Below_Oracle:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.theoretical_taxable_base equals $55,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $5,712.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $9,710.40)

#[test]
declaration scope Test_W8IB13_General56000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General56000At_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $5,712.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $9,710.40)

#[test]
declaration scope Test_W8IB13_General56000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General56000Above_Oracle:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.theoretical_taxable_base equals $56,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $5,712.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $9,710.40)

#[test]
declaration scope Test_W8IB13_General64000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General64000Below_Oracle:
  definition result.reduced_taxable_base equals $63,999.99
  definition result.theoretical_taxable_base equals $63,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_General64000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General64000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_General64000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General64000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.01
  definition result.theoretical_taxable_base equals $64,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_General72000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General72000Below_Oracle:
  definition result.reduced_taxable_base equals $71,999.99
  definition result.theoretical_taxable_base equals $71,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $7,956.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $13,525.20)

#[test]
declaration scope Test_W8IB13_General72000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General72000At_Oracle:
  definition result.reduced_taxable_base equals $72,000.00
  definition result.theoretical_taxable_base equals $72,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $7,956.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $13,525.20)

#[test]
declaration scope Test_W8IB13_General72000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General72000Above_Oracle:
  definition result.reduced_taxable_base equals $72,000.01
  definition result.theoretical_taxable_base equals $72,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $7,956.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $13,525.20)

#[test]
declaration scope Test_W8IB13_General80000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General80000Below_Oracle:
  definition result.reduced_taxable_base equals $79,999.99
  definition result.theoretical_taxable_base equals $79,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $9,180.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $15,606.00)

#[test]
declaration scope Test_W8IB13_General80000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General80000At_Oracle:
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $9,180.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $15,606.00)

#[test]
declaration scope Test_W8IB13_General80000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General80000Above_Oracle:
  definition result.reduced_taxable_base equals $80,000.01
  definition result.theoretical_taxable_base equals $80,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $9,180.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $15,606.00)

#[test]
declaration scope Test_W8IB13_General120000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General120000Below_Oracle:
  definition result.reduced_taxable_base equals $119,999.99
  definition result.theoretical_taxable_base equals $119,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $15,640.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $26,588.00)

#[test]
declaration scope Test_W8IB13_General120000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General120000At_Oracle:
  definition result.reduced_taxable_base equals $120,000.00
  definition result.theoretical_taxable_base equals $120,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $15,640.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $26,588.00)

#[test]
declaration scope Test_W8IB13_General120000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General120000Above_Oracle:
  definition result.reduced_taxable_base equals $120,000.01
  definition result.theoretical_taxable_base equals $120,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $15,640.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $26,588.00)

#[test]
declaration scope Test_W8IB13_General160000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General160000Below_Oracle:
  definition result.reduced_taxable_base equals $159,999.99
  definition result.theoretical_taxable_base equals $159,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $23,120.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $39,304.00)

#[test]
declaration scope Test_W8IB13_General160000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General160000At_Oracle:
  definition result.reduced_taxable_base equals $160,000.00
  definition result.theoretical_taxable_base equals $160,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $23,120.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $39,304.00)

#[test]
declaration scope Test_W8IB13_General160000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General160000Above_Oracle:
  definition result.reduced_taxable_base equals $160,000.01
  definition result.theoretical_taxable_base equals $160,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $23,120.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $39,304.00)

#[test]
declaration scope Test_W8IB13_General240000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General240000Below_Oracle:
  definition result.reduced_taxable_base equals $239,999.99
  definition result.theoretical_taxable_base equals $239,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $40,120.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $68,204.00)

#[test]
declaration scope Test_W8IB13_General240000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General240000At_Oracle:
  definition result.reduced_taxable_base equals $240,000.00
  definition result.theoretical_taxable_base equals $240,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $40,120.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $68,204.00)

#[test]
declaration scope Test_W8IB13_General240000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General240000Above_Oracle:
  definition result.reduced_taxable_base equals $240,000.01
  definition result.theoretical_taxable_base equals $240,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $40,120.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $68,204.00)

#[test]
declaration scope Test_W8IB13_General400000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General400000Below_Oracle:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.theoretical_taxable_base equals $399,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $80,920.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $137,564.00)

#[test]
declaration scope Test_W8IB13_General400000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General400000At_Oracle:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $80,920.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $137,564.00)

#[test]
declaration scope Test_W8IB13_General400000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General400000Above_Oracle:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.theoretical_taxable_base equals $400,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $80,920.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $137,564.00)

#[test]
declaration scope Test_W8IB13_General800000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General800000Below_Oracle:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.theoretical_taxable_base equals $799,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $199,920.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $339,864.00)

#[test]
declaration scope Test_W8IB13_General800000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General800000At_Oracle:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $199,920.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $339,864.00)

#[test]
declaration scope Test_W8IB13_General800000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_General800000Above_Oracle:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.theoretical_taxable_base equals $800,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $199,920.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $339,864.00)

#[test]
declaration scope Test_W8IB13_Special0Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special0Below_Oracle:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8IB13_Special0At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special0At_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $700,000.00 -- applicable_rate: 1% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $700,000.00 -- bracket_width: Present content $300,000.00 -- applicable_rate: 8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,000,000.00 -- bracket_width: Present content $1,000,000.00 -- applicable_rate: 11% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $2,000,000.00 -- bracket_width: Present content $1,000,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Absent -- applicable_rate: 20% }
  ])
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8IB13_Special0Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special0Above_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8IB13_Special700000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special700000Below_Oracle:
  definition result.reduced_taxable_base equals $699,999.99
  definition result.theoretical_taxable_base equals $699,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $7,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,000.00)

#[test]
declaration scope Test_W8IB13_Special700000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special700000At_Oracle:
  definition result.reduced_taxable_base equals $700,000.00
  definition result.theoretical_taxable_base equals $700,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $7,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,000.00)

#[test]
declaration scope Test_W8IB13_Special700000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special700000Above_Oracle:
  definition result.reduced_taxable_base equals $700,000.01
  definition result.theoretical_taxable_base equals $700,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $7,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,000.00)

#[test]
declaration scope Test_W8IB13_Special1000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special1000000Below_Oracle:
  definition result.reduced_taxable_base equals $999,999.99
  definition result.theoretical_taxable_base equals $999,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $31,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $31,000.00)

#[test]
declaration scope Test_W8IB13_Special1000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special1000000At_Oracle:
  definition result.reduced_taxable_base equals $1,000,000.00
  definition result.theoretical_taxable_base equals $1,000,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $31,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $31,000.00)

#[test]
declaration scope Test_W8IB13_Special1000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special1000000Above_Oracle:
  definition result.reduced_taxable_base equals $1,000,000.01
  definition result.theoretical_taxable_base equals $1,000,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $31,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $31,000.00)

#[test]
declaration scope Test_W8IB13_Special2000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special2000000Below_Oracle:
  definition result.reduced_taxable_base equals $1,999,999.99
  definition result.theoretical_taxable_base equals $1,999,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $141,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $141,000.00)

#[test]
declaration scope Test_W8IB13_Special2000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special2000000At_Oracle:
  definition result.reduced_taxable_base equals $2,000,000.00
  definition result.theoretical_taxable_base equals $2,000,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $141,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $141,000.00)

#[test]
declaration scope Test_W8IB13_Special2000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special2000000Above_Oracle:
  definition result.reduced_taxable_base equals $2,000,000.01
  definition result.theoretical_taxable_base equals $2,000,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $141,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $141,000.00)

#[test]
declaration scope Test_W8IB13_Special3000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special3000000Below_Oracle:
  definition result.reduced_taxable_base equals $2,999,999.99
  definition result.theoretical_taxable_base equals $2,999,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $291,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $291,000.00)

#[test]
declaration scope Test_W8IB13_Special3000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special3000000At_Oracle:
  definition result.reduced_taxable_base equals $3,000,000.00
  definition result.theoretical_taxable_base equals $3,000,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $291,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $291,000.00)

#[test]
declaration scope Test_W8IB13_Special3000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Special3000000Above_Oracle:
  definition result.reduced_taxable_base equals $3,000,000.01
  definition result.theoretical_taxable_base equals $3,000,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $291,000.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $291,000.00)

#[test]
declaration scope Test_W8IB13_GeneralLastRate_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_GeneralLastRate_Oracle:
  definition result.reduced_taxable_base equals $801,000.00
  definition result.theoretical_taxable_base equals $801,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $200,260.00)
  assertion (result.multiplier_coefficient = 1.7)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $340,442.00)

#[test]
declaration scope Test_W8IB13_SpecialLastRate_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_SpecialLastRate_Oracle:
  definition result.reduced_taxable_base equals $3,001,000.00
  definition result.theoretical_taxable_base equals $3,001,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $291,200.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $291,200.00)

#[test]
declaration scope Test_W8IB13_GroupOne_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_GroupOne_Oracle:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $15,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $15,000.00)

#[test]
declaration scope Test_W8IB13_DirectWealthZero_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealthZero_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $6,800.00)

#[test]
declaration scope Test_W8IB13_DirectWealth400000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth400000Below_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $6,800.00)

#[test]
declaration scope Test_W8IB13_DirectWealth400000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth400000At_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.0000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $6,800.00)

#[test]
declaration scope Test_W8IB13_DirectWealth400000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth400000Above_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.0500)
  assertion (result.excess_reduction = $339.99)
  assertion (result.tax_liability = $6,800.01)

#[test]
declaration scope Test_W8IB13_DirectWealth2000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth2000000Below_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.0500)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,140.00)

#[test]
declaration scope Test_W8IB13_DirectWealth2000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth2000000At_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.0500)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,140.00)

#[test]
declaration scope Test_W8IB13_DirectWealth2000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth2000000Above_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.1000)
  assertion (result.excess_reduction = $339.99)
  assertion (result.tax_liability = $7,140.01)

#[test]
declaration scope Test_W8IB13_DirectWealth4000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth4000000Below_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.1000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,480.00)

#[test]
declaration scope Test_W8IB13_DirectWealth4000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth4000000At_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.1000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,480.00)

#[test]
declaration scope Test_W8IB13_DirectWealth4000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealth4000000Above_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.2000)
  assertion (result.excess_reduction = $679.99)
  assertion (result.tax_liability = $7,480.01)

#[test]
declaration scope Test_W8IB13_DirectWealthTop_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_DirectWealthTop_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.2000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $8,160.00)

#[test]
declaration scope Test_W8IB13_ThirdWealthZero_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealthZero_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.2706)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $8,640.08)

#[test]
declaration scope Test_W8IB13_ThirdWealth400000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth400000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.2706)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $8,640.08)

#[test]
declaration scope Test_W8IB13_ThirdWealth400000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth400000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.2706)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $8,640.08)

#[test]
declaration scope Test_W8IB13_ThirdWealth400000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth400000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.3341)
  assertion (result.excess_reduction = $431.79)
  assertion (result.tax_liability = $8,640.09)

#[test]
declaration scope Test_W8IB13_ThirdWealth2000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth2000000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.3341)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $9,071.88)

#[test]
declaration scope Test_W8IB13_ThirdWealth2000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth2000000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.3341)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $9,071.88)

#[test]
declaration scope Test_W8IB13_ThirdWealth2000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth2000000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.3977)
  assertion (result.excess_reduction = $432.47)
  assertion (result.tax_liability = $9,071.89)

#[test]
declaration scope Test_W8IB13_ThirdWealth4000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth4000000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.3977)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $9,504.36)

#[test]
declaration scope Test_W8IB13_ThirdWealth4000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth4000000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.3977)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $9,504.36)

#[test]
declaration scope Test_W8IB13_ThirdWealth4000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealth4000000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.5247)
  assertion (result.excess_reduction = $863.59)
  assertion (result.tax_liability = $9,504.37)

#[test]
declaration scope Test_W8IB13_ThirdWealthTop_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdWealthTop_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.5247)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $10,367.96)

#[test]
declaration scope Test_W8IB13_AffinityWealthZero_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealthZero_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.6575)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,271.00)

#[test]
declaration scope Test_W8IB13_AffinityWealth400000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth400000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.6575)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,271.00)

#[test]
declaration scope Test_W8IB13_AffinityWealth400000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth400000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.6575)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,271.00)

#[test]
declaration scope Test_W8IB13_AffinityWealth400000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth400000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $288.99)
  assertion (result.tax_liability = $11,271.01)

#[test]
declaration scope Test_W8IB13_AffinityWealth2000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth2000000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_AffinityWealth2000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth2000000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_AffinityWealth2000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth2000000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7850)
  assertion (result.excess_reduction = $577.99)
  assertion (result.tax_liability = $11,560.01)

#[test]
declaration scope Test_W8IB13_AffinityWealth4000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth4000000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7850)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $12,138.00)

#[test]
declaration scope Test_W8IB13_AffinityWealth4000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth4000000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7850)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $12,138.00)

#[test]
declaration scope Test_W8IB13_AffinityWealth4000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealth4000000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.9550)
  assertion (result.excess_reduction = $1,155.99)
  assertion (result.tax_liability = $12,138.01)

#[test]
declaration scope Test_W8IB13_AffinityWealthTop_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_AffinityWealthTop_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.9550)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $13,294.00)

#[test]
declaration scope Test_W8IB13_FourthWealthZero_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealthZero_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_FourthWealth400000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth400000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_FourthWealth400000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth400000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7000)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_FourthWealth400000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth400000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7850)
  assertion (result.excess_reduction = $577.99)
  assertion (result.tax_liability = $11,560.01)

#[test]
declaration scope Test_W8IB13_FourthWealth2000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth2000000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7850)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $12,138.00)

#[test]
declaration scope Test_W8IB13_FourthWealth2000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth2000000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7850)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $12,138.00)

#[test]
declaration scope Test_W8IB13_FourthWealth2000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth2000000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.8700)
  assertion (result.excess_reduction = $577.99)
  assertion (result.tax_liability = $12,138.01)

#[test]
declaration scope Test_W8IB13_FourthWealth4000000Below_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth4000000Below_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.8700)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $12,716.00)

#[test]
declaration scope Test_W8IB13_FourthWealth4000000At_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth4000000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.8700)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $12,716.00)

#[test]
declaration scope Test_W8IB13_FourthWealth4000000Above_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealth4000000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 2.0400)
  assertion (result.excess_reduction = $1,155.99)
  assertion (result.tax_liability = $12,716.01)

#[test]
declaration scope Test_W8IB13_FourthWealthTop_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_FourthWealthTop_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 2.0400)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $13,872.00)

#[test]
declaration scope Test_W8IB13_ThirdRounding_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ThirdRounding_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $612.00)
  assertion (result.multiplier_coefficient = 1.2706)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $777.61)

#[test]
declaration scope Test_W8IB13_WealthNegative_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_WealthNegative_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals -$0.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_WealthCent_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_WealthCent_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $11,560.00)

#[test]
declaration scope Test_W8IB13_UnknownHeirs_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_UnknownHeirs_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals true
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 2.04)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $13,872.00)

#[test]
declaration scope Test_W8IB13_ExcludeTaxedGift_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ExcludeTaxedGift_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $410,000.00
  definition result.prior_taxed_gifts equals $10,000.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.2706)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $8,640.08)

#[test]
declaration scope Test_W8IB13_IncludeMaritalProperty_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_IncludeMaritalProperty_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $399,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $1,100.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.05)
  assertion (result.excess_reduction = $240.00)
  assertion (result.tax_liability = $6,900.00)

#[test]
declaration scope Test_W8IB13_JumpLastCent_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_JumpLastCent_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $400,339.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.05)
  assertion (result.excess_reduction = $0.01)
  assertion (result.tax_liability = $7,139.99)

#[test]
declaration scope Test_W8IB13_JumpAbsorbed_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_JumpAbsorbed_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $400,340.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.05)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,140.00)

#[test]
declaration scope Test_W8IB13_JumpPassed_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_JumpPassed_Oracle:
  definition result.reduced_taxable_base equals $680,000.00
  definition result.theoretical_taxable_base equals $680,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $400,340.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.05)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,140.00)

# (9.071,88 − 331,80) × 32.000 / 64.000 = 4.370,04.
#[test]
declaration scope Test_W8IB13_HalfAfterExcess_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_HalfAfterExcess_Oracle:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $400,100.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.3341)
  assertion (result.excess_reduction = $331.80)
  assertion (result.tax_liability = $4,370.04)

#[test]
declaration scope Test_W8IB13_Accumulation_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Accumulation_Oracle:
  definition result.reduced_taxable_base equals $250,000.00
  definition result.theoretical_taxable_base equals $1,000,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $31,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $7,750.00)

#[test]
declaration scope Test_W8IB13_ZeroCurrent_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ZeroCurrent_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $6,800.00)
  assertion (result.multiplier_coefficient = 1.7)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8IB13_ZeroDivisor_Oracle:
  result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_ZeroDivisor_Oracle:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.2706)
  assertion (result.excess_reduction = $0.00)
  assertion (result.tax_liability = $0.00)
```
