> Module Lis_instalment_payment
> Using Fiscal_types

# W4-IS-08 — Pagos fraccionados del Modelo 202: modalidad del art. 40.2 y modalidad del art. 40.3

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-08`; artículos: LIS 40). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3b46fca6ec7d5a9253cd3251b18e76fa8da8b7ebbc3f749d6f86af61c2d88419`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LisInstalmentPaymentObligation:
  # Art. 40.1 y 40.3: obligación de efectuar el pago fraccionado y modalidad aplicable.
  input entity_under_article_29_4_or_5 content boolean
  input net_turnover_previous_twelve_months content money
  input period_instalment_option_exercised content boolean
  output instalment_payment_required content boolean
  output period_instalment_modality_compulsory content boolean
  output period_instalment_modality_applies content boolean

declaration scope LisPriorPeriodInstalmentPayment:
  # Art. 40.2: base de la cuota íntegra del último período con plazo de declaración vencido y
  # porcentaje del 18 por ciento.
  input prior_period_gross_tax content money
  input prior_period_deductions_and_bonuses content money
  input prior_period_withholdings_and_payments_on_account content money
  internal instalment_payment_base content money
  output instalment_payment_amount content money

declaration scope LisPeriodInstalmentPayment:
  # Art. 40.3: cinco séptimos del tipo de gravamen sobre la base imponible del período.
  input partial_period_taxable_base content money
  input applicable_tax_rate content decimal
  input period_bonuses content money
  input withholdings_and_payments_on_account content money
  input prior_instalments_of_the_period content money
  internal instalment_percentage content decimal
  internal gross_instalment_payment content money
  output instalment_payment_amount content money
```
