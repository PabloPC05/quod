> Using Bizkaia_deduction_carryforward

# Tests (Coder) — W2-BI-28

La edad se contrasta alrededor de 36 años: la entrada entera y la metadata permiten probar 35/36, que decide el requisito de los arts. 79 y 87. El plazo de cinco años se prueba como límite de importe disponible, pero no puede distinguir pendientes vigentes de caducadas porque la metadata no declara año de origen ni antigüedad; esos datos quedan a cargo del llamador según ADR 076.

```catala
#[test]
declaration scope Test_W2BI28_Under_36_Includes_Articles_79_And_87:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_W2BI28_Under_36_Includes_Articles_79_And_87:
  definition result.pending_rent_deduction equals $100.00
  definition result.pending_descendants_deduction equals $200.00
  definition result.pending_housing_deduction equals $300.00
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $1,000.00
  assertion result.applicable_pending_deductions = $600.00
```

```catala
#[test]
declaration scope Test_W2BI28_Age_34_Is_Under_36:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_W2BI28_Age_34_Is_Under_36:
  definition result.pending_rent_deduction equals $1.00
  definition result.pending_descendants_deduction equals $0.00
  definition result.pending_housing_deduction equals $0.00
  definition result.taxpayer_age equals 34
  definition result.available_gross_tax equals $1.00
  assertion result.applicable_pending_deductions = $1.00
```

```catala
#[test]
declaration scope Test_W2BI28_At_36_Excludes_Articles_79_And_87:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_W2BI28_At_36_Excludes_Articles_79_And_87:
  definition result.pending_rent_deduction equals $100.00
  definition result.pending_descendants_deduction equals $200.00
  definition result.pending_housing_deduction equals $300.00
  definition result.taxpayer_age equals 36
  definition result.available_gross_tax equals $1,000.00
  assertion result.applicable_pending_deductions = $100.00
```

```catala
#[test]
declaration scope Test_W2BI28_Age_37_Is_Not_Under_36:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_W2BI28_Age_37_Is_Not_Under_36:
  definition result.pending_rent_deduction equals $1.00
  definition result.pending_descendants_deduction equals $0.00
  definition result.pending_housing_deduction equals $0.00
  definition result.taxpayer_age equals 37
  definition result.available_gross_tax equals $1.00
  assertion result.applicable_pending_deductions = $1.00
```

```catala
#[test]
declaration scope Test_W2BI28_Art86_Pending_Deduction_Has_No_Age_Limit:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_W2BI28_Art86_Pending_Deduction_Has_No_Age_Limit:
  definition result.pending_rent_deduction equals $200.00
  definition result.pending_descendants_deduction equals $0.00
  definition result.pending_housing_deduction equals $0.00
  definition result.taxpayer_age equals 80
  definition result.available_gross_tax equals $1,000.00
  assertion result.applicable_pending_deductions = $200.00
```

```catala
#[test]
declaration scope Test_W2BI28_Capped_By_Available_Gross_Tax:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_W2BI28_Capped_By_Available_Gross_Tax:
  definition result.pending_rent_deduction equals $100.00
  definition result.pending_descendants_deduction equals $200.00
  definition result.pending_housing_deduction equals $300.00
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $400.00
  assertion result.applicable_pending_deductions = $400.00
```

```catala
#[test]
declaration scope Test_W2BI28_Negative_Amounts_And_Zero_Tax:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_W2BI28_Negative_Amounts_And_Zero_Tax:
  definition result.pending_rent_deduction equals -$10.00
  definition result.pending_descendants_deduction equals -$20.00
  definition result.pending_housing_deduction equals -$30.00
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $0.00
  assertion result.applicable_pending_deductions = $0.00
```

```catala

#[test]
declaration scope Test_BI28_Age_36_Excludes_Arts_79_And_87_Not_Art_86:
  output result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward
scope Test_BI28_Age_36_Excludes_Arts_79_And_87_Not_Art_86:
  definition result.pending_descendants_deduction equals $100.00
  definition result.pending_rent_deduction equals $100.00
  definition result.pending_housing_deduction equals $100.00
  definition result.taxpayer_age equals 36
  definition result.available_gross_tax equals $500.00
  assertion result.applicable_pending_deductions = $100.00
```
