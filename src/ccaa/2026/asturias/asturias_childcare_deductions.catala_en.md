> Module Asturias_childcare_deductions
> Using Fiscal_types

# W2-AS-10 — Gastos de descendientes en centros de cero a tres años y cuidado de descendientes hasta 25 años (arts. 14 bis y 14 duodecies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-10`; artículos: Asturias 14 bis, Asturias 14 duodecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `481becbcf68389f7b518351bd3a01621c5069e48348be38bf50828bfaebc4b54`) al implementar el bloque `catala`.

```catala-metadata
declaration structure AsturiasChildcareExpense:
  data deductible_expense content money
  data regional_aid_for_same_care content money
  data qualifying_months content integer

declaration scope AsturiasChildcareDeduction:
  # Art. 14 bis.1: 15 por ciento de las cantidades satisfechas en el período en concepto de
  # gastos de descendientes en centros de cero a tres años, con el límite de 500 euros
  # anuales por cada descendiente que no supere esa edad. Art. 14 bis.2: 30 por ciento con
  # un límite de 1.000 euros anuales para los contribuyentes con residencia habitual en
  # concejos en riesgo de despoblamiento o en crisis demográfica. Art. 14 bis.3: base
  # imponible no superior a 26.000 euros en individual ni a 37.000 en conjunta, elevada a
  # 35.000 y 45.000 para los residentes en esos concejos. Art. 14 bis.4: en el período en
  # que el menor cumple los tres años, la deducción y su límite se calculan de forma
  # proporcional al número de meses en que se cumplen los requisitos. Art. 14 bis.5: la
  # deducción se minora, por cada descendiente, en las ayudas del Principado asociadas a
  # esos gastos; el Manual práctico de Renta 2025 precisa que la minoración va sobre la
  # deducción ya limitada y que el mes en que el menor cumple los tres años computa.
  # Art. 14 bis.6: prorrateo por partes iguales entre los contribuyentes con derecho.
  input childcare_expenses content list of AsturiasChildcareExpense
  input residence_in_depopulation_risk_council content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_percentage content decimal
  internal maximum_per_descendant content decimal
  internal sharing_share content decimal
  internal amount_per_descendant content list of decimal
  output childcare_deduction content money

declaration scope AsturiasDescendantCareDeduction:
  # Art. 14 duodecies.1: 600 euros por cada descendiente que genere derecho a la aplicación
  # del mínimo por descendientes del art. 58 LIRPF, y también hasta que el descendiente
  # cumpla los 26 años aunque no lo genere, si cumple los restantes requisitos de ese
  # artículo. Art. 14 duodecies.2: base imponible no superior a 35.000 euros en individual
  # ni a 45.000 en conjunta. Art. 14 duodecies.3: en el período en que el descendiente
  # cumpla veintiséis años, el importe se calcula de forma proporcional al número de meses
  # en que se cumplen los requisitos; el Manual práctico de Renta 2025 precisa que solo
  # computa hasta el mes anterior a aquel en que cumple esa edad. Art. 14 duodecies.4:
  # prorrateo por partes iguales entre los contribuyentes con derecho.
  input descendant_qualifying_months content list of integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal sharing_share content decimal
  internal amount_per_descendant content list of decimal
  output descendant_care_deduction content money
```
