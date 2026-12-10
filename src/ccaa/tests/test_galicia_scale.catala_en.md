> Using Galicia_scale
> Using Fiscal_math

# Tests de frontera — `Galicia_scale` (W2-GA-01: art. 4 del Decreto Legislativo 1/2011 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`GaliciaMinimumAllocation`), la escala autonómica del art. 4 con la minoración del art. 74.1.2.º, la
especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`GaliciaGeneralScale`), la escala del ahorro del art. 76 (`GaliciaSavingsScale`) y la suma del art. 73
(`GaliciaGrossTax`).

Umbrales: los límites de tramo del texto fijado (art. 4: `$0`, `$12,985.35`, `$21,068.60`, `$35,200.00` y
`$60,000.00`; art. 76.1.º: `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`) y el incremento de
`$1,980.00` del art. 75, que coinciden con los del backlog. Cada umbral `u` se prueba en `u - $0.01`, `u` y
`u + $0.01`, más la base `$0`; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no puede ser
negativa (arts. 50.1 y 50.2 LIRPF).

En las tablas de los arts. 4 y 76.1.º los importes esperados son la columna «Cuota íntegra» del BOE en cada
límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del céntimo desaparece por el redondeo
por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores se calculan desde la tabla del
BOE, tramo a tramo, no desde el código del módulo.

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo autonómico de `$5,789.00` (art. 4 bis.1.a) del Decreto Legislativo 1/2011, mínimo general del
contribuyente).

```catala
#[test]
declaration scope Test_GA_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_GA_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $5,789.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_GA_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_GA_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $5,789.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $5,789.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_GA_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_GA_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,789.00

#[test]
declaration scope Test_GA_Minimo_Sin_Base_General:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_GA_Minimo_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,789.00

#[test]
declaration scope Test_GA_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_GA_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_GA_Minimo_Base_General_Negativa:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_GA_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,789.00
```

## 2. Art. 4 y art. 74.1 LIRPF — escala autonómica de la base liquidable general

Sin mínimo que minorar (`regional_personal_and_family_allowance` y `regional_minimum_in_general_base`
valen `$0`), la cuota es la columna «Cuota íntegra» del art. 4 en cada límite.

```catala
#[test]
declaration scope Test_GA_General_Base_0_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GA_General_Base_0_01:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_0_01:
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GA_General_Base_12985_34:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_12985_34:
  definition result.general_taxable_base equals $12,985.34
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GA_General_Base_12985_35:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_12985_35:
  # 12.985,35 × 9,00 % = 1.168,68: es la columna «Cuota íntegra» del primer límite.
  definition result.general_taxable_base equals $12,985.35
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GA_General_Base_12985_36:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_12985_36:
  definition result.general_taxable_base equals $12,985.36
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_GA_General_Base_21068_59:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_21068_59:
  definition result.general_taxable_base equals $21,068.59
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GA_General_Base_21068_60:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_21068_60:
  # 1.168,68 + 8.083,25 × 11,65 % = 1.168,68 + 941,70 = 2.110,38.
  definition result.general_taxable_base equals $21,068.60
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GA_General_Base_21068_61:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_21068_61:
  definition result.general_taxable_base equals $21,068.61
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_GA_General_Base_35199_99:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_35199_99:
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GA_General_Base_35200_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_35200_00:
  # 2.110,38 + 14.131,40 × 14,90 % = 2.110,38 + 2.105,58 = 4.215,96.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GA_General_Base_35200_01:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_35200_01:
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_GA_General_Base_59999_99:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_59999_99:
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_GA_General_Base_60000_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_60000_00:
  # 4.215,96 + 24.800,00 × 18,40 % = 4.215,96 + 4.563,20 = 8.779,16.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_GA_General_Base_60000_01:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_60000_01:
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_GA_General_Base_100000_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_100000_00:
  # Último tramo «En adelante»: 8.779,16 + 40.000,00 × 22,50 % = 17.779,16.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,779.16
```

## 3. Art. 74.1.2.º LIRPF — minoración por el mínimo autonómico

Mínimo autonómico de `$5,789.00` y base de `$30,000.00`: escala(30.000) = 2.110,38 + 8.931,40 × 14,90 % =
3.441,16 y escala(5.789) = 521,01, luego la cuota es 2.920,15.

```catala
#[test]
declaration scope Test_GA_General_Minoracion_Del_Minimo:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Minoracion_Del_Minimo:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,920.15

#[test]
declaration scope Test_GA_General_Base_Negativa_Sin_Cuota:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_General_Base_Negativa_Sin_Cuota:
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
declaration scope Test_GA_Tipo_Medio_Base_30000:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Tipo_Medio_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # 2.920,15 ÷ 30.000,00 = 9,7338… %, que son 0,0973 en fracción.
  assertion result.regional_general_average_tax_rate = Present content 0.0973

#[test]
declaration scope Test_GA_Tipo_Medio_Base_0:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Tipo_Medio_Base_0:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_GA_Tipo_Medio_Base_Negativa:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,789.00` y anualidades de `$10,000.00`: escala(10.000) = 900,00,
escala(20.000) = 1.168,68 + 7.014,65 × 11,65 % = 1.985,89 y escala(5.789 + 1.980) = escala(7.769) = 699,21,
luego la cuota es 900,00 + 1.985,89 − 699,21 = 2.186,68.

```catala
#[test]
declaration scope Test_GA_Anualidades_Aplica:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,186.68

#[test]
declaration scope Test_GA_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # «Sin derecho a la aplicación por estos últimos del mínimo por descendientes»:
  # si los hijos tienen ese derecho, no se aplica la especialidad del art. 75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,920.15

#[test]
declaration scope Test_GA_Anualidades_Iguales_A_La_Base:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Anualidades_Iguales_A_La_Base:
  # «Cuando el importe de aquellas sea inferior a la base liquidable general»: el
  # importe igual a la base no entra en el supuesto (ADR 003 §1.1).
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,920.15

#[test]
declaration scope Test_GA_Anualidades_Sin_Cuota_Negativa:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Anualidades_Sin_Cuota_Negativa:
  # «Sin que pueda resultar negativa como consecuencia de tal minoración»: con el
  # mínimo incrementado recortado a la base, la cuota queda en $0,00.
  definition result.general_taxable_base equals $900.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  definition result.regional_minimum_in_general_base equals $900.00
  definition result.food_annuities_to_children equals $100.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_GA_Anualidades_Minimo_Incrementado_1979_99:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Anualidades_Minimo_Incrementado_1979_99:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,979.99
  definition result.regional_minimum_in_general_base equals $1,979.99
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,529.49

#[test]
declaration scope Test_GA_Anualidades_Minimo_Incrementado_1980_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Anualidades_Minimo_Incrementado_1980_00:
  # El incremento del art. 75 es exacto, de modo que un céntimo de diferencia en el
  # mínimo no mueve la cuota: 3.960,00 × 9,00 % = 356,40.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.00
  definition result.regional_minimum_in_general_base equals $1,980.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,529.49

#[test]
declaration scope Test_GA_Anualidades_Minimo_Incrementado_1980_01:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_GA_Anualidades_Minimo_Incrementado_1980_01:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.01
  definition result.regional_minimum_in_general_base equals $1,980.01
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,529.49
```

## 6. Art. 76 LIRPF — escala del ahorro

Sin mínimo que minorar, la cuota es la columna «Cuota íntegra» del art. 76.1.º en cada límite.

```catala
#[test]
declaration scope Test_GA_Ahorro_Base_0_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_GA_Ahorro_Base_0_01:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_GA_Ahorro_Base_5999_99:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_5999_99:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_GA_Ahorro_Base_6000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_6000_00:
  # 6.000 × 9,5 % = 570,00, cuota acumulada del primer límite.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_GA_Ahorro_Base_6000_01:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_6000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_GA_Ahorro_Base_49999_99:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_49999_99:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_GA_Ahorro_Base_50000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_50000_00:
  # 570,00 + 44.000 × 10,5 % = 570,00 + 4.620,00 = 5.190,00.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_GA_Ahorro_Base_50000_01:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_GA_Ahorro_Base_199999_99:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_199999_99:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_GA_Ahorro_Base_200000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_200000_00:
  # 5.190,00 + 150.000 × 11,5 % = 5.190,00 + 17.250,00 = 22.440,00.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_GA_Ahorro_Base_200000_01:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_200000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_GA_Ahorro_Base_299999_99:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_299999_99:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_GA_Ahorro_Base_300000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_300000_00:
  # 22.440,00 + 100.000 × 13,5 % = 22.440,00 + 13.500,00 = 35.940,00.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_GA_Ahorro_Base_300000_01:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_GA_Ahorro_Base_400000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Base_400000_00:
  # Último tramo «En adelante»: 35.940,00 + 100.000 × 15 % = 50.940,00.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $50,940.00

#[test]
declaration scope Test_GA_Ahorro_Minoracion_Del_Minimo:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Minoracion_Del_Minimo:
  # Art. 76.1.2.º: escala(20.000) = 570,00 + 14.000 × 10,5 % = 2.040,00 y
  # escala(5.000) = 475,00.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,000.00
  assertion result.regional_savings_gross_tax = $1,565.00
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

Suma de las dos cuotas con el reparto del mínimo del art. 56.2 hecho una sola vez.

```catala
#[test]
declaration scope Test_GA_Cuota_Integra_General_Y_Ahorro:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_GA_Cuota_Integra_General_Y_Ahorro:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,920.15
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,960.15

#[test]
declaration scope Test_GA_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_GA_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  # Art. 56.2, párrafo segundo: 5.789,00 − 3.000,00 = 2.789,00 pasan a la base del
  # ahorro. La escala general, aplicada dos veces a la misma base, da cuota cero.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,775.04
  assertion result.regional_gross_tax = $1,775.04

#[test]
declaration scope Test_GA_Cuota_Integra_Sin_Base_General:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_GA_Cuota_Integra_Sin_Base_General:
  # Art. 56.2, párrafo tercero: sin base liquidable general el mínimo pasa íntegro
  # al ahorro.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,490.04
  assertion result.regional_gross_tax = $1,490.04

#[test]
declaration scope Test_GA_Cuota_Integra_Base_General_Negativa:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_GA_Cuota_Integra_Base_General_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,490.04
  assertion result.regional_gross_tax = $1,490.04

#[test]
declaration scope Test_GA_Cuota_Integra_Con_Anualidades:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_GA_Cuota_Integra_Con_Anualidades:
  # La especialidad del art. 75 llega a la suma del art. 73: la cuota general es
  # 2.186,68 y la del ahorro 570,00 + 4.000 × 10,5 % = 990,00, luego 3.176,68.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,186.68
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,176.68
```

## 8. Saneamiento de la tanda 2B (ADR 003 §4.1) — la parte del mínimo del ahorro nunca es negativa

El art. 56.2 reparte el mínimo entre las dos bases y el art. 76 resta la cuota de la escala sobre esa
parte. `regional_minimum_in_savings_base` se acota por arriba con la base del ahorro y por abajo con
`$0`: una base del ahorro negativa —dato fuera de dominio de los arts. 50.1 y 50.2 LIRPF— no puede
convertir la minoración del art. 76 en una suma, y un mínimo que supera la base del ahorro deja la
parte del mínimo en toda la base, con cuota cero.

```catala
#[test]
declaration scope Test_GA_Minimo_Base_Ahorro_Negativa:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_GA_Minimo_Base_Ahorro_Negativa:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la parte del
  # mínimo no puede quedarse en un importe negativo. Sin el suelo, el mínimo se
  # repartiría con signo negativo y el art. 76 restaría una cuota negativa.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_GA_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_GA_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  # Con la base del ahorro negativa la cuota del art. 76 es cero —la escala no grava
  # por debajo de $0— y la cuota íntegra autonómica es solo la de la base general
  # (2.920,15 con el mínimo de 5.789 y 30.000 de base, sección 3).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,920.15
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,920.15

#[test]
declaration scope Test_GA_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_GA_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  # Mínimo de 5.789 con base general 0 y base del ahorro 1.000: el resto (5.789) supera
  # la base del ahorro y la parte del mínimo es toda la base, no el resto.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $1,000.00

#[test]
declaration scope Test_GA_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_GA_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Art. 76.1.1.º y 2.º con la parte del mínimo igual a toda la base del ahorro: las dos
  # aplicaciones de la escala dan el mismo importe (1.000 × 9,5 % = 95,00) y la cuota es 0.
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_minimum_in_savings_base equals $1,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_GA_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_GA_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  # Mínimo de 5.789 que supera la base del ahorro (1.000) sin base general: la parte del
  # mínimo es toda la base del ahorro y la cuota íntegra autonómica queda en cero.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```
