> Using Extremadura_scale
> Using Fiscal_math

# Tests de frontera — `Extremadura_scale` (W2-EX-01: art. 1 del Decreto Legislativo 1/2018 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar del art. 56.2 LIRPF
(`ExtremaduraMinimumAllocation`), la escala autonómica del art. 1 con la minoración del art.
74.1.2.º, la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`ExtremaduraGeneralScale`), la escala del ahorro del art. 76 (`ExtremaduraSavingsScale`) y la suma
del art. 73 (`ExtremaduraGrossTax`).

Umbrales: los límites de tramo del texto fijado (art. 1: `$0`, `$12,450.00`, `$20,200.00`,
`$24,200.00`, `$35,200.00`, `$60,000.00`, `$80,200.00`, `$99,200.00` y `$120,200.00`; art. 76,
número 1.º: `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`). Cada umbral `u` se
prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0`; en `u = $0` no se evalúa `u - $0.01`
porque la base liquidable no puede ser negativa (arts. 50.1 y 50.2 LIRPF).

En la tabla del art. 1 los importes esperados se calculan desde la tabla, tramo a tramo, y no desde
el código del módulo. El primer límite vale `12.450,00 × 7,75 % = 964,875`, que el redondeo al céntimo
de `money` lleva a `$964.88`; en `$12,449.99` el producto es `964,874225`, que redondea a `$964.87`.
Desde el segundo límite la columna impresa (`1.720,50`, `2.360,50`, `4.285,50`, `9.493,50`,
`14.240,50`, `18.800,50`, `23.945,50`) es la suma **exacta** de los productos redondeada una sola vez,
mientras que `Fiscal_math.ProgressiveScale` redondea el producto de cada tramo: `964,88 + 755,63 =
1.720,51` y, tramo a tramo, `2.360,51`, `4.285,51`, `9.493,51`, `14.240,51`, `18.800,51` y
`23.945,51`. Los casos de esta tabla afirman el importe que produce ese redondeo por tramo, que es el
que ordena la `catala-metadata` congelada y el que documenta `src/core/fiscal_types.catala_en.md` §4;
la desviación de un céntimo frente a la columna impresa queda abierta como duda del ticket.

## 1. Art. 56.2 LIRPF — reparto del mínimo personal y familiar entre las dos bases

Mínimo de `$5,550.00`, el mínimo estatal del contribuyente (`Minimo_personal`, W1-11): Extremadura
no aprueba importes propios de mínimo autonómico.

```catala
#[test]
declaration scope Test_EX_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_EX_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_EX_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_EX_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_EX_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_EX_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,550.00

#[test]
declaration scope Test_EX_Minimo_Sin_Base_General:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_EX_Minimo_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_EX_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_EX_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_EX_Minimo_Base_General_Negativa:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_EX_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00
```

## 2. Art. 1 y art. 74.1 LIRPF — escala autonómica de la base liquidable general

Sin mínimo que minorar (`regional_personal_and_family_allowance` y `regional_minimum_in_general_base`
valen `$0`).

```catala
#[test]
declaration scope Test_EX_General_Base_0_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_EX_General_Base_0_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_0_01:
  # 0,01 × 7,75 % = 0,000775, que redondea a cero: la escala es escalonada al céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_EX_General_Base_12449_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_12449_99:
  # 12.449,99 × 7,75 % = 964,874225, que redondea a 964,87.
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $964.87

#[test]
declaration scope Test_EX_General_Base_12450_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_12450_00:
  # 12.450,00 × 7,75 % = 964,875, publicado como 964,88 en la columna «Cuota íntegra».
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $964.88

#[test]
declaration scope Test_EX_General_Base_12450_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_12450_01:
  # 964,88 + 0,01 × 9,75 % = 964,880975, que redondea a 964,88.
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $964.88

#[test]
declaration scope Test_EX_General_Base_20199_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_20199_99:
  # 964,88 + 7.749,99 × 9,75 % = 964,88 + 755,624025 = 1.720,504025: el producto del
  # segundo tramo redondea a 755,62 y la cuota a 1.720,50, que es lo que publica la
  # columna «Cuota íntegra» en el límite siguiente.
  definition result.general_taxable_base equals $20,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,720.50

#[test]
declaration scope Test_EX_General_Base_20200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_20200_00:
  # 964,875 + 7.750,00 × 9,75 % = 964,875 + 755,625 = 1.720,50 exactos, pero el
  # redondeo por tramo de `money` da 964,88 + 755,63 = 1.720,51.
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,720.51

#[test]
declaration scope Test_EX_General_Base_20200_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_20200_01:
  # 1.720,51 + 0,01 × 16,00 % = 1.720,5116, que redondea a 1.720,51.
  definition result.general_taxable_base equals $20,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,720.51

#[test]
declaration scope Test_EX_General_Base_24199_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_24199_99:
  # 1.720,51 + 3.999,99 × 16,00 % = 1.720,51 + 639,9984 = 2.360,5084, cuya suma con el
  # producto redondeado (640,00) da 2.360,51.
  definition result.general_taxable_base equals $24,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,360.51

#[test]
declaration scope Test_EX_General_Base_24200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_24200_00:
  # 1.720,51 + 4.000,00 × 16,00 % = 1.720,51 + 640,00 = 2.360,51.
  definition result.general_taxable_base equals $24,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,360.51

#[test]
declaration scope Test_EX_General_Base_24200_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_24200_01:
  # 2.360,51 + 0,01 × 17,50 % = 2.360,51175, que redondea a 2.360,51.
  definition result.general_taxable_base equals $24,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,360.51

#[test]
declaration scope Test_EX_General_Base_35199_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_35199_99:
  # 2.360,51 + 10.999,99 × 17,50 % = 2.360,51 + 1.924,99825, que redondea a 1.925,00:
  # la cuota es 4.285,51.
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,285.51

#[test]
declaration scope Test_EX_General_Base_35200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_35200_00:
  # 2.360,51 + 11.000,00 × 17,50 % = 2.360,51 + 1.925,00 = 4.285,51.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,285.51

#[test]
declaration scope Test_EX_General_Base_35200_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_35200_01:
  # 4.285,51 + 0,01 × 21,00 % = 4.285,5121, que redondea a 4.285,51.
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,285.51

#[test]
declaration scope Test_EX_General_Base_59999_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_59999_99:
  # 4.285,51 + 24.799,99 × 21,00 % = 4.285,51 + 5.207,9979, que redondea a 5.208,00:
  # la cuota es 9.493,51.
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,493.51

#[test]
declaration scope Test_EX_General_Base_60000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_60000_00:
  # 4.285,51 + 24.800,00 × 21,00 % = 4.285,51 + 5.208,00 = 9.493,51.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,493.51

#[test]
declaration scope Test_EX_General_Base_60000_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_60000_01:
  # 9.493,51 + 0,01 × 23,50 % = 9.493,51235, que redondea a 9.493,51.
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,493.51

#[test]
declaration scope Test_EX_General_Base_80199_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_80199_99:
  # 9.493,51 + 20.199,99 × 23,50 % = 9.493,51 + 4.746,99765, que redondea a 4.747,00:
  # la cuota es 14.240,51.
  definition result.general_taxable_base equals $80,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,240.51

#[test]
declaration scope Test_EX_General_Base_80200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_80200_00:
  # 9.493,51 + 20.200,00 × 23,50 % = 9.493,51 + 4.747,00 = 14.240,51.
  definition result.general_taxable_base equals $80,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,240.51

#[test]
declaration scope Test_EX_General_Base_80200_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_80200_01:
  # 14.240,51 + 0,01 × 24,00 % = 14.240,5124, que redondea a 14.240,51.
  definition result.general_taxable_base equals $80,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,240.51

#[test]
declaration scope Test_EX_General_Base_99199_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_99199_99:
  # 14.240,51 + 18.999,99 × 24,00 % = 14.240,51 + 4.559,9976, que redondea a 4.560,00:
  # la cuota es 18.800,51.
  definition result.general_taxable_base equals $99,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,800.51

#[test]
declaration scope Test_EX_General_Base_99200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_99200_00:
  # 14.240,51 + 19.000,00 × 24,00 % = 14.240,51 + 4.560,00 = 18.800,51.
  definition result.general_taxable_base equals $99,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,800.51

#[test]
declaration scope Test_EX_General_Base_99200_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_99200_01:
  # 18.800,51 + 0,01 × 24,50 % = 18.800,51245, que redondea a 18.800,51.
  definition result.general_taxable_base equals $99,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,800.51

#[test]
declaration scope Test_EX_General_Base_120199_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_120199_99:
  # 18.800,51 + 20.999,99 × 24,50 % = 18.800,51 + 5.144,99755, que redondea a 5.145,00:
  # la cuota es 23.945,51.
  definition result.general_taxable_base equals $120,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,945.51

#[test]
declaration scope Test_EX_General_Base_120200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_120200_00:
  # 18.800,51 + 21.000,00 × 24,50 % = 18.800,51 + 5.145,00 = 23.945,51.
  definition result.general_taxable_base equals $120,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,945.51

#[test]
declaration scope Test_EX_General_Base_120200_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_120200_01:
  # 23.945,51 + 0,01 × 25,00 % = 23.945,5125, que redondea a 23.945,51.
  definition result.general_taxable_base equals $120,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,945.51

#[test]
declaration scope Test_EX_General_Base_150000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_150000_00:
  # Último tramo «en adelante» a 25,00 %: 23.945,51 + 29.800,00 × 25,00 % = 31.395,51.
  definition result.general_taxable_base equals $150,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $31,395.51
```

## 3. Art. 74.1.2.º LIRPF — minoración por el mínimo

Mínimo de `$5,550.00` y base de `$30,000.00`: escala(30.000) = 2.360,51 + 5.800,00 × 17,50 % =
3.375,51 y escala(5.550) = 5.550,00 × 7,75 % = 430,125, que redondea a 430,13; la cuota es 2.945,38.

```catala
#[test]
declaration scope Test_EX_General_Minoracion_Del_Minimo:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Minoracion_Del_Minimo:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,945.38

#[test]
declaration scope Test_EX_General_Base_Negativa_Sin_Cuota:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_General_Base_Negativa_Sin_Cuota:
  # Una base liquidable general negativa (arts. 48.a y 50.3) no se grava: la escala
  # no aporta nada por debajo de $0.
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 4. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

El tipo se devuelve como fracción en `[0, 1]` con dos decimales de porcentaje (cuatro de fracción) y
`Absent` cuando no hay base liquidable general.

```catala
#[test]
declaration scope Test_EX_Tipo_Medio_Base_30000:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Tipo_Medio_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # 2.945,38 ÷ 30.000,00 = 9,817933… %, que son 0,0982 en fracción.
  assertion result.regional_general_average_tax_rate = Present content 0.0982

#[test]
declaration scope Test_EX_Tipo_Medio_Base_0:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Tipo_Medio_Base_0:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_EX_Tipo_Medio_Base_Negativa:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,550.00` y anualidades de `$10,000.00`: escala(10.000) =
775,00, escala(20.000) = 964,88 + 7.550,00 × 9,75 % = 1.701,01 y escala(5.550 + 1.980) = escala(7.530)
= 7.530,00 × 7,75 % = 583,575, que redondea a 583,58; la cuota es 775,00 + 1.701,01 − 583,58 =
1.892,43.

```catala
#[test]
declaration scope Test_EX_Anualidades_Aplica:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,892.43

#[test]
declaration scope Test_EX_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # «Sin derecho a la aplicación por estos últimos del mínimo por descendientes»: si
  # los hijos tienen ese derecho, no se aplica la especialidad del art. 75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,945.38

#[test]
declaration scope Test_EX_Anualidades_Iguales_A_La_Base:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Anualidades_Iguales_A_La_Base:
  # «Cuando el importe de aquellas sea inferior a la base liquidable general»: el
  # importe igual a la base no entra en el supuesto (ADR 003 §1.1).
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,945.38

#[test]
declaration scope Test_EX_Anualidades_Sin_Cuota_Negativa:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Anualidades_Sin_Cuota_Negativa:
  # «Sin que pueda resultar negativa como consecuencia de tal minoración»: con el
  # mínimo incrementado recortado a la base, la cuota queda en $0,00 (7,75 + 62,00 −
  # 69,75, donde escala(900) = 900,00 × 7,75 % = 69,75).
  definition result.general_taxable_base equals $900.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  definition result.regional_minimum_in_general_base equals $900.00
  definition result.food_annuities_to_children equals $100.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_EX_Anualidades_Minimo_Incrementado_1979_99:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Anualidades_Minimo_Incrementado_1979_99:
  # 1.979,99 + 1.980,00 = 3.959,99; escala = 306,899225, que redondea a 306,90; cuota =
  # 775,00 + 1.701,01 − 306,90.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,979.99
  definition result.regional_minimum_in_general_base equals $1,979.99
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,169.11

#[test]
declaration scope Test_EX_Anualidades_Minimo_Incrementado_1980_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Anualidades_Minimo_Incrementado_1980_00:
  # 3.960,00 × 7,75 % = 306,90; un céntimo de más en el mínimo no mueve la cuota.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.00
  definition result.regional_minimum_in_general_base equals $1,980.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,169.11

#[test]
declaration scope Test_EX_Anualidades_Minimo_Incrementado_1980_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_EX_Anualidades_Minimo_Incrementado_1980_01:
  # 3.960,01 × 7,75 % = 306,900775, que redondea a 306,90.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.01
  definition result.regional_minimum_in_general_base equals $1,980.01
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,169.11
```

## 6. Art. 76 LIRPF — escala del ahorro

Sin mínimo que minorar, la cuota es la columna «Cuota íntegra» del art. 76, número 1.º.

```catala
#[test]
declaration scope Test_EX_Ahorro_Base_0_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_EX_Ahorro_Base_0_01:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_EX_Ahorro_Base_5999_99:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_5999_99:
  # 5.999,99 × 9,5 % = 569,99905, que redondea a 570,00.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_EX_Ahorro_Base_6000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_6000_00:
  # 6.000,00 × 9,5 % = 570,00, cuota acumulada del primer límite.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_EX_Ahorro_Base_6000_01:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_6000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_EX_Ahorro_Base_49999_99:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_49999_99:
  # 570,00 + 43.999,99 × 10,5 % = 570,00 + 4.619,99895, que redondea a 5.190,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_EX_Ahorro_Base_50000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_50000_00:
  # 570,00 + 44.000,00 × 10,5 % = 5.190,00, cuota acumulada del segundo límite.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_EX_Ahorro_Base_50000_01:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_EX_Ahorro_Base_199999_99:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_199999_99:
  # 5.190,00 + 149.999,99 × 11,5 % = 5.190,00 + 17.249,99885, que redondea a 22.440,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_EX_Ahorro_Base_200000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_200000_00:
  # 5.190,00 + 150.000,00 × 11,5 % = 22.440,00, cuota acumulada del tercer límite.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_EX_Ahorro_Base_200000_01:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_200000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_EX_Ahorro_Base_299999_99:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_299999_99:
  # 22.440,00 + 99.999,99 × 13,5 % = 22.440,00 + 13.499,99865, que redondea a 35.940,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_EX_Ahorro_Base_300000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_300000_00:
  # 22.440,00 + 100.000,00 × 13,5 % = 35.940,00, cuota acumulada del cuarto límite.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_EX_Ahorro_Base_300000_01:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Base_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_EX_Ahorro_Minoracion_Del_Minimo:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Minoracion_Del_Minimo:
  # Art. 76, número 2.º: 2.040,00 − 475,00 = 1.565,00, con escala(5.000) = 475,00.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,000.00
  assertion result.regional_savings_gross_tax = $1,565.00
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

Suma de las dos cuotas con el reparto del mínimo del art. 56.2 hecho una sola vez.

```catala
#[test]
declaration scope Test_EX_Cuota_Integra_General_Y_Ahorro:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_EX_Cuota_Integra_General_Y_Ahorro:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,945.38
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,985.38

#[test]
declaration scope Test_EX_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_EX_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  # Art. 56.2, párrafo segundo: 5.550,00 − 3.000,00 = 2.550,00 pasan a la base del
  # ahorro. La escala general, aplicada dos veces a la misma base, da cuota cero y la
  # del ahorro resta escala(2.550) = 242,25 a escala(20.000) = 2.040,00.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,797.75
  assertion result.regional_gross_tax = $1,797.75

#[test]
declaration scope Test_EX_Cuota_Integra_Sin_Base_General:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_EX_Cuota_Integra_Sin_Base_General:
  # Art. 56.2, párrafo tercero: sin base liquidable general el mínimo pasa íntegro al
  # ahorro y la cuota es 2.040,00 − escala(5.550) = 2.040,00 − 527,25.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75

#[test]
declaration scope Test_EX_Cuota_Integra_Base_General_Negativa:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_EX_Cuota_Integra_Base_General_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75

#[test]
declaration scope Test_EX_Cuota_Integra_Con_Anualidades:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_EX_Cuota_Integra_Con_Anualidades:
  # La especialidad del art. 75 llega a la suma del art. 73: la cuota general es
  # 1.892,43 y la del ahorro 570,00 + 4.000,00 × 10,5 % = 990,00, luego 2.882,43.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,892.43
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $2,882.43

#[test]
declaration scope Test_EX_Cuota_Integra_Base_Ahorro_Negativa:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_EX_Cuota_Integra_Base_Ahorro_Negativa:
  # Con la base del ahorro negativa la cuota del art. 76 es cero —la escala no grava
  # por debajo de $0— y la cuota íntegra autonómica es solo la de la base general.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,945.38
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,945.38
```

## 8. Clases de entrada — `negative_money` y `zero_divisor` (ADR 003 §4.1)

El art. 56.2 reparte el mínimo entre las dos bases y el art. 76 resta la cuota de la escala sobre esa
parte. `regional_minimum_in_savings_base` se acota por arriba con la base del ahorro y por abajo con
`$0`: una base del ahorro negativa —dato fuera de dominio de los arts. 50.1 y 50.2 LIRPF— no puede
convertir la minoración del art. 76 en una suma, y un mínimo que supera la base del ahorro deja la
parte del mínimo en toda la base, con cuota cero. El divisor del tipo medio del art. 74.2 se prueba
en `$0`.

```catala
#[test]
declaration scope Test_EX_Minimo_Base_Ahorro_Negativa:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_EX_Minimo_Base_Ahorro_Negativa:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la parte del
  # mínimo no puede quedarse en un importe negativo. Sin el suelo, el mínimo se
  # repartiría con signo negativo y el art. 76 restaría una cuota negativa.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_EX_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_EX_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  # Con la base del ahorro negativa la cuota del art. 76 es cero y la cuota íntegra
  # autonómica es solo la de la base general (2.945,38 con el mínimo de 5.550 y
  # 30.000 de base, sección 7).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,945.38
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,945.38

#[test]
declaration scope Test_EX_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_EX_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  # Mínimo de 5.550 con base general 0 y base del ahorro 1.000: el resto (5.550)
  # supera la base del ahorro y la parte del mínimo es toda la base, no el resto.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $1,000.00

#[test]
declaration scope Test_EX_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_EX_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Art. 76, números 1.º y 2.º, con la parte del mínimo igual a toda la base del
  # ahorro: las dos aplicaciones de la escala dan el mismo importe (1.000,00 × 9,5 %
  # = 95,00) y la cuota es 0.
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_minimum_in_savings_base equals $1,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_EX_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_EX_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  # Mínimo de 5.550 que supera la base del ahorro (1.000) sin base general: la parte
  # del mínimo es toda la base del ahorro y la cuota íntegra autonómica queda en cero.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```
