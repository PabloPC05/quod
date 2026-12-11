> Using Murcia_energy_and_electric_vehicle_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-MU-08 Deducciones por instalaciones de energías renovables y por adquisición de vehículos eléctricos

Oracle ciego del ticket `W2-MU-08` (arts. 1.Cinco y 1.Diecinueve del texto refundido de las
disposiciones legales de la Comunidad Autónoma de la Región de Murcia en materia de tributos
cedidos). Los valores esperados de este fichero están **deducidos a mano** del texto fijado, con la
aritmética escrita junto a cada caso, y no proceden de ninguna ejecución del módulo ni de la lectura
de la implementación (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), líneas 241–294 (art. 1.Cinco) y 553–612 (art.
1.Diecinueve). La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/murcia.json`, con huella
`ccdd94c770c590f846fa70d65a5f13d7d6190629c94e8968d017aa297c27eb8c`.

## 1. El texto que fija las dos deducciones

Art. 1.Cinco.4 (renovables), literal:

La base de deducción estará constituida por las cantidades satisfechas por el contribuyente
durante el ejercicio por la totalidad del coste de la instalación, con exclusión de las ayudas y
subvenciones percibidas para esta finalidad.

En ningún caso el importe de la deducción podrá superar los 7.000 euros.

Art. 1.Cinco.5, literal (los ocho tramos y el párrafo final del prorrateo):

a) En caso de declaración individual:

1.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es inferior a 35.000 euros, el 50 por 100 de la base de deducción.

2.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 35.000 euros e inferior a 45.000 euros, el 37,50 por 100 de la base de
deducción.

3.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 45.000 euros e inferior a 60.000 euros, el 25 por 100 de la base de
deducción.

4.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 60.000 euros, no habrá derecho a la deducción.

b) En caso de declaración conjunta:

1.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es inferior a 50.000 euros, el 50 por 100 de la base de deducción.

2.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 50.000 euros e inferior a 75.000 euros, el 37,50 por 100 de la base de
deducción.

3.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 75.000 euros e inferior 95.000 euros, el 25 por 100 de la base de
deducción.

4.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 95.000 euros, no habrá derecho a la deducción.

Cuando exista más de un contribuyente con derecho a practicar la deducción por una misma vivienda,
el importe y el límite máximo de la citada deducción se prorrateará en la declaración de cada uno
de ellos en proporción a la cantidad invertida.

Art. 1.Diecinueve.2 y .3 (vehículos eléctricos), literal:

2. La base de deducción estará constituida por el valor de adquisición del vehículo, incluidos los
gastos y tributos inherentes a la misma y minorado en las subvenciones o ayudas públicas percibidas
por la citada adquisición, con los límites siguientes:

– 45.000 euros en caso de turismos (53.000 euros si se trata de vehículos BEV de 8 o 9 plazas).

– 10.000 euros en caso de motocicletas.

– 3.000 euros en caso de ciclomotores.

3. El importe de la deducción, que en ningún caso podrá superar los 7.000 euros por vehículo, será
el siguiente:

a) En caso de declaración individual:

1.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro no supera los 35.000 euros, el 30 por 100 de la base de deducción.

2.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 35.000 euros e inferior a 45.000 euros, el 22,50 por 100 de la base de
deducción.

3.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 45.000 euros e inferior a 60.000 euros, el 15 por 100 de la base de
deducción.

4.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 60.000 euros, no habrá derecho a la deducción.

b) En caso de declaración conjunta:

1.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es inferior a los 50.000 euros, el 30 por 100 de la base de deducción.

2.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 50.000 euros e inferior a 75.000 euros, el 22,50 por 100 de la base de
deducción.

3.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 75.000 euros e inferior a 95.000 euros, el 15 por 100 de la base de
deducción.

4.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del
ahorro es igual o superior a 95.000 euros, no habrá derecho a la deducción.

Art. 1.Diecinueve.5, párrafo segundo, literal, que es la única base del prorrateo del vehículo:

En el supuesto de compraventa de vehículos en régimen de gananciales la deducción podrá
prorratearse a partes iguales por ambos cónyuges aun cuando la factura se emita únicamente a nombre
de uno de ellos.

## 2. Las dos deducciones que se deducen de ese texto

Con `G` = `general_tax_base`, `S` = `savings_tax_base`, `t = G + S` («la cantidad resultante de la
suma de la base imponible general y de la base imponible del ahorro`) y `n` =
`taxpayers_sharing_deduction`:

**Renovables (art. 1.Cinco).** Base `b = max(0, installation_amounts − public_subsidies_amount)`;
tipo `c` según la tabla de abajo; `D_ren = max(0, min(c × b, 7.000,00) × invested_share)`, con
`invested_share` acotado en `[0, 1]`.

**Vehículos (art. 1.Diecinueve).** Base `b = max(0, vehicle_acquisition_value −
public_subsidies_amount)`; tope de base `M` según el tipo de vehículo (45.000,00 turismo; 53.000,00
BEV de 8 o 9 plazas; 10.000,00 motocicleta; 3.000,00 ciclomotor);
`D_veh = max(0, min(c × min(b, M), 7.000,00) / max(n, 1))`.

| `t` (declaración individual) | `c` renovables | `c` vehículos |
| :--- | ---: | ---: |
| `t < 35.000,00` en renovables; `t <= 35.000,00` en vehículos | 50 % | 30 % |
| `35.000,00 <= t < 45.000,00` | 37,50 % | 22,50 % |
| `45.000,00 <= t < 60.000,00` | 25 % | 15 % |
| `t >= 60.000,00` | sin derecho | sin derecho |

| `t` (declaración conjunta) | `c` renovables | `c` vehículos |
| :--- | ---: | ---: |
| `t < 50.000,00` | 50 % | 30 % |
| `50.000,00 <= t < 75.000,00` | 37,50 % | 22,50 % |
| `75.000,00 <= t < 95.000,00` | 25 % | 15 % |
| `t >= 95.000,00` | sin derecho | sin derecho |

La única diferencia de lectura entre las dos escaleras es el primer escalón de la declaración
individual: el art. 1.Cinco.5.a).1.º dice «inferior a 35.000 euros» (`t < $35,000.00`) y el art.
1.Diecinueve.3.a).1.º dice «no supera los 35.000 euros» (`t <= $35,000.00`, ADR 003 §1.1, fila
«no supere U»). Con `t = $35,000.00` exactos las dos deducciones no coinciden: la de renovables
baja ya al 37,50 % y la del vehículo sigue en el 30 %.

## 3. Convenciones con las que se calculan los esperados

- **Un solo redondeo, al céntimo y alejándose de cero.** Toda la cadena se arrastra en `decimal` y
  se convierte a `money` una sola vez (ADR 003 §3.d.1, `AGENTS.md` §5.4, nota de redondeo de la
  especificación congelada). El medio céntimo sube: `10.000,01 × 50 % = 5.000,005` da `$5,000.01`
  (caso Ren_Ind_Half_Cent_Up) y `10.000,03 × 25 % = 2.500,0075` da `$2,500.01` (caso
  Ren_Ind_Quarter_Half_Cent_Up).
- **El tope de 7.000,00 euros se aplica sobre el producto exacto**, no sobre un producto ya
  redondeado a `money`: `14.000,02 × 50 % = 7.000,01` da `$7,000.00` y no `$7,000.01` (caso
  Ren_Cap_7000_01), y `18.666,67 × 37,50 % = 7.000,00125` da `$7,000.00` (caso Ren_Cap_7000_37_5).
- **El tope de la base del vehículo se aplica antes del tipo** y es lo que separa los casos
  Veh_Car_Limit_50000, Veh_Car_BEV46000_No_Flag, Veh_Moto_Limit_20000 y Veh_Moped_Limit_10000 de
  sus gemelos por debajo del tope: `50.000,00` de base al 15 % sobre turismo da `6.750,00` (base
  topada a `45.000,00`) y no `7.000,00`, que es lo que daría sin el tope de base.
- **El prorrateo alcanza al importe, al tope de 7.000,00 y a la base máxima**, como dice el párrafo
  final del art. 1.Cinco.5 y confirma el Manual 2025 para el vehículo (duda D-10 de la
  especificación congelada). Dividir el resultado por `n` equivale a prorratear los tres factores,
  porque `min(b, M) / n = min(b / n, M / n)`: el caso Ren_Share_Half_Cap fija el tope prorrateado de
  renovables (`$3,500.00`) y el caso Veh_Sharing_Two_Cap el del vehículo (`$3,500.00`).
- **Suelo `$0` en la deducción final** (ADR 003 §4.1): una base negativa no devuelve una deducción
  negativa. Los casos Ren_Subsidies_Above_Cost, Ren_Negative_Installation y Veh_Negative_Value
  fijan el suelo.
- **`invested_share` y `taxpayers_sharing_deduction` son divisores**: se acotan a `[0, 1]` y a
  `Integer.max of (n, 1)` (ADR 003 §3.e.2). Los casos Ren_Share_Zero, Ren_Share_Over_One,
  Veh_Sharing_Zero y Veh_Sharing_Negative lo fijan.
- **Estos dos artículos no tienen escala ni cadena de excepciones.** No hay tabla de tramos con
  columna «cuota íntegra» que cerrar (la escala autonómica de Murcia es el ticket `W2-MU-01`), ni
  dos `label` en prelación: la estructura son dos escaleras de tipos sobre la suma de bases
  imponibles, un tope de base por vehículo, un tope de deducción y un prorrateo. Cada tramo se
  prueba en sus límites con el criterio de ADR 003 §1.1 y §1.2 (el límite pertenece al tramo
  inferior, salvo que el precepto contiguo lo cierre con «no supera»).

## 4. Renovables: fronteras de la escala de la declaración individual (art. 1.Cinco.5.a)

Base de deducción constante `$10,000.00` (instalación `$10,000.00`, sin subvenciones) y
`invested_share = 1.0`, para que se vea el tipo de cada tramo sin que actúe el tope de 7.000,00: el
50 % da `$5,000.00`, el 37,50 % da `$3,750.00` y el 25 % da `$2,500.00`.

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_34999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_34999_99:
  # Frontera inferior del primer tramo: t = $34,999.99 + $0.00 = $34,999.99, inferior a $35,000.00.
  # 50 % x $10,000.00 = $5,000.00, muy por debajo del tope de $7,000.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_35000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_35000_00:
  # Frontera del umbral de $35,000.00 en su punto exacto. El art. 1.Cinco.5.a).1.º exige «inferior a
  # 35.000 euros», así que el valor exacto no entra en el 1.º y sí en el 2.º («igual o superior a
  # 35.000 euros e inferior a 45.000 euros»): 37,50 % x $10,000.00 = $3,750.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_35000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_35000_01:
  # Frontera u + 0,01 del umbral de $35,000.00: sigue en el 37,50 %.
  # 37,50 % x $10,000.00 = $3,750.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_44999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_44999_99:
  # Frontera inferior del umbral de $45,000.00: t = $44,999.99, todavía 37,50 %.
  # 37,50 % x $10,000.00 = $3,750.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_45000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_45000_00:
  # Frontera del umbral de $45,000.00: «igual o superior a 45.000 euros e inferior a 60.000 euros,
  # el 25 por 100». 25 % x $10,000.00 = $2,500.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_45000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_45000_01:
  # Frontera u + 0,01 del umbral de $45,000.00: sigue en el 25 %.
  # 25 % x $10,000.00 = $2,500.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_59999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_59999_99:
  # Frontera inferior del umbral de $60,000.00: t = $59,999.99, todavía 25 %.
  # 25 % x $10,000.00 = $2,500.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $59,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_60000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_60000_00:
  # Frontera del umbral de $60,000.00: «igual o superior a 60.000 euros, no habrá derecho a la
  # deducción». Con base de $10,000.00 la salida es $0.00 y no $2,500.00: el tramo no es un 0 % sobre
  # la base, es la pérdida del derecho.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_60000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_60000_01:
  # Frontera u + 0,01 del umbral de $60,000.00: sin derecho, $0.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $60,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_Income_Is_Sum:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_Income_Is_Sum:
  # El umbral no se mide sobre una sola base: el art. 1.Cinco.5 manda sumar «la base imponible
  # general y la base imponible del ahorro». G = $20,000.00 y S = $10,000.00 dan t = $30,000.00, que
  # es del 50 %: 50 % x $10,000.00 = $5,000.00.
  # Caso gemelo (Ren_Ind_Income_Is_Sum_Over): G = $25,000.00 y S = $10,000.00 dan t = $35,000.00, ya
  # del 37,50 %: 37,50 % x $10,000.00 = $3,750.00. Ninguna de las dos bases por separado decide el
  # tramo; lo decide la suma.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Ind_Income_Is_Sum_Over:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Ind_Income_Is_Sum_Over:
  # Caso gemelo del anterior: la misma base imponible general no basta, la suma manda.
  # G = $25,000.00 + S = $10,000.00 = t = $35,000.00, que ya es del 37,50 % por la redacción estricta
  # del 1.º: 37,50 % x $10,000.00 = $3,750.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00
```

## 5. Renovables: fronteras de la escala de la declaración conjunta (art. 1.Cinco.5.b)

Mismas entradas que la sección 4 con `filing_mode = Joint`: los umbrales pasan a 50.000,00,
75.000,00 y 95.000,00 euros y los tipos siguen siendo 50 %, 37,50 % y 25 %.

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_49999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_49999_99:
  # Frontera inferior del primer tramo conjunto: t = $49,999.99 < $50,000.00.
  # 50 % x $10,000.00 = $5,000.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_50000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_50000_00:
  # Frontera del umbral de $50,000.00: «igual o superior a 50.000 euros e inferior a 75.000 euros,
  # el 37,50 por 100». 37,50 % x $10,000.00 = $3,750.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_50000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_50000_01:
  # Frontera u + 0,01 del umbral de $50,000.00: sigue en el 37,50 %.
  # 37,50 % x $10,000.00 = $3,750.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $50,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_74999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_74999_99:
  # Frontera inferior del umbral de $75,000.00: t = $74,999.99, todavía 37,50 %.
  # 37,50 % x $10,000.00 = $3,750.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $74,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_75000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_75000_00:
  # Frontera del umbral de $75,000.00: «igual o superior a 75.000 euros e inferior 95.000 euros,
  # el 25 por 100». 25 % x $10,000.00 = $2,500.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $75,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_75000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_75000_01:
  # Frontera u + 0,01 del umbral de $75,000.00: sigue en el 25 %.
  # 25 % x $10,000.00 = $2,500.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $75,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_94999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_94999_99:
  # Frontera inferior del umbral de $95,000.00: t = $94,999.99, todavía 25 %.
  # 25 % x $10,000.00 = $2,500.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $94,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_95000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_95000_00:
  # Frontera del umbral de $95,000.00: «igual o superior a 95.000 euros, no habrá derecho a la
  # deducción». Salida $0.00 con base de $10,000.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Joint_95000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Joint_95000_01:
  # Frontera u + 0,01 del umbral de $95,000.00: sin derecho, $0.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $95,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00
```

## 6. Renovables: frontera del tope de 7.000,00 euros (art. 1.Cinco.4, párrafo segundo)

El tope se escribe en la deducción que produce, no en la base: con el 50 % el tope se alcanza
exactamente en una base de `14.000,00`, y con el 37,50 % en `18.666,666…`. Los tres puntos del tope
son `$6,999.99`, `$7,000.00` y `$7,000.01`: el producto queda en `$7,000.01` en el caso
Ren_Cap_7000_01 y el tope lo devuelve a `$7,000.00`.

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Cap_6999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Cap_6999_99:
  # u − 0,01 de la deducción: 50 % x $13,999.98 = $6,999.99 exactos, una unidad por debajo del tope,
  # que por tanto no actúa.
  definition result.installation_amounts equals $13,999.98
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $6,999.99
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Cap_7000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Cap_7000_00:
  # u del tope: 50 % x $14,000.00 = $7,000.00. El producto coincide con el límite del art. 1.Cinco.4
  # y la salida es $7,000.00.
  definition result.installation_amounts equals $14,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Cap_7000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Cap_7000_01:
  # u + 0,01: 50 % x $14,000.02 = $7,000.01, que el tope absorbe hasta $7,000.00. Este caso separa el
  # tope aplicado sobre el producto exacto en `decimal` del tope aplicado sobre un producto ya
  # redondeado a `money`: el segundo devolvería $7,000.01 y estaría por encima del límite legal.
  definition result.installation_amounts equals $14,000.02
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Cap_Far_Above:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Cap_Far_Above:
  # Muy por encima del tope: 50 % x $100,000.00 = $50,000.00 y el límite deja $7,000.00.
  definition result.installation_amounts equals $100,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Cap_37_5_Below:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Cap_37_5_Below:
  # El tope no depende del tipo: en el tramo del 37,50 % la frontera está en 7.000 ÷ 0,375 = 18.666,67.
  # u − 0,01 de la deducción: 37,50 % x $18,666.64 = $6,999.99 exactos.
  definition result.installation_amounts equals $18,666.64
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $6,999.99
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Cap_37_5_Above:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Cap_37_5_Above:
  # u + 0,01 de la deducción en el tramo del 37,50 %: 37,50 % x $18,666.67 = $7,000,00125, que el
  # tope devuelve a $7,000.00.
  definition result.installation_amounts equals $18,666.67
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Half_Cent_Up:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Half_Cent_Up:
  # Medio céntimo en el 50 %: $10,000.01 x 50 % = $5,000,005 y el redondeo al céntimo más próximo
  # alejándose de cero da $5,000.01 (descarta el truncamiento y el redondeo al par).
  definition result.installation_amounts equals $10,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $5,000.01
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Quarter_Half_Cent_Up:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Quarter_Half_Cent_Up:
  # Medio céntimo por la cola del 25 %: $10,000.03 x 25 % = $2,500,0075 y el redondeo da $2,500.01.
  definition result.installation_amounts equals $10,000.03
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.01
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Three_Eighths_Half_Cent_Up:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Three_Eighths_Half_Cent_Up:
  # Medio céntimo por la cola del 37,50 %: $10,000.02 x 37,50 % = $3,750,0075 y el redondeo da
  # $3,750.01.
  definition result.installation_amounts equals $10,000.02
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.01
```

## 7. Renovables: la base excluye las subvenciones (art. 1.Cinco.4, párrafo primero)

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Subsidies_Excluded:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Subsidies_Excluded:
  # «con exclusión de las ayudas y subvenciones percibidas para esta finalidad»:
  # b = $20,000.00 − $12,000.00 = $8,000.00; 50 % x $8,000.00 = $4,000.00.
  # Sin la exclusión serían $10,000.00 y el tope de $7,000.00 ya actuaría.
  definition result.installation_amounts equals $20,000.00
  definition result.public_subsidies_amount equals $12,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Base_Zero:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Base_Zero:
  # Subvención igual al coste: b = $20,000.00 − $20,000.00 = $0.00.
  # El $0 de la base se prueba aquí y la salida es $0.00 (frontera inferior de la base).
  definition result.installation_amounts equals $20,000.00
  definition result.public_subsidies_amount equals $20,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Subsidies_Above_Cost:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Subsidies_Above_Cost:
  # Subvención mayor que el coste: b = $10,000.00 − $15,000.00 = −$5,000.00, negativa.
  # El suelo $0 de ADR 003 §4.1 impide devolver una deducción negativa: la salida es $0.00 y no
  # un importe que sume a la cuota.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $15,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00
```

## 8. Renovables: prorrateo en proporción a la cantidad invertida (art. 1.Cinco.5, párrafo final)

«el importe y el límite máximo de la citada deducción se prorrateará en la declaración de cada uno
de ellos en proporción a la cantidad invertida»: el `invested_share` prorratea el importe y también
el tope de 7.000,00 euros.

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Share_Half:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Share_Half:
  # Mitad del importe: 50 % x $10,000.00 = $5,000.00, prorrateado al 50 % = $2,500.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 0.5
  assertion result.renewable_energy_installation_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Share_Half_Cap:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Share_Half_Cap:
  # Mitad del importe y del tope: 50 % x $20,000.00 = $10,000.00, que el tope lleva a $7,000.00;
  # el límite máximo se prorratea igual que el importe, 7.000,00 x 0,5 = $3,500.00, y el resultado
  # coincide con 50 % x $20,000.00 x 0,5 = $5,000.00 acotado a $3,500.00. El caso fija que el tope
  # de 7.000,00 forma parte del prorrateo (art. 1.Cinco.5, párrafo final) y no un techo por
  # contribuyente que se aplique después de prorratear.
  definition result.installation_amounts equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 0.5
  assertion result.renewable_energy_installation_deduction = $3,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Share_Quarter:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Share_Quarter:
  # Cuarta parte: 50 % x $10,000.00 = $5,000.00, x 0,25 = $1,250.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 0.25
  assertion result.renewable_energy_installation_deduction = $1,250.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Share_Zero:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Share_Zero:
  # Cuota cero: `invested_share = 0.0` es el divisor nulo de este *scope* y también la frontera
  # inferior de la cuota. 50 % x $10,000.00 = $5,000.00, x 0 = $0.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 0.0
  assertion result.renewable_energy_installation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Share_099:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Share_099:
  # Frontera inferior de la cuota plena: 0,99 x $5,000.00 = $4,950.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 0.99
  assertion result.renewable_energy_installation_deduction = $4,950.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Share_Over_One:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Share_Over_One:
  # Cuota por encima de 1: ADR 003 §3.e.2 acota la fracción que prorratea en [0, 1], así que 1,01 se
  # lee como 1 y la deducción es la íntegra, $5,000.00, no $5,050.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.01
  assertion result.renewable_energy_installation_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Share_Negative:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Share_Negative:
  # Cuota negativa: acotada a 0 por ADR 003 §3.e.2 y, además, por el suelo $0 de la deducción:
  # $0.00 y no −$2,500.00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals -0.5
  assertion result.renewable_energy_installation_deduction = $0.00
```

## 9. Renovables: clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Negative_Installation:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Negative_Installation:
  # Importe de instalación negativo: b = −$1,000.00 − $0.00 = −$1,000.00.
  # Producto 50 % x −$1,000.00 = −$500.00 y el suelo $0 lo lleva a $0.00 (ADR 003 §4.1).
  definition result.installation_amounts equals -$1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Ren_Negative_Savings_Base:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction
scope Test_Oracle_W2MU08_Ren_Negative_Savings_Base:
  # Base imponible del ahorro negativa: t = $40,000.00 + (−$10,000.00) = $30,000.00.
  # La suma cae al primer tramo (inferior a $35,000.00), luego 50 % x $10,000.00 = $5,000.00. Una
  # base negativa es un dato fuera de dominio del llamador, y lo que fija el caso es que el tramo se
  # decide por la suma algebraica.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals -$10,000.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $5,000.00
```

## 10. Vehículos: tope de la base por tipo de vehículo (art. 1.Diecinueve.2)

El tope de base actúa antes del tipo: turismo `$45,000.00` (`$53,000.00` en los BEV de 8 o 9
plazas), motocicleta `$10,000.00` y ciclomotor `$3,000.00`. Con `taxpayers_sharing_deduction = 1` y
sin subvenciones, la base es el valor de adquisición.

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_30:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_30:
  # Turismo al 30 % (t = $20,000.00 <= $35,000.00): base $45,000.00 igual al tope.
  # 30 % x $45,000.00 = $13,500.00 y el tope del art. 1.Diecinueve.3 deja $7,000.00.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_22_5:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_22_5:
  # Turismo al 22,50 % (t = $40,000.00, entre $35,000.00 y $45,000.00):
  # 22,50 % x $45,000.00 = $10,125.00 y el tope por vehículo deja $7,000.00.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_15:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_15:
  # Turismo al 15 % (t = $50,000.00, entre $45,000.00 y $60,000.00):
  # 15 % x $45,000.00 = $6,750.00, por debajo del tope de $7,000.00: es el único tramo del turismo
  # en el que el tope por vehículo no actúa sobre la base máxima.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_Limit_50000:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_Limit_50000:
  # El tope de base de $45,000.00 actuando: valor $50,000.00 al 15 %.
  # Base topada: 15 % x $45,000.00 = $6,750.00. Sin el tope de base serían 15 % x $50,000.00 =
  # $7,500.00 y el tope por vehículo lo dejaría en $7,000.00: este caso es el que distingue las dos
  # lecturas.
  definition result.vehicle_acquisition_value equals $50,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_Limit_Below:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_Limit_Below:
  # u − 0,01 del tope de base del turismo: valor $44,999.99, base no topada.
  # 15 % x $44,999.99 = $6,749.9985, que redondeado al céntimo más próximo da $6,750.00: el céntimo
  # de la frontera no distingue el tope, y por eso el caso que lo distingue es Veh_Car_Limit_50000.
  definition result.vehicle_acquisition_value equals $44,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_Limit_Above:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_Limit_Above:
  # u + 0,01 del tope de base del turismo: valor $45,000.01, ya topado a $45,000.00.
  # 15 % x $45,000.00 = $6,750.00.
  definition result.vehicle_acquisition_value equals $45,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_BEV46000_Flag:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_BEV46000_Flag:
  # BEV de 8 o 9 plazas: el tope de base es $53,000.00 («53.000 euros si se trata de vehículos BEV
  # de 8 o 9 plazas»). Valor $46,000.00 al 15 %: 15 % x $46,000.00 = $6,900.00.
  definition result.vehicle_acquisition_value equals $46,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: true }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_BEV46000_No_Flag:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_BEV46000_No_Flag:
  # El mismo valor y el mismo tramo con `eight_or_nine_seat_bev = false`: el tope es $45,000.00 y la
  # base queda topada. 15 % x $45,000.00 = $6,750.00. Este par es la frontera del tope de $53,000.00
  # observable al céntimo: $6,900.00 frente a $6,750.00 sobre el mismo valor.
  definition result.vehicle_acquisition_value equals $46,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_BEV53000:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_BEV53000:
  # BEV de 8 o 9 plazas en el tope de base: valor $53,000.00 al 15 %.
  # 15 % x $53,000.00 = $7,950.00 y el tope por vehículo deja $7,000.00.
  definition result.vehicle_acquisition_value equals $53,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: true }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_BEV53000_Below:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_BEV53000_Below:
  # u − 0,01 del tope de base del BEV: valor $52,999.99 al 15 %.
  # 15 % x $52,999.99 = $7,949,9985 y el tope por vehículo deja $7,000.00.
  definition result.vehicle_acquisition_value equals $52,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: true }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_BEV53000_Above:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_BEV53000_Above:
  # u + 0,01 del tope de base del BEV: valor $53,000.01 al 15 %, base topada a $53,000.00.
  # 15 % x $53,000.00 = $7,950.00 y el tope por vehículo deja $7,000.00.
  definition result.vehicle_acquisition_value equals $53,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: true }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_BEV_30:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_BEV_30:
  # BEV de 8 o 9 plazas al 30 % (t = $20,000.00): 30 % x $45,000.00 = $13,500.00 y el tope deja
  # $7,000.00, igual que en el turismo normal: el tope de base más alto no cambia el resultado
  # cuando el tope por vehículo ya actúa.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: true }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moto_10000:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moto_10000:
  # Motocicleta en el tope de base: valor $10,000.00 al 30 %. 30 % x $10,000.00 = $3,000.00.
  definition result.vehicle_acquisition_value equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moto_Limit_20000:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moto_Limit_20000:
  # Motocicleta muy por encima del tope: valor $20,000.00 al 30 %.
  # Base topada a $10,000.00: 30 % x $10,000.00 = $3,000.00. Sin el tope serían $6,000.00.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moto_Limit_Below:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moto_Limit_Below:
  # u − 0,01 del tope de base de la motocicleta: valor $9,999.99 al 30 %.
  # 30 % x $9,999.99 = $2,999,997, que redondeado al céntimo da $3,000.00.
  definition result.vehicle_acquisition_value equals $9,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moto_Limit_Above:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moto_Limit_Above:
  # u + 0,01 del tope de base de la motocicleta: valor $10,000.01 al 30 %, base topada a
  # $10,000.00. 30 % x $10,000.00 = $3,000.00.
  definition result.vehicle_acquisition_value equals $10,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moped_3000:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moped_3000:
  # Ciclomotor en el tope de base: valor $3,000.00 al 30 %. 30 % x $3,000.00 = $900.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moped_Limit_Below:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moped_Limit_Below:
  # u − 0,01 del tope de base del ciclomotor: valor $2,999.99 al 30 %.
  # 30 % x $2,999.99 = $899,997, que redondeado da $900.00.
  definition result.vehicle_acquisition_value equals $2,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moped_Limit_Above:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moped_Limit_Above:
  # u + 0,01 del tope de base del ciclomotor: valor $3,000.01 al 30 %, base topada a $3,000.00.
  # 30 % x $3,000.00 = $900.00.
  definition result.vehicle_acquisition_value equals $3,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moped_Limit_10000:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moped_Limit_10000:
  # Ciclomotor muy por encima del tope: valor $10,000.00 al 30 %.
  # Base topada a $3,000.00: 30 % x $3,000.00 = $900.00. Sin el tope serían $3,000.00.
  definition result.vehicle_acquisition_value equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moped_22_5:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moped_22_5:
  # Ciclomotor al 22,50 % con el tope de base actuando: valor $5,000.00.
  # Base topada a $3,000.00: 22,50 % x $3,000.00 = $675.00. Sin tope serían 22,50 % x $5,000.00 =
  # $1,125.00.
  definition result.vehicle_acquisition_value equals $5,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $675.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Moped_15:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Moped_15:
  # Ciclomotor al 15 %: 15 % x $3,000.00 = $450.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $450.00
```

## 11. Vehículos: fronteras de la escala individual (art. 1.Diecinueve.3.a)

Ciclomotor de `$3,000.00` (base ya topada, sin subvenciones) y `taxpayers_sharing_deduction = 1`,
para que el tipo se vea sin topes: el 30 % da `$900.00`, el 22,50 % da `$675.00` y el 15 % da
`$450.00`.

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_34999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_34999_99:
  # Frontera inferior del primer tramo: t = $34,999.99, del 30 % (30 % x $3,000.00 = $900.00).
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_35000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_35000_00:
  # Frontera del umbral de $35,000.00 en su punto exacto. El art. 1.Diecinueve.3.a).1.º dice «no
  # supera los 35.000 euros», que ADR 003 §1.1 traduce a `<= $35,000.00`, así que el valor exacto se
  # queda en el 30 %: 30 % x $3,000.00 = $900.00 y no $675.00. Es la frontera que separa esta
  # deducción de la de renovables, donde el mismo importe ya baja de tramo.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_35000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_35000_01:
  # Frontera u + 0,01 del umbral de $35,000.00: ya en el 22,50 %
  # (22,50 % x $3,000.00 = $675.00).
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $675.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_44999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_44999_99:
  # Frontera inferior del umbral de $45,000.00: t = $44,999.99, todavía 22,50 %.
  # 22,50 % x $3,000.00 = $675.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $675.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_45000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_45000_00:
  # Frontera del umbral de $45,000.00: «igual o superior a 45.000 euros e inferior a 60.000 euros,
  # el 15 por 100». 15 % x $3,000.00 = $450.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_45000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_45000_01:
  # Frontera u + 0,01 del umbral de $45,000.00: sigue en el 15 %
  # (15 % x $3,000.00 = $450.00).
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_59999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_59999_99:
  # Frontera inferior del umbral de $60,000.00: t = $59,999.99, todavía 15 %
  # (15 % x $3,000.00 = $450.00).
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $59,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_60000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_60000_00:
  # Frontera del umbral de $60,000.00: «igual o superior a 60.000 euros, no habrá derecho a la
  # deducción». Salida $0.00 con base de $3,000.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Ind_60000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Ind_60000_01:
  # Frontera u + 0,01 del umbral de $60,000.00: sin derecho, $0.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $60,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00
```

## 12. Vehículos: fronteras de la escala conjunta (art. 1.Diecinueve.3.b)

Mismas entradas que la sección 11 con `filing_mode = Joint`: los umbrales pasan a 50.000,00,
75.000,00 y 95.000,00 euros y los tipos siguen siendo 30 %, 22,50 % y 15 %.

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_49999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_49999_99:
  # Frontera inferior del primer tramo conjunto: t = $49,999.99 < $50,000.00.
  # 30 % x $3,000.00 = $900.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_50000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_50000_00:
  # Frontera del umbral de $50,000.00: «igual o superior a 50.000 euros e inferior a 75.000 euros,
  # el 22,50 por 100». 22,50 % x $3,000.00 = $675.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $675.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_50000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_50000_01:
  # Frontera u + 0,01 del umbral de $50,000.00: sigue en el 22,50 %
  # (22,50 % x $3,000.00 = $675.00).
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $675.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_74999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_74999_99:
  # Frontera inferior del umbral de $75,000.00: t = $74,999.99, todavía 22,50 %
  # (22,50 % x $3,000.00 = $675.00).
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $74,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $675.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_75000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_75000_00:
  # Frontera del umbral de $75,000.00: «igual o superior a 75.000 euros e inferior a 95.000 euros,
  # el 15 por 100». 15 % x $3,000.00 = $450.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $75,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_75000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_75000_01:
  # Frontera u + 0,01 del umbral de $75,000.00: sigue en el 15 %
  # (15 % x $3,000.00 = $450.00).
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $75,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_94999_99:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_94999_99:
  # Frontera inferior del umbral de $95,000.00: t = $94,999.99, todavía 15 %
  # (15 % x $3,000.00 = $450.00).
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $94,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_95000_00:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_95000_00:
  # Frontera del umbral de $95,000.00: «igual o superior a 95.000 euros, no habrá derecho a la
  # deducción». Salida $0.00 con base de $3,000.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_95000_01:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_95000_01:
  # Frontera u + 0,01 del umbral de $95,000.00: sin derecho, $0.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $95,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Joint_Income_Is_Sum:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Joint_Income_Is_Sum:
  # El umbral se mide sobre la suma: G = $40,000.00 y S = $10,000.00 dan t = $50,000.00 en
  # declaración conjunta, que ya es del 22,50 % (22,50 % x $3,000.00 = $675.00). Es el caso de
  # control de que el tramo no se decide por la base general sola.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $675.00
```

## 13. Vehículos: subvenciones y clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Subsidies_Excluded:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Subsidies_Excluded:
  # «minorado en las subvenciones o ayudas públicas percibidas» (art. 1.Diecinueve.2):
  # b = $12,000.00 − $2,000.00 = $10,000.00, que es exactamente el tope de la motocicleta;
  # 30 % x $10,000.00 = $3,000.00.
  definition result.vehicle_acquisition_value equals $12,000.00
  definition result.public_subsidies_amount equals $2,000.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Subsidies_Above_Value:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Subsidies_Above_Value:
  # Subvenciones mayores que el valor: b = $10,000.00 − $12,000.00 = −$2,000.00.
  # El suelo $0 de ADR 003 §4.1 da $0.00 y no una deducción negativa.
  definition result.vehicle_acquisition_value equals $10,000.00
  definition result.public_subsidies_amount equals $12,000.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Car_Subsidies:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Car_Subsidies:
  # Turismo al 15 % con subvenciones: b = $60,000.00 − $15,000.00 = $45,000.00, base igual al
  # tope. 15 % x $45,000.00 = $6,750.00.
  definition result.vehicle_acquisition_value equals $60,000.00
  definition result.public_subsidies_amount equals $15,000.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Negative_Value:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Negative_Value:
  # Valor de adquisición negativo: b = −$5,000.00 y el suelo $0 da $0.00.
  definition result.vehicle_acquisition_value equals -$5,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Negative_Savings_Base:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Negative_Savings_Base:
  # Base imponible del ahorro negativa: t = $40,000.00 + (−$10,000.00) = $30,000.00, primer tramo
  # («no supera los 35.000 euros»): 30 % x $3,000.00 = $900.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals -$10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00
```

## 14. Vehículos: `taxpayers_sharing_deduction` (art. 1.Diecinueve.5, párrafo segundo)

El prorrateo entre los titulares alcanza al importe, al tope de 7.000,00 euros y a la base máxima
por vehículo (duda D-10 de la especificación congelada, con el Manual 2025 detrás):
`min(b, M) / n = min(b / n, M / n)`.

```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Sharing_Two_Cap:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Sharing_Two_Cap:
  # Dos titulares con el tope por vehículo actuando: 30 % x $45,000.00 = $13,500.00, tope de
  # $7,000.00 y mitad por titular: $7,000.00 / 2 = $3,500.00.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_purchase_deduction = $3,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Sharing_Two_No_Cap:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Sharing_Two_No_Cap:
  # Dos titulares sin que actúe el tope por vehículo: 15 % x $45,000.00 = $6,750.00,
  # / 2 = $3,375.00.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_purchase_deduction = $3,375.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Sharing_Three:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Sharing_Three:
  # Tres titulares: 15 % x $45,000.00 = $6,750.00, / 3 = $2,250.00.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.electric_vehicle_purchase_deduction = $2,250.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Sharing_Two_Moped:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Sharing_Two_Moped:
  # Dos titulares en ciclomotor: 30 % x $3,000.00 = $900.00, / 2 = $450.00.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_purchase_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Sharing_Zero:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Sharing_Zero:
  # Divisor nulo: `taxpayers_sharing_deduction = 0`. Es el divisor que hay que blindar antes de
  # dividir (ADR 003 §3.e.2, `Integer.max of (n, 1)`), así que se lee como un titular:
  # 15 % x $45,000.00 = $6,750.00, y no una división por cero.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.electric_vehicle_purchase_deduction = $6,750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU08_Veh_Sharing_Negative:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction
scope Test_Oracle_W2MU08_Veh_Sharing_Negative:
  # Divisor negativo: `taxpayers_sharing_deduction = -2` se acota a 1 por la misma regla y la
  # deducción es la íntegra, $6,750.00.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.electric_vehicle_purchase_deduction = $6,750.00
```

## 15. Lo que la interfaz congelada no puede probar

Estas condiciones del texto no llegan a ningún `input` del *scope*, así que son hechos acreditados
del llamador (ADR 003 §4.2) y quedan fuera de estos tests; se anotan en el cierre del ticket:

- **Art. 1.Cinco.2 y .3.** Autoconsumo exclusivo, declaración responsable ante el órgano
  competente cuando la normativa la exija, exclusión de la modalidad fotovoltaica «con excedentes
  no acogida a compensación», concepto de vivienda habitual del IRPF y extensión a viviendas
  arrendadas sin actividad económica (art. 27.2 LIRPF): no hay entrada que los exprese.
- **Art. 1.Cinco.4, párrafo tercero y cuarto.** Factura de instalador habilitado (RD 1619/2012) y
  pago por tarjeta, transferencia, cheque nominativo o ingreso en cuenta, nunca en efectivo.
- **Art. 1.Cinco.6 y .7.** Prelación en último lugar frente a otras deducciones autonómicas,
  compensación del exceso en los dos ejercicios siguientes y certificado de la Comunidad de
  Propietarios con el coeficiente de participación.
- **Art. 1.Cinco.8.** Inversiones en viviendas radicadas en la Región de Murcia.
- **Art. 1.Diecinueve.1.** Definición de vehículo eléctrico según el RD 266/2021 (BEV, EREV, PHEV,
  FCV, FCHV), potencia y autonomía mínimas de las motocicletas, no afección a actividad económica,
  vehículo nuevo o de importación matriculado por primera vez en España a nombre del beneficiario y
  vehículos de demostración de hasta dieciocho meses.
- **Art. 1.Diecinueve.4, .5 y .6.** Domicilio fiscal en la Región de Murcia en el ejercicio de
  adquisición, contrato de compraventa, leasing o renting, titularidad durante cinco años (dos en
  el renting) y compensación del exceso en los tres ejercicios siguientes. El art. 1.Diecinueve.6
  remite a la cuota íntegra autonómica, que no es una entrada de este *scope*.

## 16. Resumen de fronteras probadas

| Umbral | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- |
| `$35,000.00` individual | `$34,999.99` | `$35,000.00` | `$35,000.01` | Ren_Ind_*, Veh_Ind_* |
| `$45,000.00` individual | `$44,999.99` | `$45,000.00` | `$45,000.01` | Ren_Ind_*, Veh_Ind_* |
| `$60,000.00` individual | `$59,999.99` | `$60,000.00` | `$60,000.01` | Ren_Ind_*, Veh_Ind_* |
| `$50,000.00` conjunta | `$49,999.99` | `$50,000.00` | `$50,000.01` | Ren_Joint_*, Veh_Joint_* |
| `$75,000.00` conjunta | `$74,999.99` | `$75,000.00` | `$75,000.01` | Ren_Joint_*, Veh_Joint_* |
| `$95,000.00` conjunta | `$94,999.99` | `$95,000.00` | `$95,000.01` | Ren_Joint_*, Veh_Joint_* |
| `$7,000.00` de deducción | `$6,999.99` | `$7,000.00` | `$7,000.01` | Ren_Cap_*, Veh_Car_30 |
| `$45,000.00` de base (turismo) | `$44,999.99` | `$45,000.00` | `$45,000.01` | Veh_Car_Limit_* |
| `$53,000.00` de base (BEV 8/9) | `$52,999.99` | `$53,000.00` | `$53,000.01` | Veh_Car_BEV53000* |
| `$10,000.00` de base (moto) | `$9,999.99` | `$10,000.00` | `$10,000.01` | Veh_Moto_* |
| `$3,000.00` de base (ciclomotor) | `$2,999.99` | `$3,000.00` | `$3,000.01` | Veh_Moped_* |

Tipos probados: 50 %, 37,50 % y 25 % en renovables (secciones 4 y 5) y 30 %, 22,50 % y 15 % en
vehículos (secciones 11 y 12). La frontera del tope de `$7,000.00` se escribe en la deducción que
lo produce (`13.999,98` y `14.000,02` de base al 50 %, `18.666,64` y `18.666,67` al 37,50 %), porque
no existe la base `$6,999.99` ni `$7,000.01` que dé esos importes exactos con tipos de dos
decimales.

