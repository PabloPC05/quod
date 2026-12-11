> Module Catalonia_environment_and_forest_deductions
> Using Fiscal_types

# W2-CT-09 — Donaciones ambientales e inversiones forestales: 15 % con el límite del 5 % de la cuota íntegra autonómica (arts. 612-8 y 612-14)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-09`; artículos: Cataluña 612-8, Cataluña 612-14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c24ac03f5a00a5b1bbb8a52532edd215aa31da6f4401989a166612baca6ec47e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaEnvironmentDonationsDeduction:
  # Art. 612-8.1 del Decreto Legislativo 1/2024: 15 % de las cantidades donadas a favor de
  # fundaciones o asociaciones del censo de entidades ambientales del departamento
  # competente en materia de medio ambiente, «con el límite máximo del 5 % de la cuota
  # íntegra autonómica».
  input environment_donations_paid content money
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se mide el límite.
  input regional_gross_tax content money
  internal deduction_before_cap content decimal
  internal maximum_deduction content decimal
  output environment_donations_deduction content money

declaration scope CataloniaForestInvestmentDeduction:
  # Art. 612-14.1: 15 % de las cantidades invertidas en inversiones no productivas y en
  # prevención de incendios por titulares de terrenos forestales con un instrumento de
  # ordenación forestal aprobado y vigente, «con el límite máximo del 5% de la cuota íntegra
  # autonómica».
  input forest_investment_paid content money
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se mide el límite.
  input regional_gross_tax content money
  internal deduction_before_cap content decimal
  internal maximum_deduction content decimal
  output forest_investment_deduction content money
```
