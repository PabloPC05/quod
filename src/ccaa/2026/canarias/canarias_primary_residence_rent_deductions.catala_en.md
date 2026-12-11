> Module Canarias_primary_residence_rent_deductions
> Using Fiscal_types

# W2-CA-08 — Deducciones por el alquiler de la vivienda habitual y por el arrendamiento vinculado a la dación en pago

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-08`; artículos: Canarias 15, Canarias 15 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a714cac1cd492fa5a025aa92cec07e5f94c7f9d04713e10f15695634d00db627`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasPrimaryResidenceRentDeduction:
  # Art. 15.1: el 24 % de las cantidades satisfechas por el alquiler de la vivienda
  # habitual, con un máximo de 740 euros anuales por contribuyente (760 euros si el
  # contribuyente tiene una edad inferior a 40 años o igual o superior a 75 años).
  input rent_paid content money
  # Art. 15.1.a): renta no superior a 46.455 euros, con 15.315 euros más en tributación
  # conjunta; art. 17 para el concepto de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 15.1.b): «las cantidades satisfechas en concepto de alquiler excedan del 10% de las
  # rentas obtenidas en el periodo impositivo, que a estos efectos se descontará, si lo
  # hubiere, en el importe de las subvenciones que por este concepto hubiera percibido el
  # arrendatario».
  input housing_subsidies_received content money
  input taxpayer_completed_age content integer
  internal income_limit_met content boolean
  internal net_income_for_ten_percent_test content decimal
  internal rent_exceeds_ten_percent_of_income content boolean
  internal annual_maximum content money
  internal deduction_before_limit content decimal
  output primary_residence_rent_deduction content money

declaration scope CanariasDeedInLieuRentDeduction:
  # Art. 15 bis: el 25 % de las cantidades satisfechas por el arrendamiento de la vivienda
  # habitual, con un máximo de 1.200 euros anuales por contribuyente; en tributación
  # conjunta cada contribuyente aplica su límite individual y se suman las deducciones.
  input rent_paid content money
  # Art. 15 bis: nivel de renta no superior a 46.455 euros, con 15.315 euros más en
  # tributación conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_before_limit content decimal
  internal annual_maximum content money
  output deed_in_lieu_rent_deduction content money
```
