> Using Murcia_water_and_charging_deductions

# Tests (Coder) — W2-MU-07 Deducciones por dispositivos domésticos de ahorro de agua y por instalación de infraestructuras de recarga

Cubre los cinco umbrales del ticket —la base máxima de **300,00** euros y el tope de **60,00** euros
del art. 1.Cuatro.4, el límite de la base de **4.000,00** euros del art. 1.Veinte.2, y los
porcentajes del **20 %** (art. 1.Cuatro.1) y del **100 %** (art. 1.Veinte.2 y Manual 2025)— y las dos
clases de entrada que declara el backlog: `negative_money` y `zero_divisor`.

Los dos topes del art. 1.Cuatro.4 son cotas distintas —una de la base y otra del importe— y con el
20 por 100 coinciden exactamente: el 20 por 100 de 300,00 euros son 60,00 euros. La frontera de la
base se prueba en el espacio de la entrada (299,99 / 300,00 / 300,01 euros) y la del importe en el
suyo (59,99 / 60,00 euros de deducción, que se alcanzan con 299,95 y 300,00 euros de inversión). El
punto `u + 0,01` del importe —60,01 euros de deducción— **no es alcanzable**: exigiría una base de
300,05 euros, que la cota de la base deja en 300,00, así que el caso superior comprueba que la
deducción se queda en 60,00 euros cuando la base ya está topada.

El límite de 4.000,00 euros del art. 1.Veinte.2 es una cota de la base, así que sus tres puntos se
prueban sobre el coste de instalación con subvenciones a cero (3.999,99 / 4.000,00 / 4.000,01 euros)
y se añade el caso en que la base llega al tope después de restar la subvención (5.000,00 − 1.000,00).

Clases de entrada obligatorias del ticket:

- `negative_money`: un coste y una inversión negativos, y una subvención mayor que el coste. Ninguna
  entrada fuera de dominio puede producir una minoración negativa en cuota: las dos salidas se acotan
  en `$0.00` (decisión 6 del módulo; ADR 003 §4.1).
- `zero_divisor`: el ticket no declara `zero_divisor_fields` y el módulo divide por el número de
  contribuyentes que comparten la deducción del art. 1.Veinte, `taxpayers_sharing_deduction`. Un
  cero en ese campo es el divisor que hay que blindar: `Integer.max of (…, 1)` lo lleva a uno y la
  deducción no se amplía (decisión 5; ADR 003 §3.e.2). El art. 1.Cuatro no divide por nada.

Extremos inferiores: cada salida se prueba en `$0.00` y en `$0.01` de entrada. Con un céntimo de
inversión el 20 por 100 son 0,002 euros y la deducción es `$0.00`; en el art. 1.Veinte, donde el
porcentaje es el 100 por 100, un céntimo de coste da `$0.01`. El redondeo único del producto del 20
por 100 se fija con 0,07 euros de inversión: son 0,014 exactos y la conversión a `money` los lleva a
`$0.01` (ADR 003 §3.d.1; `fiscal_types.catala_en.md` §4).

## 1. Art. 1.Cuatro — base máxima de 300,00 euros

```catala
#[test]
declaration scope Test_W2MU07_Water_Base_At_Three_Hundred:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_Base_At_Three_Hundred:
  # Art. 1.Cuatro.4, umbral `u`: 300,00 euros de inversión agotan la base máxima y el 20 por 100 del
  # art. 1.Cuatro.1 da exactamente el tope de 60,00 euros.
  definition result.water_saving_device_investment equals $300.00
  assertion result.water_saving_device_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2MU07_Water_Base_Just_Below_Three_Hundred:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_Base_Just_Below_Three_Hundred:
  # Frontera `u - 0,01`: 299,99 euros dan 59,998 euros de deducción, que la única conversión a
  # `money` redondea a `$60.00` (mitad hacia arriba en valor absoluto no llega a aplicarse: 59,998
  # ya está por encima de 59,995). La base no está topada, pero la deducción coincide con el tope.
  definition result.water_saving_device_investment equals $299.99
  assertion result.water_saving_device_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2MU07_Water_Base_Just_Above_Three_Hundred:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_Base_Just_Above_Three_Hundred:
  # Frontera `u + 0,01`: 300,01 euros se acotan en la base máxima de 300,00 y la deducción sigue
  # siendo el tope de `$60.00`; el céntimo de exceso no se deduce.
  definition result.water_saving_device_investment equals $300.01
  assertion result.water_saving_device_deduction = $60.00
```

## 2. Art. 1.Cuatro — tope de 60,00 euros de deducción

```catala
#[test]
declaration scope Test_W2MU07_Water_Deduction_Just_Below_Sixty:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_Deduction_Just_Below_Sixty:
  # Frontera `u - 0,01` del importe: el 20 por 100 de 299,95 euros son 59,99 euros exactos, un
  # céntimo por debajo del tope de 60,00 euros del art. 1.Cuatro.4.
  definition result.water_saving_device_investment equals $299.95
  assertion result.water_saving_device_deduction = $59.99
```

```catala
#[test]
declaration scope Test_W2MU07_Water_Deduction_At_Sixty:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_Deduction_At_Sixty:
  # Frontera `u` del importe: 300,00 euros de inversión dan 60,00 euros de deducción, el tope del
  # art. 1.Cuatro.4 sin recortar nada.
  definition result.water_saving_device_investment equals $300.00
  assertion result.water_saving_device_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2MU07_Water_Deduction_Just_Above_Sixty:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_Deduction_Just_Above_Sixty:
  # Frontera `u + 0,01` del importe: 300,05 euros de inversión darían 60,01 euros de deducción, pero
  # la base máxima de 300,00 euros del art. 1.Cuatro.4 los deja en 60,00. El punto $60.01 de la
  # deducción no es alcanzable con este porcentaje: la cota de la base muerde antes que la del
  # importe (decisión 1 del módulo).
  definition result.water_saving_device_investment equals $300.05
  assertion result.water_saving_device_deduction = $60.00
```

## 3. Art. 1.Cuatro — extremos inferiores, redondeo único e importes negativos

```catala
#[test]
declaration scope Test_W2MU07_Water_At_Zero:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_At_Zero:
  # Base cero: no hay inversión que deducir.
  definition result.water_saving_device_investment equals $0.00
  assertion result.water_saving_device_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU07_Water_At_One_Cent:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_At_One_Cent:
  # Un céntimo invertido: el 20 por 100 son 0,002 euros y la conversión única a `money` deja la
  # deducción en `$0.00`.
  definition result.water_saving_device_investment equals $0.01
  assertion result.water_saving_device_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU07_Water_Single_Rounding_Of_The_Product:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_Single_Rounding_Of_The_Product:
  # El 20 por 100 de 0,07 euros son 0,014 exactos: una sola conversión a `money` los lleva a `$0.01`
  # (ADR 003 §3.c.1 y §3.d.1). Truncar la cadena en céntimos daría `$0.00` y encadenar dos productos
  # sobre `money` daría otro importe.
  definition result.water_saving_device_investment equals $0.07
  assertion result.water_saving_device_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2MU07_Water_Negative_Investment:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction

scope Test_W2MU07_Water_Negative_Investment:
  # Clase `negative_money`: una inversión negativa está fuera de dominio y no puede producir una
  # minoración negativa en la cuota. El suelo en `$0` de la base y el tope del art. 1.Cuatro.4 dejan
  # la deducción en `$0.00` (decisión 6; ADR 003 §4.1).
  definition result.water_saving_device_investment equals -$1,000.00
  assertion result.water_saving_device_deduction = $0.00
```

## 4. Art. 1.Veinte — límite de la base de 4.000,00 euros

```catala
#[test]
declaration scope Test_W2MU07_Charging_Base_Just_Below_Four_Thousand:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Base_Just_Below_Four_Thousand:
  # Frontera `u - 0,01` del límite de la base: con el 100 por 100 del Manual 2025 la deducción es el
  # coste satisfecho, 3.999,99 euros, sin que el límite del art. 1.Veinte.2 recorte nada.
  definition result.charging_point_installation_cost equals $3,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Base_At_Four_Thousand:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Base_At_Four_Thousand:
  # Frontera `u`: 4.000,00 euros de coste agotan el límite de la base y la deducción es exactamente
  # `$4,000.00`.
  definition result.charging_point_installation_cost equals $4,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Base_Just_Above_Four_Thousand:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Base_Just_Above_Four_Thousand:
  # Frontera `u + 0,01`: 4.000,01 euros de coste se acotan en el límite de la base y la deducción se
  # queda en `$4,000.00`; el céntimo de exceso no se deduce.
  definition result.charging_point_installation_cost equals $4,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Subsidies_Reach_The_Limit:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Subsidies_Reach_The_Limit:
  # Art. 1.Veinte.2: la base es el coste «minorada con las subvenciones o ayudas públicas percibidas,
  # con un límite máximo de 4.000 euros». 5.000,00 − 1.000,00 = 4.000,00, justo el límite: la
  # deducción es `$4,000.00` y no `$5,000.00`.
  definition result.charging_point_installation_cost equals $5,000.00
  definition result.public_subsidies_amount equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $4,000.00
```

## 5. Art. 1.Veinte — extremos inferiores, importes negativos y divisor

```catala
#[test]
declaration scope Test_W2MU07_Charging_At_Zero:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_At_Zero:
  # Base cero: no hay instalación que deducir.
  definition result.charging_point_installation_cost equals $0.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_At_One_Cent:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_At_One_Cent:
  # Un céntimo de coste: con el 100 por 100 del Manual 2025 la deducción es `$0.01`, el primer
  # céntimo deducible del art. 1.Veinte.
  definition result.charging_point_installation_cost equals $0.01
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Negative_Cost:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Negative_Cost:
  # Clase `negative_money`: un coste negativo está fuera de dominio y no puede producir una
  # minoración negativa en la cuota (decisión 6; ADR 003 §4.1).
  definition result.charging_point_installation_cost equals -$500.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Subsidies_Above_Cost:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Subsidies_Above_Cost:
  # Clase `negative_money` por el lado de la subvención: una subvención mayor que el coste daría una
  # base negativa y, sin el suelo en `$0`, una deducción negativa o un importe ampliado. La base se
  # acota en `$0.00` y la salida también (decisión 6).
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $1,500.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Zero_Taxpayers:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Zero_Taxpayers:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es el denominador del prorrateo del Manual
  # 2025. Con cero contribuyentes el divisor se blinda con `Integer.max of (…, 1)` y la deducción es
  # la parte entera, `$4,000.00`, en lugar de un cociente indefinido (decisión 5; ADR 003 §3.e.2).
  definition result.charging_point_installation_cost equals $4,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.electric_vehicle_charging_point_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Two_Taxpayers:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Two_Taxpayers:
  # Prorrateo del Manual 2025 a partes iguales entre dos contribuyentes que han satisfecho cantidades
  # por la misma infraestructura: 4.000,00 / 2 = `$2,000.00` (decisión 5).
  definition result.charging_point_installation_cost equals $4,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_charging_point_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Three_Taxpayers_One_Rounding:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Three_Taxpayers_One_Rounding:
  # El prorrateo se compone en `decimal` —1 / 3 = 0,3333…— y la conversión a `money` ocurre una sola
  # vez al final: 1.000,00 / 3 = 333,3333… → `$333.33` (ADR 003 §3.d.1).
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.electric_vehicle_charging_point_deduction = $333.33
```

```catala
#[test]
declaration scope Test_W2MU07_Charging_Full_Hundred_Per_Cent:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction

scope Test_W2MU07_Charging_Full_Hundred_Per_Cent:
  # Umbral del 100 por 100 (art. 1.Veinte.2 y Manual 2025): sin subvenciones y con un solo
  # contribuyente la deducción es exactamente la base, 1.500,00 euros.
  definition result.charging_point_installation_cost equals $1,500.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $1,500.00
```
