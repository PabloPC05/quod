> Module CastileAndLeon_young_tenant_deductions
> Using Fiscal_types

# W2-CL-10 — Deducción por el arrendamiento de la vivienda habitual por jóvenes, con el límite conjunto del medio rural

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-10`; artículos: Castilla y León 7.4, Castilla y León 7.5). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `161ccc8f86d7491c651ae5836099931d276192f3cc836dc46a18747663288c4c`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CastileAndLeonRentContract:
  # Arts. 7.4 y 7.5: cantidades satisfechas en el período impositivo en concepto de alquiler
  # de la vivienda habitual. La deducción se practica por el titular o titulares del contrato
  # de arrendamiento (Manual de Renta 2025), así que entra lo que ha satisfecho cada titular.
  data rent_amount_paid content money
  # Art. 7.5: población del municipio o entidad local menor de la vivienda (10.000 habitantes
  # con carácter general, o 3.000 si dista menos de 30 kilómetros de la capital de la
  # provincia).
  data municipality_population content integer
  data distance_to_provincial_capital_km content integer
  # Arts. 7.4 y 7.5, párrafo segundo: ayudas percibidas de cualquier administración o ente
  # público por el concepto de alquiler de esa vivienda.
  data public_housing_aid_received content money

declaration scope CastileAndLeonYoungTenantDeduction:
  # Art. 7.4: 20 % de las cantidades satisfechas con un límite de 459 euros. Art. 7.5: 25 % con
  # un límite de 612 euros cuando la vivienda está en el medio rural. El Manual de Renta 2025
  # fija el límite máximo conjunto de 612 euros cuando el contribuyente tiene derecho a la
  # deducción por más de una vivienda.
  input rent_contracts content list of CastileAndLeonRentContract
  # Arts. 7.4 y 61.3.ª LIRPF: menos de 36 años a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 10.1: límite de renta de la base imponible total menos el mínimo personal y familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal income_limit_met content boolean
  internal contract_amounts content list of money
  internal total_rent_amount_paid content money
  internal total_public_housing_aid content money
  internal joint_maximum_deduction content money
  internal rents_net_of_aids_limit content money
  output young_tenant_deduction content money
```
