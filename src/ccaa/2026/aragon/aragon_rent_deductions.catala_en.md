> Module Aragon_rent_deductions
> Using Fiscal_types

# W2-AR-09 — Deducciones por arrendamiento de vivienda habitual tras dación en pago y por arrendamiento de vivienda social

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-09`; artículos: Aragón 110-12, Aragón 110-13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f73089641a6337417dcfa5ded5a582574e4a91906df20073bcad2b33d4d50e0c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AragonDacionEnPagoRentDeduction:
  # Art. 110-12.1: 10 % de las cantidades satisfechas por el arrendamiento de la vivienda
  # habitual en los supuestos de dación en pago del art. 121-10, con base máxima de 4.800 euros
  # anuales.
  input rent_paid_after_dacion_en_pago content money
  # Art. 110-12.1.a): suma de las bases imponibles general y del ahorro (15.000 euros en
  # individual y 25.000 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction_base content money
  internal eligible_base content money
  output dacion_en_pago_rent_deduction content money

declaration scope AragonSocialHousingRentDeduction:
  # Art. 110-13.2: base de la deducción, «la cuota íntegra autonómica que corresponda a la base
  # liquidable general derivada de los rendimientos netos de capital inmobiliario […] de dichas
  # viviendas». La cuota y la base liquidable general vienen de W2-AR-01 y W1-14; la parte de
  # base de los arrendamientos la aporta el llamador.
  input regional_general_gross_tax content money
  input general_taxable_base content money
  input rental_general_taxable_base content money
  internal rental_share content decimal
  internal coefficient content decimal
  internal deduction_base content money
  output social_housing_rent_deduction content money
```
