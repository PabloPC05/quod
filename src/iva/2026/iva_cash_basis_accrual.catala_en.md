> Module Iva_cash_basis_accrual

# W4-IVR-09 — Régimen especial del criterio de caja: devengo diferido, derecho a la deducción y efectos del concurso

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-09`; artículos: LIVA 163 terdecies, LIVA 163 quinquiesdecies, LIVA 163 sexiesdecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8eb549bab6010a3425062999282a309b2d95257425f8d041f72579e69651866c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaCashBasisAccrual:
  # Art. 163 terdecies.uno y dos: devengo diferido al cobro. La rama la decide el constructor
  # de `collection_date` —`Absent` es «no se ha producido el cobro»— y la cuota es el tipo por
  # el importe percibido o, si no lo hubo, por `total_operation_amount`, el precio pendiente
  # (ADR 027 §5).
  input operation_date content date
  input collection_date content optional of date
  input collected_amount content money
  input total_operation_amount content money
  input vat_rate_of_the_operation content decimal
  internal deferred_accrual_deadline content date
  output vat_accrual_date content date
  output vat_accrued_in_the_period content money

declaration scope IvaCashBasisDeduction:
  # Art. 163 terdecies.tres: nacimiento, ejercicio y caducidad del derecho a la deducción. Sin
  # pago, el derecho nace con la cuota soportada entera y `paid_amount` no elige la rama
  # (ADR 027 §5).
  input operation_date content date
  input payment_date content optional of date
  input paid_amount content money
  input input_vat_amount content money
  input deduction_right_arose_on content date
  input deduction_exercised_on content date
  internal deferred_deduction_deadline content date
  output deduction_right_date content date
  output deductible_vat_in_the_period content money
  output deduction_right_lapsed content boolean

declaration scope IvaCashBasisRecipientDeduction:
  # Art. 163 quinquiesdecies.uno: derecho a la deducción del destinatario no acogido.
  # `recipient_is_under_the_cash_basis_regime` identifica el precepto aplicable y no anula la
  # salida: el destinatario acogido deduce por el art. 163 terdecies.tres.a), con la misma
  # fecha y la misma cuota (ADR 027 §5).
  input recipient_is_under_the_cash_basis_regime content boolean
  input operation_date content date
  input payment_date content optional of date
  input paid_amount content money
  input input_vat_amount content money
  internal deferred_deduction_deadline content date
  output deduction_right_date content date
  output deductible_vat_in_the_period content money

declaration scope IvaCashBasisInsolvency:
  # Art. 163 sexiesdecies: efectos del auto de declaración del concurso.
  input insolvency_order_date content date
  input pending_accrued_vat_amount content money
  input pending_input_vat_amount content money
  input deduction_right_arose_on content date
  output vat_accrued_on_the_insolvency_order_date content money
  output deductible_vat_on_the_insolvency_order_date content money
  output deduction_right_lapsed_before_the_insolvency content boolean
```
