> Module Bizkaia_deduction_carryforward
> Using Fiscal_types

# W2-BI-28 — Régimen especial de las deducciones pendientes y normas comunes de aplicación (arts. 93 bis y 93 ter)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-28`; artículos: Bizkaia 93 bis, Bizkaia 93 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `84e452780437747c707488acb973774ce5844d419d287a3d8b9b9959586b6156`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaDeductionCarryforward:
  # Arts. 93 bis y 93 ter: deducciones pendientes de los cinco ejercicios siguientes, con los
  # límites y porcentajes del período de origen y antes que las del ejercicio corriente.
  input pending_rent_deduction content money
  input pending_descendants_deduction content money
  input pending_housing_deduction content money
  input taxpayer_age content integer
  input available_gross_tax content money
  output applicable_pending_deductions content money
```
