> Module Cantabria_education_deduction
> Using Fiscal_types

# W2-CB-07 — Deducción por gastos de educación: libros de texto y enseñanza de idiomas extraescolar (art. 2.13 [Sic])

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-07`; artículos: Cantabria 2.13 [Sic]). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4d6f47d63544d0ee84519ac82aff04c6f5eec5c6b0150baf56e0c1ab558e7797`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaEducationDeduction:
  # Art. 2.13 [Sic]: «El 100 por ciento de las cantidades satisfechas por los gastos destinados a
  # la adquisición de libros de texto editados para las enseñanzas obligatorias» y «El 15 por
  # cien de las cantidades satisfechas [...] por la enseñanza de idiomas como actividad
  # extraescolar». La suma de las dos deducciones no puede ser superior a 200 euros por unidad
  # familiar.
  input textbook_expenses_paid content money
  input extracurricular_language_expenses_paid content money
  # Art. 2.13 [Sic]: «prorrateándose por mitad para cada progenitor en caso de declaración
  # individual». Fracción acotada en [0, 1].
  input prorated_share content decimal
  internal education_deduction_before_cap content decimal
  internal deduction_amount content decimal
  output education_deduction content money
```
