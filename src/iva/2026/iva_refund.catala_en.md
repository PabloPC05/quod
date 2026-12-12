> Module Iva_refund
> Using Fiscal_types

# W4-IVA-13 — Devolución del saldo a favor: supuestos generales y plazo de la Administración

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-13`; artículos: LIVA 115). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ccdc9d9d0f225eb914ca3e9f959af992c1ed6eb08db834d729aba8ec6b4d92ab`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaRefundOfCreditBalance:
  # Art. 115.uno y 115.dos: devolución del saldo a favor al final del año o de
  # cada periodo de liquidación.
  input credit_balance_at_period_end content money
  input credit_balance_at_year_end content money
  input taxpayer_opts_for_monthly_refund content boolean
  output refundable_amount content money
  output refund_request_available content boolean
  output period_of_liquidation_is_monthly content boolean

declaration scope IvaRefundAdministrationDeadline:
  # Art. 115.tres: plazo de seis meses para la liquidación provisional y
  # devengo del interés de demora.
  input self_assessment_filing_date content date
  input self_assessment_filing_deadline_end_date content date
  input filing_presented_within_the_deadline content boolean
  input payment_order_date content optional of date
  internal six_month_period_start content date
  internal six_month_period_end content date
  output provisional_assessment_deadline content date
  output automatic_refund_applies content boolean
  output late_payment_interest_accrual_start_date content date
```
