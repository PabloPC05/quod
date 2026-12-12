> Module Navarre_housing_access_deductions

# W2-NA-42 — Deducciones para facilitar el acceso a una vivienda en régimen de alquiler (art. 68 quinquies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-42`; artículos: CCAA_NAVARRA 68 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `64a8484fd1e07e01b0b2ac4377c3c63f80d9d9510979815045619d21ee94a6cd`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreHousingAccessDeductions:
  # Art. 68 quinquies.A.1: arrendamiento para emancipación, 50 por 100 con el límite de 280 euros
  # mensuales, entre 23 y 35 años.
  input tenant_completed_age content integer
  input monthly_rent_paid content money
  # Art. 68 quinquies.A.3: rentas que no superen 22.000 euros individuales ni 33.000 conjuntas.
  input taxpayer_income content money
  input family_unit_income content money
  input joint_filing content boolean
  # Art. 68 quinquies.B.1 y B.3: acceso a vivienda en alquiler, con los tramos por ingresos
  # familiares ponderados en veces el indicador SARA.
  input weighted_family_income_over_sara content decimal
  input beneficiary_of_social_housing_program content boolean
  input registered_in_housing_census_before_january_first content boolean
  # Art. 68 quinquies.C.2, C.3 y C.5: requisitos de ingresos y de patrimonio.
  input general_base_plus_exempt_income content money
  input transfer_income_last_five_years content money
  input savings_base_declared content money
  input assets_value_excluding_business_assets content money
  input monthly_rent_price content money
  # Art. 68 quinquies.C.7: el 50 por 100 de la renta mensual, o el límite de 280 euros, se divide
  # entre todos los titulares del contrato.
  input contract_holders_count content integer
  # Art. 68 quinquies.C.1: sin abono anticipado solicitado no se genera el derecho.
  input advance_payment_requested content boolean
  internal emancipation_rate content decimal
  internal emancipation_cap content decimal
  internal access_rate content decimal
  internal access_cap content decimal
  internal holders_share content decimal
  output emancipation_deduction content money
  output housing_access_deduction content money
```
