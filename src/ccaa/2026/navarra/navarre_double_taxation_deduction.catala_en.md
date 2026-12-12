> Module Navarre_double_taxation_deduction

# W2-NA-39 — Deducción por doble imposición internacional (art. 67)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-39`; artículos: CCAA_NAVARRA 67). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3252650a95e7782c1fd4a317b0f80bc9962fed108c6ed82f6d1c9522675bcd8b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreDoubleTaxationDeduction:
  # Art. 67.1.a): impuesto efectivamente satisfecho en el extranjero.
  input foreign_tax_paid content money
  # Art. 67.1.b) y 67.2: tipo medio efectivo de gravamen sobre la parte de base liquidable
  # correspondiente a las rentas gravadas en el extranjero, diferenciando la parte general y la
  # especial del ahorro.
  input net_tax_liability content money
  input general_taxable_base content money
  input savings_taxable_base content money
  input foreign_income_general content money
  input foreign_income_savings content money
  internal effective_rate content optional of decimal
  output double_taxation_deduction content money
  # Art. 67.2: el tipo se expresa con dos decimales de porcentaje, como fracción en [0, 1].
  output effective_average_tax_rate content optional of decimal
```
