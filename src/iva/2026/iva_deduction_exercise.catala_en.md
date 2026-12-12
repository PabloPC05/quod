> Module Iva_deduction_exercise
> Using Fiscal_types

# W4-IVA-08 — Ejercicio del derecho a la deducción: plazo de cuatro años, caducidad y compensación del exceso de cuotas

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-08`; artículos: LIVA 99, LIVA 100). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `349d5294689dabdb2764abba36b73ed91a8a8023f498999e5b1dc632fe24ca08`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaSupportedQuotaTiming:
  # Art. 99.cuatro: momento en que se entienden soportadas las cuotas.
  input invoice_receipt_date content date
  input operation_accrual_date content date
  input accrual_rule_under_article_98_four content boolean
  input deduction_right_accrual_date content date
  output quota_supported_date content date

declaration scope IvaDestinationRectification:
  # Art. 99.dos: rectificación por alteración del destino previsible.
  input intended_destination_changed content boolean
  input destruction_or_loss_not_attributable_to_taxpayer content boolean
  output rectification_required content boolean

declaration scope IvaDeductionExerciseDeadline:
  # Art. 99.tres y art. 100: plazo de cuatro años y caducidad, incluso en los
  # supuestos de concurso y de controversia pendiente.
  input deduction_right_accrual_date content date
  input deduction_exercise_date content date
  input insolvency_declared content boolean
  input insolvency_period_end_date content date
  input dispute_final_resolution_date content optional of date
  internal four_year_period_end content date
  internal insolvency_four_year_period_end content date
  output deduction_exercise_deadline content date
  output deduction_period_rectification_available content boolean
  output deduction_right_has_lapsed content boolean

declaration scope IvaExcessCompensation:
  # Art. 99.cinco: compensación del exceso de cuotas deducibles en periodos
  # posteriores, con el plazo de cuatro años y la opción por la devolución.
  input excess_amount content money
  input origin_period_filing_date content date
  input compensation_claim_date content date
  input compensated_amount content money
  input taxpayer_opts_for_refund content boolean
  internal four_year_period_end content date
  output compensation_deadline content date
  output compensation_available content boolean
  output compensation_applies content boolean
  output pending_excess_after_compensation content money
```
