> Module Valencia_electric_vehicle_deduction
> Using Fiscal_types

# W2-CV-19 — Deducción por adquisición de vehículos eléctricos nuevos (art. 4.Uno.y)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-19`; artículos: Valencia 4.Uno.y). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `007435b3387abc12f6b674ad788a71e840d63bfb55572fd617425ba3a278c608`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaElectricVehicleDeduction:
  # Art. 4.Uno.y): «El 10 % de las cantidades destinadas por el contribuyente durante el periodo
  # impositivo a la adquisición de vehículos nuevos pertenecientes a las categorías incluidas en
  # la Orden 5/2020, de 8 de junio».
  input vehicle_amount content money
  # «La base máxima de la deducción estará constituida por el importe máximo subvencionable para
  # cada tipo de vehículo, de acuerdo con la mencionada Orden 5/2020 ... incrementado en un 10 %,
  # del que se excluirá la parte de la adquisición financiada con subvenciones o ayudas públicas».
  input maximum_subsidised_amount content money
  input public_subsidy_amount content money
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  internal maximum_deductible_base content money
  output electric_vehicle_deduction content money
```
