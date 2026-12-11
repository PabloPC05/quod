> Module CastileAndLeon_multiple_birth_and_adoption_expenses_deductions
> Using Fiscal_types

# W2-CL-05 — Deducciones por partos o adopciones múltiples y por gastos de adopción

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-05`; artículos: Castilla y León 4.4, Castilla y León 4.5). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `506d95bfff4e299c2b3c72d46ec8e980ec5d29c1d47a4ce1e2cfc14d2edceda8`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonMultipleBirthDeduction:
  # Art. 4.4: partos múltiples o adopciones, simultáneos o independientes producidos en un
  # período de doce meses, de dos o más hijos que generen el derecho al mínimo por
  # descendiente. Entra la lista de las cantidades que el art. 4.1 a 4.3 concede por cada uno
  # de esos hijos (salida de `CastileAndLeonBirthOrAdoptionDeduction`, W2-CL-04), para no
  # duplicar las cuantías legales. El porcentaje del art. 4.4 se aplica a la suma de esos
  # importes, no a uno solo de ellos (ADR 006 §9).
  input birth_or_adoption_deduction_amounts content list of money
  # Art. 4.4.a) y b): 50 % si el parto o la adopción es de dos hijos y 100 % si es de tres o
  # más.
  internal children_count content integer
  internal multiple_birth_percentage content decimal
  # Art. 4.4.c): 901 euros durante los dos años siguientes al nacimiento o adopción, sin
  # incluir el año en que se produce (Manual de Renta 2025: la deducción adicional del
  # ejercicio corresponde a los partos de los dos años anteriores).
  input tax_year content integer
  input last_multiple_birth_or_adoption_year content integer
  internal years_since_last_multiple_birth content integer
  internal additional_deduction_applies content boolean
  internal multiple_birth_amount content decimal
  internal additional_multiple_birth_amount content decimal
  # Art. 10.3.a): el prorrateo alcanza a las deducciones de los arts. 3 a 5, y por tanto a
  # las del art. 4.4. Cuando exista más de un contribuyente con derecho, el importe se
  # prorratea por partes iguales en la declaración de cada uno de ellos (ADR 007 §18).
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output multiple_birth_deduction content money

declaration scope CastileAndLeonAdoptionExpensesDeduction:
  # Art. 4.5: 784 euros por cada adopción, y 3.625 euros si es internacional, en el período
  # impositivo en que se produzca la inscripción en el Registro Civil.
  input adoption_registered_in_tax_period content boolean
  input international_adoption content boolean
  # Art. 10.3.a): cuando exista más de un contribuyente con derecho, el importe se prorratea
  # por partes iguales en la declaración de cada uno de ellos.
  input taxpayers_sharing_deduction content integer
  internal base_amount content money
  internal sharing_share content decimal
  output adoption_expenses_deduction content money
```
