> Module Cantabria_home_improvement_deduction
> Using Fiscal_types

# W2-CB-09 — Deducción por obras de mejora en viviendas (art. 2.3)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-09`; artículos: Cantabria 2.3). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d5ea1d1a9c684b14279b4ce0637c4e99629ea7ddeda236111e20c311d4294667`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaHomeImprovementDeduction:
  # Art. 2.3: «El contribuyente se podrá deducir un 15 por ciento de las cantidades satisfechas en
  # obras realizadas, durante el ejercicio fiscal, en cualquier vivienda o viviendas de su
  # propiedad, siempre que esté situada en la Comunidad de Cantabria» y que persigan alguno de los
  # fines de las letras a) a d).
  input qualifying_works_expenses_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.3, párrafo cuarto: «La deducción tendrá un límite anual de 1.000 euros en tributación
  # individual y 1.500 en tributación conjunta. Estos límites se incrementarán en 500 euros en
  # tributación individual cuando el contribuyente sea una persona con discapacidad y acredite un
  # grado de discapacidad igual o superior al 65 %. En el caso de tributación conjunta el
  # incremento será de 500 euros por cada contribuyente con dicha discapacidad».
  input declarants_with_disability_at_least_65 content integer
  internal applicable_cap content money
  internal deduction_before_cap content decimal
  output home_improvement_deduction content money
```
