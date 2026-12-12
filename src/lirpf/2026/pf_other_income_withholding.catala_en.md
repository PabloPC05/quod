> Module Pf_other_income_withholding

# W4-PF-05 — Importe de las retenciones sobre derechos de imagen, resto del art. 75.2.b), premios y derechos de suscripción

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/pagos_a_cuenta.json`, ticket `W4-PF-05`; artículos: RIRPF 99, RIRPF 101). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0652d3a478070fd709d83ae6409424c13b23347be51d17708016b30fb4347e1f`) al implementar el bloque `catala`.

```catala-metadata
declaration scope PfImageRightsAndOtherIncomeWithholding:
  # Art. 101.1 RIRPF: 24 por ciento sobre los ingresos íntegros satisfechos por la cesión del
  # derecho a la explotación del derecho de imagen. Art. 101.2: 19 por ciento sobre los ingresos
  # íntegros satisfechos de los restantes conceptos del art. 75.2.b), con el 15 por ciento de la
  # propiedad intelectual y el 7 por ciento de sus anticipos a cuenta. El porcentaje se consume de
  # Withholdings.FixedWithholdings (W1-18): este scope solo fija la base y el importe.
  input gross_income_paid content money
  input withholding_rate content decimal
  output withholding_base content money
  output withholding_amount content money

declaration scope PfPrizesWithholding:
  # Art. 99.1 RIRPF: la retención sobre los premios en metálico es del 19 por ciento de su importe.
  # Art. 75.3.f): no existe obligación de retener cuando la base de retención no sea superior a
  # 300 euros o cuando el premio proceda de juegos organizados al amparo del Real Decreto-ley
  # 16/1977.
  input prize_amount content money
  input withholding_rate content decimal
  input prize_under_ley_16_1977_gaming_regulation content boolean
  internal retention_excluded content boolean
  output retention_required content boolean
  output withholding_base content money
  output withholding_amount content money

declaration scope PfSubscriptionRightsWithholding:
  # Art. 99.3 RIRPF: 19 por ciento sobre el importe obtenido en la operación o, cuando el obligado
  # a practicar la retención sea la entidad depositaria, sobre el importe recibido por ésta para su
  # entrega al contribuyente.
  input amount_obtained_in_the_operation content money
  input amount_received_by_depositary_entity content money
  input withholding_obligor_is_depositary_entity content boolean
  input withholding_rate content decimal
  output withholding_base content money
  output withholding_amount content money
```
