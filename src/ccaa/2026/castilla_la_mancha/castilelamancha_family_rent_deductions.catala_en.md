> Module CastileLaMancha_family_rent_deductions
> Using Fiscal_types

# W2-CM-07 — Deducciones por arrendamiento de vivienda habitual de familias numerosas, monoparentales y personas con discapacidad (arts. 9 ter, 9 quáter y 9 quinquies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-07`; artículos: Castilla-La Mancha 9 ter, Castilla-La Mancha 9 quáter, Castilla-La Mancha 9 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `aa3c3f50139bfca832279a3aeca8174f9c2d143898f63f77d18b5fa8ec7597f1`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaLargeFamilyRentDeduction:
  # Art. 9 ter.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la
  # vivienda habitual en Castilla-La Mancha, con un máximo de 500 euros, para los
  # contribuyentes que integren una familia numerosa reconocida conforme a la Ley 40/2003.
  input rent_deduction_base content money
  input large_family_title content boolean
  # Art. 9 ter.2.a): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 9 ter.4: prorrateo del límite por días de vigencia del arrendamiento y entre los
  # declarantes con derecho por una misma vivienda.
  input lease_days_in_period content integer
  input period_days content integer
  input taxpayers_sharing_deduction content integer
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal day_share content decimal
  internal sharing_share content decimal
  internal prorated_limit content money
  internal deduction_coefficient content decimal
  output large_family_rent_deduction content money

declaration scope CastileLaManchaSingleParentRentDeduction:
  # Art. 9 quáter.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la
  # vivienda habitual en Castilla-La Mancha, con un máximo de 500 euros, para el padre o la
  # madre que integre una familia monoparental (art. 9 quáter.5 remite al art. 2 bis.2 y 3).
  input rent_deduction_base content money
  input single_parent_family content boolean
  # Art. 9 quáter.2.a): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 9 quáter.4: prorrateo del límite por días de vigencia del arrendamiento y entre los
  # declarantes con derecho por una misma vivienda.
  input lease_days_in_period content integer
  input period_days content integer
  input taxpayers_sharing_deduction content integer
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal day_share content decimal
  internal sharing_share content decimal
  internal prorated_limit content money
  internal deduction_coefficient content decimal
  output single_parent_rent_deduction content money

declaration scope CastileLaManchaDisabledTenantRentDeduction:
  # Art. 9 quinquies.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la
  # vivienda habitual en Castilla-La Mancha, con un máximo de 500 euros, para los contribuyentes
  # con un grado de discapacidad acreditado igual o superior al 65 por ciento y derecho al
  # mínimo por discapacidad del contribuyente.
  input rent_deduction_base content money
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 9 quinquies.2.a): la suma de la base imponible general y la del ahorro menos el mínimo
  # por descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 9 quinquies.4: prorrateo del límite por días de vigencia del arrendamiento y entre los
  # declarantes con derecho por una misma vivienda.
  input lease_days_in_period content integer
  input period_days content integer
  input taxpayers_sharing_deduction content integer
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal taxpayer_requirement_met content boolean
  internal day_share content decimal
  internal sharing_share content decimal
  internal prorated_limit content money
  internal deduction_coefficient content decimal
  output disabled_tenant_rent_deduction content money
```
