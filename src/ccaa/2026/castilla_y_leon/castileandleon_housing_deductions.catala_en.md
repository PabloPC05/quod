> Module CastileAndLeon_housing_deductions
> Using Fiscal_types

# W2-CL-09 — Deducciones en materia de vivienda: adquisición por jóvenes en el medio rural y rehabilitaciones

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-09`; artículos: Castilla y León 7.1, Castilla y León 7.2, Castilla y León 7.3). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `961a19fa625a017db18dd81317a02f34f053059f166468dd5823faa98f3b32ed`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonRuralYouthHousingAcquisitionDeduction:
  # Art. 7.1: 15 % de las cantidades satisfechas en el período impositivo por la adquisición
  # o rehabilitación de la vivienda que vaya a constituir la residencia habitual del
  # contribuyente en Castilla y León, con una base máxima de 10.000 euros anuales.
  input housing_acquisition_or_rehabilitation_amounts content money
  # Art. 7.1.a) y art. 61.3.ª LIRPF: residencia habitual en la Comunidad y menos de 36 años a
  # la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 7.1.b) y art. 10.2.g): primera vivienda, es decir, sin derecho de plena propiedad
  # igual o superior al 50 % sobre otra vivienda.
  input first_dwelling content boolean
  # Art. 7.1.c) y art. 10.2: población del municipio o entidad local menor en el momento de la
  # adquisición o rehabilitación (10.000 habitantes con carácter general, o 3.000 si dista
  # menos de 30 kilómetros de la capital de la provincia) y valor de la vivienda a efectos
  # del impuesto que grave su adquisición (menor de 150.000 euros).
  input municipality_population content integer
  input distance_to_provincial_capital_km content integer
  input housing_value_for_acquisition_tax content money
  # Art. 7.1.d) y art. 10.2.f): vivienda de nueva construcción —incluida la que el
  # contribuyente construye satisfaciendo directamente los gastos de ejecución de las obras—
  # o rehabilitación en el concepto del art. 7.6.
  input new_construction_or_rehabilitation content boolean
  # Art. 7.1.e): la adquisición o rehabilitación debe producirse a partir del 1 de enero de
  # 2023.
  input acquisition_or_rehabilitation_date content date
  # Art. 10.1: límite de renta de la base imponible total menos el mínimo personal y familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal municipality_requirement_met content boolean
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output rural_youth_housing_acquisition_deduction content money

declaration scope CastileAndLeonSubsidisedRehabilitationDeduction:
  # Art. 7.2: 15 % de las inversiones en actuaciones de rehabilitación subvencionadas en el
  # marco de planes estatales o autonómicos de vivienda destinadas a la mejora de la
  # eficiencia energética, la sostenibilidad y la adecuación a la discapacidad, con una base
  # máxima de 20.000 euros.
  input rehabilitation_investment_amounts content money
  # Art. 7.2, requisitos de la actuación y de la vivienda.
  input dwelling_in_castile_and_leon content boolean
  input habitual_residence content boolean
  input subsidised_by_housing_plan content boolean
  # Art. 7.2, párrafo final: la deducción se practica en el ejercicio en que se perciba el pago
  # de la subvención concedida para la actuación.
  input subsidy_payment_received_in_tax_period content boolean
  internal requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output subsidised_rehabilitation_deduction content money

declaration scope CastileAndLeonRuralHousingRehabilitationForLeaseDeduction:
  # Art. 7.3: 15 % de las cantidades invertidas en actuaciones de rehabilitación de viviendas
  # en el medio rural destinadas a su alquiler, con una base máxima de 20.000 euros.
  input rehabilitation_amounts content money
  # Art. 7.3, remisión a la letra c) del apartado 1 y art. 10.2: población y distancia a la
  # capital de la provincia en el momento de la rehabilitación y valor de la vivienda a
  # efectos del impuesto que grave su adquisición (menor de 150.000 euros).
  input municipality_population content integer
  input distance_to_provincial_capital_km content integer
  input housing_value_for_acquisition_tax content money
  # Art. 7.3.c): el importe del alquiler mensual no puede superar 300 euros.
  input monthly_rent content money
  # Art. 7.3.a), b) y d): alquiler durante los cinco años siguientes a personas distintas del
  # cónyuge, ascendientes, descendientes o familiares hasta el tercer grado, vivienda
  # ofertada para el alquiler en los períodos vacíos y fianza legal depositada. Son hechos
  # acreditados del llamador.
  input leased_to_non_relatives_for_five_years content boolean
  input offered_for_rent_when_vacant content boolean
  input legal_deposit_lodged content boolean
  internal municipality_requirement_met content boolean
  internal requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output rural_housing_rehabilitation_for_lease_deduction content money
```
