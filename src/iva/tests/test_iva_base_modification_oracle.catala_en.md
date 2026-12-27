> Using Iva_base_modification

# Tests (Oracle) — W4-IVA-03

## Artículos 80.uno y 80.dos — reducciones acumuladas

```catala
#[test]
declaration scope Test_W4IVA03_All_Legal_Reductions_Oracle:
  output result scope Iva_base_modification.IvaBaseReduction
scope Test_W4IVA03_All_Legal_Reductions_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.returned_reusable_packaging_amount equals $10.00
  definition result.post_operation_discounts_amount equals $5.00
  definition result.operation_void_amount equals $20.00
  definition result.price_altered_amount equals $5.00
  assertion result.modified_taxable_base = $60.00
```

```catala
#[test]
declaration scope Test_W4IVA03_Negative_Base_Is_Not_Clamped_Oracle:
  output result scope Iva_base_modification.IvaBaseReduction
scope Test_W4IVA03_Negative_Base_Is_Not_Clamped_Oracle:
  definition result.taxable_base_before_reduction equals ($0.00 - $0.01)
  definition result.returned_reusable_packaging_amount equals $0.00
  definition result.post_operation_discounts_amount equals $0.00
  definition result.operation_void_amount equals $0.00
  definition result.price_altered_amount equals $0.00
  assertion result.modified_taxable_base = ($0.00 - $0.01)
```

```catala
#[test]
declaration scope Test_W4IVA03_Provisional_Amount_Without_Final_Amount_Oracle:
  output result scope Iva_base_modification.IvaProvisionalTaxableBase
scope Test_W4IVA03_Provisional_Amount_Without_Final_Amount_Oracle:
  definition result.provisional_amount_determined_on_founded_criteria equals $250.00
  definition result.final_amount equals Absent
  assertion result.taxable_base = $250.00
  assertion result.taxable_base_is_provisional = true
```

```catala
#[test]
declaration scope Test_W4IVA03_Final_Amount_Replaces_Provisional_Amount_Oracle:
  output result scope Iva_base_modification.IvaProvisionalTaxableBase
scope Test_W4IVA03_Final_Amount_Replaces_Provisional_Amount_Oracle:
  definition result.provisional_amount_determined_on_founded_criteria equals $250.00
  definition result.final_amount equals Present content $275.00
  assertion result.taxable_base = $275.00
  assertion result.taxable_base_is_provisional = false
```


```catala
#[test]
declaration scope Test_UncollectibleBaseZero_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleBaseZero_Oracle:
  definition result.taxable_base_before_reduction equals $0.00
  definition result.total_credit_amount equals $21.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $10.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals false
  definition result.taxable_base_of_operation_without_vat equals $0.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = false

#[test]
declaration scope Test_UncollectibleBaseBelow50_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleBaseBelow50_Oracle:
  definition result.taxable_base_before_reduction equals $49.99
  definition result.total_credit_amount equals $70.99
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $10.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals false
  definition result.taxable_base_of_operation_without_vat equals $49.99
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = false

#[test]
declaration scope Test_UncollectibleBaseAt50_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleBaseAt50_Oracle:
  definition result.taxable_base_before_reduction equals $50.00
  definition result.total_credit_amount equals $71.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $10.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals false
  definition result.taxable_base_of_operation_without_vat equals $50.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = false

#[test]
declaration scope Test_UncollectibleBaseAbove50_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleBaseAbove50_Oracle:
  definition result.taxable_base_before_reduction equals $50.01
  definition result.total_credit_amount equals $71.01
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $10.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals false
  definition result.taxable_base_of_operation_without_vat equals $50.01
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = true

#[test]
declaration scope Test_SixMonthVolumeZeroVolume_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthVolumeZeroVolume_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $0.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = true

#[test]
declaration scope Test_SixMonthVolumeBelowLimit_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthVolumeBelowLimit_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.03
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = true

#[test]
declaration scope Test_SixMonthVolumeAtLimit_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthVolumeAtLimit_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.04
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = true

#[test]
declaration scope Test_SixMonthVolumeAboveLimit_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthVolumeAboveLimit_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.05
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = false

#[test]
declaration scope Test_InsolvencyTwoMonthBeforeTwoMonthEnd_Oracle:
  output result scope Iva_base_modification.IvaInsolvencyBaseReduction
scope Test_InsolvencyTwoMonthBeforeTwoMonthEnd_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.unpaid_taxable_base_amount equals $100.00
  definition result.unpaid_repercutied_vat_amount equals $21.00
  definition result.insolvency_order_date equals Date.of_year_month_day of (2024, 2, 1)
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.insolvency_debtor_report_deadline_end_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 3, 30)
  definition result.taxpayer_elects_reduction equals true
  definition result.insolvency_conclusion_ground equals OtherGround
  assertion result.reduction_applies = true

#[test]
declaration scope Test_InsolvencyTwoMonthAtTwoMonthEnd_Oracle:
  output result scope Iva_base_modification.IvaInsolvencyBaseReduction
scope Test_InsolvencyTwoMonthAtTwoMonthEnd_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.unpaid_taxable_base_amount equals $100.00
  definition result.unpaid_repercutied_vat_amount equals $21.00
  definition result.insolvency_order_date equals Date.of_year_month_day of (2024, 2, 1)
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.insolvency_debtor_report_deadline_end_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 4, 1)
  definition result.taxpayer_elects_reduction equals true
  definition result.insolvency_conclusion_ground equals OtherGround
  assertion result.reduction_applies = false

#[test]
declaration scope Test_SixMonthTermBeforeSixMonths_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthTermBeforeSixMonths_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 30)
  assertion result.reduction_applies = false

#[test]
declaration scope Test_SixMonthTermAtSixMonths_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthTermAtSixMonths_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 31)
  assertion result.reduction_applies = true

#[test]
declaration scope Test_SixMonthTermAfterSixMonths_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthTermAfterSixMonths_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 8, 1)
  assertion result.reduction_applies = true

#[test]
declaration scope Test_OneYearTermBeforeOneYear_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_OneYearTermBeforeOneYear_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals OneYear
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2025, 1, 30)
  assertion result.reduction_applies = false

#[test]
declaration scope Test_OneYearTermAtOneYear_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_OneYearTermAtOneYear_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals OneYear
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2025, 1, 31)
  assertion result.reduction_applies = true

#[test]
declaration scope Test_OneYearTermAfterOneYear_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_OneYearTermAfterOneYear_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.total_credit_amount equals $121.00
  definition result.repercutied_vat_amount equals $21.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1,000.00
  definition result.uncollectible_term equals OneYear
  definition result.unpaid_credit_amount equals $100.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $100.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2025, 2, 1)
  assertion result.reduction_applies = true
```

```catala
#[test]
declaration scope Test_InsolvencyBaseReductionAt21Percent_Oracle:
  output result scope Iva_base_modification.IvaInsolvencyBaseReduction
scope Test_InsolvencyBaseReductionAt21Percent_Oracle:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.unpaid_repercutied_vat_amount equals $21.00
  definition result.unpaid_taxable_base_amount equals $100.00
  definition result.insolvency_order_date equals Date.of_year_month_day of (2024, 2, 1)
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.insolvency_debtor_report_deadline_end_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 3, 30)
  definition result.taxpayer_elects_reduction equals true
  definition result.insolvency_conclusion_ground equals OtherGround
  assertion result.reduction_applies = true
  assertion result.modified_taxable_base = $0.00

#[test]
declaration scope Test_UncollectibleCreditFullAndPartialAt21Percent_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleCreditFullAndPartialAt21Percent_Oracle:
  definition result.taxable_base_before_reduction equals $1000.00
  definition result.repercutied_vat_amount equals $210.00
  definition result.total_credit_amount equals $1210.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $1210.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $1000.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = true
  assertion result.uncollectible_credit_amount = $1000.00
  assertion result.modified_taxable_base = $0.00

#[test]
declaration scope Test_UncollectibleCreditHalfAt21Percent_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleCreditHalfAt21Percent_Oracle:
  definition result.taxable_base_before_reduction equals $1000.00
  definition result.repercutied_vat_amount equals $210.00
  definition result.total_credit_amount equals $1210.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $605.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $1000.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.reduction_applies = true
  assertion result.uncollectible_credit_amount = $500.00
  assertion result.modified_taxable_base = $500.00

#[test]
declaration scope Test_UncollectibleCreditZeroTotal_Oracle:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleCreditZeroTotal_Oracle:
  definition result.taxable_base_before_reduction equals $1000.00
  definition result.repercutied_vat_amount equals $210.00
  definition result.total_credit_amount equals $0.00
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $1000.00
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $605.00
  definition result.credit_recorded_in_required_ledgers equals true
  definition result.recipient_is_business_or_professional equals true
  definition result.taxable_base_of_operation_without_vat equals $1000.00
  definition result.collection_claimed_judicially_notarially_or_by_other_means equals true
  definition result.public_entity_certificate_provided equals false
  definition result.credit_owed_by_public_entity equals false
  definition result.cash_basis_regime_applies equals false
  definition result.cash_basis_accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 7, 1)
  assertion result.uncollectible_credit_amount = $0.00
  assertion result.modified_taxable_base = $1000.00
```
