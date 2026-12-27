> Using Iva_deduction_right

# Tests (Oracle) — W4-IVA-05

## Artículo 94.tres — límite de la deducción y devengo

```catala
#[test]
declaration scope Test_W4IVA05_Zero_Requested_At_Zero_Threshold_Oracle:
  output result scope Iva_deduction_right.IvaDeductionCap
scope Test_W4IVA05_Zero_Requested_At_Zero_Threshold_Oracle:
  definition result.requested_deduction_amount equals $0.00
  definition result.legally_applicable_amount equals $100.00
  definition result.quota_has_accrued equals true
  assertion result.admissible_amount = $0.00
  assertion result.deduction_is_admitted = false
```

```catala
#[test]
declaration scope Test_W4IVA05_One_Cent_Requested_Above_Zero_Threshold_Oracle:
  output result scope Iva_deduction_right.IvaDeductionCap
scope Test_W4IVA05_One_Cent_Requested_Above_Zero_Threshold_Oracle:
  definition result.requested_deduction_amount equals $0.01
  definition result.legally_applicable_amount equals $100.00
  definition result.quota_has_accrued equals true
  assertion result.admissible_amount = $0.01
  assertion result.deduction_is_admitted = true
```

```catala
#[test]
declaration scope Test_W4IVA05_Request_Above_Legal_Cap_Oracle:
  output result scope Iva_deduction_right.IvaDeductionCap
scope Test_W4IVA05_Request_Above_Legal_Cap_Oracle:
  definition result.requested_deduction_amount equals $120.00
  definition result.legally_applicable_amount equals $100.00
  definition result.quota_has_accrued equals true
  assertion result.admissible_amount = $100.00
  assertion result.deduction_is_admitted = true
```

```catala
#[test]
declaration scope Test_W4IVA05_Not_Yet_Accrued_Quota_Is_Not_Admitted_Oracle:
  output result scope Iva_deduction_right.IvaDeductionCap
scope Test_W4IVA05_Not_Yet_Accrued_Quota_Is_Not_Admitted_Oracle:
  definition result.requested_deduction_amount equals $100.00
  definition result.legally_applicable_amount equals $100.00
  definition result.quota_has_accrued equals false
  assertion result.admissible_amount = $0.00
  assertion result.deduction_is_admitted = false
```

```catala
#[test]
declaration scope Test_W4IVA05_Fully_Eligible_Quota_Originates_Right_Oracle:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_W4IVA05_Fully_Eligible_Quota_Originates_Right_Oracle:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $21.00
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = true
  assertion result.deductible_quota_amount = $21.00
```

```catala
#[test]
declaration scope Test_W4IVA05_No_Qualifying_Use_No_Right_Oracle:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_W4IVA05_No_Qualifying_Use_No_Right_Oracle:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $21.00
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals false
  assertion result.deduction_right_arises = false
  assertion result.deductible_quota_amount = $0.00
```


```catala
#[test]
declaration scope Test_DeductionQuotaNegativeQuota_Oracle:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionQuotaNegativeQuota_Oracle:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals ($0.00 - $0.01)
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = false
  assertion result.deductible_quota_amount = $0.00

#[test]
declaration scope Test_DeductionQuotaZeroQuota_Oracle:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionQuotaZeroQuota_Oracle:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $0.00
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = false
  assertion result.deductible_quota_amount = $0.00

#[test]
declaration scope Test_DeductionQuotaOneCentQuota_Oracle:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionQuotaOneCentQuota_Oracle:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $0.01
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = true
  assertion result.deductible_quota_amount = $0.01

#[test]
declaration scope Test_DeductionQuotaPositiveQuota_Oracle:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionQuotaPositiveQuota_Oracle:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $1.00
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = true
  assertion result.deductible_quota_amount = $1.00

#[test]
declaration scope Test_AllocationZeroPercent_Oracle:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationZeroPercent_Oracle:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $0.00
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 0.0

#[test]
declaration scope Test_AllocationBelowHundredPercent_Oracle:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationBelowHundredPercent_Oracle:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $99.99
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 0.9999

#[test]
declaration scope Test_AllocationHundredPercent_Oracle:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationHundredPercent_Oracle:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $100.00
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 1.0

#[test]
declaration scope Test_AllocationAboveHundredPercentClamped_Oracle:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationAboveHundredPercentClamped_Oracle:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $100.01
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 1.0

#[test]
declaration scope Test_AllocationActualZeroDivisor_Oracle:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationActualZeroDivisor_Oracle:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $0.00
  definition result.total_income_amount equals $0.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 0.0
  assertion result.deductible_amount = $0.00
```
