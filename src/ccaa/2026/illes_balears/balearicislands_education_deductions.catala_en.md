> Module BalearicIslands_education_deductions
> Using Fiscal_types

# W2-IB-07 — Deducciones por libros de texto, aprendizaje extraescolar de idiomas y estudios superiores fuera de la isla de residencia

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-07`; artículos: Illes Balears 4, Illes Balears 4 bis, Illes Balears 4 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `1d0a6dadec617415793c6b6728555395d782ab1a36ff3d5d4a72c24d80add76d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsTextbooksDeduction:
  # Art. 4.1: «se deducirá el 100% de los importes destinados a estos gastos por cada hijo que
  # curse estos estudios, hasta el límite máximo de 220 euros por hijo».
  # Art. 4.4: el límite «será de 350 euros por hijo» cuando el contribuyente sea menor de 30
  # años, tenga un grado de discapacidad igual o superior al 33 %, tenga derecho al mínimo por
  # discapacidad de ascendientes o descendientes, integre una familia numerosa o una familia
  # monoparental de las previstas en el art. 7.7 de la Ley 8/2018 o sea un trabajador autónomo
  # dado de alta 183 días o más.
  input textbook_expenses content list of money
  input enhanced_cap_circumstances_met content boolean
  # Art. 4.3: «la base imponible total no supere el importe de 52.800 euros en el caso de
  # tributación conjunta y de 33.000 euros en el caso de tributación individual». Art. 4.4,
  # párrafo segundo: +20 % para familias numerosas o monoparentales y +30 % para las familias
  # numerosas de categoría especial.
  input large_family_general_or_single_parent_category content boolean
  input large_family_special_category content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 4.2, párrafo segundo: si los hijos conviven con ambos padres y estos tributan
  # individualmente, se prorratean por partes iguales tanto las cantidades satisfechas como el
  # límite máximo.
  input taxpayers_sharing_deduction content integer
  internal income_limit content decimal
  internal income_limit_met content boolean
  internal cap_per_child content decimal
  internal deductible_expenses content list of decimal
  internal deduction_per_child content list of decimal
  output textbooks_deduction content money

declaration scope BalearicIslandsForeignLanguageLearningDeduction:
  # Art. 4 bis.1: «se deducirá el 15 % de los importes destinados a dicho aprendizaje, con el
  # límite de 110 euros por hijo». El Manual de la AEAT precisa que «el límite puede aplicarse
  # de forma global para el conjunto de hijos que den derecho a la aplicación del mínimo por
  # descendientes», y esa lectura global es la que se congela.
  input language_expenses content list of money
  # Art. 4 bis.3: límite de renta de 33.000 / 52.800 euros, sin incrementos por familia
  # numerosa.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 4 bis.2: prorrateo por partes iguales entre los dos padres en declaración individual.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal aggregate_cap content decimal
  internal deductible_expenses content decimal
  output foreign_language_learning_deduction content money

declaration scope BalearicIslandsHigherEducationAwayFromIslandDeduction:
  # Art. 4 ter.1: «una deducción de 1.800 euros por cada descendente que dependa económicamente
  # del contribuyente y curse, fuera de la isla del archipiélago balear en que se encuentre la
  # residencia habitual del contribuyente, estudios ... de educación superior, con el límite
  # del 50 % de la cuota íntegra autonómica».
  input qualifying_descendants_count content integer
  # Art. 4 ter.3 a): los estudios deben completar un curso académico o un mínimo de 30
  # créditos; c): el descendiente no puede obtener rentas superiores a 8.000 euros. Hechos del
  # llamador, que entrega solo los descendientes que cumplen.
  # Art. 4 ter.3 b): límite de renta de 33.000 / 52.800 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Cuota íntegra autonómica del ejercicio (casilla [0546] del Manual): el tope del 50 % se
  # aplica sobre ella. La publica `BalearicIslandsGrossTax.regional_gross_tax` (W2-IB-01) y en
  # la tanda paralela entra como dato del llamador.
  input regional_gross_tax content money
  # Art. 4 ter.2: cuando los descendientes conviven con dos o más ascendientes que tributan
  # individualmente, la deducción se prorratea por partes iguales.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_before_cap content decimal
  internal gross_tax_cap content decimal
  output higher_education_away_from_island_deduction content money
```
