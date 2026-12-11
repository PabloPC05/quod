> Module Extremadura_veterinary_expenses_deduction
> Using Fiscal_types

# W2-EX-14 — Deducción por gastos veterinarios de animales de compañía y perros de asistencia

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-14`; artículos: Extremadura 11 nonies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2c66de3ae3e509c2cfa6aadb5a296963ae655b4b9b078659efc6d7d8c0c0d73d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraVeterinaryExpensesDeduction:
  # Art. 11 nonies.1 y 4: 30 % de las cantidades satisfechas en el período impositivo en concepto
  # de gastos por servicios veterinarios derivados de la tenencia de animales de compañía.
  input companion_animal_veterinary_expenses content money
  # Art. 11 nonies.1 y 2.b): los mismos gastos cuando están vinculados a la tenencia de perros de
  # asistencia o de perros de aviso de víctimas de violencia de género.
  input assistance_dog_veterinary_expenses content money
  # Art. 11 nonies.3, último guión: suma de la base imponible general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal coefficient content decimal
  internal income_limit_met content boolean
  internal veterinary_expenses_total content money
  # Art. 11 nonies.1: 100 euros por declaración, que se incrementan hasta un máximo de 200 euros
  # cuando los gastos estén vinculados a la tenencia de perros de asistencia.
  internal maximum_deduction content money
  output veterinary_expenses_deduction content money
```
