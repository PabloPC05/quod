> Using Bizkaia_deduction_carryforward

```catala
#[test]
declaration scope Test_Oracle_W2BI28_ZeroAge:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_ZeroAge:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 0
  definition result.available_gross_tax equals $100
  assertion (result.applicable_pending_deductions = $81)

#[test]
declaration scope Test_Oracle_W2BI28_Under:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_Under:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $100
  assertion (result.applicable_pending_deductions = $81)

#[test]
declaration scope Test_Oracle_W2BI28_At:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_At:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 36
  definition result.available_gross_tax equals $100
  assertion (result.applicable_pending_deductions = $11)

#[test]
declaration scope Test_Oracle_W2BI28_Over:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_Over:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 37
  definition result.available_gross_tax equals $100
  assertion (result.applicable_pending_deductions = $11)

#[test]
declaration scope Test_Oracle_W2BI28_NoRent:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_NoRent:
  definition result.pending_rent_deduction equals $0
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 36
  definition result.available_gross_tax equals $100
  assertion (result.applicable_pending_deductions = $0)

#[test]
declaration scope Test_Oracle_W2BI28_NoCapacity:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_NoCapacity:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $0
  assertion (result.applicable_pending_deductions = $0)

#[test]
declaration scope Test_Oracle_W2BI28_BelowCapacity:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_BelowCapacity:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $80.99
  assertion (result.applicable_pending_deductions = $80.99)

#[test]
declaration scope Test_Oracle_W2BI28_ExactCapacity:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_ExactCapacity:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $81
  assertion (result.applicable_pending_deductions = $81)

#[test]
declaration scope Test_Oracle_W2BI28_AboveCapacity:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_AboveCapacity:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 35
  definition result.available_gross_tax equals $81.01
  assertion (result.applicable_pending_deductions = $81)

#[test]
declaration scope Test_Oracle_W2BI28_RentLimited:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_RentLimited:
  definition result.pending_rent_deduction equals $11
  definition result.pending_descendants_deduction equals $23
  definition result.pending_housing_deduction equals $47
  definition result.taxpayer_age equals 60
  definition result.available_gross_tax equals $0.01
  assertion (result.applicable_pending_deductions = $0.01)

#[test]
declaration scope Test_Oracle_W2BI28_DescendantsOnly:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_DescendantsOnly:
  definition result.pending_rent_deduction equals $0
  definition result.pending_descendants_deduction equals $5.02
  definition result.pending_housing_deduction equals $0
  definition result.taxpayer_age equals 30
  definition result.available_gross_tax equals $10
  assertion (result.applicable_pending_deductions = $5.02)

#[test]
declaration scope Test_Oracle_W2BI28_HousingOnly:
  result scope Bizkaia_deduction_carryforward.BizkaiaDeductionCarryforward

scope Test_Oracle_W2BI28_HousingOnly:
  definition result.pending_rent_deduction equals $0
  definition result.pending_descendants_deduction equals $0
  definition result.pending_housing_deduction equals $4.01
  definition result.taxpayer_age equals 30
  definition result.available_gross_tax equals $10
  assertion (result.applicable_pending_deductions = $4.01)
```
