```catala
> Module Test_iva_period_settlement_oracle
> Using Iva_period_settlement

# Oracle independiente de W4-IVA-14. Los resultados se calculan desde RIVA 71,
# LIVA 99.uno y 115, y ADR 064/074; no se consulta la implementación.

# Umbral literal: 6.010.121,04 €. El número 1.º activa mensualidad solo por
# volumen propio estrictamente superior al umbral.
scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $0.00
  definition qualifying_business_patrimony_acquired = false
  definition business_patrimony_monthly_period_effective = false
  definition transmitted_patrimony_operations_volume_previous_year = $0.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = QuarterlyNatural
  assert monthly_settlement_required = false

scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $6,010,121.03
  definition qualifying_business_patrimony_acquired = false
  definition business_patrimony_monthly_period_effective = false
  definition transmitted_patrimony_operations_volume_previous_year = $0.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = QuarterlyNatural
  assert monthly_settlement_required = false

scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $6,010,121.04
  definition qualifying_business_patrimony_acquired = false
  definition business_patrimony_monthly_period_effective = false
  definition transmitted_patrimony_operations_volume_previous_year = $0.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = QuarterlyNatural
  assert monthly_settlement_required = false

scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $6,010,121.05
  definition qualifying_business_patrimony_acquired = false
  definition business_patrimony_monthly_period_effective = false
  definition transmitted_patrimony_operations_volume_previous_year = $0.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = MonthlyNatural
  assert monthly_settlement_required = true

# RIVA 71.3.2.º: frontera de la suma de volumen propio y volumen del
# transmitente realizado mediante el patrimonio. No se usa el valor del activo.
scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $0.00
  definition qualifying_business_patrimony_acquired = true
  definition business_patrimony_monthly_period_effective = true
  definition transmitted_patrimony_operations_volume_previous_year = $0.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = QuarterlyNatural
  assert monthly_settlement_required = false

scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $3,000,000.00
  definition qualifying_business_patrimony_acquired = true
  definition business_patrimony_monthly_period_effective = true
  definition transmitted_patrimony_operations_volume_previous_year = $3,010,121.03
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = QuarterlyNatural
  assert monthly_settlement_required = false

scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $3,000,000.00
  definition qualifying_business_patrimony_acquired = true
  definition business_patrimony_monthly_period_effective = true
  definition transmitted_patrimony_operations_volume_previous_year = $3,010,121.04
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = QuarterlyNatural
  assert monthly_settlement_required = false

scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $3,000,000.00
  definition qualifying_business_patrimony_acquired = true
  definition business_patrimony_monthly_period_effective = true
  definition transmitted_patrimony_operations_volume_previous_year = $3,010,121.05
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = MonthlyNatural
  assert monthly_settlement_required = true

# Sin adquisición cualificada, el volumen atribuido al transmitente no se suma.
scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $3,000,000.00
  definition qualifying_business_patrimony_acquired = false
  definition business_patrimony_monthly_period_effective = true
  definition transmitted_patrimony_operations_volume_previous_year = $4,000,000.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert settlement_period_class = QuarterlyNatural
  assert monthly_settlement_required = false

# Los supuestos independientes 3.º a 5.º bastan por sí mismos.
scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $0.00
  definition qualifying_business_patrimony_acquired = false
  definition business_patrimony_monthly_period_effective = false
  definition transmitted_patrimony_operations_volume_previous_year = $0.00
  definition authorised_for_monthly_refund = true
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert monthly_settlement_required = true

scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $0.00
  definition qualifying_business_patrimony_acquired = false
  definition business_patrimony_monthly_period_effective = false
  definition transmitted_patrimony_operations_volume_previous_year = $0.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = true
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert monthly_settlement_required = true

scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $0.00
  definition qualifying_business_patrimony_acquired = false
  definition business_patrimony_monthly_period_effective = false
  definition transmitted_patrimony_operations_volume_previous_year = $0.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = true
  assert monthly_settlement_required = true

# RIVA 71.3.2.º: antes de surtir efecto la transmisión, la suma no cambia el
# periodo en curso; después de su efecto sí lo cambia.
scope IvaSettlementPeriod
  definition annual_volume_of_operations_previous_year = $3,000,000.00
  definition qualifying_business_patrimony_acquired = true
  definition business_patrimony_monthly_period_effective = false
  definition transmitted_patrimony_operations_volume_previous_year = $4,000,000.00
  definition authorised_for_monthly_refund = false
  definition applies_special_group_of_entities_regime = false
  definition holder_of_tax_warehouse_of_hydrocarbons_or_extractor = false
  assert monthly_settlement_required = false

# Plazo trimestral ordinario: día 20 natural del mes siguiente.
scope IvaSettlementFilingDeadline
  definition settlement_period_class = QuarterlyNatural
  definition period_end_date = Date.of_year_month_day 2026 3 31
  definition is_last_or_only_period_of_the_year = false
  assert filing_deadline = Date.of_year_month_day 2026 4 20
  assert filing_deadline_day = 20

scope IvaSettlementFilingDeadline
  definition settlement_period_class = QuarterlyNatural
  definition period_end_date = Date.of_year_month_day 2026 6 30
  definition is_last_or_only_period_of_the_year = false
  assert filing_deadline = Date.of_year_month_day 2026 7 20
  assert filing_deadline_day = 20

scope IvaSettlementFilingDeadline
  definition settlement_period_class = QuarterlyNatural
  definition period_end_date = Date.of_year_month_day 2026 9 30
  definition is_last_or_only_period_of_the_year = false
  assert filing_deadline = Date.of_year_month_day 2026 10 20
  assert filing_deadline_day = 20

# Último o único periodo trimestral: 30 de enero.
scope IvaSettlementFilingDeadline
  definition settlement_period_class = QuarterlyNatural
  definition period_end_date = Date.of_year_month_day 2026 12 31
  definition is_last_or_only_period_of_the_year = true
  assert filing_deadline = Date.of_year_month_day 2027 1 30
  assert filing_deadline_day = 30

# Plazo mensual: día 30 del mes siguiente, también para febrero; no día 20.
scope IvaSettlementFilingDeadline
  definition settlement_period_class = MonthlyNatural
  definition period_end_date = Date.of_year_month_day 2026 2 28
  definition is_last_or_only_period_of_the_year = false
  assert filing_deadline = Date.of_year_month_day 2026 3 30
  assert filing_deadline_day = 30

scope IvaSettlementFilingDeadline
  definition settlement_period_class = MonthlyNatural
  definition period_end_date = Date.of_year_month_day 2026 3 31
  definition is_last_or_only_period_of_the_year = false
  assert filing_deadline = Date.of_year_month_day 2026 4 30
  assert filing_deadline_day = 30

scope IvaSettlementFilingDeadline
  definition settlement_period_class = MonthlyNatural
  definition period_end_date = Date.of_year_month_day 2026 4 30
  definition is_last_or_only_period_of_the_year = false
  assert filing_deadline = Date.of_year_month_day 2026 5 30
  assert filing_deadline_day = 30

scope IvaSettlementFilingDeadline
  definition settlement_period_class = MonthlyNatural
  definition period_end_date = Date.of_year_month_day 2026 12 31
  definition is_last_or_only_period_of_the_year = true
  assert filing_deadline = Date.of_year_month_day 2027 1 30
  assert filing_deadline_day = 30

# ADR 064: enero mensual vence el último día de febrero, incluso en año
# bisiesto; el booleano de último periodo no sustituye esta regla.
scope IvaSettlementFilingDeadline
  definition settlement_period_class = MonthlyNatural
  definition period_end_date = Date.of_year_month_day 2024 1 31
  definition is_last_or_only_period_of_the_year = false
  assert filing_deadline = Date.of_year_month_day 2024 2 29
  assert filing_deadline_day = 29

scope IvaSettlementFilingDeadline
  definition settlement_period_class = MonthlyNatural
  definition period_end_date = Date.of_year_month_day 2026 1 31
  definition is_last_or_only_period_of_the_year = false
  assert filing_deadline = Date.of_year_month_day 2026 2 28
  assert filing_deadline_day = 28

# Liquidación: cuota devengada menos deducible; el signo se conserva y el saldo
# negativo se compensa, salvo opción de devolución disponible.
scope IvaPeriodSettlement
  definition accrued_vat_amount = $120.00
  definition deductible_vat_amount = $50.00
  definition pending_compensation_from_previous_periods = $10.00
  definition taxpayer_opts_for_refund = false
  definition refund_option_available = false
  assert settlement_result = $70.00
  assert amount_to_pay = $60.00
  assert amount_to_compensate = $0.00
  assert amount_to_refund = $0.00
  assert final_balance_after_compensation = $60.00

scope IvaPeriodSettlement
  definition accrued_vat_amount = $10.00
  definition deductible_vat_amount = $30.00
  definition pending_compensation_from_previous_periods = $0.00
  definition taxpayer_opts_for_refund = false
  definition refund_option_available = false
  assert settlement_result = -$20.00
  assert amount_to_pay = $0.00
  assert amount_to_compensate = $20.00
  assert amount_to_refund = $0.00
  assert final_balance_after_compensation = -$20.00

scope IvaPeriodSettlement
  definition accrued_vat_amount = $10.00
  definition deductible_vat_amount = $30.00
  definition pending_compensation_from_previous_periods = $0.00
  definition taxpayer_opts_for_refund = true
  definition refund_option_available = true
  assert settlement_result = -$20.00
  assert amount_to_pay = $0.00
  assert amount_to_compensate = $0.00
  assert amount_to_refund = $20.00
  assert final_balance_after_compensation = $0.00

scope IvaPeriodSettlement
  definition accrued_vat_amount = $10.00
  definition deductible_vat_amount = $30.00
  definition pending_compensation_from_previous_periods = $5.00
  definition taxpayer_opts_for_refund = true
  definition refund_option_available = false
  assert settlement_result = -$20.00
  assert amount_to_pay = $0.00
  assert amount_to_compensate = $25.00
  assert amount_to_refund = $0.00
  assert final_balance_after_compensation = -$25.00

# Obligaciones: la exención exclusiva de arts. 20 y 26 elimina la periódica,
# el resumen y la presentación electrónica; la suficiencia de información por
# sí sola exonera el resumen anual, no la autoliquidación periódica.
scope IvaSettlementObligations
  definition carries_out_only_exempt_operations_under_articles_20_and_26 = true
  definition administration_has_sufficient_information = true
  assert periodic_self_assessment_required = false
  assert annual_summary_return_required = false
  assert electronic_filing_required = false

scope IvaSettlementObligations
  definition carries_out_only_exempt_operations_under_articles_20_and_26 = true
  definition administration_has_sufficient_information = false
  assert periodic_self_assessment_required = false
  assert annual_summary_return_required = false
  assert electronic_filing_required = false

scope IvaSettlementObligations
  definition carries_out_only_exempt_operations_under_articles_20_and_26 = false
  definition administration_has_sufficient_information = true
  assert periodic_self_assessment_required = true
  assert annual_summary_return_required = false
  assert electronic_filing_required = true

scope IvaSettlementObligations
  definition carries_out_only_exempt_operations_under_articles_20_and_26 = false
  definition administration_has_sufficient_information = false
  assert periodic_self_assessment_required = true
  assert annual_summary_return_required = true
  assert electronic_filing_required = true

# Concurso: saldo preconcursal favorable compensable con la declaración
# posterior; el saldo desfavorable no habilita compensación entre ambas.
scope IvaInsolvencyPeriodSettlement
  definition insolvency_declared_in_the_period = true
  definition balance_in_favour_before_the_insolvency = -$25.00
  assert two_declarations_required = true
  assert compensation_between_both_declarations_available = true

scope IvaInsolvencyPeriodSettlement
  definition insolvency_declared_in_the_period = true
  definition balance_in_favour_before_the_insolvency = $25.00
  assert two_declarations_required = true
  assert compensation_between_both_declarations_available = false

scope IvaInsolvencyPeriodSettlement
  definition insolvency_declared_in_the_period = false
  definition balance_in_favour_before_the_insolvency = -$25.00
  assert two_declarations_required = false
  assert compensation_between_both_declarations_available = false
```
