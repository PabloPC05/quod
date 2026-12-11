> Module Catalonia_cooperative_deduction
> Using Fiscal_types

# W2-CT-11 — Deducción por inversión en sociedades cooperativas agrarias y de vivienda (art. 612-12)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-11`; artículos: Cataluña 612-12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a051452034ad8d7eb188a36f88feccb43e7853624fd7777f47fe020af5af952b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaCooperativeDeduction:
  # Art. 612-12.1 del Decreto Legislativo 1/2024: 20 % de las aportaciones de capital,
  # obligatorias y voluntarias, invertidas y efectivamente desembolsadas en sociedades
  # cooperativas agrarias o de vivienda, «con el límite de 3.000 euros por ejercicio».
  input capital_contributions_to_cooperative content money
  # Art. 612-12.2.2: la aportación no puede destinarse a una cooperativa de vivienda para
  # uso turístico o de corta duración, que queda fuera de la deducción.
  input contribution_to_touristic_housing_cooperative content boolean
  internal deduction_before_cap content decimal
  internal maximum_amount content money
  output cooperative_deduction content money
```
