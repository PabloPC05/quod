> Module Murcia_single_parent_family_deduction
> Using Fiscal_types

# W2-MU-14 — Deducción por familia monoparental

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-14`; artículos: Murcia 1.Dieciséis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4560e72ca35d6aad7c7a9e6d44a609436b154f261777d36e9c93d1da401b5ba4`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaSingleParentFamilyDeduction:
  # Art. 1.Dieciséis.1: «Podrá aplicar una deducción de 303 euros sobre la cuota autonómica
  # del impuesto todo contribuyente que tenga a su cargo descendientes», siempre que no
  # conviva con otra persona ajena a ellos salvo ascendientes con derecho al mínimo por
  # ascendientes (hecho acreditado del llamador).
  input single_parent_family content boolean
  # Art. 1.Dieciséis.2: los descendientes no pueden tener rentas anuales, excluidas las
  # exentas, superiores a 8.000 euros (hecho acreditado del llamador).
  input dependent_descendants_income_limit_met content boolean
  # Art. 1.Dieciséis.5: «No tendrán derecho a esta deducción los contribuyentes cuya suma de
  # base imponible y anualidades por alimentos exentas excedan de 35.240 euros».
  input general_tax_base content money
  input savings_tax_base content money
  input exempt_food_annuities content money
  internal income_limit_met content boolean
  internal maximum_deduction content money
  output single_parent_family_deduction content money
```
