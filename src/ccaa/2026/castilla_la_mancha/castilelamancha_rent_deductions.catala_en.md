> Module CastileLaMancha_rent_deductions
> Using Fiscal_types

# W2-CM-06 — Deducciones por arrendamiento de vivienda habitual de menores de 36 años y vinculado a dación en pago (arts. 9 y 9 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-06`; artículos: Castilla-La Mancha 9, Castilla-La Mancha 9 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `735235cf2962da7c4a5bda644e3c7e4e4a1dc828bf517c3e40953b0020d495aa`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaYoungTenantRentDeduction:
  # Art. 9.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la vivienda
  # habitual en Castilla-La Mancha, con un máximo de 500 euros.
  input rent_deduction_base content money
  # Art. 9.3.a) y ADR 002: «menor de treinta y seis años a la fecha del devengo del impuesto»;
  # el llamador calcula la edad con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF).
  input taxpayer_age content integer
  # Art. 9.2: el porcentaje sube al 20 por 100 con un máximo de 612 euros cuando el domicilio
  # habitual está en un municipio de hasta 2.500 habitantes, o en uno de más de 2.500 y hasta
  # 10.000 habitantes que esté a más de 30 kilómetros de un municipio de más de 50.000.
  input municipality_population content integer
  input distance_to_large_municipality_km content integer
  input nearest_large_municipality_population content integer
  # Art. 9.3.b): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal age_requirement_met content boolean
  internal rural_municipality_requirement_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output young_tenant_rent_deduction content money

declaration scope CastileLaManchaDebtReliefTenantRentDeduction:
  # Art. 9 bis.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la
  # vivienda habitual situada en Castilla-La Mancha, con un máximo de 500 euros, cuando el
  # contrato está vinculado a la adjudicación de la vivienda en pago de la deuda hipotecaria.
  input rent_deduction_base content money
  input debt_relief_adjudication content boolean
  # Art. 9 bis.3: el límite se prorratea por el número de días en los que permanezca vigente el
  # arrendamiento dentro del período impositivo.
  input lease_days_in_period content integer
  input period_days content integer
  # Art. 9 bis.3: y, cuando dos o más contribuyentes declarantes tengan derecho por una misma
  # vivienda, el límite se prorratea entre ellos a partes iguales.
  input taxpayers_sharing_deduction content integer
  # Art. 9 bis.1.b): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal day_share content decimal
  internal sharing_share content decimal
  internal prorated_limit content money
  internal deduction_coefficient content decimal
  output debt_relief_rent_deduction content money
```
