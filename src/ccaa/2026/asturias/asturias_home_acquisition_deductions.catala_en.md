> Module Asturias_home_acquisition_deductions
> Using Fiscal_types

# W2-AS-06 — Adquisición o adecuación de vivienda habitual con discapacidad y vivienda habitual protegida (arts. 4 y 6)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-06`; artículos: Asturias 4, Asturias 6). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0c4b4dd40c6a8d698b2e8eec8cf83766f733f60caf5ca51af560b95864b5a184`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasDisabledHousingDeduction:
  # Art. 4.1: 3 por ciento de las cantidades satisfechas en la adquisición o adecuación de
  # la vivienda que constituya o vaya a constituir la residencia habitual en el Principado,
  # para los contribuyentes que acrediten un grado de discapacidad igual o superior al 65
  # por ciento. Art. 4.2: también cuando la discapacidad sea del cónyuge, ascendientes o
  # descendientes que convivan más de 183 días al año y no tengan rentas anuales, incluidas
  # las exentas, superiores a 35.000 euros. Los dos hechos los acredita el llamador.
  # Art. 4.4: la base son las cantidades satisfechas durante el ejercicio, incluidas las de
  # amortización de préstamos hipotecarios. Art. 4.5: base máxima de 15.000 euros.
  # Art. 4.6: la base máxima se prorratea por partes iguales entre los contribuyentes con
  # derecho por los mismos ascendientes o descendientes.
  input qualifying_disability_requirement_met content boolean
  input amounts_paid content money
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  internal sharing_share content decimal
  output disabled_housing_deduction content money

declaration scope AsturiasProtectedHousingDeduction:
  # Art. 6.1: hasta 5.000 euros en el ejercicio en que se lleve a cabo la adquisición o
  # rehabilitación de una vivienda habitual protegida y hasta 1.000 euros en los ejercicios
  # sucesivos, por las cantidades satisfechas en esa adquisición o rehabilitación.
  # Art. 6.2: el límite máximo es la cuantía del gasto efectivo cuando no supera esos
  # importes y el importe total de la deducción no puede superarlos en ningún caso, lo que
  # equivale al 100 por ciento del gasto acotado por el límite anual. Art. 6.3: la base son
  # las cantidades satisfechas, incluidas las de amortización de préstamos hipotecarios.
  # Art. 6.6: el importe máximo se prorratea por partes iguales entre los contribuyentes con
  # derecho por los mismos bienes.
  # Art. 6.5 (arrastre a los tres ejercicios siguientes por insuficiencia de cuota) queda
  # fuera del scope: la compensación entre ejercicios es del llamador.
  input first_year_of_acquisition_or_rehabilitation content boolean
  input eligible_expenditure content money
  input taxpayers_sharing_deduction content integer
  internal annual_cap content money
  internal sharing_share content decimal
  output protected_housing_deduction content money
```
