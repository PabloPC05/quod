> Module Murcia_childcare_deduction
> Using Fiscal_types

# W2-MU-06 — Deducción por gastos de guardería del primer ciclo de educación infantil

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-06`; artículos: Murcia 1.Tres, LIRPF 58). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9ab2bda06ed3e88a28ccd0a46bb32e6bb4ad1c08bb7690d7e8ec5330b9d3db48`) al implementar el bloque `catala`.

```catala-metadata
declaration structure MurciaChildcareExpense:
  # Art. 1.Tres.2: la base son las cantidades satisfechas por custodia, alimentación y
  # adquisición de vestuario de uso exclusivo escolar del descendiente, minorada en las
  # becas y ayudas obtenidas de cualquier Administración Pública que cubran esos gastos.
  data childcare_expense content money
  data public_scholarship_amount content money

declaration scope MurciaChildcareDeduction:
  # Art. 1.Tres.1: el 20 por 100 de los gastos de guardería del primer ciclo de educación
  # infantil. Un elemento por descendiente con derecho al mínimo por descendientes del
  # art. 58 LIRPF (art. 1.Tres.1), porque el tope del apartado 3 y la minoración por becas
  # del apartado 2 son por descendiente.
  input descendants content list of MurciaChildcareExpense
  # Art. 1.Tres.4: «la suma de la base imponible general y de la base imponible del ahorro
  # no supere la cantidad de 30.000 euros, en declaraciones individuales y 50.000 euros en
  # declaraciones conjuntas».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Tres.5: el importe «se prorrateará por partes iguales en la declaración de cada
  # uno» de los progenitores, tutores o adoptantes. El Manual 2025 lo fija en 500 euros
  # para cada uno cuando ambos tienen derecho (duda D-15): el tope de 1.000 euros por
  # descendiente se divide entre los declarantes con derecho.
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_per_descendant content money
  internal amount_per_descendant content list of decimal
  internal coefficient content decimal
  internal income_limit_met content boolean
  output childcare_deduction content money
```
