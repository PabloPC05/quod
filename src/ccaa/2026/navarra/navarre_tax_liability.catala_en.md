> Module Navarre_tax_liability

# W2-NA-38 — Cuota líquida y cuota diferencial (arts. 61 y 66)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-38`; artículos: CCAA_NAVARRA 61, CCAA_NAVARRA 66). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5ccbbbff5215bd1ff681177d28c0b9d406a5bc7eaf3d204339a24a862390bce0`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreTaxLiability:
  # Art. 61: cuota líquida = cuota íntegra menos las deducciones del art. 62, sin que pueda
  # resultar negativa.
  input gross_tax content money
  input total_deductions content money
  # Art. 66: la cuota diferencial minora la cuota líquida en las deducciones y los pagos a cuenta.
  input double_taxation_deduction content money
  input withholdings_and_payments_on_account content money
  input installment_payments content money
  input transparency_and_image_rights_deductions content money
  input nonresident_tax_paid_on_residence_change content money
  internal net_amount content decimal
  internal differential_amount content decimal
  output net_tax_liability content money
  output differential_tax_due content money
```
