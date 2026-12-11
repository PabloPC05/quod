> Using Canarias_scale

# Tests de frontera — `Canarias_scale` (W2-CA-01: art. 18 bis del Decreto Legislativo 1/2009 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`CanariasMinimumAllocation`), la escala autonómica del art. 18 bis con la minoración del art.
74.1.2.º, la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`CanariasGeneralScale`), la escala del ahorro del art. 76 (`CanariasSavingsScale`) y la suma del art.
73 (`CanariasGrossTax`).

Umbrales: los límites de tramo del texto fijado (art. 18 bis: `$0`, `$13,748.00`, `$19,422.00`,
`$35,924.00`, `$57,566.00`, `$93,268.00` y `$123,745.00`; art. 76, número 1.º: `$0`, `$6,000.00`,
`$50,000.00`, `$200,000.00` y `$300,000.00`) y el incremento de `$1,980.00` del art. 75, que coinciden
con los del backlog. Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0` y la
base `$0.01`; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no puede ser negativa
(arts. 50.1 y 50.2 LIRPF).

En las tablas de los arts. 18 bis y 76, número 1.º, los importes esperados son la columna «Cuota
íntegra» del BOE en cada límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del céntimo
desaparece por el redondeo por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores se
calculan desde la tabla del BOE, tramo a tramo, no desde el código del módulo.

El mínimo autonómico de los casos es `$5,606.00`, el importe del art. 18 quater.Uno.a) del Decreto
Legislativo 1/2009 (`Canarias_minimum`, W2-CA-02); el módulo lo recibe como entrada y no lo recalcula.

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

```catala
#[test]
declaration scope Test_CA_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_CA_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  assertion result.regional_minimum_in_general_base = $5,606.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CA_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_CA_Minimo_Base_General_Igual_Al_Minimo:
  # «Cuando la base liquidable general sea superior al importe del mínimo», el valor
  # exacto queda fuera del segundo párrafo y el mínimo entra íntegro en la general.
  definition result.general_taxable_base equals $5,606.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  assertion result.regional_minimum_in_general_base = $5,606.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CA_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_CA_Minimo_Base_General_Menor_Que_El_Minimo:
  # 5.606,00 − 3.000,00 = 2.606,00 pasan a la base del ahorro.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,606.00

#[test]
declaration scope Test_CA_Minimo_Sin_Base_General:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_CA_Minimo_Sin_Base_General:
  # Art. 56.2, párrafo tercero: sin base liquidable general el mínimo pasa íntegro al
  # ahorro.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,606.00

#[test]
declaration scope Test_CA_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_CA_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  # El resto (4.606,00) supera la base del ahorro (500,00): la parte del mínimo es toda
  # la base del ahorro, no el resto.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_CA_Minimo_Base_General_Negativa:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_CA_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,606.00
```

## 2. Art. 18 bis y art. 74.1 LIRPF — escala autonómica de la base liquidable general

Sin mínimo que minorar (`regional_personal_and_family_allowance` y `regional_minimum_in_general_base`
valen `$0`), la cuota es la columna «Cuota íntegra» del art. 18 bis en cada límite.

```catala
#[test]
declaration scope Test_CA_General_Base_0_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CA_General_Base_0_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_0_01:
  # 0,01 × 9,00 % = 0,0009, que redondea a cero: la escala es una función escalonada
  # del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CA_General_Base_13747_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_13747_99:
  # 13.747,99 × 9,00 % = 1.237,3191, que redondea a 1.237,32.
  definition result.general_taxable_base equals $13,747.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.32

#[test]
declaration scope Test_CA_General_Base_13748_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_13748_00:
  # 13.748,00 × 9,00 % = 1.237,32, cuota acumulada del primer límite.
  definition result.general_taxable_base equals $13,748.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.32

#[test]
declaration scope Test_CA_General_Base_13748_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_13748_01:
  # El céntimo del tramo 2 aporta 0,01 × 11,50 % = 0,00115 y desaparece.
  definition result.general_taxable_base equals $13,748.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.32

#[test]
declaration scope Test_CA_General_Base_19421_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_19421_99:
  # 1.237,32 + 5.673,99 × 11,50 % = 1.237,32 + 652,51.
  definition result.general_taxable_base equals $19,421.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,889.83

#[test]
declaration scope Test_CA_General_Base_19422_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_19422_00:
  # 1.237,32 + 5.674,00 × 11,50 % = 1.889,83, segundo límite del BOE.
  definition result.general_taxable_base equals $19,422.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,889.83

#[test]
declaration scope Test_CA_General_Base_19422_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_19422_01:
  definition result.general_taxable_base equals $19,422.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,889.83

#[test]
declaration scope Test_CA_General_Base_35923_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_35923_99:
  # 1.889,83 + 16.501,99 × 14,00 % = 1.889,83 + 2.310,28.
  definition result.general_taxable_base equals $35,923.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,200.11

#[test]
declaration scope Test_CA_General_Base_35924_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_35924_00:
  # 1.889,83 + 16.502,00 × 14,00 % = 4.200,11, tercer límite del BOE.
  definition result.general_taxable_base equals $35,924.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,200.11

#[test]
declaration scope Test_CA_General_Base_35924_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_35924_01:
  definition result.general_taxable_base equals $35,924.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,200.11

#[test]
declaration scope Test_CA_General_Base_57565_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_57565_99:
  # 4.200,11 + 21.641,99 × 18,50 %.
  definition result.general_taxable_base equals $57,565.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,203.88

#[test]
declaration scope Test_CA_General_Base_57566_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_57566_00:
  # 4.200,11 + 21.642,00 × 18,50 % = 8.203,88, cuarto límite del BOE.
  definition result.general_taxable_base equals $57,566.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,203.88

#[test]
declaration scope Test_CA_General_Base_57566_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_57566_01:
  definition result.general_taxable_base equals $57,566.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,203.88

#[test]
declaration scope Test_CA_General_Base_93267_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_93267_99:
  # 8.203,88 + 35.701,99 × 23,50 %.
  definition result.general_taxable_base equals $93,267.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $16,593.85

#[test]
declaration scope Test_CA_General_Base_93268_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_93268_00:
  # 8.203,88 + 35.702,00 × 23,50 % = 16.593,85, quinto límite del BOE.
  definition result.general_taxable_base equals $93,268.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $16,593.85

#[test]
declaration scope Test_CA_General_Base_93268_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_93268_01:
  definition result.general_taxable_base equals $93,268.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $16,593.85

#[test]
declaration scope Test_CA_General_Base_123744_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_123744_99:
  # 16.593,85 + 30.476,99 × 25,00 %.
  definition result.general_taxable_base equals $123,744.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $24,213.10

#[test]
declaration scope Test_CA_General_Base_123745_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_123745_00:
  # 16.593,85 + 30.477,00 × 25,00 % = 24.213,10: el texto fijado imprime «24.213,1» en
  # la columna «Cuota íntegra» del tramo 7, que es un defecto de la tabla consolidada; el
  # cálculo cierra en 24.213,10.
  definition result.general_taxable_base equals $123,745.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $24,213.10

#[test]
declaration scope Test_CA_General_Base_123745_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_123745_01:
  definition result.general_taxable_base equals $123,745.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $24,213.10

#[test]
declaration scope Test_CA_General_Base_150000_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_150000_00:
  # Último tramo «en adelante»: 24.213,10 + 26.255,00 × 26,00 % = 31.039,40.
  definition result.general_taxable_base equals $150,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $31,039.40
```

## 3. Art. 74.1.2.º LIRPF — minoración por el mínimo autonómico

Mínimo autonómico de `$5,606.00` y base de `$30,000.00`: escala(30.000) = 1.237,32 + 652,51 + 10.578,00
× 14,00 % = 3.370,75 y escala(5.606) = 504,54, luego la cuota es 2.866,21.

```catala
#[test]
declaration scope Test_CA_General_Minoracion_Del_Minimo:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Minoracion_Del_Minimo:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.regional_minimum_in_general_base equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,866.21

#[test]
declaration scope Test_CA_General_Base_Negativa_Sin_Cuota:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_General_Base_Negativa_Sin_Cuota:
  # Una base liquidable general negativa (arts. 48.a y 50.3) no se grava: la escala no
  # aporta nada por debajo de $0.
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 4. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

El tipo se devuelve como fracción en `[0, 1]` con dos decimales de porcentaje (cuatro de fracción) y
`Absent` cuando no hay base liquidable general, que es la clase `zero_divisor`.

```catala
#[test]
declaration scope Test_CA_Tipo_Medio_Base_30000:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Tipo_Medio_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.regional_minimum_in_general_base equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # 2.866,21 ÷ 30.000,00 = 9,5540… %, que son 0,0955 en fracción.
  assertion result.regional_general_average_tax_rate = Present content 0.0955

#[test]
declaration scope Test_CA_Tipo_Medio_Base_0_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Tipo_Medio_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_CA_Tipo_Medio_Base_0_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Tipo_Medio_Base_0_01:
  # Con base 0,01 existe cociente (cero entre 0,01) y el tipo medio es 0,0000.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_CA_Tipo_Medio_Base_Negativa:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,606.00` y anualidades de `$10,000.00`: escala(10.000) = 900,00,
escala(20.000) = 1.237,32 + 652,51 + 578,00 × 14,00 % = 1.970,75 y escala(5.606 + 1.980) = escala(7.586)
= 682,74, luego la cuota es 900,00 + 1.970,75 − 682,74 = 2.188,01.

```catala
#[test]
declaration scope Test_CA_Anualidades_Aplica:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.regional_minimum_in_general_base equals $5,606.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,188.01

#[test]
declaration scope Test_CA_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # «Sin derecho a la aplicación por estos últimos del mínimo por descendientes»: si los
  # hijos tienen ese derecho, no se aplica la especialidad del art. 75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.regional_minimum_in_general_base equals $5,606.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,866.21

#[test]
declaration scope Test_CA_Anualidades_Iguales_A_La_Base:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Anualidades_Iguales_A_La_Base:
  # «Cuando el importe de aquellas sea inferior a la base liquidable general»: el importe
  # igual a la base no entra en el supuesto (ADR 003 §1.1).
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.regional_minimum_in_general_base equals $5,606.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,866.21

#[test]
declaration scope Test_CA_Anualidades_Sin_Cuota_Negativa:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Anualidades_Sin_Cuota_Negativa:
  # «Sin que pueda resultar negativa como consecuencia de tal minoración»: con el mínimo
  # incrementado recortado a la base, la cuota es 9,00 + 72,00 − 81,00 = 0,00, donde
  # escala(900) = 81,00.
  definition result.general_taxable_base equals $900.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  definition result.regional_minimum_in_general_base equals $900.00
  definition result.food_annuities_to_children equals $100.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CA_Anualidades_Minimo_Incrementado_1979_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Anualidades_Minimo_Incrementado_1979_99:
  # 1.979,99 + 1.980,00 = 3.959,99; escala = 356,40; cuota = 900,00 + 1.970,75 − 356,40.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,979.99
  definition result.regional_minimum_in_general_base equals $1,979.99
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,514.35

#[test]
declaration scope Test_CA_Anualidades_Minimo_Incrementado_1980_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Anualidades_Minimo_Incrementado_1980_00:
  # 3.960,00 × 9,00 % = 356,40; un céntimo en el mínimo no mueve la cuota.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.00
  definition result.regional_minimum_in_general_base equals $1,980.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,514.35

#[test]
declaration scope Test_CA_Anualidades_Minimo_Incrementado_1980_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_CA_Anualidades_Minimo_Incrementado_1980_01:
  # 3.960,01 × 9,00 % = 356,4009, que redondea a 356,40.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.01
  definition result.regional_minimum_in_general_base equals $1,980.01
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,514.35
```

## 6. Art. 76 LIRPF — escala del ahorro

```catala
#[test]
declaration scope Test_CA_Ahorro_Base_0_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CA_Ahorro_Base_0_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CA_Ahorro_Base_5999_99:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_5999_99:
  # 5.999,99 × 9,50 % = 569,99905, que redondea a 570,00.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CA_Ahorro_Base_6000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CA_Ahorro_Base_6000_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_6000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CA_Ahorro_Base_49999_99:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_49999_99:
  # 570,00 + 43.999,99 × 10,50 %.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CA_Ahorro_Base_50000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_50000_00:
  # 570,00 + 44.000,00 × 10,50 % = 5.190,00, segundo límite del BOE.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CA_Ahorro_Base_50000_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CA_Ahorro_Base_199999_99:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_199999_99:
  # 5.190,00 + 149.999,99 × 11,50 %.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CA_Ahorro_Base_200000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_200000_00:
  # 5.190,00 + 150.000,00 × 11,50 % = 22.440,00, tercer límite del BOE.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CA_Ahorro_Base_200000_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_200000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CA_Ahorro_Base_299999_99:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_299999_99:
  # 22.440,00 + 99.999,99 × 13,50 %.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CA_Ahorro_Base_300000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_300000_00:
  # 22.440,00 + 100.000,00 × 13,50 % = 35.940,00, cuarto límite del BOE.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CA_Ahorro_Base_300000_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Base_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CA_Ahorro_Minoracion_Del_Minimo:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Minoracion_Del_Minimo:
  # Art. 76, número 2.º: 2.040,00 − 475,00 = 1.565,00, con escala(5.000) = 475,00.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,000.00
  assertion result.regional_savings_gross_tax = $1,565.00
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

Suma de las dos cuotas con el reparto del mínimo del art. 56.2 hecho una sola vez.

```catala
#[test]
declaration scope Test_CA_Cuota_Integra_General_Y_Ahorro:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_CA_Cuota_Integra_General_Y_Ahorro:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,866.21
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,906.21

#[test]
declaration scope Test_CA_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_CA_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  # Art. 56.2, párrafo segundo: 5.606,00 − 3.000,00 = 2.606,00 pasan a la base del
  # ahorro. La escala general, aplicada dos veces a la misma base, da cuota cero y la del
  # ahorro resta escala(2.606) = 247,57 a escala(20.000) = 2.040,00.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,792.43
  assertion result.regional_gross_tax = $1,792.43

#[test]
declaration scope Test_CA_Cuota_Integra_Sin_Base_General:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_CA_Cuota_Integra_Sin_Base_General:
  # Art. 56.2, párrafo tercero: sin base liquidable general el mínimo pasa íntegro al
  # ahorro y la cuota es 2.040,00 − escala(5.606) = 2.040,00 − 532,57.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,507.43
  assertion result.regional_gross_tax = $1,507.43

#[test]
declaration scope Test_CA_Cuota_Integra_Base_General_Negativa:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_CA_Cuota_Integra_Base_General_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,507.43
  assertion result.regional_gross_tax = $1,507.43

#[test]
declaration scope Test_CA_Cuota_Integra_Con_Anualidades:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_CA_Cuota_Integra_Con_Anualidades:
  # La especialidad del art. 75 llega a la suma del art. 73: la cuota general es 2.188,01
  # y la del ahorro 570,00 + 4.000,00 × 10,50 % = 990,00, luego 3.178,01.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,188.01
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,178.01
```

## 8. Clases de entrada — `negative_money` y `zero_divisor` (ADR 003 §4.1)

El art. 56.2 reparte el mínimo entre las dos bases y el art. 76 resta la cuota de la escala sobre esa
parte. `regional_minimum_in_savings_base` se acota por arriba con la base del ahorro y por abajo con
`$0`: una base del ahorro negativa —dato fuera de dominio de los arts. 50.1 y 50.2 LIRPF— no puede
convertir la minoración del art. 76 en una suma, y un mínimo que supera la base del ahorro deja la parte
del mínimo en toda la base, con cuota cero. El divisor del tipo medio del art. 74.2 se prueba en `$0` y
en `$0.01`.

```catala
#[test]
declaration scope Test_CA_Minimo_Base_Ahorro_Negativa:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_CA_Minimo_Base_Ahorro_Negativa:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la parte del mínimo no
  # puede quedarse en un importe negativo. Sin el suelo, el mínimo se repartiría con signo
  # negativo y el art. 76 restaría una cuota negativa.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CA_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_CA_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  # Con la base del ahorro negativa la cuota del art. 76 es cero —la escala no grava por
  # debajo de $0— y la cuota íntegra autonómica es solo la de la base general (2.866,21
  # con el mínimo de 5.606 y 30.000 de base, sección 3).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,866.21
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,866.21

#[test]
declaration scope Test_CA_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_CA_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  # Mínimo de 5.606 con base general 0 y base del ahorro 1.000: el resto (5.606) supera la
  # base del ahorro y la parte del mínimo es toda la base, no el resto.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $1,000.00

#[test]
declaration scope Test_CA_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_CA_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Art. 76, números 1.º y 2.º, con la parte del mínimo igual a toda la base del ahorro:
  # las dos aplicaciones de la escala dan el mismo importe (1.000,00 × 9,50 % = 95,00) y
  # la cuota es 0.
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_minimum_in_savings_base equals $1,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CA_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_CA_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  # Mínimo de 5.606 que supera la base del ahorro (1.000) sin base general: la parte del
  # mínimo es toda la base del ahorro y la cuota íntegra autonómica queda en cero.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```
