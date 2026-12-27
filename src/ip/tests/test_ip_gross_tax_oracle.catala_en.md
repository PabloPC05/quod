> Using Ip_gross_tax
> Using Fiscal_math

# Tests (Oracle) — W5-IP-17

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — arts. 29 y 30

Se ejercitan el devengo de 31 de diciembre, la escala vacía y unitaria, importes negativos y los umbrales monetarios declarados. La tarifa estatal se aplica en obligación real y personal cuando no hay tarifa autonómica.

```catala
#[test]
declaration scope Test_W5IP17_Devengo_Oracle:
  output result scope Ip_gross_tax.IpAccrual

scope Test_W5IP17_Devengo_Oracle:
  definition result.tax_year equals 2026
  assertion result.accrual_date = |2026-12-31|
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_Vacia_Oracle:
  output result scope Ip_gross_tax.IpStateScale

scope Test_W5IP17_Escala_Vacia_Oracle:
  definition result.regional_scale_approved equals false
  definition result.regional_scale_brackets equals []
  definition result.taxes_under_real_obligation equals false
  definition result.taxpayer_is_non_resident_under_personal_obligation equals false
  assertion result.regional_scale_applied = false
```

```catala
#[test]
declaration scope Test_W5IP17_Cuota_Cero_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Cuota_Cero_Oracle:
  definition result.liquidable_base equals $0.00
  definition result.scale_brackets equals []
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP17_Cuota_Negativa_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Cuota_Negativa_Oracle:
  definition result.liquidable_base equals -$1.00
  definition result.scale_brackets equals []
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_1_Below_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_1_Below_Oracle:
  definition result.liquidable_base equals $167,129.44
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $334.26
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_1_At_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_1_At_Oracle:
  definition result.liquidable_base equals $167,129.45
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $334.26
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_1_Above_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_1_Above_Oracle:
  definition result.liquidable_base equals $167,129.46
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $334.26
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_2_Below_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_2_Below_Oracle:
  definition result.liquidable_base equals $334,252.87
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $835.63
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_2_At_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_2_At_Oracle:
  definition result.liquidable_base equals $334,252.88
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $835.63
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_2_Above_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_2_Above_Oracle:
  definition result.liquidable_base equals $334,252.89
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $835.63
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_3_Below_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_3_Below_Oracle:
  definition result.liquidable_base equals $668,499.74
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $2506.86
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_3_At_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_3_At_Oracle:
  definition result.liquidable_base equals $668,499.75
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $2506.86
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_3_Above_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_3_Above_Oracle:
  definition result.liquidable_base equals $668,499.76
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $2506.86
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_4_Below_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_4_Below_Oracle:
  definition result.liquidable_base equals $1,336,999.50
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $8523.36
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_4_At_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_4_At_Oracle:
  definition result.liquidable_base equals $1,336,999.51
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $8523.36
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_4_Above_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_4_Above_Oracle:
  definition result.liquidable_base equals $1,336,999.52
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $8523.36
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_5_Below_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_5_Below_Oracle:
  definition result.liquidable_base equals $2,673,999.00
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $25904.35
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_5_At_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_5_At_Oracle:
  definition result.liquidable_base equals $2,673,999.01
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $25904.35
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_5_Above_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_5_Above_Oracle:
  definition result.liquidable_base equals $2,673,999.02
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $25904.35
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_6_Below_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_6_Below_Oracle:
  definition result.liquidable_base equals $5,347,998.02
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $71362.33
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_6_At_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_6_At_Oracle:
  definition result.liquidable_base equals $5,347,998.03
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $71362.33
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_6_Above_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_6_Above_Oracle:
  definition result.liquidable_base equals $5,347,998.04
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $71362.33
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_7_Below_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_7_Below_Oracle:
  definition result.liquidable_base equals $10,695,996.05
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $183670.29
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_7_At_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_7_At_Oracle:
  definition result.liquidable_base equals $10,695,996.06
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $183670.29
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_7_Above_Oracle:
  output result scope Ip_gross_tax.IpGrossTax

scope Test_W5IP17_Escala_7_Above_Oracle:
  definition result.liquidable_base equals $10,695,996.07
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
  assertion result.gross_tax = $183670.29
```

```catala
#[test]
declaration scope Test_W5IP17_Escala_Singleton_Oracle:
  output result scope Ip_gross_tax.IpStateScale

scope Test_W5IP17_Escala_Singleton_Oracle:
  definition result.regional_scale_approved equals true
  definition result.regional_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 1.0% }]
  definition result.taxes_under_real_obligation equals false
  definition result.taxpayer_is_non_resident_under_personal_obligation equals false
  assertion result.scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 1.0% }]
  assertion result.regional_scale_applied = true
```

```catala
#[test]
declaration scope Test_Nonresident_Personal_Obligation_Uses_State_Scale_Oracle:
  output result scope Ip_gross_tax.IpStateScale

scope Test_Nonresident_Personal_Obligation_Uses_State_Scale_Oracle:
  definition result.regional_scale_approved equals true
  definition result.regional_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 10% }]
  definition result.taxes_under_real_obligation equals false
  definition result.taxpayer_is_non_resident_under_personal_obligation equals true
  assertion result.regional_scale_applied = false
  assertion result.scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167129.45 -- bracket_width: Present content $167123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334252.88 -- bracket_width: Present content $334246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668499.75 -- bracket_width: Present content $668499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1336999.51 -- bracket_width: Present content $1336999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2673999.01 -- bracket_width: Present content $2673999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5347998.03 -- bracket_width: Present content $5347998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10695996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
```
