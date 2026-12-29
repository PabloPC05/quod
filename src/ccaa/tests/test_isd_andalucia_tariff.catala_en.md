> Using Isd_andalucia_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-AN-07 · Pruebas del Coder

Las fronteras de hechos ya acreditados se representan con los datos que
recibe el módulo según el ADR 083.

```catala
#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket0At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket0Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket8000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket8000Below:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $7,999.99
  assertion result.gross_tax = $560.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket8000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket8000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $560.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket8000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket8000Above:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.01
  assertion result.gross_tax = $560.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket15000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket15000Below:
  definition result.reduced_taxable_base equals $14,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $14,999.99
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket15000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket15000At:
  definition result.reduced_taxable_base equals $15,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $15,000.00
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket15000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket15000Above:
  definition result.reduced_taxable_base equals $15,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $15,000.01
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket30000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket30000Below:
  definition result.reduced_taxable_base equals $29,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $29,999.99
  assertion result.gross_tax = $2,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket30000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket30000At:
  definition result.reduced_taxable_base equals $30,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $30,000.00
  assertion result.gross_tax = $2,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket30000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket30000Above:
  definition result.reduced_taxable_base equals $30,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $30,000.01
  assertion result.gross_tax = $2,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket50000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket50000Below:
  definition result.reduced_taxable_base equals $49,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $49,999.99
  assertion result.gross_tax = $5,020.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket50000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket50000At:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $5,020.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket50000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket50000Above:
  definition result.reduced_taxable_base equals $50,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $50,000.01
  assertion result.gross_tax = $5,020.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket70000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket70000Below:
  definition result.reduced_taxable_base equals $69,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $69,999.99
  assertion result.gross_tax = $7,820.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket70000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket70000At:
  definition result.reduced_taxable_base equals $70,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $70,000.00
  assertion result.gross_tax = $7,820.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket70000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket70000Above:
  definition result.reduced_taxable_base equals $70,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $70,000.01
  assertion result.gross_tax = $7,820.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket100000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket100000Below:
  definition result.reduced_taxable_base equals $99,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $99,999.99
  assertion result.gross_tax = $12,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket100000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket100000At:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket100000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket100000Above:
  definition result.reduced_taxable_base equals $100,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $100,000.01
  assertion result.gross_tax = $12,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket150000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket150000Below:
  definition result.reduced_taxable_base equals $149,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $149,999.99
  assertion result.gross_tax = $21,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket150000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket150000At:
  definition result.reduced_taxable_base equals $150,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,000.00
  assertion result.gross_tax = $21,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket150000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket150000Above:
  definition result.reduced_taxable_base equals $150,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,000.01
  assertion result.gross_tax = $21,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket200000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket200000Below:
  definition result.reduced_taxable_base equals $199,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $199,999.99
  assertion result.gross_tax = $31,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket200000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket200000At:
  definition result.reduced_taxable_base equals $200,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $200,000.00
  assertion result.gross_tax = $31,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket200000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket200000Above:
  definition result.reduced_taxable_base equals $200,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $200,000.01
  assertion result.gross_tax = $31,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket400000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket400000Below:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $399,999.99
  assertion result.gross_tax = $75,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket400000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket400000At:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $400,000.00
  assertion result.gross_tax = $75,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket400000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket400000Above:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $400,000.01
  assertion result.gross_tax = $75,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket800000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket800000Below:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $799,999.99
  assertion result.gross_tax = $171,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket800000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket800000At:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,000.00
  assertion result.gross_tax = $171,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_Bracket800000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_Bracket800000Above:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,000.01
  assertion result.gross_tax = $171,620.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_LastRate:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_LastRate:
  definition result.reduced_taxable_base equals $800,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,100.00
  assertion result.gross_tax = $171,646.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_PriorBefore:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_PriorBefore:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2022-06-29| >= (Date.sub_round_down of |2026-06-30|, 4 year) then $7,000 else $0
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $560.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_PriorAnniversary:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_PriorAnniversary:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2022-06-30| >= (Date.sub_round_down of |2026-06-30|, 4 year) then $7,000 else $0
  assertion result.theoretical_taxable_base = $15,000.00
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceScale_PriorAfter:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_Coder_InheritanceScale_PriorAfter:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2022-07-01| >= (Date.sub_round_down of |2026-06-30|, 4 year) then $7,000 else $0
  assertion result.theoretical_taxable_base = $15,000.00
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceTariff_GroupI:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_Coder_InheritanceTariff_GroupI:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupI
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = (1792.0 / 3.0)
  assertion result.tax_liability = $597.33

#[test]
declaration scope Test_W8AN07_Coder_InheritanceTariff_GroupII:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_Coder_InheritanceTariff_GroupII:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupII
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = (1792.0 / 3.0)
  assertion result.tax_liability = $597.33

#[test]
declaration scope Test_W8AN07_Coder_InheritanceTariff_GroupIII:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_Coder_InheritanceTariff_GroupIII:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupIII
  assertion result.multiplier_coefficient = 1.5
  assertion result.current_tax_exact = 896.0
  assertion result.tax_liability = $896.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceTariff_GroupIV:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_Coder_InheritanceTariff_GroupIV:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupIV
  assertion result.multiplier_coefficient = 1.9
  assertion result.current_tax_exact = (17024.0 / 15.0)
  assertion result.tax_liability = $1,134.93

#[test]
declaration scope Test_W8AN07_Coder_InheritanceTariff_ZeroDenominator:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_Coder_InheritanceTariff_ZeroDenominator:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceTariff_OnlyPrevious:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_Coder_InheritanceTariff_OnlyPrevious:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupII
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8AN07_Coder_InheritanceTariff_NoPrevious:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_Coder_InheritanceTariff_NoPrevious:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.gross_tax equals $560.00
  definition result.relationship_group equals GroupII
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 560.0
  assertion result.tax_liability = $560.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket0At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket0Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket8000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket8000Below:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $7,999.99
  assertion result.gross_tax = $560.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket8000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket8000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $560.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket8000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket8000Above:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.01
  assertion result.gross_tax = $560.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket15000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket15000Below:
  definition result.reduced_taxable_base equals $14,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $14,999.99
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket15000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket15000At:
  definition result.reduced_taxable_base equals $15,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $15,000.00
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket15000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket15000Above:
  definition result.reduced_taxable_base equals $15,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $15,000.01
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket30000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket30000Below:
  definition result.reduced_taxable_base equals $29,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $29,999.99
  assertion result.gross_tax = $2,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket30000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket30000At:
  definition result.reduced_taxable_base equals $30,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $30,000.00
  assertion result.gross_tax = $2,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket30000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket30000Above:
  definition result.reduced_taxable_base equals $30,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $30,000.01
  assertion result.gross_tax = $2,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket50000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket50000Below:
  definition result.reduced_taxable_base equals $49,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $49,999.99
  assertion result.gross_tax = $5,020.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket50000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket50000At:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $5,020.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket50000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket50000Above:
  definition result.reduced_taxable_base equals $50,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $50,000.01
  assertion result.gross_tax = $5,020.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket70000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket70000Below:
  definition result.reduced_taxable_base equals $69,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $69,999.99
  assertion result.gross_tax = $7,820.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket70000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket70000At:
  definition result.reduced_taxable_base equals $70,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $70,000.00
  assertion result.gross_tax = $7,820.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket70000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket70000Above:
  definition result.reduced_taxable_base equals $70,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $70,000.01
  assertion result.gross_tax = $7,820.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket100000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket100000Below:
  definition result.reduced_taxable_base equals $99,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $99,999.99
  assertion result.gross_tax = $12,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket100000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket100000At:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket100000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket100000Above:
  definition result.reduced_taxable_base equals $100,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $100,000.01
  assertion result.gross_tax = $12,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket150000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket150000Below:
  definition result.reduced_taxable_base equals $149,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $149,999.99
  assertion result.gross_tax = $21,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket150000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket150000At:
  definition result.reduced_taxable_base equals $150,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,000.00
  assertion result.gross_tax = $21,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket150000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket150000Above:
  definition result.reduced_taxable_base equals $150,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,000.01
  assertion result.gross_tax = $21,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket200000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket200000Below:
  definition result.reduced_taxable_base equals $199,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $199,999.99
  assertion result.gross_tax = $31,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket200000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket200000At:
  definition result.reduced_taxable_base equals $200,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $200,000.00
  assertion result.gross_tax = $31,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket200000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket200000Above:
  definition result.reduced_taxable_base equals $200,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $200,000.01
  assertion result.gross_tax = $31,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket400000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket400000Below:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $399,999.99
  assertion result.gross_tax = $75,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket400000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket400000At:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $400,000.00
  assertion result.gross_tax = $75,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket400000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket400000Above:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $400,000.01
  assertion result.gross_tax = $75,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket800000Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket800000Below:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $799,999.99
  assertion result.gross_tax = $171,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket800000At:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket800000At:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,000.00
  assertion result.gross_tax = $171,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_Bracket800000Above:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_Bracket800000Above:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,000.01
  assertion result.gross_tax = $171,620.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_LastRate:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_LastRate:
  definition result.reduced_taxable_base equals $800,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,100.00
  assertion result.gross_tax = $171,646.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_PriorBefore:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_PriorBefore:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2023-06-29| >= (Date.sub_round_down of |2026-06-30|, 3 year) then $7,000 else $0
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $560.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_PriorAnniversary:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_PriorAnniversary:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2023-06-30| >= (Date.sub_round_down of |2026-06-30|, 3 year) then $7,000 else $0
  assertion result.theoretical_taxable_base = $15,000.00
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_DonationScale_PriorAfter:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_Coder_DonationScale_PriorAfter:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2023-07-01| >= (Date.sub_round_down of |2026-06-30|, 3 year) then $7,000 else $0
  assertion result.theoretical_taxable_base = $15,000.00
  assertion result.gross_tax = $1,120.00

#[test]
declaration scope Test_W8AN07_Coder_DonationTariff_GroupI:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_Coder_DonationTariff_GroupI:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupI
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = (1792.0 / 3.0)
  assertion result.tax_liability = $597.33

#[test]
declaration scope Test_W8AN07_Coder_DonationTariff_GroupII:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_Coder_DonationTariff_GroupII:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupII
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = (1792.0 / 3.0)
  assertion result.tax_liability = $597.33

#[test]
declaration scope Test_W8AN07_Coder_DonationTariff_GroupIII:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_Coder_DonationTariff_GroupIII:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupIII
  assertion result.multiplier_coefficient = 1.5
  assertion result.current_tax_exact = 896.0
  assertion result.tax_liability = $896.00

#[test]
declaration scope Test_W8AN07_Coder_DonationTariff_GroupIV:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_Coder_DonationTariff_GroupIV:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupIV
  assertion result.multiplier_coefficient = 1.9
  assertion result.current_tax_exact = (17024.0 / 15.0)
  assertion result.tax_liability = $1,134.93

#[test]
declaration scope Test_W8AN07_Coder_DonationTariff_ZeroDenominator:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_Coder_DonationTariff_ZeroDenominator:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8AN07_Coder_DonationTariff_OnlyPrevious:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_Coder_DonationTariff_OnlyPrevious:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupII
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8AN07_Coder_DonationTariff_NoPrevious:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_Coder_DonationTariff_NoPrevious:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.gross_tax equals $560.00
  definition result.relationship_group equals GroupII
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 560.0
  assertion result.tax_liability = $560.00
```

## Rechazos del contrato

Ejecutar cada caso con `catala interpret --whole-program -s Reject_…`.
Cada llamada debe fallar por una aserción del módulo.

```catala
declaration scope Reject_W8AN07_Coder_InheritanceScale_Bracket0Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Reject_W8AN07_Coder_InheritanceScale_Bracket0Below:
  definition result.reduced_taxable_base equals -$0.01
  definition result.accumulated_previous_taxable_bases equals $0.00

declaration scope Reject_W8AN07_Coder_InheritanceScale_NegativePrior:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Reject_W8AN07_Coder_InheritanceScale_NegativePrior:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals -$0.01

declaration scope Reject_W8AN07_Coder_InheritanceTariff_ImpossibleDenominator:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Reject_W8AN07_Coder_InheritanceTariff_ImpossibleDenominator:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupII

declaration scope Reject_W8AN07_Coder_InheritanceTariff_NegativeGross:
  output result scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Reject_W8AN07_Coder_InheritanceTariff_NegativeGross:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals -$0.01
  definition result.relationship_group equals GroupII

declaration scope Reject_W8AN07_Coder_DonationScale_Bracket0Below:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Reject_W8AN07_Coder_DonationScale_Bracket0Below:
  definition result.reduced_taxable_base equals -$0.01
  definition result.accumulated_previous_taxable_bases equals $0.00

declaration scope Reject_W8AN07_Coder_DonationScale_NegativePrior:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Reject_W8AN07_Coder_DonationScale_NegativePrior:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals -$0.01

declaration scope Reject_W8AN07_Coder_DonationTariff_ImpossibleDenominator:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Reject_W8AN07_Coder_DonationTariff_ImpossibleDenominator:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $1,120.00
  definition result.relationship_group equals GroupII

declaration scope Reject_W8AN07_Coder_DonationTariff_NegativeGross:
  output result scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Reject_W8AN07_Coder_DonationTariff_NegativeGross:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $15,000.00
  definition result.gross_tax equals -$0.01
  definition result.relationship_group equals GroupII
```
