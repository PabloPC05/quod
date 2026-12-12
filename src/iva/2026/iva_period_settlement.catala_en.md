> Module Iva_period_settlement
> Using Fiscal_types

# W4-IVA-14 — Liquidación periódica: periodo de liquidación, plazo de presentación y resultado de los Modelos 303 y 390

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-14`; artículos: RIVA 71). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b7b6bf9a5a3050fa64722ae2d038039cb78c3aac6edeed6dd3b3d0e0547ccdb4`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaSettlementPeriodClass:
  # RIVA art. 71.3: periodo de liquidación trimestral o mensual.
  -- QuarterlyNatural
  -- MonthlyNatural

declaration scope IvaSettlementPeriod:
  # RIVA art. 71.3: periodo de liquidación que corresponde al sujeto pasivo.
  input annual_volume_of_operations_previous_year content money
  input acquired_business_patrimony_volume_amount content money
  input transmitted_patrimony_volume_amount content money
  input authorised_for_monthly_refund content boolean
  input applies_special_group_of_entities_regime content boolean
  input holder_of_tax_warehouse_of_hydrocarbons_or_extractor content boolean
  internal volume_of_operations_exceeds_the_limit content boolean
  output settlement_period_class content IvaSettlementPeriodClass
  output monthly_settlement_required content boolean

declaration scope IvaSettlementFilingDeadline:
  # RIVA art. 71.4: plazo de presentación de la declaración-liquidación.
  input settlement_period_class content IvaSettlementPeriodClass
  input period_end_date content date
  input is_last_or_only_period_of_the_year content boolean
  internal filing_year content integer
  internal filing_month content integer
  internal filing_day content integer
  output filing_deadline content date
  output filing_deadline_day content integer

declaration scope IvaPeriodSettlement:
  # LIVA art. 99.uno con el RIVA art. 71: cuota devengada menos cuota deducible,
  # resultado del periodo y magnitudes de los Modelos 303 y 390.
  input accrued_vat_amount content money
  input deductible_vat_amount content money
  input pending_compensation_from_previous_periods content money
  input taxpayer_opts_for_refund content boolean
  input refund_option_available content boolean
  internal applied_deduction_amount content money
  output settlement_result content money
  output amount_to_pay content money
  output amount_to_compensate content money
  output amount_to_refund content money
  output final_balance_after_compensation content money

declaration scope IvaSettlementObligations:
  # RIVA art. 71.1, 71.2, 71.7 y 71.8: obligación de autoliquidar, resumen anual
  # y presentación electrónica.
  input carries_out_only_exempt_operations_under_articles_20_and_26 content boolean
  input administration_has_sufficient_information content boolean
  output periodic_self_assessment_required content boolean
  output annual_summary_return_required content boolean
  output electronic_filing_required content boolean

declaration scope IvaInsolvencyPeriodSettlement:
  # RIVA art. 71.5: dos declaraciones-liquidaciones en el periodo en que se
  # declara el concurso.
  input insolvency_declared_in_the_period content boolean
  input balance_in_favour_before_the_insolvency content money
  output two_declarations_required content boolean
  output compensation_between_both_declarations_available content boolean
```
