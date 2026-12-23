> Using Itsgf_gross_tax
> Using Fiscal_math

# Tests (Coder) — W5-IP-23 Mínimo exento, devengo y escala estatal

Las fronteras se comprueban en el céntimo inferior, el umbral exacto y el céntimo superior. En la escala marginal, los pequeños incrementos pueden redondear a cero en el primer céntimo conforme a la semántica nativa de `money`.

```catala
#[test]
declaration scope Test_ItsgfLiquidableBase_Zero:
  output result scope Itsgf_gross_tax.ItsgfLiquidableBase
scope Test_ItsgfLiquidableBase_Zero:
  definition result.taxable_base equals $0.00
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_ItsgfLiquidableBase_699999_99:
  output result scope Itsgf_gross_tax.ItsgfLiquidableBase
scope Test_ItsgfLiquidableBase_699999_99:
  definition result.taxable_base equals $699,999.99
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_ItsgfLiquidableBase_700000_00:
  output result scope Itsgf_gross_tax.ItsgfLiquidableBase
scope Test_ItsgfLiquidableBase_700000_00:
  definition result.taxable_base equals $700,000.00
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_ItsgfLiquidableBase_700000_01:
  output result scope Itsgf_gross_tax.ItsgfLiquidableBase
scope Test_ItsgfLiquidableBase_700000_01:
  definition result.taxable_base equals $700,000.01
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_ItsgfAccrual_2026:
  output result scope Itsgf_gross_tax.ItsgfAccrual
scope Test_ItsgfAccrual_2026:
  definition result.tax_year equals 2026
  assertion result.accrual_date = Date.of_year_month_day of (2026, 12, 31)

#[test]
declaration scope Test_ItsgfGrossTax_3000000_Below:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_3000000_Below:
  definition result.liquidable_base equals $2,999,999.99
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_ItsgfGrossTax_3000000_At:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_3000000_At:
  definition result.liquidable_base equals $3,000,000.00
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_ItsgfGrossTax_3000000_Above:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_3000000_Above:
  definition result.liquidable_base equals $3,000,000.01
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_ItsgfGrossTax_5347998_Below:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_5347998_Below:
  definition result.liquidable_base equals $5,347,998.02
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $39,915.97

#[test]
declaration scope Test_ItsgfGrossTax_5347998_At:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_5347998_At:
  definition result.liquidable_base equals $5,347,998.03
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $39,915.97

#[test]
declaration scope Test_ItsgfGrossTax_5347998_Above:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_5347998_Above:
  definition result.liquidable_base equals $5,347,998.04
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $39,915.97

#[test]
declaration scope Test_ItsgfGrossTax_10695996_Below:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_10695996_Below:
  definition result.liquidable_base equals $10,695,996.05
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $152,223.93

#[test]
declaration scope Test_ItsgfGrossTax_10695996_At:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_10695996_At:
  definition result.liquidable_base equals $10,695,996.06
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $152,223.93

#[test]
declaration scope Test_ItsgfGrossTax_10695996_Above:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_10695996_Above:
  definition result.liquidable_base equals $10,695,996.07
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $152,223.93

#[test]
declaration scope Test_ItsgfGrossTax_Zero:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_Zero:
  definition result.liquidable_base equals $0.00
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $0.00
#[test]
declaration scope Test_ItsgfGrossTax_NegativeMoney:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
  output scale scope Itsgf_gross_tax.ItsgfStateScale
scope Test_ItsgfGrossTax_NegativeMoney:
  definition result.liquidable_base equals -$1.00
  definition result.scale_brackets equals scale.scale_brackets
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_ItsgfAccrual_LeapYearEnd:
  output result scope Itsgf_gross_tax.ItsgfAccrual
scope Test_ItsgfAccrual_LeapYearEnd:
  definition result.tax_year equals 2024
  assertion result.accrual_date = |2024-12-31|

#[test]
declaration scope Test_ItsgfGrossTax_EmptyScale:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
scope Test_ItsgfGrossTax_EmptyScale:
  definition result.liquidable_base equals $100.00
  definition result.scale_brackets equals []
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_ItsgfGrossTax_SingletonScale:
  output result scope Itsgf_gross_tax.ItsgfGrossTax
scope Test_ItsgfGrossTax_SingletonScale:
  definition result.liquidable_base equals $100.00
  definition result.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 10% }
  ]
  assertion result.gross_tax = $10.00

```
