> Using CastileAndLeon_electric_vehicle_deduction

# Tests (Oracle) — W2-CL-14 Deducción por adquisición de vehículo eléctrico (art. 9.g del Decreto Legislativo 1/2013)

Oracle ciego del ticket `W2-CL-14`. Todos los valores esperados de este fichero están calculados a
mano desde el texto legal fijado y la `catala-metadata` congelada; **no** proceden de leer ni de
ejecutar el módulo del Coder ni sus tests (`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el
módulo, o la spec congelada, no reproducen el BOE: se escala con el cierre JSON y aquí no se ajusta
ningún caso.

- **Texto fijado:** `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (norma
  `BOCL-h-2013-90254`, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 452-470 (art.
  9.g), 496 (art. 10.2.j) y 506 (art. 10.3.d).
- **Spec congelada:** `docs/wave2_backlog/castilla_y_leon.json`, huella
  `d8fe8786e3a9c7f1f42925f029cf443f9acbc2d425f01b82747bcf22eaa1865d`, un solo scope
  (`CastileAndLeonElectricVehicleDeduction`) con seis entradas, tres internas y la salida
  `electric_vehicle_deduction`.
- **Norma que lo resuelve:** ADR 003 §3.c.1, §3.d.1 y §4.1 (redondeo único y suelo `$0` en la
  deducción). El apartado de ADR que nombra esta comunidad es el §9 del ADR 006 (partos múltiples,
  art. 4.4) y no toca este artículo.

## 1. Texto fijado, copiado literalmente de `sources/`

### Art. 9.g) — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:452-470`

```text
g) Las cantidades destinadas por el contribuyente a la adquisición de un vehículo turismo nuevo que tenga la consideración de vehículo eléctrico puro o de vehículo eléctrico con autonomía extendida o de vehículo híbrido enchufable con autonomía en modo eléctrico de más de 40 kilómetros. El importe máximo de la deducción, que se prorrateará, en su caso, entre los adquirentes, será de 4.000 euros por vehículo y su aplicación está sujeta al cumplimiento de las siguientes condiciones:

– El valor de adquisición del vehículo, impuestos incluidos, no podrá superar los 40.000 euros.

– El vehículo adquirido no podrá estar afecto a actividades profesionales o empresariales, cualquiera que sea el titular de estas actividades.

– La deducción solamente será de aplicación en el periodo impositivo en el cual se matricule el vehículo cuya adquisición genera el derecho a aplicar la deducción.

– El vehículo adquirido deberá mantenerse en el patrimonio del contribuyente al menos durante cuatro años desde su adquisición.

En el supuesto de que el contribuyente tuviera derecho a la deducción a que se refiere la Disposición adicional quincuagésima octava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, la cuantía de la misma minorará el importe máximo de deducción de 4.000 euros establecido en el párrafo anterior.

> <small>Se modifica la letra g) por el art. 1.3 de la Ley 4/2024, de 9 de mayo. [Ref. BOE-A-2024-14546](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-14546)</small>

> <small>Se modifica la letra g) por el art. 1.3 de la Ley 1/2021, de 22 de febrero. [Ref. BOE-A-2021-4321](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-4321)</small>

> <small>Se modifica el título y se añade la letra g), con efectos desde el 1 de enero de 2019, por el art. 1.2 y 3 de la Ley 1/2019, de 14 de febrero. [Ref. BOE-A-2019-2864](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-2864)</small>

> <small>Se modifica el título y se añade la letra f) por el art. 1.3 y 4 de la Ley 11/2013, de 23 de diciembre. [Ref. BOE-A-2014-839](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-839).</small>
```

### Art. 10.2.j) — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:496`

```text
j) A efectos de la aplicación de la deducción establecida en la letra g) del artículo 9, la autonomía en modo eléctrico de los vehículos cuya adquisición genere el derecho a aplicar la deducción se determinará mediante la aplicación del procedimiento WLTP (Worldwide harmonized Light vehicles Test Procedure) o del procedimiento que le sustituya a efectos del Impuesto sobre Determinados Medios de Transporte.
```

### Art. 10.3.d) — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:506`

```text
d) Cuando en períodos impositivos posteriores al de su aplicación se pierda el derecho, en todo o en parte, a las deducciones practicadas en aplicación de lo dispuesto en los apartados uno, dos y tres del artículo 7 y en el artículo 8, o se incumplan los requisitos para la aplicación de la deducción regulada en la letra g) del artículo 9, el contribuyente estará obligado a sumar a la cuota líquida autonómica devengada en el ejercicio en que se hayan incumplido los requisitos las cantidades indebidamente deducidas, más los intereses de demora a que se refiere el artículo 26.6 de la Ley 58/2003, de 17 de diciembre, General Tributaria.
```

## 2. Cuentas a mano

La spec congelada fija una única salida y tres internas, y de ahí sale la única fórmula compatible
con el texto: la deducción es el 15 % de la cantidad destinada a la adquisición, con dos topes en
cascada —el de 4.000 euros por vehículo, ya minorado por la deducción estatal de la DA 58.ª LIRPF— y
el suelo `$0` de toda deducción en cuota (ADR 003 §4.1).

- `maximum_deduction = Money.max of $0.00, ($4,000.00 − state_electric_vehicle_deduction)`: el
  párrafo final del art. 9.g) manda que la deducción de la DA 58.ª «minore el importe máximo de
  deducción de 4.000 euros»; el suelo `$0` impide que una minoración mayor que el tope convierta el
  tope en un importe negativo, que no describe ningún supuesto legal.
- `coefficient = 15 %`: el tipo es una constante legal, no una entrada. El art. 9 abre con «Los
  contribuyentes podrán deducirse el 15 % de las siguientes cantidades» y el tipo del art. 9.g) es
  el mismo 15 %.
- `electric_vehicle_deduction = $0.00` si no se cumplen los cuatro requisitos del art. 9.g); si se
  cumplen, `Money.min of maximum_deduction, (15 % × vehicle_acquisition_amount)`. El 15 % se aplica
  en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1: al céntimo más
  próximo, mitad al alza).

Productos y topes, todos exactos salvo donde se indica:

| Cantidad destinada | 15 % exacto | `money` | Tope aplicable | Deducción |
| ---: | ---: | ---: | ---: | ---: |
| 0,01 | 0,0015 | 0,00 | 4.000,00 | **0,00** |
| 1.000,10 | 150,015 (mitad exacta) | 150,02 (al alza) | 4.000,00 | **150,02** |
| 10.000,00 | 1.500,00 | 1.500,00 | 2.500,00 | **1.500,00** |
| 20.000,00 | 3.000,00 | 3.000,00 | 4.000,00 | **3.000,00** |
| 26.666,60 | 3.999,99 | 3.999,99 | 4.000,00 | **3.999,99** |
| 26.666,66 | 3.999,999 | 4.000,00 | 4.000,00 | **4.000,00** |
| 26.666,67 | 4.000,0005 | 4.000,00 | 4.000,00 | **4.000,00** |
| 26.666,68 | 4.000,002 | 4.000,00 | 4.000,00 | **4.000,00** |
| 30.000,00 | 4.500,00 | 4.500,00 | 4.000,00 / 3.999,99 / 2.500,00 / 0,01 / 0,00 | **el tope** |
| 40.000,00 | 6.000,00 | 6.000,00 | 4.000,00 | **4.000,00** |
| −10.000,00 | −1.500,00 | −1.500,00 | 4.000,00 | **0,00** (suelo `$0`) |

El cruce exacto del tope con el 15 % está en 4.000 ÷ 0,15 = 26.666,666… euros, que **no se ve al
céntimo**: 26.666,66 da 3.999,999 (redondea a 4.000,00) y 26.666,67 da 4.000,0005. Por eso las tres
fronteras del tope se prueban en 26.666,66, 26.666,67 y 26.666,68 —las tres en 4.000,00— y la
frontera que sí discrimina es 26.666,60, la última cantidad cuyo 15 % queda por debajo: 3.999,99.

Minoraciones de la DA 58.ª sobre el tope de 4.000,00: 4.000,00 − 0,00 = 4.000,00; 4.000,00 − 0,01 =
3.999,99; 4.000,00 − 1.500,00 = 2.500,00; 4.000,00 − 3.999,99 = 0,01; 4.000,00 − 4.000,00 = 0,00;
4.000,00 − 4.000,01 = −0,01 → 0,00 por el suelo; 4.000,00 − 6.000,00 = −2.000,00 → 0,00.

## 3. Los umbrales del ticket y cómo se prueban

| Umbral del backlog | Artículo | Cómo entra en la spec congelada | Casos de este fichero |
| :--- | :--- | :--- | :--- |
| `$40,000.00` | art. 9.g), «no podrá superar los 40.000 euros» | entrada `vehicle_value_including_taxes` | $39,999.99, $40,000.00, $40,000.01 y $0.00 |
| `$4,000.00` | art. 9.g), «importe máximo … 4.000 euros por vehículo» | interna `maximum_deduction` | tope íntegro, tope minorado en 0,01, 1.500,00, 3.999,99, 4.000,00 y por encima |
| `15 %` | art. 9, «podrán deducirse el 15 %» | interna `coefficient` | exactitud al céntimo, mitad al alza, y cruce con el tope |
| `cuatro años` | art. 9.g), «al menos durante cuatro años» | booleano `vehicle_held_for_four_years` | `true` y `false` (el umbral en años no es observable: duda D-2 del cierre) |
| `40 kilómetros` | art. 9.g) y art. 10.2.j), WLTP | **no hay campo en la metadata congelada** | no se puede probar: duda D-1 del cierre |

El umbral de los 40.000 euros es una **cota superior cerrada**: «no podrá superar» deja dentro el
valor exactamente igual a 40.000,00 y fuera 40.000,01. El 4.000 es un tope por vehículo y la
minoración de la DA 58.ª se aplica **antes** del `Money.min` con el 15 %, de modo que el 15 % nunca
puede devolver más que el tope ya minorado.

Los cuatro requisitos del art. 9.g) **no forman una cadena de excepciones**: el precepto no hace
prevalecer ninguno sobre otro —«su aplicación está sujeta al cumplimiento de las siguientes
condiciones», todas— y por eso la metadata los agrupa en una interna `requirements_met`. El módulo no
tiene ningún `label` ni ningún `exception` que probar; lo que se prueba es que el incumplimiento de
cualquiera de los tres booleanos deja la deducción en `$0.00` y que el incumplimiento simultáneo de
los tres también. El cuarto requisito (valor de adquisición) es la frontera de los 40.000 euros ya
descrita.

## 4. Casos

### 4.1 Frontera del valor de adquisición, impuestos incluidos: 40.000,00

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Value_Lower_Zero:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Value_Lower_Zero:
  # Un valor de adquisición de 0,00 cumple «no podrá superar los 40.000 euros».
  # 15 % × 20.000,00 = 3.000,00 < 4.000,00.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $0.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Value_39999_99:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Value_39999_99:
  # 40.000,00 − 0,01: por debajo del límite. 15 % × 20.000,00 = 3.000,00.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $39,999.99
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Value_40000_00:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Value_40000_00:
  # «No podrá superar los 40.000 euros»: el valor igual al límite está dentro.
  # 15 % × 40.000,00 = 6.000,00 y el tope lo deja en 4.000,00.
  definition result.vehicle_acquisition_amount equals $40,000.00
  definition result.vehicle_value_including_taxes equals $40,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Value_40000_01:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Value_40000_01:
  # 40.000,01 supera el límite aunque el 15 % de la cantidad daría 3.000,00: sin requisito no hay deducción.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $40,000.01
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

### 4.2 El tipo del 15 %: exactitud al céntimo y suelo `$0`

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Rate_At_20000_00:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Rate_At_20000_00:
  # 20.000,00 × 0,15 = 3.000,00 exacto, por debajo del tope de 4.000,00.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $25,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Rate_Half_Cent:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Rate_Half_Cent:
  # 1.000,10 × 0,15 = 150,015, mitad exacta de céntimo: ADR 003 §3.d.1 redondea al alza (150,02).
  # Discrimina el redondeo del truncamiento, que daría 150,01.
  definition result.vehicle_acquisition_amount equals $1,000.10
  definition result.vehicle_value_including_taxes equals $1,200.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $150.02
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Rate_Lower_0_01:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Rate_Lower_0_01:
  # 0,01 × 0,15 = 0,0015, que no llega a medio céntimo: 0,00.
  definition result.vehicle_acquisition_amount equals $0.01
  definition result.vehicle_value_including_taxes equals $0.01
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Rate_Zero:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Rate_Zero:
  # Cantidad destinada 0,00: 15 % de 0,00 = 0,00 y suelo $0 de la deducción.
  definition result.vehicle_acquisition_amount equals $0.00
  definition result.vehicle_value_including_taxes equals $0.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

### 4.3 Tope de 4.000,00 euros por vehículo y su cruce con el 15 %

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Cap_Below_26666_60:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Cap_Below_26666_60:
  # 26.666,60 × 0,15 = 3.999,99: la última cantidad cuyo 15 % queda por debajo del tope.
  definition result.vehicle_acquisition_amount equals $26,666.60
  definition result.vehicle_value_including_taxes equals $26,666.60
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Cap_At_26666_66:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Cap_At_26666_66:
  # 26.666,66 × 0,15 = 3.999,999: redondea al céntimo y toca el tope por redondeo, no por el Money.min.
  definition result.vehicle_acquisition_amount equals $26,666.66
  definition result.vehicle_value_including_taxes equals $26,666.66
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Cap_At_26666_67:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Cap_At_26666_67:
  # 26.666,67 × 0,15 = 4.000,0005: el cruce exacto del tope (4.000 ÷ 0,15 = 26.666,666…) cae aquí.
  definition result.vehicle_acquisition_amount equals $26,666.67
  definition result.vehicle_value_including_taxes equals $26,666.67
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Cap_Above_26666_68:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Cap_Above_26666_68:
  # 26.666,68 × 0,15 = 4.000,002: el tope es un Money.min y no admite el exceso.
  definition result.vehicle_acquisition_amount equals $26,666.68
  definition result.vehicle_value_including_taxes equals $26,666.68
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Cap_At_30000_00:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Cap_At_30000_00:
  # 30.000,00 × 0,15 = 4.500,00, muy por encima del tope: 4.000,00.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

### 4.4 Minoración del tope por la deducción estatal de la DA 58.ª LIRPF

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_Zero:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_Zero:
  # Sin deducción estatal el tope es el íntegro: 4.000,00 − 0,00 = 4.000,00; el 15 % da 4.500,00.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_0_01:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_0_01:
  # 4.000,00 − 0,01 = 3.999,99: la menor minoración posible recorta el tope en un céntimo.
  # 15 % × 30.000,00 = 4.500,00, así que manda el tope minorado.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.01
  assertion result.electric_vehicle_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_1500_00:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_1500_00:
  # 4.000,00 − 1.500,00 = 2.500,00; 15 % × 20.000,00 = 3.000,00 > 2.500,00 → 2.500,00.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $20,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $1,500.00
  assertion result.electric_vehicle_deduction = $2,500.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_1500_00_Cap_Not_Binding:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_1500_00_Cap_Not_Binding:
  # El tope minorado (2.500,00) no muerde: 15 % × 10.000,00 = 1.500,00 se devuelve entero.
  # El 15 % no se calcula sobre el tope, sino sobre la cantidad destinada.
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $10,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $1,500.00
  assertion result.electric_vehicle_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_3999_99:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_3999_99:
  # 4.000,00 − 3.999,99 = 0,01: el tope minorado deja un céntimo de deducción autonómica.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $3,999.99
  assertion result.electric_vehicle_deduction = $0.01
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_4000_00:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_4000_00:
  # 4.000,00 − 4.000,00 = 0,00: la deducción estatal consume el tope autonómico entero.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $4,000.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_4000_01:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_4000_01:
  # 4.000,00 − 4.000,01 = −0,01: el suelo $0 de la deducción (ADR 003 §4.1) impide el tope negativo
  # sin inventar una condición que el texto no escribe.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $4,000.01
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_Above_Cap:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_State_Deduction_Above_Cap:
  # 4.000,00 − 6.000,00 = −2.000,00 → 0,00.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $6,000.00
  assertion result.electric_vehicle_deduction = $0.00
```

### 4.5 Los tres requisitos booleanos del art. 9.g): se acumulan, no se jerarquizan

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Requirement_Professional_Activity:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Requirement_Professional_Activity:
  # «El vehículo adquirido no podrá estar afecto a actividades profesionales o empresariales»:
  # todo lo demás se cumple y el 15 % daría 3.000,00.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $20,000.00
  definition result.vehicle_affected_to_professional_activity equals true
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Requirement_Registered_In_Period:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Requirement_Registered_In_Period:
  # «La deducción solamente será de aplicación en el periodo impositivo en el cual se matricule»:
  # matrícula en otro período → 0,00 aunque el vehículo cumpla todo lo demás.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $20,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals false
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Requirement_Held_Four_Years:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Requirement_Held_Four_Years:
  # «Deberá mantenerse en el patrimonio del contribuyente al menos durante cuatro años»:
  # incumplido el período de mantenimiento, la interna requirements_met es falsa → 0,00.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $20,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals false
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Requirements_All_Broken:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Requirements_All_Broken:
  # Los tres requisitos booleanos incumplidos a la vez: ninguno prevalece sobre otro y el resultado
  # es 0,00, no un Conflict (el precepto no jerarquiza condiciones).
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals $45,000.00
  definition result.vehicle_affected_to_professional_activity equals true
  definition result.vehicle_registered_in_tax_period equals false
  definition result.vehicle_held_for_four_years equals false
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

### 4.6 Clase de entrada declarada: `negative_money`

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Negative_Acquisition_Amount:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Negative_Acquisition_Amount:
  # −10.000,00 × 0,15 = −1.500,00; la deducción en cuota nunca es negativa (ADR 003 §4.1): 0,00.
  definition result.vehicle_acquisition_amount equals -$10,000.00
  definition result.vehicle_value_including_taxes equals $10,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Negative_Acquisition_Amount_Cent:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Negative_Acquisition_Amount_Cent:
  # −0,01 × 0,15 = −0,0015; el suelo $0 devuelve 0,00 y no un céntimo negativo.
  definition result.vehicle_acquisition_amount equals -$0.01
  definition result.vehicle_value_including_taxes equals $10,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Negative_Value_Including_Taxes:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Negative_Value_Including_Taxes:
  # «No podrá superar los 40.000 euros» es una cota superior, no una banda: un valor negativo la
  # cumple. La condición no puede convertirse en un requisito de signo que el texto no escribe.
  definition result.vehicle_acquisition_amount equals $20,000.00
  definition result.vehicle_value_including_taxes equals -$1.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Negative_State_Deduction:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Negative_State_Deduction:
  # Una deducción estatal negativa está fuera del dominio de la DA 58.ª. El caso elige una cantidad
  # en la que las dos lecturas del tope (4.000,00 − (−500,00) = 4.500,00 o el techo legal 4.000,00)
  # coinciden: 15 % × 10.000,00 = 1.500,00. La duda sobre el techo queda en el cierre (D-4).
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $10,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals -$500.00
  assertion result.electric_vehicle_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_ElectricVehicle_Negative_Amount_And_State:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction

scope Test_CastileAndLeon_ElectricVehicle_Negative_Amount_And_State:
  # Las dos entradas de dinero negativas: el producto es −1.500,00 y el suelo $0 lo deja en 0,00.
  definition result.vehicle_acquisition_amount equals -$10,000.00
  definition result.vehicle_value_including_taxes equals $10,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals -$500.00
  assertion result.electric_vehicle_deduction = $0.00
```

## 5. Cobertura declarada y lo que la spec congelada no permite probar

**Clases de entrada.** El ticket declara una sola clase, `negative_money`, con
`edge_classes_strict: true`. La evidencia son los importes negativos literales `-$10,000.00`,
`-$0.01`, `-$1.00` y `-$500.00` de §4.6. `zero_divisor`, `empty_and_singleton_list` y
`boundary_dates` **no aplican**: la metadata congelada no tiene ningún divisor (y `zero_divisor_fields`
está vacía), ninguna lista y ninguna fecha. El extremo inferior de cada importe se prueba con `$0.00`
y `$0.01` (§4.2 y §4.3).

**Fronteras.** `$40,000.00` en `u-0.01`, `u` y `u+0.01` (§4.1); `$4,000.00` como tope íntegro,
minorado y desbordado (§4.3 y §4.4); el cruce del 15 % con el tope en `26.666,60`, `26.666,66`,
`26.666,67` y `26.666,68` (§4.3); el 15 % exacto, en la mitad de céntimo y en el céntimo que no llega
(§4.2). `$0` en `$0.00` y `$0.01` (§4.2) y el suelo de la deducción en §4.4 y §4.6.

**No hay escala autonómica en este ticket**, así que ni el límite de tramo del ADR 003 §1.2 ni la
coherencia de la columna «Cuota íntegra» tienen nada que probar aquí; y **no hay `label` ni
`exception`**: el art. 9.g) no hace prevalecer ninguna condición sobre otra.

**Lo que no se puede probar y se escala en el cierre JSON:**

- **D-1 — falta la condición del tipo de vehículo.** El art. 9.g) solo da derecho a la deducción por
  «un vehículo turismo nuevo que tenga la consideración de vehículo eléctrico puro o de vehículo
  eléctrico con autonomía extendida o de vehículo híbrido enchufable con autonomía en modo eléctrico
  de más de 40 kilómetros», y el art. 10.2.j) remite esa autonomía al procedimiento WLTP. La metadata
  congelada no tiene ni la categoría del vehículo ni la autonomía, de modo que el umbral de los 40
  kilómetros —declarado en `boundary_thresholds`— no es observable y un vehículo de combustión con
  los otros cuatro requisitos obtendría la deducción.
- **D-2 — el umbral de los cuatro años no es observable.** `vehicle_held_for_four_years` es un
  booleano: no hay forma de probar el punto exacto del plazo (cuatro años frente a cuatro años menos
  un día) ni de distinguir un incumplimiento futuro —que el art. 10.3.d) repara sumando lo deducido
  más intereses— de un requisito que se exija en el momento de presentar la declaración.
- **D-3 — el prorrateo entre adquirentes no tiene entrada.** El precepto dice que el importe máximo
  «se prorrateará, en su caso, entre los adquirentes», y la metadata no tiene cotitulares.
- **D-4 — el techo legal de 4.000,00 con una minoración negativa.** El párrafo final del art. 9.g)
  fija el máximo en 4.000 euros y manda minorarlo; una deducción estatal negativa está fuera de
  dominio (ADR 003 §4.4) y el caso de §4.6 se elige para que no dependa de la lectura elegida.
