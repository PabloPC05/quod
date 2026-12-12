> Module Bizkaia_age_deduction
> Using Fiscal_types

# W2-BI-20 — Deducción por edad y deducción por viudedad (arts. 83 y 83 quinquies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-20`; artículos: Bizkaia 83, Bizkaia 83 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a79788afa419b75dde6c6009b05f110bac7fa74e4b51d967961b247d3e3cc548`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaAgeDeduction:
  # Art. 83.1 a 83.3: 393 euros desde 65 años y 714 desde 75, con la minoración lineal entre
  # 20.000 y 30.000 euros de base imponible del art. 83.4.
  input taxpayer_age content integer
  input tax_base content money
  output age_deduction content money

declaration scope BizkaiaWidowhoodDeduction:
  # Art. 83 quinquies: 200 euros con la misma minoración lineal, base imponible del apartado 3.
  input widow_or_widower content boolean
  input tax_base content money
  output widowhood_deduction content money
```
