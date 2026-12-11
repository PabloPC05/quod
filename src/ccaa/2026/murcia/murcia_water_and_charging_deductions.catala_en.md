> Module Murcia_water_and_charging_deductions
> Using Fiscal_types

# W2-MU-07 — Deducciones por dispositivos domésticos de ahorro de agua y por instalación de infraestructuras de recarga

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-07`; artículos: Murcia 1.Cuatro, Murcia 1.Veinte). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d10834109eaa2c3c65ea85d7cd759b08efc59cc508775939b3bdd4e19b442ede`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaWaterSavingDeviceDeduction:
  # Art. 1.Cuatro.1: «una deducción en el tramo autonómico del citado Impuesto del 20% de
  # las inversiones realizadas en dispositivos domésticos de ahorro de agua».
  input water_saving_device_investment content money
  # Art. 1.Cuatro.4: «La base máxima anual de esta deducción se establece en la cantidad de
  # 300 euros, sin que, en todo caso, el importe de la citada deducción pueda superar los
  # 60 euros anuales».
  # Art. 1.Cuatro.5: la deducción exige el reconocimiento previo de la Administración
  # regional (hecho acreditado del llamador).
  internal maximum_deduction_base content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output water_saving_device_deduction content money

declaration scope MurciaElectricVehicleChargingPointDeduction:
  # Art. 1.Veinte.2: la base son las cantidades satisfechas para la instalación de la
  # infraestructura de recarga, «incluidos los gastos y tributos inherentes a la misma,
  # minorada con las subvenciones o ayudas públicas percibidas, con un límite máximo de
  # 4.000 euros». El texto fijado no fija el porcentaje; el Manual 2025, «Por gastos en la
  # instalación de infraestructuras de recarga de vehículos eléctricos», dice «El 100 por
  # 100 de la base definida en el punto siguiente» y «Se establece un límite máximo de
  # 4.000 euros por infraestructura de recarga y contribuyente» (duda D-6).
  input charging_point_installation_cost content money
  input public_subsidies_amount content money
  # Manual 2025, misma página: «Si hubiera más de un contribuyente que hubiera satisfecho
  # cantidades por la misma infraestructura procederá el prorrateo de la deducción, a
  # partes iguales en el caso de gananciales y según los pagos realizados en el resto de
  # supuestos».
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output electric_vehicle_charging_point_deduction content money
```
