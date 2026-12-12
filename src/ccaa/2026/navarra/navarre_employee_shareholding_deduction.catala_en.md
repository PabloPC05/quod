> Module Navarre_employee_shareholding_deduction

# W2-NA-32 — Deducción por participación de las personas trabajadoras en el capital (art. 62.11)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-32`; artículos: CCAA_NAVARRA 62.11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `623bb7f462cb6c42a8139d57e092b5007b3b363bbf5a1125ea0cdec9053a2892`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreEmployeeShareholdingDeduction:
  # Art. 62.11.a): 15 por 100 de la adquisición o suscripción, y 20 por 100 si es mujer.
  input acquisition_amount content money
  input is_woman content boolean
  # Art. 62.11.a), párrafo segundo: si hubo transmisión en los cinco años anteriores, la base es
  # solo el aumento de participación.
  input prior_transmission_within_five_years content boolean
  input participation_increase_amount content money
  # Art. 62.11.b) y c): 1.500 euros (2.000 si es mujer) por ejercicio y 6.000 euros (8.000 si es
  # mujer) acumulados, con arrastre de cuatro ejercicios.
  input previously_applied_deduction content money
  # Art. 62.11.d).1.º, 4.º y 5.º: tres años de los cinco anteriores, cinco años de mantenimiento
  # y el 20 % de participación con el grupo familiar.
  input worked_in_company_years content integer
  input maintenance_years content integer
  input family_participation_percentage content decimal
  input shares_are_listed content boolean
  input entity_is_patrimonial content boolean
  internal deduction_rate content decimal
  internal annual_cap content decimal
  internal accumulated_cap content decimal
  output employee_shareholding_deduction content money
  output employee_shareholding_carryforward content money
```
