> Using Andalucia_scale
> Using Fiscal_math

# Tests de frontera — `Andalucia_scale` (W2-AN-01: art. 23 de la Ley 5/2021 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`AndaluciaMinimumAllocation`), la escala autonómica del art. 23 con la minoración del art. 74.1.2.º,
la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`AndaluciaGeneralScale`), la escala del ahorro del art. 76 (`AndaluciaSavingsScale`) y la suma del
art. 73 (`AndaluciaGrossTax`).

Umbrales: los límites de tramo del texto fijado (art. 23: `$0`, `$13,000.00`, `$21,100.00`,
`$35,200.00` y `$60,000.00`; art. 76, número 1.º: `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y
`$300,000.00`) y el incremento de `$1,980.00` del art. 75, que coinciden con los del backlog. Cada
umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0`; en `u = $0` no se evalúa
`u - $0.01` porque la base liquidable no puede ser negativa (arts. 50.1 y 50.2 LIRPF).

En las tablas de los arts. 23 y 76, número 1.º, los importes esperados son la columna «Cuota íntegra»
del BOE en cada límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del céntimo
desaparece por el redondeo por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores
se calculan desde la tabla del BOE, tramo a tramo, no desde el código del módulo.

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo autonómico de `$5,790.00` (art. 23 bis.1.a) de la Ley 5/2021, mínimo general del contribuyente).

```catala
#[test]
declaration scope Test_AN_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Andalucia_scale.AndaluciaMinimumAllocation

scope Test_AN_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $5,790.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_AN_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Andalucia_scale.AndaluciaMinimumAllocation

scope Test_AN_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $5,790.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $5,790.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_AN_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Andalucia_scale.AndaluciaMinimumAllocation

scope Test_AN_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,790.00

#[test]
declaration scope Test_AN_Minimo_Sin_Base_General:
  output result scope Andalucia_scale.AndaluciaMinimumAllocation

scope Test_AN_Minimo_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,790.00

#[test]
declaration scope Test_AN_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Andalucia_scale.AndaluciaMinimumAllocation

scope Test_AN_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_AN_Minimo_Base_General_Negativa:
  output result scope Andalucia_scale.AndaluciaMinimumAllocation

scope Test_AN_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,790.00
```

## 2. Art. 23 y art. 74.1 LIRPF — escala autonómica de la base liquidable general

Sin mínimo que minorar (`regional_personal_and_family_allowance` y `regional_minimum_in_general_base`
valen `$0`), la cuota es la columna «Cuota íntegra» del art. 23 en cada límite.

```catala
#[test]
declaration scope Test_AN_General_Base_0_00:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_General_Base_0_01:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_0_01:
  # 0,01 × 9,50 % = 0,00095, que redondea a cero: la escala es una función
  # escalonada del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_General_Base_12999_99:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_12999_99:
  definition result.general_taxable_base equals $12,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,235.00

#[test]
declaration scope Test_AN_General_Base_13000_00:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_13000_00:
  # 13.000,00 × 9,50 % = 1.235,00, cuota acumulada del primer límite.
  definition result.general_taxable_base equals $13,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,235.00

#[test]
declaration scope Test_AN_General_Base_13000_01:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_13000_01:
  definition result.general_taxable_base equals $13,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,235.00

#[test]
declaration scope Test_AN_General_Base_21099_99:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_21099_99:
  definition result.general_taxable_base equals $21,099.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,207.00

#[test]
declaration scope Test_AN_General_Base_21100_00:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_21100_00:
  # 1.235,00 + 8.100,00 × 12,00 % = 2.207,00, cuota acumulada del segundo límite.
  definition result.general_taxable_base equals $21,100.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,207.00

#[test]
declaration scope Test_AN_General_Base_21100_01:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_21100_01:
  definition result.general_taxable_base equals $21,100.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,207.00

#[test]
declaration scope Test_AN_General_Base_35199_99:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_35199_99:
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,322.00

#[test]
declaration scope Test_AN_General_Base_35200_00:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_35200_00:
  # 2.207,00 + 14.100,00 × 15,00 % = 4.322,00, cuota acumulada del tercer límite.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,322.00

#[test]
declaration scope Test_AN_General_Base_35200_01:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_35200_01:
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,322.00

#[test]
declaration scope Test_AN_General_Base_59999_99:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_59999_99:
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,910.00

#[test]
declaration scope Test_AN_General_Base_60000_00:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_60000_00:
  # 4.322,00 + 24.800,00 × 18,50 % = 8.910,00, cuota acumulada del cuarto límite.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,910.00

#[test]
declaration scope Test_AN_General_Base_60000_01:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_60000_01:
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,910.00

#[test]
declaration scope Test_AN_General_Base_100000_00:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_100000_00:
  # Último tramo «En adelante»: 8.910,00 + 40.000,00 × 22,50 % = 17.910,00.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,910.00
```

## 3. Art. 74.1.2.º LIRPF — minoración por el mínimo autonómico

Mínimo autonómico de `$5,790.00` y base de `$30,000.00`: escala(30.000) = 2.207,00 + 8.900,00 × 15,00 %
= 3.542,00 y escala(5.790) = 550,05, luego la cuota es 2.991,95.

```catala
#[test]
declaration scope Test_AN_General_Minoracion_Del_Minimo:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Minoracion_Del_Minimo:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,991.95

#[test]
declaration scope Test_AN_General_Base_Negativa_Sin_Cuota:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_General_Base_Negativa_Sin_Cuota:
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
declaration scope Test_AN_Tipo_Medio_Base_30000:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Tipo_Medio_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # 2.991,95 ÷ 30.000,00 = 9,9731… %, que son 0,0997 en fracción.
  assertion result.regional_general_average_tax_rate = Present content 0.0997

#[test]
declaration scope Test_AN_Tipo_Medio_Base_0:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Tipo_Medio_Base_0:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_AN_Tipo_Medio_Base_Negativa:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,790.00` y anualidades de `$10,000.00`: escala(10.000) = 950,00,
escala(20.000) = 1.235,00 + 7.000,00 × 12,00 % = 2.075,00 y escala(5.790 + 1.980) = escala(7.770) =
738,15, luego la cuota es 950,00 + 2.075,00 − 738,15 = 2.286,85.

```catala
#[test]
declaration scope Test_AN_Anualidades_Aplica:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,286.85

#[test]
declaration scope Test_AN_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # «Sin derecho a la aplicación por estos últimos del mínimo por descendientes»:
  # si los hijos tienen ese derecho, no se aplica la especialidad del art. 75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,991.95

#[test]
declaration scope Test_AN_Anualidades_Iguales_A_La_Base:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Anualidades_Iguales_A_La_Base:
  # «Cuando el importe de aquellas sea inferior a la base liquidable general»: el
  # importe igual a la base no entra en el supuesto (ADR 003 §1.1).
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,991.95

#[test]
declaration scope Test_AN_Anualidades_Sin_Cuota_Negativa:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Anualidades_Sin_Cuota_Negativa:
  # «Sin que pueda resultar negativa como consecuencia de tal minoración»: con el
  # mínimo incrementado recortado a la base, la cuota queda en $0,00 (9,50 + 76,00 −
  # 85,50, donde escala(900) = 900,00 × 9,50 % = 85,50).
  definition result.general_taxable_base equals $900.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  definition result.regional_minimum_in_general_base equals $900.00
  definition result.food_annuities_to_children equals $100.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Anualidades_Minimo_Incrementado_1979_99:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Anualidades_Minimo_Incrementado_1979_99:
  # 1.979,99 + 1.980,00 = 3.959,99; escala = 376,20; cuota = 950,00 + 2.075,00 − 376,20.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,979.99
  definition result.regional_minimum_in_general_base equals $1,979.99
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,648.80

#[test]
declaration scope Test_AN_Anualidades_Minimo_Incrementado_1980_00:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Anualidades_Minimo_Incrementado_1980_00:
  # 3.960,00 × 9,50 % = 376,20; un céntimo en el mínimo no mueve la cuota.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.00
  definition result.regional_minimum_in_general_base equals $1,980.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,648.80

#[test]
declaration scope Test_AN_Anualidades_Minimo_Incrementado_1980_01:
  output result scope Andalucia_scale.AndaluciaGeneralScale

scope Test_AN_Anualidades_Minimo_Incrementado_1980_01:
  # 3.960,01 × 9,50 % = 376,20095, que redondea a 376,20.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.01
  definition result.regional_minimum_in_general_base equals $1,980.01
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,648.80
```

## 6. Art. 76 LIRPF — escala del ahorro

Sin mínimo que minorar, la cuota es la columna «Cuota íntegra» del art. 76, número 1.º, en cada límite.

```catala
#[test]
declaration scope Test_AN_Ahorro_Base_0_00:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_AN_Ahorro_Base_0_01:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_AN_Ahorro_Base_5999_99:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_5999_99:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AN_Ahorro_Base_6000_00:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_6000_00:
  # 6.000,00 × 9,5 % = 570,00, cuota acumulada del primer límite.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AN_Ahorro_Base_6000_01:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_6000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AN_Ahorro_Base_49999_99:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_49999_99:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AN_Ahorro_Base_50000_00:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_50000_00:
  # 570,00 + 44.000,00 × 10,5 % = 5.190,00, cuota acumulada del segundo límite.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AN_Ahorro_Base_50000_01:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AN_Ahorro_Base_199999_99:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_199999_99:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AN_Ahorro_Base_200000_00:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_200000_00:
  # 5.190,00 + 150.000,00 × 11,5 % = 22.440,00, cuota acumulada del tercer límite.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AN_Ahorro_Base_200000_01:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_200000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AN_Ahorro_Base_299999_99:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_299999_99:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AN_Ahorro_Base_300000_00:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_300000_00:
  # 22.440,00 + 100.000,00 × 13,5 % = 35.940,00, cuota acumulada del cuarto límite.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AN_Ahorro_Base_300000_01:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Base_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AN_Ahorro_Minoracion_Del_Minimo:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Minoracion_Del_Minimo:
  # Art. 76, número 2.º: 2.040,00 − 475,00 = 1.565,00, con escala(5.000) = 475,00.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,000.00
  assertion result.regional_savings_gross_tax = $1,565.00
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

Suma de las dos cuotas con el reparto del mínimo del art. 56.2 hecho una sola vez.

```catala
#[test]
declaration scope Test_AN_Cuota_Integra_General_Y_Ahorro:
  output result scope Andalucia_scale.AndaluciaGrossTax

scope Test_AN_Cuota_Integra_General_Y_Ahorro:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,991.95
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $5,031.95

#[test]
declaration scope Test_AN_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  output result scope Andalucia_scale.AndaluciaGrossTax

scope Test_AN_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  # Art. 56.2, párrafo segundo: 5.790,00 − 3.000,00 = 2.790,00 pasan a la base del
  # ahorro. La escala general, aplicada dos veces a la misma base, da cuota cero y la
  # del ahorro resta escala(2.790) = 265,05 a escala(20.000) = 2.040,00.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,774.95
  assertion result.regional_gross_tax = $1,774.95

#[test]
declaration scope Test_AN_Cuota_Integra_Sin_Base_General:
  output result scope Andalucia_scale.AndaluciaGrossTax

scope Test_AN_Cuota_Integra_Sin_Base_General:
  # Art. 56.2, párrafo tercero: sin base liquidable general el mínimo pasa íntegro al
  # ahorro y la cuota es 2.040,00 − escala(5.790) = 2.040,00 − 550,05.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,489.95
  assertion result.regional_gross_tax = $1,489.95

#[test]
declaration scope Test_AN_Cuota_Integra_Base_General_Negativa:
  output result scope Andalucia_scale.AndaluciaGrossTax

scope Test_AN_Cuota_Integra_Base_General_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,489.95
  assertion result.regional_gross_tax = $1,489.95

#[test]
declaration scope Test_AN_Cuota_Integra_Con_Anualidades:
  output result scope Andalucia_scale.AndaluciaGrossTax

scope Test_AN_Cuota_Integra_Con_Anualidades:
  # La especialidad del art. 75 llega a la suma del art. 73: la cuota general es
  # 2.286,85 y la del ahorro 570,00 + 4.000,00 × 10,5 % = 990,00, luego 3.276,85.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,286.85
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,276.85
```

## 8. Clases de entrada — `negative_money` y `zero_divisor` (ADR 003 §4.1)

El art. 56.2 reparte el mínimo entre las dos bases y el art. 76 resta la cuota de la escala sobre esa
parte. `regional_minimum_in_savings_base` se acota por arriba con la base del ahorro y por abajo con
`$0`: una base del ahorro negativa —dato fuera de dominio de los arts. 50.1 y 50.2 LIRPF— no puede
convertir la minoración del art. 76 en una suma, y un mínimo que supera la base del ahorro deja la parte
del mínimo en toda la base, con cuota cero. El divisor del tipo medio del art. 74.2 se prueba en `$0`.

```catala
#[test]
declaration scope Test_AN_Minimo_Base_Ahorro_Negativa:
  output result scope Andalucia_scale.AndaluciaMinimumAllocation

scope Test_AN_Minimo_Base_Ahorro_Negativa:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la parte del
  # mínimo no puede quedarse en un importe negativo. Sin el suelo, el mínimo se
  # repartiría con signo negativo y el art. 76 restaría una cuota negativa.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_AN_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  output result scope Andalucia_scale.AndaluciaGrossTax

scope Test_AN_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  # Con la base del ahorro negativa la cuota del art. 76 es cero —la escala no grava
  # por debajo de $0— y la cuota íntegra autonómica es solo la de la base general
  # (2.991,95 con el mínimo de 5.790 y 30.000 de base, sección 3).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,991.95
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,991.95

#[test]
declaration scope Test_AN_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  output result scope Andalucia_scale.AndaluciaMinimumAllocation

scope Test_AN_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  # Mínimo de 5.790 con base general 0 y base del ahorro 1.000: el resto (5.790)
  # supera la base del ahorro y la parte del mínimo es toda la base, no el resto.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $1,000.00

#[test]
declaration scope Test_AN_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope Andalucia_scale.AndaluciaSavingsScale

scope Test_AN_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Art. 76, números 1.º y 2.º, con la parte del mínimo igual a toda la base del
  # ahorro: las dos aplicaciones de la escala dan el mismo importe (1.000,00 × 9,5 %
  # = 95,00) y la cuota es 0.
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_minimum_in_savings_base equals $1,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_AN_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  output result scope Andalucia_scale.AndaluciaGrossTax

scope Test_AN_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  # Mínimo de 5.790 que supera la base del ahorro (1.000) sin base general: la parte
  # del mínimo es toda la base del ahorro y la cuota íntegra autonómica queda en cero.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```
