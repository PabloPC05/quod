> Using Iva_period_settlement

# Tests (Oracle) — W4-IVA-14 Liquidación periódica

Oracle ciego. Los resultados se calculan desde el contrato congelado, RIVA art. 71,
LIVA art. 99.uno y los ADR 064 y 074.

## Periodo de liquidación

```catala
#[test]
declaration scope Test_W4IVA14_volume_zero:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_volume_zero:
  definition result.annual_volume_of_operations_previous_year equals $0.00
  definition result.qualifying_business_patrimony_acquired equals false
  definition result.business_patrimony_monthly_period_effective equals false
  definition result.transmitted_patrimony_operations_volume_previous_year equals $0.00
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_volume_below_limit:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_volume_below_limit:
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.03
  definition result.qualifying_business_patrimony_acquired equals false
  definition result.business_patrimony_monthly_period_effective equals false
  definition result.transmitted_patrimony_operations_volume_previous_year equals $0.00
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_volume_at_limit:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_volume_at_limit:
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.04
  definition result.qualifying_business_patrimony_acquired equals false
  definition result.business_patrimony_monthly_period_effective equals false
  definition result.transmitted_patrimony_operations_volume_previous_year equals $0.00
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_volume_above_limit:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_volume_above_limit:
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.05
  definition result.qualifying_business_patrimony_acquired equals false
  definition result.business_patrimony_monthly_period_effective equals false
  definition result.transmitted_patrimony_operations_volume_previous_year equals $0.00
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = MonthlyNatural
  assertion result.monthly_settlement_required = true
```

```catala
#[test]
declaration scope Test_W4IVA14_negative_volume:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_negative_volume:
  definition result.annual_volume_of_operations_previous_year equals -$1.00
  definition result.qualifying_business_patrimony_acquired equals false
  definition result.business_patrimony_monthly_period_effective equals false
  definition result.transmitted_patrimony_operations_volume_previous_year equals $0.00
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_acquired_volume_at_limit:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_acquired_volume_at_limit:
  definition result.annual_volume_of_operations_previous_year equals $5,000,000.00
  definition result.qualifying_business_patrimony_acquired equals true
  definition result.business_patrimony_monthly_period_effective equals true
  definition result.transmitted_patrimony_operations_volume_previous_year equals $1,010,121.04
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_acquired_volume_above_limit:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_acquired_volume_above_limit:
  definition result.annual_volume_of_operations_previous_year equals $5,000,000.00
  definition result.qualifying_business_patrimony_acquired equals true
  definition result.business_patrimony_monthly_period_effective equals true
  definition result.transmitted_patrimony_operations_volume_previous_year equals $1,010,121.05
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = MonthlyNatural
  assertion result.monthly_settlement_required = true
```

```catala
#[test]
declaration scope Test_W4IVA14_acquisition_not_effective:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_acquisition_not_effective:
  definition result.annual_volume_of_operations_previous_year equals $5,000,000.00
  definition result.qualifying_business_patrimony_acquired equals true
  definition result.business_patrimony_monthly_period_effective equals false
  definition result.transmitted_patrimony_operations_volume_previous_year equals $2,000,000.00
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_independent_monthly_trigger:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_independent_monthly_trigger:
  definition result.annual_volume_of_operations_previous_year equals $0.00
  definition result.qualifying_business_patrimony_acquired equals false
  definition result.business_patrimony_monthly_period_effective equals false
  definition result.transmitted_patrimony_operations_volume_previous_year equals $0.00
  definition result.authorised_for_monthly_refund equals true
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = MonthlyNatural
  assertion result.monthly_settlement_required = true
```

## Plazos de presentación

```catala
#[test]
declaration scope Test_W4IVA14_quarter_deadline:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_quarter_deadline:
  definition result.settlement_period_class equals QuarterlyNatural
  definition result.period_end_date equals |2026-03-31|
  definition result.is_last_or_only_period_of_the_year equals false
  assertion result.filing_deadline = |2026-04-20|
  assertion result.filing_deadline_day = 20
```

```catala
#[test]
declaration scope Test_W4IVA14_last_quarter_deadline:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_last_quarter_deadline:
  definition result.settlement_period_class equals QuarterlyNatural
  definition result.period_end_date equals |2026-12-31|
  definition result.is_last_or_only_period_of_the_year equals true
  assertion result.filing_deadline = |2027-01-30|
  assertion result.filing_deadline_day = 30
```

```catala
#[test]
declaration scope Test_W4IVA14_monthly_january_deadline_nonleap:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_monthly_january_deadline_nonleap:
  definition result.settlement_period_class equals MonthlyNatural
  definition result.period_end_date equals |2026-01-31|
  definition result.is_last_or_only_period_of_the_year equals false
  assertion result.filing_deadline = |2026-02-28|
  assertion result.filing_deadline_day = 28
```

```catala
#[test]
declaration scope Test_W4IVA14_monthly_january_deadline_leap:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_monthly_january_deadline_leap:
  definition result.settlement_period_class equals MonthlyNatural
  definition result.period_end_date equals |2024-01-31|
  definition result.is_last_or_only_period_of_the_year equals false
  assertion result.filing_deadline = |2024-02-29|
  assertion result.filing_deadline_day = 29
```

```catala
#[test]
declaration scope Test_W4IVA14_monthly_february_deadline:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_monthly_february_deadline:
  definition result.settlement_period_class equals MonthlyNatural
  definition result.period_end_date equals |2024-02-29|
  definition result.is_last_or_only_period_of_the_year equals false
  assertion result.filing_deadline = |2024-03-30|
  assertion result.filing_deadline_day = 30
```

## Resultado de liquidación

```catala
#[test]
declaration scope Test_W4IVA14_positive_result:
  output result scope Iva_period_settlement.IvaPeriodSettlement

scope Test_W4IVA14_positive_result:
  definition result.accrued_vat_amount equals $100.00
  definition result.deductible_vat_amount equals $60.00
  definition result.pending_compensation_from_previous_periods equals $10.00
  definition result.taxpayer_opts_for_refund equals false
  definition result.refund_option_available equals true
  assertion result.settlement_result = $40.00
  assertion result.amount_to_pay = $30.00
  assertion result.amount_to_compensate = $0.00
  assertion result.amount_to_refund = $0.00
  assertion result.final_balance_after_compensation = $30.00
```

```catala
#[test]
declaration scope Test_W4IVA14_zero_result:
  output result scope Iva_period_settlement.IvaPeriodSettlement

scope Test_W4IVA14_zero_result:
  definition result.accrued_vat_amount equals $0.00
  definition result.deductible_vat_amount equals $0.00
  definition result.pending_compensation_from_previous_periods equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  definition result.refund_option_available equals false
  assertion result.settlement_result = $0.00
  assertion result.amount_to_pay = $0.00
  assertion result.amount_to_compensate = $0.00
  assertion result.amount_to_refund = $0.00
  assertion result.final_balance_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA14_negative_result:
  output result scope Iva_period_settlement.IvaPeriodSettlement

scope Test_W4IVA14_negative_result:
  definition result.accrued_vat_amount equals $0.00
  definition result.deductible_vat_amount equals $1.00
  definition result.pending_compensation_from_previous_periods equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  definition result.refund_option_available equals false
  assertion result.settlement_result = -$1.00
  assertion result.amount_to_pay = $0.00
  assertion result.amount_to_compensate = $1.00
  assertion result.amount_to_refund = $0.00
  assertion result.final_balance_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA14_negative_result_refund:
  output result scope Iva_period_settlement.IvaPeriodSettlement

scope Test_W4IVA14_negative_result_refund:
  definition result.accrued_vat_amount equals $0.00
  definition result.deductible_vat_amount equals $1.00
  definition result.pending_compensation_from_previous_periods equals $0.00
  definition result.taxpayer_opts_for_refund equals true
  definition result.refund_option_available equals true
  assertion result.settlement_result = -$1.00
  assertion result.amount_to_pay = $0.00
  assertion result.amount_to_compensate = $0.00
  assertion result.amount_to_refund = $1.00
  assertion result.final_balance_after_compensation = $0.00
```

## Obligaciones y concurso

```catala
#[test]
declaration scope Test_W4IVA14_regular_obligations:
  output result scope Iva_period_settlement.IvaSettlementObligations

scope Test_W4IVA14_regular_obligations:
  definition result.carries_out_only_exempt_operations_under_articles_20_and_26 equals false
  definition result.administration_has_sufficient_information equals false
  assertion result.periodic_self_assessment_required = true
  assertion result.annual_summary_return_required = true
  assertion result.electronic_filing_required = true
```

```catala
#[test]
declaration scope Test_W4IVA14_exempt_obligations:
  output result scope Iva_period_settlement.IvaSettlementObligations

scope Test_W4IVA14_exempt_obligations:
  definition result.carries_out_only_exempt_operations_under_articles_20_and_26 equals true
  definition result.administration_has_sufficient_information equals false
  assertion result.periodic_self_assessment_required = false
  assertion result.annual_summary_return_required = false
  assertion result.electronic_filing_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_information_sufficient:
  output result scope Iva_period_settlement.IvaSettlementObligations

scope Test_W4IVA14_information_sufficient:
  definition result.carries_out_only_exempt_operations_under_articles_20_and_26 equals false
  definition result.administration_has_sufficient_information equals true
  assertion result.periodic_self_assessment_required = true
  assertion result.annual_summary_return_required = false
  assertion result.electronic_filing_required = true
```

```catala
#[test]
declaration scope Test_W4IVA14_insolvency_negative_balance:
  output result scope Iva_period_settlement.IvaInsolvencyPeriodSettlement

scope Test_W4IVA14_insolvency_negative_balance:
  definition result.insolvency_declared_in_the_period equals true
  definition result.balance_in_favour_before_the_insolvency equals -$1.00
  assertion result.two_declarations_required = true
  assertion result.compensation_between_both_declarations_available = false
```

```catala
#[test]
declaration scope Test_W4IVA14_insolvency_favourable_balance:
  output result scope Iva_period_settlement.IvaInsolvencyPeriodSettlement

scope Test_W4IVA14_insolvency_favourable_balance:
  definition result.insolvency_declared_in_the_period equals true
  definition result.balance_in_favour_before_the_insolvency equals $1.00
  assertion result.two_declarations_required = true
  assertion result.compensation_between_both_declarations_available = true
```
