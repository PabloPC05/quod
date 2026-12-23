> Using Iva_period_settlement

# Tests (Coder) — W4-IVA-14

## Frontera de volumen de operaciones: 6.010.121,04 euros

```catala
#[test]
declaration scope Test_W4IVA14_Volumen_Inferior:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_Volumen_Inferior:
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.03
  definition result.acquired_business_patrimony_volume_amount equals $0
  definition result.transmitted_patrimony_volume_amount equals $0
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_Volumen_En_Limite:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_Volumen_En_Limite:
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.04
  definition result.acquired_business_patrimony_volume_amount equals $0
  definition result.transmitted_patrimony_volume_amount equals $0
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_Volumen_Supera_Un_Centimo:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_Volumen_Supera_Un_Centimo:
  definition result.annual_volume_of_operations_previous_year equals $6,010,121.05
  definition result.acquired_business_patrimony_volume_amount equals $0
  definition result.transmitted_patrimony_volume_amount equals $0
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = MonthlyNatural
  assertion result.monthly_settlement_required = true
```

```catala
#[test]
declaration scope Test_W4IVA14_Adquisicion_De_Patrimonio_Suma_Volumenes:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_Adquisicion_De_Patrimonio_Suma_Volumenes:
  definition result.annual_volume_of_operations_previous_year equals $5,000,000.00
  definition result.acquired_business_patrimony_volume_amount equals $1.00
  definition result.transmitted_patrimony_volume_amount equals $1,010,121.04
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = QuarterlyNatural
  assertion result.monthly_settlement_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_Adquisicion_Suma_Supera_Un_Centimo:
  output result scope Iva_period_settlement.IvaSettlementPeriod

scope Test_W4IVA14_Adquisicion_Suma_Supera_Un_Centimo:
  definition result.annual_volume_of_operations_previous_year equals $5,000,000.00
  definition result.acquired_business_patrimony_volume_amount equals $1.00
  definition result.transmitted_patrimony_volume_amount equals $1,010,121.05
  definition result.authorised_for_monthly_refund equals false
  definition result.applies_special_group_of_entities_regime equals false
  definition result.holder_of_tax_warehouse_of_hydrocarbons_or_extractor equals false
  assertion result.settlement_period_class = MonthlyNatural
  assertion result.monthly_settlement_required = true
```

## Fechas de presentación y fin de mes

```catala
#[test]
declaration scope Test_W4IVA14_Plazo_Trimestral_Dia_20:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_Plazo_Trimestral_Dia_20:
  definition result.settlement_period_class equals QuarterlyNatural
  definition result.period_end_date equals |2026-03-31|
  definition result.is_last_or_only_period_of_the_year equals false
  assertion result.filing_deadline = |2026-04-20|
  assertion result.filing_deadline_day = 20
```

```catala
#[test]
declaration scope Test_W4IVA14_Plazo_Ultimo_Periodo_Dia_30:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_Plazo_Ultimo_Periodo_Dia_30:
  definition result.settlement_period_class equals QuarterlyNatural
  definition result.period_end_date equals |2026-12-31|
  definition result.is_last_or_only_period_of_the_year equals true
  assertion result.filing_deadline = |2027-01-30|
  assertion result.filing_deadline_day = 30
```

```catala
#[test]
declaration scope Test_W4IVA14_Plazo_Mensual_Enero_Fin_De_Febrero:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_Plazo_Mensual_Enero_Fin_De_Febrero:
  definition result.settlement_period_class equals MonthlyNatural
  definition result.period_end_date equals |2024-01-31|
  definition result.is_last_or_only_period_of_the_year equals false
  assertion result.filing_deadline = |2024-02-29|
  assertion result.filing_deadline_day = 29
```

```catala
#[test]
declaration scope Test_W4IVA14_Plazo_Mensual_Fin_De_Mes:
  output result scope Iva_period_settlement.IvaSettlementFilingDeadline

scope Test_W4IVA14_Plazo_Mensual_Fin_De_Mes:
  definition result.settlement_period_class equals MonthlyNatural
  definition result.period_end_date equals |2026-07-31|
  definition result.is_last_or_only_period_of_the_year equals false
  assertion result.filing_deadline = |2026-08-30|
  assertion result.filing_deadline_day = 30
```

## Liquidación, saldos previos e importes negativos

```catala
#[test]
declaration scope Test_W4IVA14_Liquidacion_A_Ingresar_Con_Compensacion:
  output result scope Iva_period_settlement.IvaPeriodSettlement

scope Test_W4IVA14_Liquidacion_A_Ingresar_Con_Compensacion:
  definition result.accrued_vat_amount equals $1,200.00
  definition result.deductible_vat_amount equals $700.00
  definition result.pending_compensation_from_previous_periods equals $100.00
  definition result.taxpayer_opts_for_refund equals false
  definition result.refund_option_available equals false
  assertion result.settlement_result = $500.00
  assertion result.amount_to_pay = $400.00
  assertion result.amount_to_compensate = $0.00
  assertion result.amount_to_refund = $0.00
  assertion result.final_balance_after_compensation = $400.00
```

```catala
#[test]
declaration scope Test_W4IVA14_Liquidacion_Negativa_Se_Compensa:
  output result scope Iva_period_settlement.IvaPeriodSettlement

scope Test_W4IVA14_Liquidacion_Negativa_Se_Compensa:
  definition result.accrued_vat_amount equals $100.00
  definition result.deductible_vat_amount equals $250.00
  definition result.pending_compensation_from_previous_periods equals $20.00
  definition result.taxpayer_opts_for_refund equals false
  definition result.refund_option_available equals true
  assertion result.settlement_result = -$150.00
  assertion result.amount_to_pay = $0.00
  assertion result.amount_to_compensate = $170.00
  assertion result.amount_to_refund = $0.00
  assertion result.final_balance_after_compensation = -$170.00
```

```catala
#[test]
declaration scope Test_W4IVA14_Liquidacion_Negativa_Se_Devuelve:
  output result scope Iva_period_settlement.IvaPeriodSettlement

scope Test_W4IVA14_Liquidacion_Negativa_Se_Devuelve:
  definition result.accrued_vat_amount equals $100.00
  definition result.deductible_vat_amount equals $250.00
  definition result.pending_compensation_from_previous_periods equals $20.00
  definition result.taxpayer_opts_for_refund equals true
  definition result.refund_option_available equals true
  assertion result.settlement_result = -$150.00
  assertion result.amount_to_pay = $0.00
  assertion result.amount_to_compensate = $0.00
  assertion result.amount_to_refund = $170.00
  assertion result.final_balance_after_compensation = -$170.00
```

```catala
#[test]
declaration scope Test_W4IVA14_Dinero_Negativo_Conserva_El_Signo:
  output result scope Iva_period_settlement.IvaPeriodSettlement

scope Test_W4IVA14_Dinero_Negativo_Conserva_El_Signo:
  definition result.accrued_vat_amount equals -$10.00
  definition result.deductible_vat_amount equals $0.00
  definition result.pending_compensation_from_previous_periods equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  definition result.refund_option_available equals false
  assertion result.settlement_result = -$10.00
  assertion result.amount_to_pay = $0.00
  assertion result.amount_to_compensate = $10.00
  assertion result.amount_to_refund = $0.00
  assertion result.final_balance_after_compensation = -$10.00
```

## Obligaciones y concurso

```catala
#[test]
declaration scope Test_W4IVA14_Obligaciones_Ordinarias:
  output result scope Iva_period_settlement.IvaSettlementObligations

scope Test_W4IVA14_Obligaciones_Ordinarias:
  definition result.carries_out_only_exempt_operations_under_articles_20_and_26 equals false
  definition result.administration_has_sufficient_information equals false
  assertion result.periodic_self_assessment_required = true
  assertion result.annual_summary_return_required = true
  assertion result.electronic_filing_required = true
```

```catala
#[test]
declaration scope Test_W4IVA14_Exento_Y_Informacion_Suficiente:
  output result scope Iva_period_settlement.IvaSettlementObligations

scope Test_W4IVA14_Exento_Y_Informacion_Suficiente:
  definition result.carries_out_only_exempt_operations_under_articles_20_and_26 equals true
  definition result.administration_has_sufficient_information equals true
  assertion result.periodic_self_assessment_required = false
  assertion result.annual_summary_return_required = false
  assertion result.electronic_filing_required = false
```

```catala
#[test]
declaration scope Test_W4IVA14_Concurso_Con_Saldo_Favorable:
  output result scope Iva_period_settlement.IvaInsolvencyPeriodSettlement

scope Test_W4IVA14_Concurso_Con_Saldo_Favorable:
  definition result.insolvency_declared_in_the_period equals true
  definition result.balance_in_favour_before_the_insolvency equals $25.00
  assertion result.two_declarations_required = true
  assertion result.compensation_between_both_declarations_available = true
```

```catala
#[test]
declaration scope Test_W4IVA14_Sin_Concurso:
  output result scope Iva_period_settlement.IvaInsolvencyPeriodSettlement

scope Test_W4IVA14_Sin_Concurso:
  definition result.insolvency_declared_in_the_period equals false
  definition result.balance_in_favour_before_the_insolvency equals $25.00
  assertion result.two_declarations_required = false
  assertion result.compensation_between_both_declarations_available = false
```
