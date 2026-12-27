> Using Iva_deduction_right

# Tests (Coder) — W4-IVA-05

Pruebas de cuota $0, $0.01, proporciones 0 % y 100 %, entrada -$0.01 y divisor cero.

```catala
#[test]
declaration scope Test_DeductionZero:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionZero:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $0.00
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = false
  assertion result.deductible_quota_amount = $0.00

#[test]
declaration scope Test_AllocationZeroDivisor:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationZeroDivisor:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $0.00
  definition result.total_income_amount equals $0.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 0.0
  assertion result.deductible_amount = $0.00

#[test]
declaration scope Test_AllocationOneHundredPercent:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationOneHundredPercent:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $100.00
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 1.0
  assertion result.deductible_amount = $100.00

#[test]
declaration scope Test_TransportCap:
  output result scope Iva_deduction_right.IvaOccasionalTransportDeduction
scope Test_TransportCap:
  definition result.supported_quota_amount equals $120.00
  definition result.quota_that_would_be_charged_if_not_exempt equals $100.00
  assertion result.deductible_amount = $100.00

#[test]
declaration scope Test_TaxpayerRequirement:
  output result scope Iva_deduction_right.IvaDeductionTaxpayerRequirement
scope Test_TaxpayerRequirement:
  definition result.is_business_or_professional equals true
  definition result.has_started_habitual_activity equals true
  definition result.quotas_supported_before_start_of_activity equals false
  definition result.delivers_new_transport_means_occasionally equals false
  assertion result.may_exercise_deduction_right = true
  assertion result.deduction_under_articles_111_to_113_applies = false

#[test]
declaration scope Test_DestinationOperation:
  output result scope Iva_deduction_right.IvaDestinationOperationDeduction
scope Test_DestinationOperation:
  definition result.destination_operation_class equals TaxableAndNotExemptOperationInTheTerritory
  definition result.recipient_established_outside_the_community equals false
  definition result.operation_directly_related_to_exports equals false
  assertion result.operation_originates_deduction_right = true

#[test]
declaration scope Test_DeductionCap:
  output result scope Iva_deduction_right.IvaDeductionCap
scope Test_DeductionCap:
  definition result.requested_deduction_amount equals $100.00
  definition result.legally_applicable_amount equals $80.00
  definition result.quota_has_accrued equals true
  assertion result.admissible_amount = $80.00
  assertion result.deduction_is_admitted = true
```


```catala
#[test]
declaration scope Test_DeductionQuotaNegativeQuota:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionQuotaNegativeQuota:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals ($0.00 - $0.01)
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = false
  assertion result.deductible_quota_amount = $0.00

#[test]
declaration scope Test_DeductionQuotaZeroQuota:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionQuotaZeroQuota:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $0.00
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = false
  assertion result.deductible_quota_amount = $0.00

#[test]
declaration scope Test_DeductionQuotaOneCentQuota:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionQuotaOneCentQuota:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $0.01
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = true
  assertion result.deductible_quota_amount = $0.01

#[test]
declaration scope Test_DeductionQuotaPositiveQuota:
  output result scope Iva_deduction_right.IvaDeductionRight
scope Test_DeductionQuotaPositiveQuota:
  definition result.quota_origin equals DomesticOperationByAnotherTaxpayer
  definition result.quota_amount equals $1.00
  definition result.quota_repercutied_directly equals true
  definition result.goods_used_in_operations_under_article_94_one equals true
  assertion result.deduction_right_arises = true
  assertion result.deductible_quota_amount = $1.00

#[test]
declaration scope Test_AllocationZeroPercent:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationZeroPercent:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $0.00
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 0.0

#[test]
declaration scope Test_AllocationBelowHundredPercent:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationBelowHundredPercent:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $99.99
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 0.9999

#[test]
declaration scope Test_AllocationHundredPercent:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationHundredPercent:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $100.00
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 1.0

#[test]
declaration scope Test_AllocationAboveHundredPercentClamped:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationAboveHundredPercentClamped:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $100.01
  definition result.total_income_amount equals $100.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 1.0

#[test]
declaration scope Test_AllocationActualZeroDivisor:
  output result scope Iva_deduction_right.IvaActivityAllocationDeduction
scope Test_AllocationActualZeroDivisor:
  definition result.quotas_without_intention_of_business_use equals $100.00
  definition result.subject_operations_amount equals $0.00
  definition result.total_income_amount equals $0.00
  definition result.goods_destined_exclusively_to_non_subject_operations equals false
  assertion result.deductible_percentage = 0.0
  assertion result.deductible_amount = $0.00
```
