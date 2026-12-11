> Module Canarias_home_works_deductions
> Using Fiscal_types

# W2-CA-07 — Obras en la vivienda habitual: rehabilitación energética, adecuación por discapacidad y límite conjunto del 15 %

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-07`; artículos: Canarias 14 bis, Canarias 14 ter, Canarias 14 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e0199254148d8cf05123b0b08ed588b8a7e4728280d9cf2e4449e1223589c8c2`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasEnergyRehabilitationDeduction:
  # Art. 14 bis.1: el 12 % de las cantidades destinadas a obras de rehabilitación energética
  # de la vivienda habitual, con el límite del 10 % de la cuota íntegra autonómica.
  input rehabilitation_expenses content money
  # Art. 14 bis.3: la base máxima anual es de 7.000 euros por contribuyente.
  input regional_gross_tax content money
  internal limited_base content money
  internal deduction_before_limit content decimal
  internal quota_limit content money
  output energy_rehabilitation_deduction content money

declaration scope CanariasDisabilityHomeAdaptationDeduction:
  # Art. 14 ter.1 y 2: el 14 % de las cantidades satisfechas en la adecuación de la vivienda
  # habitual y el 18 % si la persona con discapacidad es además mayor de 65 años. La base
  # máxima es de 15.000 euros por contribuyente.
  input adaptation_expenses content money
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_completed_age content integer
  # Art. 14 ter.2: la discapacidad puede ser la del cónyuge, ascendiente o descendiente que
  # conviva con el contribuyente y no tenga rentas anuales superiores a 35.735 euros.
  input cohabiting_disabled_person_level content Fiscal_types.DisabilityLevel
  input cohabiting_disabled_person_completed_age content integer
  input cohabiting_disabled_person_non_exempt_income content money
  # Art. 14 ter.6: la base máxima se prorratea por partes iguales entre los contribuyentes
  # con derecho respecto de los mismos ascendientes o descendientes.
  input taxpayers_sharing_deduction_base content integer
  internal applicable_rate content decimal
  internal prorated_maximum_base content money
  internal limited_base content money
  output disability_home_adaptation_deduction content money

declaration scope CanariasHousingDeductionsCap:
  # Art. 14 quater: «El importe de las deducciones previstas en los artículos 6, 14, 14-bis y
  # 14-ter ... no podrá superar el 15 por 100 de la cuota íntegra autonómica». Los cuatro
  # importes llegan en ese orden desde los tickets W2-CA-06 y W2-CA-07.
  input housing_deductions content list of money
  input regional_gross_tax content money
  internal housing_deductions_sum content decimal
  internal housing_deductions_limit content money
  # ADR 006 §4: si la suma supera el límite, el recorte se reparte a prorrata —factor =
  # límite ÷ suma, en `decimal`— con un solo redondeo por sumando y el céntimo residual en la
  # deducción de mayor importe aplicado (en empate, la del artículo de número menor).
  internal apportionment_factor content decimal
  output applied_housing_deductions content list of money
  output applied_housing_deductions_total content money
```
