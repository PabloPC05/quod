> Module Valencia_rental_income_deduction
> Using Fiscal_types

# W2-CV-09 — Deducción por rendimientos de arrendamientos de vivienda (art. 4.Uno.j)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-09`; artículos: Valencia 4.Uno.j). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e98ebc38b0363c6c72d5ea02e175b594f81de4ea3c7992b15d9fa33d4d41be60`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaRentalIncomeDeduction:
  # Art. 4.Uno.j): «el 5 % de los rendimientos íntegros en el periodo impositivo», con los
  # requisitos del precepto: contrato iniciado en el período, renta mensual que no supere el
  # precio de referencia y fianza depositada a favor de la Generalitat antes de que termine.
  input gross_rental_income content money
  input contract_started_in_period content boolean
  input monthly_rent_within_reference_price content boolean
  input deposit_paid_to_generalitat content boolean
  # Art. 4.Uno.j).2: «En el caso de que la vivienda hubiese estado arrendada con anterioridad por
  # una duración inferior a tres años, la persona inquilina no coincida con la establecida en el
  # contrato anterior».
  input previous_lease_duration_months content integer
  input tenant_differs_from_previous_contract content boolean
  # Art. 4.Dos: «La aplicación de las deducciones recogidas en las letras j, k, l, m y o ...
  # requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo
  # impositivo exceda del valor que arrojase su comprobación al comienzo del mismo en, al menos,
  # la cuantía de las inversiones realizadas».
  input wealth_increase_covers_investment content boolean
  # Art. 4.Uno.j), último párrafo: «La base máxima anual de esta deducción se establece en 3.300
  # euros».
  internal deductible_rental_income content money
  output rental_income_deduction content money
```
