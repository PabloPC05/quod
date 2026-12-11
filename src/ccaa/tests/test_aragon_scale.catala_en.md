> Using Aragon_scale

# Tests de frontera — `Aragon_scale` (W2-AR-01: art. 110-1 del Decreto Legislativo 1/2005 y arts. 56, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar del art. 56.2 LIRPF (`AragonMinimumAllocation`), la
escala autonómica del art. 110-1 con la minoración del art. 74.1.2.º, la especialidad de las
anualidades por alimentos del art. 75 y el tipo medio del art. 74.2 (`AragonGeneralScale`), la escala
del ahorro del art. 76 (`AragonSavingsScale`) y la suma del art. 73 (`AragonGrossTax`).

Umbrales: los límites de tramo del texto fijado (art. 110-1: `$0`, `$13,072.50`, `$21,210.00`,
`$36,960.00`, `$52,500.00`, `$60,000.00`, `$80,000.00`, `$90,000.00` y `$130,000.00`; art. 76, número
1.º: `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`), más el incremento de `$1,980.00`
del art. 75. Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0`; en `u = $0`
no se evalúa `u - $0.01` porque la base liquidable no puede ser negativa (arts. 50.1 y 50.2 LIRPF).

En las tablas de los arts. 110-1 y 76, número 1.º, los importes esperados son la columna «Cuota
íntegra» del BOE en cada límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del céntimo
desaparece por el redondeo por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores
se calculan desde la tabla del BOE, tramo a tramo, no desde el código del módulo.

## 1. Art. 56.2 LIRPF — reparto del mínimo personal y familiar entre las dos bases

Mínimo de `$5,550.00` (art. 57.1 LIRPF, mínimo del contribuyente; en Aragón es el estatal, porque la
Comunidad no aprueba importes propios).

```catala
#[test]
declaration scope Test_AR_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_AR_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_AR_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_AR_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_AR_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_AR_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,550.00

#[test]
declaration scope Test_AR_Minimo_Sin_Base_General:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_AR_Minimo_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_AR_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_AR_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_AR_Minimo_Base_General_Negativa:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_AR_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_AR_Minimo_Base_Del_Ahorro_Negativa:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_AR_Minimo_Base_Del_Ahorro_Negativa:
  # La parte del mínimo que va al ahorro se acota por abajo en $0: una base del ahorro
  # negativa no puede convertir la minoración del art. 76 en una suma (ADR 003 §4.1).
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals -$500.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 2. Art. 110-1 y art. 74.1 LIRPF — escala autonómica de la base liquidable general

Sin mínimo que minorar (`personal_and_family_allowance` y `regional_minimum_in_general_base` valen
`$0`), la cuota es la columna «Cuota íntegra» del art. 110-1 en cada límite.

```catala
#[test]
declaration scope Test_AR_General_Base_0_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AR_General_Base_0_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Base_0_01:
  # 0,01 × 9,50 % = 0,00095, que redondea a cero: la escala es una función del importe
  # y por debajo del céntimo no aporta nada.
  definition result.general_taxable_base equals $0.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AR_General_13_072_49:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_13_072_49:
  definition result.general_taxable_base equals $13,072.49
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,241.89

#[test]
declaration scope Test_AR_General_13_072_50:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_13_072_50:
  definition result.general_taxable_base equals $13,072.50
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,241.89

#[test]
declaration scope Test_AR_General_13_072_51:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_13_072_51:
  definition result.general_taxable_base equals $13,072.51
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,241.89

#[test]
declaration scope Test_AR_General_21_209_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_21_209_99:
  definition result.general_taxable_base equals $21,209.99
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,218.39

#[test]
declaration scope Test_AR_General_21_210_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_21_210_00:
  definition result.general_taxable_base equals $21,210.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,218.39

#[test]
declaration scope Test_AR_General_21_210_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_21_210_01:
  definition result.general_taxable_base equals $21,210.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,218.39

#[test]
declaration scope Test_AR_General_36_959_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_36_959_99:
  definition result.general_taxable_base equals $36,959.99
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,580.89

#[test]
declaration scope Test_AR_General_36_960_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_36_960_00:
  definition result.general_taxable_base equals $36,960.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,580.89

#[test]
declaration scope Test_AR_General_36_960_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_36_960_01:
  definition result.general_taxable_base equals $36,960.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,580.89

#[test]
declaration scope Test_AR_General_52_499_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_52_499_99:
  definition result.general_taxable_base equals $52,499.99
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,455.79

#[test]
declaration scope Test_AR_General_52_500_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_52_500_00:
  definition result.general_taxable_base equals $52,500.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,455.79

#[test]
declaration scope Test_AR_General_52_500_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_52_500_01:
  definition result.general_taxable_base equals $52,500.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,455.79

#[test]
declaration scope Test_AR_General_59_999_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_59_999_99:
  definition result.general_taxable_base equals $59,999.99
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,993.29

#[test]
declaration scope Test_AR_General_60_000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_60_000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,993.29

#[test]
declaration scope Test_AR_General_60_000_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_60_000_01:
  definition result.general_taxable_base equals $60,000.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,993.29

#[test]
declaration scope Test_AR_General_79_999_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_79_999_99:
  definition result.general_taxable_base equals $79,999.99
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $13,593.29

#[test]
declaration scope Test_AR_General_80_000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_80_000_00:
  definition result.general_taxable_base equals $80,000.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $13,593.29

#[test]
declaration scope Test_AR_General_80_000_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_80_000_01:
  definition result.general_taxable_base equals $80,000.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $13,593.29

#[test]
declaration scope Test_AR_General_89_999_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_89_999_99:
  definition result.general_taxable_base equals $89,999.99
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,993.29

#[test]
declaration scope Test_AR_General_90_000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_90_000_00:
  definition result.general_taxable_base equals $90,000.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,993.29

#[test]
declaration scope Test_AR_General_90_000_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_90_000_01:
  definition result.general_taxable_base equals $90,000.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,993.29

#[test]
declaration scope Test_AR_General_129_999_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_129_999_99:
  definition result.general_taxable_base equals $129,999.99
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,993.29

#[test]
declaration scope Test_AR_General_130_000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_130_000_00:
  definition result.general_taxable_base equals $130,000.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,993.29

#[test]
declaration scope Test_AR_General_130_000_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_130_000_01:
  definition result.general_taxable_base equals $130,000.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,993.29
```

## 3. Art. 74.1.2.º LIRPF — minoración de la cuota de la parte de la base que corresponde al mínimo

El mínimo de `$5,550.00` cabe en la base general en todos estos casos, de modo que
`regional_minimum_in_general_base` es el que devuelve `AragonMinimumAllocation`.

```catala
#[test]
declaration scope Test_AR_General_Minimo_Base_30_000:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Minimo_Base_30_000:
  # 3.536,89 de la escala sobre 30.000,00 − 527,25 de la escala sobre 5.550,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,009.64

#[test]
declaration scope Test_AR_General_Minimo_Base_Igual_Al_Minimo:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Minimo_Base_Igual_Al_Minimo:
  # La escala se aplica dos veces al mismo importe: cuota cero, no una cuota negativa.
  definition result.general_taxable_base equals $5,550.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AR_General_Minimo_Base_21_209_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Minimo_Base_21_209_99:
  definition result.general_taxable_base equals $21,209.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,691.14

#[test]
declaration scope Test_AR_General_Minimo_Base_21_210_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Minimo_Base_21_210_00:
  definition result.general_taxable_base equals $21,210.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,691.14

#[test]
declaration scope Test_AR_General_Minimo_Base_21_210_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Minimo_Base_21_210_01:
  definition result.general_taxable_base equals $21,210.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,691.14

#[test]
declaration scope Test_AR_General_Minimo_Base_100_000:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Minimo_Base_100_000:
  definition result.general_taxable_base equals $100,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,966.04

#[test]
declaration scope Test_AR_General_Minimo_Base_130_000:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Minimo_Base_130_000:
  definition result.general_taxable_base equals $130,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,466.04

#[test]
declaration scope Test_AR_General_Minimo_Base_130_000_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_General_Minimo_Base_130_000_01:
  # Último tramo «en adelante»: 0,01 al 25,50 % redondea a cero sobre la cuota.
  definition result.general_taxable_base equals $130,000.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,466.04
```

## 4. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

El tipo se devuelve como fracción en `[0, 1]` con cuatro decimales (los dos del porcentaje) y
`Absent` cuando el cociente no existe (ADR 003 §3.e.2 y §3.e.4).

```catala
#[test]
declaration scope Test_AR_Tipo_Medio_Base_30_000:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Tipo_Medio_Base_30_000:
  # 3.009,64 ÷ 30.000,00 = 10,032133… % → 0,1003.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1003

#[test]
declaration scope Test_AR_Tipo_Medio_Base_21_210:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Tipo_Medio_Base_21_210:
  # 1.691,14 ÷ 21.210,00 = 7,9733… % → 0,0797.
  definition result.general_taxable_base equals $21,210.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0797

#[test]
declaration scope Test_AR_Tipo_Medio_Base_100_000:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Tipo_Medio_Base_100_000:
  # 17.966,04 ÷ 100.000,00 = 17,96604 % → 0,1797.
  definition result.general_taxable_base equals $100,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1797

#[test]
declaration scope Test_AR_Tipo_Medio_Base_130_000:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Tipo_Medio_Base_130_000:
  # 25.466,04 ÷ 130.000,00 = 19,58926… % → 0,1959.
  definition result.general_taxable_base equals $130,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1959

#[test]
declaration scope Test_AR_Tipo_Medio_Base_0_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Tipo_Medio_Base_0_00:
  # Clase zero_divisor: sin base liquidable general el cociente no existe y el texto no
  # fija ningún tipo medio (ADR 003 §3.e.4).
  definition result.general_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_AR_Tipo_Medio_Base_Negativa:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Tipo_Medio_Base_Negativa:
  # Art. 50.3 LIRPF: una base liquidable general negativa no tiene tipo medio.
  definition result.general_taxable_base equals -$1,000.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

```catala
#[test]
declaration scope Test_AR_Anualidades_Aplica:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Aplica:
  # Escala separada sobre 6.000,00 y sobre 24.000,00, minorada en la escala sobre
  # 5.550,00 + 1.980,00 = 7.530,00: 570,00 + 2.636,89 − 715,35.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,491.54

#[test]
declaration scope Test_AR_Anualidades_Hijos_Con_Minimo_Por_Descendientes:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Hijos_Con_Minimo_Por_Descendientes:
  # El art. 75 exige que los hijos no tengan derecho al mínimo por descendientes del
  # art. 58: con derecho, la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $3,009.64

#[test]
declaration scope Test_AR_Anualidades_Igual_A_La_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Igual_A_La_Base:
  # «cuando el importe de aquellas sea inferior a la base liquidable general»: en el
  # límite exacto (igual, no inferior) no aplica la especialidad.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,009.64

#[test]
declaration scope Test_AR_Anualidades_Superior_A_La_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Superior_A_La_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $30,000.01
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,009.64

#[test]
declaration scope Test_AR_Anualidades_0_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_0_00:
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,009.64

#[test]
declaration scope Test_AR_Anualidades_0_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_0_01:
  # El céntimo de anualidad ya activa la especialidad: 0,00 + 3.536,89 − 715,35, donde
  # la minoración se hace sobre 5.550,00 + 1.980,00 en vez de sobre 5.550,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.01
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,821.54

#[test]
declaration scope Test_AR_Anualidades_Casi_Toda_La_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Casi_Toda_La_Base:
  # 10.000,00 con 9.000,00 de anualidades y mínimo de la minoración 7.530,00: 855,00 +
  # 95,00 − 715,35.
  definition result.general_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $9,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $234.65

#[test]
declaration scope Test_AR_Anualidades_Incremento_1_979_99:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Incremento_1_979_99:
  # El mínimo de la minoración del art. 75 es el mínimo personal y familiar incrementado
  # en 1.980,00 euros: 11.092,49 + 1.980,00 = 13.072,49.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $11,092.49
  definition result.regional_minimum_in_general_base equals $11,092.49
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,965.00

#[test]
declaration scope Test_AR_Anualidades_Incremento_1_980_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Incremento_1_980_00:
  # 11.092,50 + 1.980,00 = 13.072,50, el límite del primer tramo del art. 110-1.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $11,092.50
  definition result.regional_minimum_in_general_base equals $11,092.50
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,965.00

#[test]
declaration scope Test_AR_Anualidades_Incremento_1_980_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Incremento_1_980_01:
  # 11.092,51 + 1.980,00 = 13.072,51: el céntimo de más no cambia la cuota, porque el
  # producto por el 9,50 % redondea al céntimo.
  definition result.general_taxable_base equals $30,000.00
  definition result.personal_and_family_allowance equals $11,092.51
  definition result.regional_minimum_in_general_base equals $11,092.51
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,965.00

#[test]
declaration scope Test_AR_Anualidades_Minimo_Recortado_A_La_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_AR_Anualidades_Minimo_Recortado_A_La_Base:
  # El mínimo incrementado (5.550,00 + 1.980,00 = 7.530,00) excede la base de 6.000,00
  # y se recorta a ella: 570,00 + 0,00 − 570,00.
  definition result.general_taxable_base equals $6,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 6. Art. 76 LIRPF — escala del ahorro

Sin mínimo que minorar (`regional_minimum_in_savings_base` vale `$0`), la cuota es la columna «Cuota
íntegra» del art. 76, número 1.º en cada límite.

```catala
#[test]
declaration scope Test_AR_Ahorro_Base_0_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_AR_Ahorro_Base_0_01:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_AR_Ahorro_5_999_99:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_5_999_99:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AR_Ahorro_6_000_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_6_000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AR_Ahorro_6_000_01:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_6_000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AR_Ahorro_49_999_99:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_49_999_99:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AR_Ahorro_50_000_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_50_000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AR_Ahorro_50_000_01:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_50_000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AR_Ahorro_199_999_99:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_199_999_99:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AR_Ahorro_200_000_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_200_000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AR_Ahorro_200_000_01:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_200_000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AR_Ahorro_299_999_99:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_299_999_99:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AR_Ahorro_300_000_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_300_000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AR_Ahorro_300_000_01:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_300_000_01:
  # Último tramo «En adelante»: 0,01 al 15 % redondea a cero.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AR_Ahorro_Con_Minimo:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_Con_Minimo:
  # Art. 76, número 2.º: 2.040,00 de la escala sobre 20.000,00 − 527,25 de la escala
  # sobre los 5.550,00 del mínimo.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $1,512.75

#[test]
declaration scope Test_AR_Ahorro_Base_Negativa:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_AR_Ahorro_Base_Negativa:
  # Clase negative_money: una base del ahorro negativa no aporta cuota.
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

```catala
#[test]
declaration scope Test_AR_Cuota_General_Y_Ahorro:
  output result scope Aragon_scale.AragonGrossTax

scope Test_AR_Cuota_General_Y_Ahorro:
  # 5.143,29 − 527,25 = 4.616,04 de la base general y 2.040,00 de la del ahorro (el
  # mínimo cabe entero en la general).
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,616.04
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $6,656.04

#[test]
declaration scope Test_AR_Cuota_Sin_Base_General:
  output result scope Aragon_scale.AragonGrossTax

scope Test_AR_Cuota_Sin_Base_General:
  # Párrafo tercero del art. 56.2: el mínimo íntegro va al ahorro.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75

#[test]
declaration scope Test_AR_Cuota_Sin_Base_Del_Ahorro:
  output result scope Aragon_scale.AragonGrossTax

scope Test_AR_Cuota_Sin_Base_Del_Ahorro:
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $422.75
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $422.75

#[test]
declaration scope Test_AR_Cuota_Minimo_Repartido_Entre_Las_Dos_Bases:
  output result scope Aragon_scale.AragonGrossTax

scope Test_AR_Cuota_Minimo_Repartido_Entre_Las_Dos_Bases:
  # Art. 56.2, párrafo segundo: 3.000,00 en la general y 2.550,00 en el ahorro.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $747.75
  assertion result.regional_gross_tax = $747.75

#[test]
declaration scope Test_AR_Cuota_Base_General_Negativa:
  output result scope Aragon_scale.AragonGrossTax

scope Test_AR_Cuota_Base_General_Negativa:
  # Clase negative_money: base general negativa (arts. 48.a y 50.3 LIRPF) sin cuota.
  definition result.general_taxable_base equals -$500.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_AR_Cuota_Base_Del_Ahorro_Negativa:
  output result scope Aragon_scale.AragonGrossTax

scope Test_AR_Cuota_Base_Del_Ahorro_Negativa:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,616.04
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $4,616.04

#[test]
declaration scope Test_AR_Cuota_Con_Anualidades:
  output result scope Aragon_scale.AragonGrossTax

scope Test_AR_Cuota_Con_Anualidades:
  # Art. 75 en la base general (2.491,54) y escala del ahorro sin mínimo (2.040,00).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,491.54
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,531.54

#[test]
declaration scope Test_AR_Cuota_0_00:
  output result scope Aragon_scale.AragonGrossTax

scope Test_AR_Cuota_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```
