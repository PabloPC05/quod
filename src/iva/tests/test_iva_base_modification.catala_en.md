> Using Iva_base_modification

# Tests (Coder) — W4-IVA-03

Casos de base cero y positiva, umbral de 50 euros con $49.99, $50.00 y $50.01, y volumen con $6,010,121.03, $6,010,121.04 y $6,010,121.05. Se prueban plazo de 2 meses, 6 meses y 1 año, entradas -$0.01 y fecha 2024-02-29.

```catala
#[test]
declaration scope Test_BaseReduction:
  output result scope Iva_base_modification.IvaBaseReduction
scope Test_BaseReduction:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.returned_reusable_packaging_amount equals $10.00
  definition result.post_operation_discounts_amount equals $5.00
  definition result.operation_void_amount equals $0.00
  definition result.price_altered_amount equals $0.00
  assertion result.modified_taxable_base = $85.00

#[test]
declaration scope Test_UncollectibleThreshold50:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleThreshold50:
  definition result.taxable_base_before_reduction equals $50.01
  definition result.total_credit_amount equals $60.51
  definition result.repercutied_vat_amount equals $10.50
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.last_or_only_instalment_due_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.operation_is_deferred_price_with_period_over_one_year equals false
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.04
  definition result.uncollectible_term equals SixMonths
  definition result.unpaid_credit_amount equals $0.00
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
declaration scope Test_ZeroAndNegativeMoney:
  output result scope Iva_base_modification.IvaBaseReduction
scope Test_ZeroAndNegativeMoney:
  definition result.taxable_base_before_reduction equals $0.00
  definition result.returned_reusable_packaging_amount equals ($0.00 - $1.00)
  definition result.post_operation_discounts_amount equals $0.00
  definition result.operation_void_amount equals $0.00
  definition result.price_altered_amount equals $0.00
  assertion result.modified_taxable_base = $0.00

#[test]
declaration scope Test_ProvisionalBase:
  output result scope Iva_base_modification.IvaProvisionalTaxableBase
scope Test_ProvisionalBase:
  definition result.provisional_amount_determined_on_founded_criteria equals $80.00
  definition result.final_amount equals Absent
  assertion result.taxable_base = $80.00
  assertion result.taxable_base_is_provisional = true

#[test]
declaration scope Test_TreasuryCredit:
  output result scope Iva_base_modification.IvaTreasuryCreditOnModification
scope Test_TreasuryCredit:
  definition result.repercutied_vat_amount equals $21.00
  definition result.recipient_applied_deduction_amount equals $10.00
  assertion result.treasury_credit_amount = $11.00
  assertion result.recipient_is_also_debtor = true

#[test]
declaration scope Test_BaseModificationProhibition:
  output result scope Iva_base_modification.IvaBaseModificationExclusion
scope Test_BaseModificationProhibition:
  definition result.taxable_base_before_modification equals $100.00
  definition result.credit_has_real_guarantee equals true
  definition result.real_guaranteed_amount equals $100.00
  definition result.credit_guaranteed_or_insured_by_entity equals false
  definition result.guaranteed_or_insured_amount equals $0.00
  definition result.credit_between_linked_parties equals false
  definition result.credit_owed_or_guaranteed_by_public_entity equals false
  definition result.modification_under_article_80_four equals false
  definition result.recipient_established_in_application_territory_or_canaries_ceuta_melilla equals true
  definition result.insolvency_order_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.accrual_date equals Date.of_year_month_day of (2023, 1, 1)
  assertion result.base_modification_is_prohibited = true
  assertion result.modifiable_amount = $0.00

#[test]
declaration scope Test_InsolvencyReductionDeadline:
  output result scope Iva_base_modification.IvaInsolvencyBaseReduction
scope Test_InsolvencyReductionDeadline:
  definition result.taxable_base_before_reduction equals $100.00
  definition result.unpaid_taxable_base_amount equals $100.00
  definition result.unpaid_repercutied_vat_amount equals $21.00
  definition result.insolvency_order_date equals Date.of_year_month_day of (2024, 1, 2)
  definition result.accrual_date equals Date.of_year_month_day of (2024, 1, 1)
  definition result.insolvency_debtor_report_deadline_end_date equals Date.of_year_month_day of (2024, 1, 31)
  definition result.reduction_request_date equals Date.of_year_month_day of (2024, 4, 1)
  definition result.taxpayer_elects_reduction equals true
  definition result.insolvency_conclusion_ground equals OtherGround
  assertion result.reduction_applies = false
```


```catala
#[test]
declaration scope Test_UncollectibleBaseZero:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleBaseZero:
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
declaration scope Test_UncollectibleBaseBelow50:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleBaseBelow50:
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
declaration scope Test_UncollectibleBaseAt50:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleBaseAt50:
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
declaration scope Test_UncollectibleBaseAbove50:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleBaseAbove50:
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
declaration scope Test_SixMonthVolumeZeroVolume:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthVolumeZeroVolume:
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
declaration scope Test_SixMonthVolumeBelowLimit:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthVolumeBelowLimit:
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
declaration scope Test_SixMonthVolumeAtLimit:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthVolumeAtLimit:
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
declaration scope Test_SixMonthVolumeAboveLimit:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthVolumeAboveLimit:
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
declaration scope Test_InsolvencyTwoMonthBeforeTwoMonthEnd:
  output result scope Iva_base_modification.IvaInsolvencyBaseReduction
scope Test_InsolvencyTwoMonthBeforeTwoMonthEnd:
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
declaration scope Test_InsolvencyTwoMonthAtTwoMonthEnd:
  output result scope Iva_base_modification.IvaInsolvencyBaseReduction
scope Test_InsolvencyTwoMonthAtTwoMonthEnd:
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
declaration scope Test_SixMonthTermBeforeSixMonths:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthTermBeforeSixMonths:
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
declaration scope Test_SixMonthTermAtSixMonths:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthTermAtSixMonths:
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
declaration scope Test_SixMonthTermAfterSixMonths:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_SixMonthTermAfterSixMonths:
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
declaration scope Test_OneYearTermBeforeOneYear:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_OneYearTermBeforeOneYear:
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
declaration scope Test_OneYearTermAtOneYear:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_OneYearTermAtOneYear:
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
declaration scope Test_OneYearTermAfterOneYear:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_OneYearTermAfterOneYear:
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
declaration scope Test_InsolvencyBaseReductionAt21Percent:
  output result scope Iva_base_modification.IvaInsolvencyBaseReduction
scope Test_InsolvencyBaseReductionAt21Percent:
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
declaration scope Test_UncollectibleCreditFullAndPartialAt21Percent:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleCreditFullAndPartialAt21Percent:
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
declaration scope Test_UncollectibleCreditHalfAt21Percent:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleCreditHalfAt21Percent:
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
declaration scope Test_UncollectibleCreditZeroTotal:
  output result scope Iva_base_modification.IvaUncollectibleCreditReduction
scope Test_UncollectibleCreditZeroTotal:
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
