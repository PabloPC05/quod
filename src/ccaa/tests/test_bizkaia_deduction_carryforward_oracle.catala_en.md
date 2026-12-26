> Using Bizkaia_deduction_carryforward

# Oracle — W2-BI-28 (arts. 93 bis y 93 ter)

Los valores se calculan desde el texto fijado de la Norma Foral 13/2013, arts. 93 bis y 93 ter, líneas 2850–2872 de `sources/ccaa/2026/bizkaia/NF-13-2013.md`.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI28_Under36:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward
scope Test_Oracle_Bizkaia_W2BI28_Under36:
  # Con 35 años, las tres clases son aplicables; la suma queda limitada por cuota: min(250, 300).
  definition result.pending_rent_deduction equals $100.00
  definition result.pending_descendants_deduction equals $100.00
  definition result.pending_housing_deduction equals $100.00
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $250.00
  assertion result.applicable_pending_deductions = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI28_At36:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward
scope Test_Oracle_Bizkaia_W2BI28_At36:
  # A los 36 no se cumple «menores de 36»: solo se admite el pendiente del art. 86 (renta).
  definition result.pending_rent_deduction equals $100.00
  definition result.pending_descendants_deduction equals $100.00
  definition result.pending_housing_deduction equals $100.00
  definition result.taxpayer_age equals 36
  definition result.available_gross_tax equals $250.00
  assertion result.applicable_pending_deductions = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI28_Over36:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward
scope Test_Oracle_Bizkaia_W2BI28_Over36:
  definition result.pending_rent_deduction equals $100.00
  definition result.pending_descendants_deduction equals $100.00
  definition result.pending_housing_deduction equals $100.00
  definition result.taxpayer_age equals 37
  definition result.available_gross_tax equals $250.00
  assertion result.applicable_pending_deductions = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI28_Zero_Age:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward
scope Test_Oracle_Bizkaia_W2BI28_Zero_Age:
  # Frontera inferior 0 años: menor de 36.
  definition result.pending_rent_deduction equals $10.00
  definition result.pending_descendants_deduction equals $20.00
  definition result.pending_housing_deduction equals $30.00
  definition result.taxpayer_age equals 0
  definition result.available_gross_tax equals $60.00
  assertion result.applicable_pending_deductions = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI28_Zero_Pending:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward
scope Test_Oracle_Bizkaia_W2BI28_Zero_Pending:
  definition result.pending_rent_deduction equals $0.00
  definition result.pending_descendants_deduction equals $0.00
  definition result.pending_housing_deduction equals $0.00
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $0.00
  assertion result.applicable_pending_deductions = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI28_Negative_Pending:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward
scope Test_Oracle_Bizkaia_W2BI28_Negative_Pending:
  # Un importe negativo no constituye una deducción pendiente aplicable.
  definition result.pending_rent_deduction equals -$10.00
  definition result.pending_descendants_deduction equals $0.00
  definition result.pending_housing_deduction equals $0.00
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $100.00
  assertion result.applicable_pending_deductions = $0.00
```

```catala

#[test]
declaration scope Test_BI28_Age_36_Excludes_Arts_79_And_87_Not_Art_86_Oracle:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward
scope Test_BI28_Age_36_Excludes_Arts_79_And_87_Not_Art_86_Oracle:
  definition result.pending_descendants_deduction equals $100.00
  definition result.pending_rent_deduction equals $100.00
  definition result.pending_housing_deduction equals $100.00
  definition result.taxpayer_age equals 36
  definition result.available_gross_tax equals $500.00
  assertion result.applicable_pending_deductions = $100.00
```
