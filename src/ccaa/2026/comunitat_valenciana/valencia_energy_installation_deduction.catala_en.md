> Module Valencia_energy_installation_deduction
> Using Fiscal_types

# W2-CV-12 — Deducción por instalaciones de autoconsumo y de energía renovable en la vivienda (art. 4.Uno.o)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-12`; artículos: Valencia 4.Uno.o). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0094a12e67843dc4f0f4619500d5f950a503aeb2d2e563cacf4486673489e70a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaEnergyInstallationDeduction:
  # Art. 4.Uno.o): «Los contribuyentes podrán deducirse un 40 % del importe de las cantidades
  # invertidas en instalaciones realizadas en la vivienda habitual del contribuyente o en
  # instalaciones colectivas del edificio» con las finalidades de las letras a), b) y c).
  input investment_amount content money
  # «Esta deducción podrá aplicarse a las inversiones realizadas en las viviendas que constituyan
  # segundas residencias ... si bien en este supuesto el porcentaje de deducción será del 20 %».
  input second_residence content boolean
  # «No darán derecho a practicar esta deducción aquellas instalaciones que sean de carácter
  # obligatorio en virtud de la aplicación del Real decreto 314/2006».
  input mandatory_by_building_code content boolean
  # «La parte de la inversión apoyada, en su caso, con subvenciones públicas no dará derecho a
  # deducción».
  input public_subsidy_amount content money
  # «La base máxima anual de esta deducción se establece en 8.800 euros por vivienda y ejercicio».
  internal deduction_percentage content decimal
  internal deductible_base content money
  output energy_installation_deduction content money
```
