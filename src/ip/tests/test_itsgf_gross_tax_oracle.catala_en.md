> Using Itsgf_gross_tax
> Using Fiscal_math

# Tests (Oracle) — W5-IP-23

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — art. 3.Nueve a Once L38/2022

El mínimo exento es 700.000 euros. El primer tramo de la escala es al 0 % hasta 3.000.000; devengo siempre el 31 de diciembre. Se incluye escala vacía y singleton.

```catala
#[test]
declaration scope Test_W5IP23_Devengo_Oracle:
  output result scope Itsgf_gross_tax.ItsgfAccrual

scope Test_W5IP23_Devengo_Oracle:
  definition result.tax_year equals 2026
  assertion result.accrual_date = |2026-12-31|
```

```catala
#[test]
declaration scope Test_W5IP23_Minimo_Oracle:
  output result scope Itsgf_gross_tax.ItsgfLiquidableBase

scope Test_W5IP23_Minimo_Oracle:
  definition result.taxable_base equals $700,000.00
  assertion result.liquidable_base = $0.00
```

```catala
#[test]
declaration scope Test_W5IP23_Base_Negativa_Oracle:
  output result scope Itsgf_gross_tax.ItsgfLiquidableBase

scope Test_W5IP23_Base_Negativa_Oracle:
  definition result.taxable_base equals -$1.00
  assertion result.liquidable_base = $0.00
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_Vacia_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax

scope Test_W5IP23_Escala_Vacia_Oracle:
  definition result.liquidable_base equals $100.00
  definition result.scale_brackets equals []
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP23_Cuota_Cero_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax

scope Test_W5IP23_Cuota_Cero_Oracle:
  definition result.liquidable_base equals $0.00
  definition result.scale_brackets equals []
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP23_Minimo_Below_Oracle:
  output result scope Itsgf_gross_tax.ItsgfLiquidableBase

scope Test_W5IP23_Minimo_Below_Oracle:
  definition result.taxable_base equals $699,999.99
  assertion result.liquidable_base = $0.00
```

```catala
#[test]
declaration scope Test_W5IP23_Minimo_Above_Oracle:
  output result scope Itsgf_gross_tax.ItsgfLiquidableBase

scope Test_W5IP23_Minimo_Above_Oracle:
  definition result.taxable_base equals $700,000.01
  assertion result.liquidable_base = $0.01
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_1_Below_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_1_Below_Oracle:
  definition result.liquidable_base equals $2,999,999.99
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_1_At_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_1_At_Oracle:
  definition result.liquidable_base equals $3,000,000.00
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_1_Above_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_1_Above_Oracle:
  definition result.liquidable_base equals $3,000,000.01
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_2_Below_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_2_Below_Oracle:
  definition result.liquidable_base equals $5,347,998.02
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $39,915.97
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_2_At_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_2_At_Oracle:
  definition result.liquidable_base equals $5,347,998.03
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $39,915.97
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_2_Above_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_2_Above_Oracle:
  definition result.liquidable_base equals $5,347,998.04
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $39,915.97
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_3_Below_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_3_Below_Oracle:
  definition result.liquidable_base equals $10,695,996.05
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $152,223.93
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_3_At_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_3_At_Oracle:
  definition result.liquidable_base equals $10,695,996.06
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $152,223.93
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_3_Above_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale

scope Test_W5IP23_Escala_3_Above_Oracle:
  definition result.liquidable_base equals $10,695,996.07
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $152,223.93
```

```catala
#[test]
declaration scope Test_W5IP23_Escala_Singleton_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax

scope Test_W5IP23_Escala_Singleton_Oracle:
  definition result.liquidable_base equals $100.00
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 10% }]
  assertion result.gross_tax = $10.00
```

```catala
#[test]
declaration scope Test_W5IP23_Cuota_Centimo_Oracle:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
scope Test_W5IP23_Cuota_Centimo_Oracle:
  definition result.liquidable_base equals $0.01
  definition result.scale_brackets equals []
  assertion result.gross_tax = $0.00
```
