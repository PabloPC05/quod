> Using Bizkaia_scale
> Using Fiscal_math

# Tests (Oracle) — W2-BI-16 Escalas general y del ahorro de Bizkaia

Los casos se calculan a mano desde los artículos 75 y 76 de la Norma Foral 13/2013 fijada en `sources/ccaa/2026/bizkaia/NF-13-2013.md`. Las tablas reproducen literalmente sus tramos; las cuotas se obtienen acumulando cada tramo hasta la base indicada.

Los importes de `boundary_thresholds` son fronteras de entrada y se prueban en `u - $0.01`, `u`, `u + $0.01` y el punto inicial `0`; para `u = $0` se conserva además la entrada `-$0.01`. Los tipos porcentuales son valores de tabla, no umbrales de entrada, y se comprueban en la transcripción íntegra de cada tabla.

```catala
#[test]
declaration scope Test_W2BI16_Bizkaia_General_Table:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Table:
  definition result.general_taxable_base equals $0.00
  assertion result.general_scale = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $18,080.00 -- applicable_rate: 23.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $18,080.00 -- bracket_width: Present content $18,080.00 -- applicable_rate: 28.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $36,160.00 -- bracket_width: Present content $18,080.00 -- applicable_rate: 35.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $54,240.00 -- bracket_width: Present content $23,210.00 -- applicable_rate: 40.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $77,450.00 -- bracket_width: Present content $29,810.00 -- applicable_rate: 45.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $107,260.00 -- bracket_width: Present content $35,700.00 -- applicable_rate: 46.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $142,960.00 -- bracket_width: Present content $65,430.00 -- applicable_rate: 47.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $208,390.00 -- bracket_width: Absent -- applicable_rate: 49.00% }]


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Table:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Table:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_scale = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,500.00 -- applicable_rate: 19.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $7,500.00 -- bracket_width: Present content $7,500.00 -- applicable_rate: 20.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $15,000.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 22.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 24.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 25.500% }; Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 26.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $120,000.00 -- applicable_rate: 26.500% }; Fiscal_math.ScaleBracket { -- bracket_floor: $240,000.00 -- bracket_width: Present content $60,000.00 -- applicable_rate: 27.00% }; Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 28.00% }]


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_1_negative_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_1_negative_zero:
  definition result.general_taxable_base equals -$0.01
  assertion result.general_gross_tax = $0.00


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_1_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_1_zero:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_1_plus_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_1_plus_zero:
  definition result.general_taxable_base equals $0.01
  assertion result.general_gross_tax = $0.00


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_2_minus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_2_minus:
  definition result.general_taxable_base equals $18,079.99
  assertion result.general_gross_tax = $4,158.40


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_2_at:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_2_at:
  definition result.general_taxable_base equals $18,080.00
  assertion result.general_gross_tax = $4,158.40


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_2_plus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_2_plus:
  definition result.general_taxable_base equals $18,080.01
  assertion result.general_gross_tax = $4,158.40


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_3_minus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_3_minus:
  definition result.general_taxable_base equals $36,159.99
  assertion result.general_gross_tax = $9,220.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_3_at:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_3_at:
  definition result.general_taxable_base equals $36,160.00
  assertion result.general_gross_tax = $9,220.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_3_plus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_3_plus:
  definition result.general_taxable_base equals $36,160.01
  assertion result.general_gross_tax = $9,220.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_4_minus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_4_minus:
  definition result.general_taxable_base equals $54,239.99
  assertion result.general_gross_tax = $15,548.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_4_at:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_4_at:
  definition result.general_taxable_base equals $54,240.00
  assertion result.general_gross_tax = $15,548.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_4_plus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_4_plus:
  definition result.general_taxable_base equals $54,240.01
  assertion result.general_gross_tax = $15,548.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_5_minus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_5_minus:
  definition result.general_taxable_base equals $77,449.99
  assertion result.general_gross_tax = $24,832.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_5_at:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_5_at:
  definition result.general_taxable_base equals $77,450.00
  assertion result.general_gross_tax = $24,832.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_5_plus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_5_plus:
  definition result.general_taxable_base equals $77,450.01
  assertion result.general_gross_tax = $24,832.80


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_6_minus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_6_minus:
  definition result.general_taxable_base equals $107,259.99
  assertion result.general_gross_tax = $38,247.30


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_6_at:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_6_at:
  definition result.general_taxable_base equals $107,260.00
  assertion result.general_gross_tax = $38,247.30


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_6_plus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_6_plus:
  definition result.general_taxable_base equals $107,260.01
  assertion result.general_gross_tax = $38,247.30


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_7_minus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_7_minus:
  definition result.general_taxable_base equals $142,959.99
  assertion result.general_gross_tax = $54,669.30


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_7_at:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_7_at:
  definition result.general_taxable_base equals $142,960.00
  assertion result.general_gross_tax = $54,669.30


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_7_plus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_7_plus:
  definition result.general_taxable_base equals $142,960.01
  assertion result.general_gross_tax = $54,669.30


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_8_minus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_8_minus:
  definition result.general_taxable_base equals $208,389.99
  assertion result.general_gross_tax = $85,421.40


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_8_at:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_8_at:
  definition result.general_taxable_base equals $208,390.00
  assertion result.general_gross_tax = $85,421.40


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_8_plus:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_8_plus:
  definition result.general_taxable_base equals $208,390.01
  assertion result.general_gross_tax = $85,421.40


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_1_negative_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_1_negative_zero:
  definition result.savings_taxable_base equals -$0.01
  assertion result.savings_gross_tax = $0.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_1_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_1_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_1_plus_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_1_plus_zero:
  definition result.savings_taxable_base equals $0.01
  assertion result.savings_gross_tax = $0.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_2_minus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_2_minus:
  definition result.savings_taxable_base equals $7,499.99
  assertion result.savings_gross_tax = $1,425.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_2_at:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_2_at:
  definition result.savings_taxable_base equals $7,500.00
  assertion result.savings_gross_tax = $1,425.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_2_plus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_2_plus:
  definition result.savings_taxable_base equals $7,500.01
  assertion result.savings_gross_tax = $1,425.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_3_minus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_3_minus:
  definition result.savings_taxable_base equals $14,999.99
  assertion result.savings_gross_tax = $2,925.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_3_at:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_3_at:
  definition result.savings_taxable_base equals $15,000.00
  assertion result.savings_gross_tax = $2,925.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_3_plus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_3_plus:
  definition result.savings_taxable_base equals $15,000.01
  assertion result.savings_gross_tax = $2,925.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_4_minus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_4_minus:
  definition result.savings_taxable_base equals $29,999.99
  assertion result.savings_gross_tax = $6,225.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_4_at:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_4_at:
  definition result.savings_taxable_base equals $30,000.00
  assertion result.savings_gross_tax = $6,225.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_4_plus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_4_plus:
  definition result.savings_taxable_base equals $30,000.01
  assertion result.savings_gross_tax = $6,225.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_5_minus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_5_minus:
  definition result.savings_taxable_base equals $49,999.99
  assertion result.savings_gross_tax = $11,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_5_at:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_5_at:
  definition result.savings_taxable_base equals $50,000.00
  assertion result.savings_gross_tax = $11,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_5_plus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_5_plus:
  definition result.savings_taxable_base equals $50,000.01
  assertion result.savings_gross_tax = $11,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_6_minus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_6_minus:
  definition result.savings_taxable_base equals $89,999.99
  assertion result.savings_gross_tax = $21,225.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_6_at:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_6_at:
  definition result.savings_taxable_base equals $90,000.00
  assertion result.savings_gross_tax = $21,225.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_6_plus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_6_plus:
  definition result.savings_taxable_base equals $90,000.01
  assertion result.savings_gross_tax = $21,225.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_7_minus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_7_minus:
  definition result.savings_taxable_base equals $119,999.99
  assertion result.savings_gross_tax = $29,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_7_at:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_7_at:
  definition result.savings_taxable_base equals $120,000.00
  assertion result.savings_gross_tax = $29,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_7_plus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_7_plus:
  definition result.savings_taxable_base equals $120,000.01
  assertion result.savings_gross_tax = $29,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_8_minus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_8_minus:
  definition result.savings_taxable_base equals $239,999.99
  assertion result.savings_gross_tax = $60,825.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_8_at:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_8_at:
  definition result.savings_taxable_base equals $240,000.00
  assertion result.savings_gross_tax = $60,825.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_8_plus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_8_plus:
  definition result.savings_taxable_base equals $240,000.01
  assertion result.savings_gross_tax = $60,825.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_9_minus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_9_minus:
  definition result.savings_taxable_base equals $299,999.99
  assertion result.savings_gross_tax = $77,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_9_at:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_9_at:
  definition result.savings_taxable_base equals $300,000.00
  assertion result.savings_gross_tax = $77,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_9_plus:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_9_plus:
  definition result.savings_taxable_base equals $300,000.01
  assertion result.savings_gross_tax = $77,025.00


#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_1_zero_edge_class:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_1_zero_edge_class:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_2_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_2_zero:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_3_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_3_zero:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_4_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_4_zero:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_5_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_5_zero:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_6_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_6_zero:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_7_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_7_zero:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_General_Boundary_8_zero:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_W2BI16_Bizkaia_General_Boundary_8_zero:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_1_zero_edge_class:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_1_zero_edge_class:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_2_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_2_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_3_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_3_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_4_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_4_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_5_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_5_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_6_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_6_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_7_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_7_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_8_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_8_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

#[test]
declaration scope Test_W2BI16_Bizkaia_Savings_Boundary_9_zero:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_W2BI16_Bizkaia_Savings_Boundary_9_zero:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00

```
