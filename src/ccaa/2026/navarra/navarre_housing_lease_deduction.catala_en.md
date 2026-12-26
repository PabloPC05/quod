> Module Navarre_housing_lease_deduction

# Decreto Foral Legislativo 4/2008 — Deducción por alquiler de vivienda (art. 62.2)

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.

2\. Deducción por alquiler de vivienda.

El 15 por 100, con el máximo de 1.500 euros anuales, de las cantidades satisfechas en el periodo impositivo por el sujeto pasivo por el alquiler de la vivienda que constituya su domicilio habitual siempre que concurran los siguientes requisitos:

a) Que el sujeto pasivo no tenga rentas superiores a 30.000 euros en el periodo impositivo.

b) Que las cantidades satisfechas en concepto de alquiler excedan del 10 por 100 de las rentas del periodo impositivo correspondientes al sujeto pasivo.

Esta deducción será del 20 por 100, con el máximo de 1.600 euros anuales, de las cantidades satisfechas en el periodo impositivo por el alquiler de la vivienda que constituya el domicilio habitual del sujeto pasivo que, cumpliendo los anteriores requisitos, tenga una edad inferior a 30 años o forme parte de una unidad familiar a la que se refiere el artículo 71.1.c), salvo que en este último caso el padre y la madre convivan o tengan custodia compartida sobre los hijos comunes.

## Metadata congelada

```catala-metadata
declaration scope NavarreHousingLeaseDeduction:
  # Art. 62.2: 15 por 100 de las cantidades satisfechas, con el máximo de 1.500 euros anuales.
  input rent_paid content money
  # Art. 62.2.a): rentas del sujeto pasivo no superiores a 30.000 euros.
  input taxpayer_income content money
  # Art. 62.2.b): el alquiler debe exceder del 10 por 100 de las rentas del período.
  # Art. 62.2, párrafo segundo: 20 por 100, con el máximo de 1.600 euros, si el sujeto pasivo
  # tiene menos de 30 años o forma parte de una unidad familiar del art. 71.1.c).
  input taxpayer_completed_age content integer
  input single_parent_family_unit content boolean
  input both_parents_cohabit_or_shared_custody content boolean
  internal rent_over_income_ratio content decimal
  internal increase_applies content boolean
  internal deduction_rate content decimal
  internal deduction_cap content decimal
  output housing_lease_deduction content money
  output rent_over_income_requirement_met content boolean
```

```catala
scope NavarreHousingLeaseDeduction:
  definition rent_over_income_ratio equals if taxpayer_income > $0.00 then (decimal of rent_paid) / (decimal of taxpayer_income) else 0.0
  definition rent_over_income_requirement_met equals (taxpayer_income = $0.00 and rent_paid > $0.00) or rent_over_income_ratio > 10%
  definition increase_applies equals taxpayer_completed_age < 30 or (single_parent_family_unit and not both_parents_cohabit_or_shared_custody)
  definition deduction_rate equals if increase_applies then 20% else 15%
  definition deduction_cap equals if increase_applies then 1600.0 else 1500.0
  label lease_deduction_requirements_met_art_62_2
  definition housing_lease_deduction equals
    if taxpayer_income <= $30,000.00 and rent_over_income_requirement_met
    then $1.00 * Decimal.min of deduction_cap, (deduction_rate * Decimal.max of 0.0, (decimal of rent_paid))
    else $0.00
```
