> Module Canarias_landlord_expense_deductions
> Using Fiscal_types

# W2-CA-09 — Deducciones del arrendador: adecuación del inmueble arrendado y primas de seguros de impago

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-09`; artículos: Canarias 15 ter, Canarias 15 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ab22dfbc689ec8a36d06740bc31a242ef72eee8e5e57900de1da4b18deff5375`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CanariasRentedPropertyExpense:
  # Art. 15 ter.1: gastos de reparación y conservación, gastos de formalización de contratos,
  # primas de seguros por daños e impagos y gastos de certificados de eficiencia energética.
  data deductible_expenses content money
  # Art. 15 ter.3: «su importe se prorrateará entre ellos en función del porcentaje de
  # participación en la propiedad o usufructo del inmueble».
  data ownership_share content decimal

declaration scope CanariasRentalPropertyPreparationDeduction:
  # Art. 15 ter: el 10 % de las cantidades satisfechas, con un límite de 150 euros por
  # inmueble arrendado, tanto en tributación individual como en conjunta.
  input rented_properties content list of CanariasRentedPropertyExpense
  internal property_deductions content list of decimal
  output rental_property_preparation_deduction content money

declaration scope CanariasRentDefaultInsuranceDeduction:
  # Art. 15 quater: el 75 % de las primas de seguros de crédito que cubran el impago de las
  # rentas del arrendamiento de una vivienda, con un máximo de 150 euros anuales por
  # contribuyente.
  input insurance_premiums content money
  # Art. 15 quater.e): «Que el importe mensual del arrendamiento no sea superior a 800 euros».
  input monthly_rent content money
  internal monthly_rent_limit_met content boolean
  internal deduction_before_limit content decimal
  output rent_default_insurance_deduction content money
```
