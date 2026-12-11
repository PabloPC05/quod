> Module Asturias_school_materials_deduction
> Using Fiscal_types

# W2-AS-11 — Libros de texto y material escolar: tramos por base imponible y tope de familia numerosa (art. 14 ter)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-11`; artículos: Asturias 14 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b9a88af33cfb718d7ce18062dfc3e141ade8a65819ccb448717944033cce9760`) al implementar el bloque `catala`.

```catala-metadata
declaration structure AsturiasSchoolExpense:
  data deductible_expense content money
  data scholarships_for_same_expense content money

declaration scope AsturiasSchoolMaterialsDeduction:
  # Art. 14 ter.1: el 100 por ciento de los importes destinados a la adquisición de libros
  # de texto y material escolar de Educación Primaria y Educación Secundaria Obligatoria,
  # con el límite por descendiente del cuadro de las letras a) y b) según la suma de la base
  # imponible general y de la base imponible del ahorro —50, 37,50 y 25 euros en individual
  # y 100, 75 y 50 en conjunta— y el de la letra c) para los miembros de familia numerosa:
  # 150 euros en conjunta y 75 en individual. El Manual práctico de Renta 2025 precisa que
  # los dos importes de la letra c) están referidos a cada uno de los hijos que originen el
  # derecho y que los límites se aplican individualmente, sin poder aplicarse de forma
  # global al conjunto de descendientes. Art. 14 ter.2: base imponible no superior a 26.000
  # euros en individual ni a 37.000 en conjunta. Art. 14 ter.3: el importe de la deducción
  # —no así el límite máximo— se prorratea por partes iguales. Art. 14 ter.4: la deducción
  # se minora, por cada descendiente, en las becas y ayudas que cubran esos gastos; el
  # Manual precisa que la minoración va, también por cada hijo, sobre la deducción ya
  # limitada.
  input school_expenses content list of AsturiasSchoolExpense
  input large_family_title content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal maximum_per_descendant content decimal
  internal sharing_share content decimal
  internal amount_per_descendant content list of decimal
  output school_materials_deduction content money
```
