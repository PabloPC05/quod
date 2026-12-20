> Using LaRioja_scale

# Tests de frontera — `LaRioja_scale` (W2-LR-01: art. 31 de la Ley 10/2017 y arts. 56.2 y 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`LaRiojaMinimumAllocation`), la escala autonómica del art. 31 de la Ley 10/2017 con la minoración del
art. 74.1.2.º, la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`LaRiojaGeneralScale`), la escala del ahorro del art. 76 (`LaRiojaSavingsScale`) y la suma del art. 73
(`LaRiojaGrossTax`).

Umbrales: los ocho límites de tramo del art. 31 (`$0`, `$12,450.00`, `$20,200.00`, `$35,200.00`,
`$40,000.00`, `$50,000.00`, `$60,000.00` y `$120,000.00`), los cinco del art. 76, número 1.º (`$0`,
`$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`) y el incremento de `$1,980.00` del art. 75,
que coinciden con los del backlog. Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la
base `$0` y `$0.01`; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no puede ser
negativa con una escala que empieza en cero (arts. 50.1 y 50.2 LIRPF).

En las tablas de los arts. 31 y 76, número 1.º, los importes esperados son la columna «Cuota íntegra»
del BOE en cada límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del céntimo
desaparece por el redondeo por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores se
calculan desde la tabla del BOE, tramo a tramo, no desde el código del módulo.

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo autonómico de `$6,000.00` a modo de ejemplo: el importe real del art. 31 bis de la Ley 10/2017
lo publica `LaRioja_minimum` (W2-LR-02) y este *scope* solo lo reparte.

```catala
#[test]
declaration scope Test_LR_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LR_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  assertion result.regional_minimum_in_general_base = $6,000.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_LR_Minimo_Base_General_Igual_Al_Minimo:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LR_Minimo_Base_General_Igual_Al_Minimo:
  # Base general igual al mínimo: el párrafo primero y el segundo dan el mismo
  # resultado y el mínimo no deja resto para el ahorro.
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  assertion result.regional_minimum_in_general_base = $6,000.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_LR_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LR_Minimo_Base_General_Menor_Que_El_Minimo:
  # El mínimo forma parte de la base general por el importe de esta (3.000,00) y de
  # la base del ahorro por el resto (3.000,00).
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $3,000.00

#[test]
declaration scope Test_LR_Minimo_Sin_Base_General:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LR_Minimo_Sin_Base_General:
  # Párrafo tercero del art. 56.2: sin base liquidable general, el mínimo pasa
  # íntegro a la base del ahorro.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,000.00

#[test]
declaration scope Test_LR_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LR_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  # El resto del mínimo (5.000,00) excede la base del ahorro (500,00): la parte del
  # mínimo en el ahorro es toda la base del ahorro.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_LR_Minimo_Base_General_Negativa:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LR_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,000.00
```
## 2. Art. 31 y art. 74.1.1.º LIRPF — escala general, límite a límite

Sin mínimo que minorar (`regional_minimum_in_general_base` en `$0.00`), la cuota es la de la escala
sobre toda la base y coincide con la columna «Cuota íntegra» del BOE en cada límite.

```catala
#[test]
declaration scope Test_LR_Escala_General_Tabla_Ocho_Tramos:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Tabla_Ocho_Tramos:
  # La tabla del art. 31 tiene ocho tramos: los siete «Resto base liquidable» y el
  # último «En adelante».
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion number of result.regional_general_scale = 8

#[test]
declaration scope Test_LR_Escala_General_Base_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Base_0_01:
  # 0,01 × 8 % = 0,0008: el tramo aporta $0.00 y la cuota queda en cero.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_LR_Escala_General_Limite_12450_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_12450_Menos_0_01:
  # La base se queda un céntimo por debajo de 12.450,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 996,00.
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $996.00

#[test]
declaration scope Test_LR_Escala_General_Limite_12450:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_12450:
  # 12.450,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 996,00, la de la columna «Cuota íntegra» del BOE.
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $996.00

#[test]
declaration scope Test_LR_Escala_General_Limite_12450_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_12450_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00080 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 996,00.
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $996.00

#[test]
declaration scope Test_LR_Escala_General_Limite_20200_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_20200_Menos_0_01:
  # La base se queda un céntimo por debajo de 20.200,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 1.817,50.
  definition result.general_taxable_base equals $20,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,817.50

#[test]
declaration scope Test_LR_Escala_General_Limite_20200:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_20200:
  # 20.200,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 1.817,50, la de la columna «Cuota íntegra» del BOE.
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,817.50

#[test]
declaration scope Test_LR_Escala_General_Limite_20200_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_20200_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00106 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 1.817,50.
  definition result.general_taxable_base equals $20,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,817.50

#[test]
declaration scope Test_LR_Escala_General_Limite_35200_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_35200_Menos_0_01:
  # La base se queda un céntimo por debajo de 35.200,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 3.857,50.
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,857.50

#[test]
declaration scope Test_LR_Escala_General_Limite_35200:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_35200:
  # 35.200,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 3.857,50, la de la columna «Cuota íntegra» del BOE.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,857.50

#[test]
declaration scope Test_LR_Escala_General_Limite_35200_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_35200_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00136 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 3.857,50.
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,857.50

#[test]
declaration scope Test_LR_Escala_General_Limite_40000_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_40000_Menos_0_01:
  # La base se queda un céntimo por debajo de 40.000,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 4.711,90.
  definition result.general_taxable_base equals $39,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,711.90

#[test]
declaration scope Test_LR_Escala_General_Limite_40000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_40000:
  # 40.000,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 4.711,90, la de la columna «Cuota íntegra» del BOE.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,711.90

#[test]
declaration scope Test_LR_Escala_General_Limite_40000_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_40000_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00178 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 4.711,90.
  definition result.general_taxable_base equals $40,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,711.90

#[test]
declaration scope Test_LR_Escala_General_Limite_50000_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_50000_Menos_0_01:
  # La base se queda un céntimo por debajo de 50.000,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 6.541,90.
  definition result.general_taxable_base equals $49,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,541.90

#[test]
declaration scope Test_LR_Escala_General_Limite_50000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_50000:
  # 50.000,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 6.541,90, la de la columna «Cuota íntegra» del BOE.
  definition result.general_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,541.90

#[test]
declaration scope Test_LR_Escala_General_Limite_50000_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_50000_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00183 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 6.541,90.
  definition result.general_taxable_base equals $50,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,541.90

#[test]
declaration scope Test_LR_Escala_General_Limite_60000_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_60000_Menos_0_01:
  # La base se queda un céntimo por debajo de 60.000,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 8.441,90.
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,441.90

#[test]
declaration scope Test_LR_Escala_General_Limite_60000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_60000:
  # 60.000,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 8.441,90, la de la columna «Cuota íntegra» del BOE.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,441.90

#[test]
declaration scope Test_LR_Escala_General_Limite_60000_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_60000_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00190 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 8.441,90.
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,441.90

#[test]
declaration scope Test_LR_Escala_General_Limite_120000_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_120000_Menos_0_01:
  # La base se queda un céntimo por debajo de 120.000,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 23.141,90.
  definition result.general_taxable_base equals $119,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,141.90

#[test]
declaration scope Test_LR_Escala_General_Limite_120000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_120000:
  # 120.000,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 23.141,90, la de la columna «Cuota íntegra» del BOE.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,141.90

#[test]
declaration scope Test_LR_Escala_General_Limite_120000_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Limite_120000_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00245 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 23.141,90.
  definition result.general_taxable_base equals $120,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,141.90

#[test]
declaration scope Test_LR_Escala_General_Base_45000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Base_45000:
  # Cuota del BOE en 40.000,00 (4.711,90) más 5.000,00 al 18,3 % (915,00).
  definition result.general_taxable_base equals $45,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $5,626.90

#[test]
declaration scope Test_LR_Escala_General_Base_150000_Ultimo_Tramo:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Base_150000_Ultimo_Tramo:
  # Por encima de 120.000,00 el tramo es «En adelante» al 27 %: 23.141,90 +
  # 30.000,00 × 27 % = 23.141,90 + 8.100,00.
  definition result.general_taxable_base equals $150,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $31,241.90

#[test]
declaration scope Test_LR_Escala_General_Base_300000_Ultimo_Tramo:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Base_300000_Ultimo_Tramo:
  # 23.141,90 + 180.000,00 × 27 % = 23.141,90 + 48.600,00.
  definition result.general_taxable_base equals $300,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $71,741.90

#[test]
declaration scope Test_LR_Escala_General_Con_Minimo_Base_30000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Con_Minimo_Base_30000:
  # Art. 74.1.1.º y 2.º: escala de 30.000,00 (3.150,30) menos escala del mínimo de
  # 5.550,00 (444,00). El mínimo se recibe ya repartido y el scope no lo recalcula.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,706.30

#[test]
declaration scope Test_LR_Escala_General_Minimo_Fuera_De_La_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Minimo_Fuera_De_La_Base:
  # La minoración del art. 74.1.2.º solo alcanza a «la parte de la base liquidable
  # general correspondiente al mínimo», que la entrada ya trae recortada a la base
  # (3.000,00): escala de 3.000,00 (240,00) menos escala de 3.000,00 (240,00).
  definition result.general_taxable_base equals $3,000.00
  definition result.regional_personal_and_family_allowance equals $9,000.00
  definition result.regional_minimum_in_general_base equals $3,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_LR_Escala_General_Base_Negativa:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Escala_General_Base_Negativa:
  # Una base liquidable general negativa (arts. 48.a y 50.3) no aporta cuota: ningún
  # tramo grava importe por debajo de su suelo de $0.
  definition result.general_taxable_base equals -$2,500.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```
## 3. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con anualidades del art. 7.k, hijos sin derecho al mínimo por descendientes del art. 58 y anualidades
inferiores a la base liquidable general, la escala se aplica por separado al importe de las anualidades
y al resto de la base, y la suma se minora en la escala del mínimo incrementado en 1.980 euros.

```catala
#[test]
declaration scope Test_LR_Anualidades_Art_75:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Anualidades_Art_75:
  # Base 30.000,00, mínimo 5.550,00, anualidades 5.000,00. Escala de las anualidades
  # (5.000,00 × 8 % = 400,00) más escala del resto (25.000,00: 996,00 + 821,50 +
  # 4.800,00 × 13,6 % = 652,80 = 2.470,30) = 2.870,30, menos escala del mínimo
  # incrementado (5.550,00 + 1.980,00 = 7.530,00 → 602,40).
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,267.90

#[test]
declaration scope Test_LR_Anualidades_No_Aplica_Por_Minimo_Por_Descendientes:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Anualidades_No_Aplica_Por_Minimo_Por_Descendientes:
  # Si los hijos tienen derecho al mínimo por descendientes del art. 58, la
  # especialidad no se aplica y la cuota es la del art. 74.1 sobre toda la base.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,706.30

#[test]
declaration scope Test_LR_Anualidades_Iguales_A_La_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Anualidades_Iguales_A_La_Base:
  # El art. 75 exige que las anualidades sean estrictamente inferiores a la base
  # liquidable general: con 10.000,00 iguales a la base, la especialidad no se
  # aplica y la cuota es la escala de toda la base.
  definition result.general_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $800.00

#[test]
declaration scope Test_LR_Anualidades_Minimo_Incrementado_Excede_La_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Anualidades_Minimo_Incrementado_Excede_La_Base:
  # Base 3.000,00, anualidades 1.000,00, mínimo 2.500,00: el mínimo incrementado
  # (4.480,00) excede la base y se recorta a ella, de modo que la cuota es cero y no
  # negativa.
  definition result.general_taxable_base equals $3,000.00
  definition result.regional_personal_and_family_allowance equals $2,500.00
  definition result.regional_minimum_in_general_base equals $2,500.00
  definition result.food_annuities_to_children equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_LR_Anualidades_Minoracion_No_Negativa:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Anualidades_Minoracion_No_Negativa:
  # Base 20.000,00, mínimo 18.000,00, anualidades 10.000,00: las dos aplicaciones de
  # la escala suman 1.600,00 (800,00 + 800,00) y la escala del mínimo incrementado
  # (19.980,00) da 1.794,18, así que la cláusula «sin que pueda resultar negativa»
  # del art. 75 cierra la cuota en cero.
  definition result.general_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $18,000.00
  definition result.regional_minimum_in_general_base equals $18,000.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```
## 4. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

El tipo se devuelve como fracción en `[0, 1]` con cuatro decimales (dos del porcentaje) y como `Absent`
cuando no hay base liquidable general, que es el divisor del precepto.

```catala
#[test]
declaration scope Test_LR_Tipo_Medio_Base_30000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Tipo_Medio_Base_30000:
  # 2.706,30 ÷ 30.000,00 = 0,09021, que son 0,0902 en fracción.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0902

#[test]
declaration scope Test_LR_Tipo_Medio_Base_100000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Tipo_Medio_Base_100000:
  # 17.797,90 ÷ 100.000,00 = 0,177979, que redondea a 0,1780.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1780

#[test]
declaration scope Test_LR_Tipo_Medio_Base_12000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Tipo_Medio_Base_12000:
  # 516,00 ÷ 12.000,00 = 0,043 exacto: el cuarto decimal es cero y se conserva.
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0430

#[test]
declaration scope Test_LR_Tipo_Medio_Base_0:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Tipo_Medio_Base_0:
  # Cociente con denominador cero: la ley no define ningún tipo medio.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_LR_Tipo_Medio_Base_Negativa:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Tipo_Medio_Base_Negativa:
  # Base liquidable general negativa: tampoco hay cociente que expresar.
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_LR_Tipo_Medio_Con_Anualidades_Art_75:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Tipo_Medio_Con_Anualidades_Art_75:
  # 2.267,90 ÷ 30.000,00 = 0,075597: el divisor es la base liquidable general
  # completa, que es la del art. 74.2, también bajo la especialidad del art. 75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0756
```
## 5. Art. 76, número 1.º LIRPF — escala del ahorro, límite a límite

Sin mínimo en la base del ahorro, la cuota coincide con la columna «Cuota íntegra» del BOE en cada
límite.

```catala
#[test]
declaration scope Test_LR_Escala_Ahorro_Tabla_Cinco_Tramos:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Tabla_Cinco_Tramos:
  # La tabla del art. 76, número 1.º, tiene cinco tramos: los cuatro «Resto base
  # liquidable del ahorro» y el último «En adelante».
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion number of result.regional_savings_scale = 5

#[test]
declaration scope Test_LR_Escala_Ahorro_Base_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Base_0_01:
  # 0,01 × 9,5 % = 0,00095: el tramo aporta $0.00.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_6000_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_6000_Menos_0_01:
  # La base se queda un céntimo por debajo de 6.000,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 570,00.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_6000:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_6000:
  # 6.000,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 570,00.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_6000_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_6000_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00095 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 570,00.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_50000_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_50000_Menos_0_01:
  # La base se queda un céntimo por debajo de 50.000,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 5.190,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_50000:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_50000:
  # 50.000,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 5.190,00.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_50000_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_50000_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00105 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 5.190,00.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_200000_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_200000_Menos_0_01:
  # La base se queda un céntimo por debajo de 200.000,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 22.440,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_200000:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_200000:
  # 200.000,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 22.440,00.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_200000_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_200000_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00115 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 22.440,00.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_300000_Menos_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_300000_Menos_0_01:
  # La base se queda un céntimo por debajo de 300.000,00; la cuota es la de la
  # columna «Cuota íntegra» del BOE en ese límite, 35.940,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_300000:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_300000:
  # 300.000,00 es el límite del tramo y pertenece al tramo inferior: la cuota es
  # 35.940,00.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Limite_300000_Mas_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Limite_300000_Mas_0_01:
  # Un céntimo por encima del límite: el tramo superior aporta 0,00135 de
  # euro, que redondea a $0.00, así que la cuota no se mueve de 35.940,00.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Base_350000_Ultimo_Tramo:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Base_350000_Ultimo_Tramo:
  # Por encima de 300.000,00 el tramo es «En adelante» al 15 %: 35.940,00 +
  # 50.000,00 × 15 % = 35.940,00 + 7.500,00.
  definition result.savings_taxable_base equals $350,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $43,440.00

#[test]
declaration scope Test_LR_Escala_Ahorro_Con_Minimo_Base_20000:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Con_Minimo_Base_20000:
  # Art. 76, números 1.º y 2.º: escala de 20.000,00 (570,00 + 14.000,00 × 10,5 % =
  # 1.470,00) menos escala de la parte del mínimo en el ahorro (1.500,00 × 9,5 % =
  # 142,50).
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $1,500.00
  assertion result.regional_savings_gross_tax = $1,897.50

#[test]
declaration scope Test_LR_Escala_Ahorro_Minimo_Igual_A_La_Base:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Escala_Ahorro_Minimo_Igual_A_La_Base:
  # Si la parte del mínimo en el ahorro es toda la base (6.000,00), las dos
  # aplicaciones coinciden y la cuota es cero.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00
```
## 6. Art. 73 LIRPF — cuota íntegra autonómica

```catala
#[test]
declaration scope Test_LR_Cuota_Integra_Suma:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LR_Cuota_Integra_Suma:
  # Art. 73: 2.706,30 de la base general más 1.897,50 de la base del ahorro. El
  # *scope* publica también cada sumando, que es lo que necesita el art. 80.2.
  definition result.general_base_regional_gross_tax equals $2,706.30
  definition result.savings_base_regional_gross_tax equals $1,897.50
  assertion result.regional_general_gross_tax = $2,706.30
  assertion result.regional_savings_gross_tax = $1,897.50
  assertion result.regional_gross_tax = $4,603.80

#[test]
declaration scope Test_LR_Cuota_Integra_Solo_Base_General:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LR_Cuota_Integra_Solo_Base_General:
  # Sin base liquidable del ahorro, la cuota íntegra autonómica es la de la base
  # general.
  definition result.general_base_regional_gross_tax equals $5,626.90
  definition result.savings_base_regional_gross_tax equals $0.00
  assertion result.regional_gross_tax = $5,626.90

#[test]
declaration scope Test_LR_Cuota_Integra_Cero:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LR_Cuota_Integra_Cero:
  # Las dos cuotas en cero: la suma de dos importes nulos es nula y no hay suelo que
  # aplicar.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  assertion result.regional_gross_tax = $0.00
```

## Contrato del llamador — fuera de dominio el signo se conserva

El art. 74.1.2.º resta dos aplicaciones de la misma escala y la ley no le añade la cláusula de no
negatividad que sí lleva el art. 75: la cuota no puede ser negativa porque la parte del mínimo nunca
supera la base a la que se aplica. `regional_minimum_in_general_base` y
`regional_minimum_in_savings_base` no son datos libres del contribuyente: las publica
`LaRiojaMinimumAllocation` acotadas a `Money.max of $0, base` y a la base misma (art. 56.2 LIRPF). Un
mínimo mayor que la base es un error de quien llama (ADR 003 §4.4), no un supuesto regulado: el
*scope* no lo corrige ni inventa un recorte, y publica el signo para que se vea. Los dos casos
siguientes fijan ese contrato; si alguien añade un `Money.max of $0` arbitrario en la rama general
—donde el texto no lo manda— fallan, y el cambio hay que justificarlo con el BOE.

```catala
#[test]
declaration scope Test_LR_Contrato_Minimo_Por_Encima_De_La_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LR_Contrato_Minimo_Por_Encima_De_La_Base:
  # Entrada fuera de contrato: base 0,00 y parte del mínimo 0,99, que ningún llamador puede
  # producir. escala(0,99) = 0,99 × 8 % = 0,0792 → 0,08, y la cuota es 0,00 − 0,08 = −0,08.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.99
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = -$0.08

#[test]
declaration scope Test_LR_Contrato_Minimo_De_Ahorro_Por_Encima_De_La_Base:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LR_Contrato_Minimo_De_Ahorro_Por_Encima_De_La_Base:
  # El mismo contrato en la escala del ahorro: escala(0,06) = 0,06 × 9,5 % = 0,0057 → 0,01, y la
  # cuota es 0,00 − 0,01 = −0,01.
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.06
  assertion result.regional_savings_gross_tax = -$0.01
```
