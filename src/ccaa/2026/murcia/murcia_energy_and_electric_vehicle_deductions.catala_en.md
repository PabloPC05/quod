> Module Murcia_energy_and_electric_vehicle_deductions
> Using Fiscal_types

# W2-MU-08 — Deducciones por instalaciones de energías renovables y por adquisición de vehículos eléctricos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-08`; artículos: Murcia 1.Cinco, Murcia 1.Diecinueve). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ccdd94c770c590f846fa70d65a5f13d7d6190629c94e8968d017aa297c27eb8c`) al implementar el bloque `catala`.

```catala-metadata
declaration structure MurciaElectricVehicleKind:
  # Art. 1.Diecinueve.1.b) y 2: turismos (categoría M1), motocicletas (L3e, L4e y L5e) y
  # ciclomotores (L1e); el límite de la base por vehículo depende del tipo.
  data vehicle_category content MurciaElectricVehicleCategory
  data eight_or_nine_seat_bev content boolean

declaration enumeration MurciaElectricVehicleCategory:
  -- PassengerCar
  -- Motorcycle
  -- Moped

declaration scope MurciaRenewableEnergyInstallationDeduction:
  # Art. 1.Cinco.4: base = «la totalidad del coste de la instalación, con exclusión de las
  # ayudas y subvenciones percibidas para esta finalidad».
  input installation_amounts content money
  input public_subsidies_amount content money
  # Art. 1.Cinco.5: el porcentaje depende de «la cantidad resultante de la suma de la base
  # imponible general y de la base imponible del ahorro»: 50 por 100 por debajo de 35.000
  # euros en declaración individual, 37,50 por 100 desde 35.000, 25 por 100 desde 45.000 y
  # sin derecho desde 60.000; en conjunta, 50, 37,50 y 25 por 100 con los umbrales de
  # 50.000, 75.000 y 95.000 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Cinco.5, párrafo final: «el importe y el límite máximo de la citada deducción se
  # prorrateará en la declaración de cada uno de ellos en proporción a la cantidad
  # invertida».
  input invested_share content decimal
  # Art. 1.Cinco.4: «En ningún caso el importe de la deducción podrá superar los 7.000
  # euros».
  internal total_income content money
  internal maximum_deduction_base content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output renewable_energy_installation_deduction content money

declaration scope MurciaElectricVehiclePurchaseDeduction:
  # Art. 1.Diecinueve.3: el 30, el 22,50 o el 15 por 100 de la base según la suma de las
  # bases imponibles, sin derecho desde 60.000 euros en declaración individual y desde
  # 95.000 en conjunta.
  input vehicle_acquisition_value content money
  input public_subsidies_amount content money
  input vehicle_kind content MurciaElectricVehicleKind
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Diecinueve.2: límites de la base por vehículo de 45.000 euros (53.000 en los
  # BEV de 8 o 9 plazas), 10.000 en motocicletas y 3.000 en ciclomotores.
  # Art. 1.Diecinueve.3: «en ningún caso podrá superar los 7.000 euros por vehículo».
  # Manual 2025: el prorrateo entre los dos titulares del contrato alcanza al importe, al
  # límite de 7.000 euros y a la base máxima (duda D-10).
  input taxpayers_sharing_deduction content integer
  internal total_income content money
  internal maximum_deduction_base content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output electric_vehicle_purchase_deduction content money
```
