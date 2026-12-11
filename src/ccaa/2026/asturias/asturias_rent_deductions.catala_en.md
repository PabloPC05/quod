> Module Asturias_rent_deductions
> Using Fiscal_types

# W2-AS-07 — Arrendamiento de la vivienda habitual y gastos de los arrendamientos de viviendas (arts. 7 y 14 quindecies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-07`; artículos: Asturias 7, Asturias 14 quindecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5959f33fbe8f0aad19a8b3c487422e479f4efa7ce12b2071ead9f055e43b1c95`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasRentDeduction:
  # Art. 7.1: 10 por ciento de las cantidades satisfechas en el período por arrendamiento
  # de la vivienda habitual, con un máximo de 500 euros. Art. 7.2: 30 por ciento con el
  # límite de 1.500 euros para los contribuyentes con residencia habitual en concejos en
  # riesgo de despoblamiento o en crisis demográfica, clasificados por el Decreto 83/2025.
  # Art. 7.3: 30 por ciento con el límite de 1.500 euros para los jóvenes de hasta 35 años,
  # familias numerosas, familias monoparentales y mujeres víctimas de violencia de género.
  # Los tres supuestos exigen que la base imponible no exceda de 35.000 euros en
  # tributación individual ni de 45.000 en tributación conjunta. Art. 7.7: prorrateo por
  # partes iguales entre los contribuyentes con derecho por los mismos bienes.
  # El Manual práctico de Renta 2025 precisa que el porcentaje y el límite incrementados se
  # aplican asimismo en el año en que el contribuyente cumple los 36 años: ese hecho entra
  # en `enhanced_rate_condition_met` y en `residence_in_depopulation_risk_council`, que el
  # llamador resuelve con el art. 9 LIRPF y el Decreto 83/2025.
  input rent_paid content money
  input residence_in_depopulation_risk_council content boolean
  input enhanced_rate_condition_met content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_percentage content decimal
  internal annual_cap content money
  internal deduction_before_sharing content decimal
  internal sharing_share content decimal
  output rent_deduction content money

declaration scope AsturiasLeaseManagementExpensesDeduction:
  # Art. 14 quindecies: el importe de las cantidades satisfechas en el ejercicio por gastos
  # de conservación y reparación, formalización de contratos de arrendamiento, primas de
  # seguros por daños e impagos y obtención de certificados de eficiencia energética
  # vinculados a arrendamientos de vivienda habitual retribuidos a precios con
  # sostenibilidad social, con un límite de deducción de 500 euros anuales.
  # El Manual práctico de Renta 2025 precisa que es un límite global, independiente del
  # número de inmuebles, y que en tributación conjunta cada miembro que realice la
  # inversión con sus propios ingresos aplica su propio límite de 500 euros: no hay
  # prorrateo, y el reparto de los gastos entre los miembros lo hace el llamador.
  input eligible_lease_expenses content money
  input social_sustainability_price_lease content boolean
  output lease_management_expenses_deduction content money
```
