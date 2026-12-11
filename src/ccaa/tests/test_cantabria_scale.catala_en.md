> Using Cantabria_scale
> Using Fiscal_math

# Tests de frontera — `Cantabria_scale` (W2-CB-01: art. 1 del Decreto Legislativo 62/2008 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`CantabriaMinimumAllocation`), la escala autonómica del art. 1 con la minoración del art. 74.1.2.º,
la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`CantabriaGeneralScale`), la escala del ahorro del art. 76 (`CantabriaSavingsScale`) y la suma del
art. 73 (`CantabriaGrossTax`).

Umbrales probados, todos del texto fijado: los límites de tramo de la escala general (`$0`,
`$13,000.00`, `$21,000.00`, `$35,200.00`, `$60,000.00` y `$90,000.00`), sus amplitudes
(`$8,000.00`, `$14,200.00`, `$24,800.00` y `$30,000.00`), los límites de la escala del ahorro (`$0`,
`$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`), sus amplitudes (`$44,000.00`, `$150,000.00`
y `$100,000.00`) y el incremento de `$1,980.00` del art. 75. Cada umbral `u` se prueba en `u - $0.01`,
`u` y `u + $0.01`, más la base `$0`; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no
puede ser negativa (arts. 50.1 y 50.2 LIRPF).

La amplitud de cada tramo no necesita un caso propio: es la diferencia entre su límite y el del
tramo siguiente y el recorte se ejerce justo en ese límite, así que el test del límite superior
prueba la amplitud. Los tipos del 8,50 %, 11,00 %, 14,50 %, 18,00 %, 22,50 % y 24,50 % y los del
9,5 %, 10,5 %, 11,5 %, 13,5 % y 15 % se prueban por sus cuotas: el importe de cada tramo intermedio es
el producto de su amplitud por su tipo, y el último tramo se prueba con bases por encima de su
límite.

En las tablas del art. 1 y del art. 76, número 1.º, los importes esperados son la columna «Cuota
íntegra» del BOE en cada límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del
céntimo desaparece por el redondeo por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los
valores se calculan desde la tabla del BOE, tramo a tramo, no desde el código del módulo.

Mínimo autonómico de los tests: `$5,550.00`, el mínimo del contribuyente del art. 57 LIRPF tal como
lo publica `Minimo_personal` (W1-11). Cantabria no aprueba importes propios de mínimo, así que el
mínimo del art. 56.3 LIRPF no se incrementa ni se disminuye.

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

```catala
#[test]
declaration scope Test_CB_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_CB_Minimo_Base_General_Mayor_Que_El_Minimo:
  # Art. 56.2, párrafo primero: el mínimo forma parte de la base liquidable general.
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CB_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_CB_Minimo_Base_General_Igual_Al_Minimo:
  # La base igual al mínimo no es «inferior»: el párrafo primero del art. 56.2 sigue
  # aplicándose y el mínimo entero cae en la base general (ADR 003 §1.1).
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CB_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_CB_Minimo_Base_General_Menor_Que_El_Minimo:
  # Art. 56.2, párrafo segundo: el mínimo forma parte de la base general por el
  # importe de esta y de la base del ahorro por el resto (5.550,00 − 3.000,00).
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,550.00

#[test]
declaration scope Test_CB_Minimo_Sin_Base_General:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_CB_Minimo_Sin_Base_General:
  # Art. 56.2, párrafo tercero: sin base liquidable general el mínimo pasa íntegro al
  # ahorro.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CB_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_CB_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  # El resto del mínimo (4.550,00) supera la base del ahorro: la parte del mínimo es
  # toda la base del ahorro, no el resto.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_CB_Minimo_Base_General_Negativa:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_CB_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00
```

## 2. Art. 1 y art. 74.1 LIRPF — escala autonómica de la base liquidable general

Sin mínimo que minorar (`regional_personal_and_family_allowance` y
`regional_minimum_in_general_base` valen `$0`), la cuota es la columna «Cuota íntegra» del art. 1 en
cada límite.

```catala
#[test]
declaration scope Test_CB_General_Base_0_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CB_General_Base_0_01:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_0_01:
  # 0,01 × 8,50 % = 0,00085, que redondea a cero: la escala es una función
  # escalonada del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CB_General_Base_12999_99:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_12999_99:
  # 12.999,99 × 8,50 % = 1.104,99915, que redondea a 1.105,00: la cuota no baja al
  # céntimo anterior del límite.
  definition result.general_taxable_base equals $12,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,105.00

#[test]
declaration scope Test_CB_General_Base_13000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_13000_00:
  # 13.000,00 × 8,50 % = 1.105,00, cuota acumulada del primer límite.
  definition result.general_taxable_base equals $13,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,105.00

#[test]
declaration scope Test_CB_General_Base_13000_01:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_13000_01:
  # 0,01 × 11,00 % = 0,0011, que redondea a cero: la cuota no se mueve al cruzar el
  # límite.
  definition result.general_taxable_base equals $13,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,105.00

#[test]
declaration scope Test_CB_General_Base_20999_99:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_20999_99:
  # 1.105,00 + 7.999,99 × 11,00 % = 1.105,00 + 879,9989 = 1.984,9989, que redondea
  # a 1.985,00.
  definition result.general_taxable_base equals $20,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,985.00

#[test]
declaration scope Test_CB_General_Base_21000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_21000_00:
  # 8.000,00 × 11,00 % = 880,00 y 1.105,00 + 880,00 = 1.985,00, cuota acumulada del
  # segundo límite.
  definition result.general_taxable_base equals $21,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,985.00

#[test]
declaration scope Test_CB_General_Base_21000_01:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_21000_01:
  # 0,01 × 14,50 % = 0,00145, que redondea a cero.
  definition result.general_taxable_base equals $21,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,985.00

#[test]
declaration scope Test_CB_General_Base_35199_99:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_35199_99:
  # 1.985,00 + 14.199,99 × 14,50 % = 1.985,00 + 2.058,99855 = 4.043,99855, que
  # redondea a 4.044,00.
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,044.00

#[test]
declaration scope Test_CB_General_Base_35200_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_35200_00:
  # 14.200,00 × 14,50 % = 2.059,00 y 1.985,00 + 2.059,00 = 4.044,00, cuota acumulada
  # del tercer límite.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,044.00

#[test]
declaration scope Test_CB_General_Base_35200_01:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_35200_01:
  # 0,01 × 18,00 % = 0,0018, que redondea a cero.
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,044.00

#[test]
declaration scope Test_CB_General_Base_59999_99:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_59999_99:
  # 4.044,00 + 24.799,99 × 18,00 % = 4.044,00 + 4.463,9982 = 8.507,9982, que redondea
  # a 8.508,00.
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,508.00

#[test]
declaration scope Test_CB_General_Base_60000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_60000_00:
  # 24.800,00 × 18,00 % = 4.464,00 y 4.044,00 + 4.464,00 = 8.508,00, cuota acumulada
  # del cuarto límite.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,508.00

#[test]
declaration scope Test_CB_General_Base_60000_01:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_60000_01:
  # 0,01 × 22,50 % = 0,00225, que redondea a cero.
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,508.00

#[test]
declaration scope Test_CB_General_Base_89999_99:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_89999_99:
  # 8.508,00 + 29.999,99 × 22,50 % = 8.508,00 + 6.749,99775 = 15.257,99775, que
  # redondea a 15.258,00.
  definition result.general_taxable_base equals $89,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,258.00

#[test]
declaration scope Test_CB_General_Base_90000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_90000_00:
  # 30.000,00 × 22,50 % = 6.750,00 y 8.508,00 + 6.750,00 = 15.258,00, cuota acumulada
  # del quinto límite.
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,258.00

#[test]
declaration scope Test_CB_General_Base_90000_01:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_90000_01:
  # 0,01 × 24,50 % = 0,00245, que redondea a cero.
  definition result.general_taxable_base equals $90,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,258.00

#[test]
declaration scope Test_CB_General_Ultimo_Tramo_120000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Ultimo_Tramo_120000_00:
  # Tramo «En adelante»: 15.258,00 + 30.000,00 × 24,50 % = 15.258,00 + 7.350,00.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,608.00
```

## 3. Art. 74.1.2.º LIRPF — minoración por el mínimo autonómico

Mínimo autonómico de `$5,550.00` y base de `$30,000.00`: escala(30.000) = 1.985,00 + 9.000,00 ×
14,50 % = 3.290,00 y escala(5.550) = 471,75, luego la cuota es 2.818,25.

```catala
#[test]
declaration scope Test_CB_General_Minoracion_Del_Minimo:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Minoracion_Del_Minimo:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,818.25

#[test]
declaration scope Test_CB_General_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Mínimo igual a la base: las dos aplicaciones de la escala dan el mismo importe
  # (5.550,00 × 8,50 % = 471,75) y la cuota del art. 74.1 es cero.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CB_General_Base_Negativa_Sin_Cuota:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_Negativa_Sin_Cuota:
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
declaration scope Test_CB_Tipo_Medio_Base_30000:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Tipo_Medio_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # 2.818,25 ÷ 30.000,00 = 9,3941… %, que son 0,0939 en fracción.
  assertion result.regional_general_average_tax_rate = Present content 0.0939

#[test]
declaration scope Test_CB_Tipo_Medio_Base_13000_Sin_Minimo:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Tipo_Medio_Base_13000_Sin_Minimo:
  # 1.105,00 ÷ 13.000,00 = 8,50 % exacto, que es 0,085 en fracción.
  definition result.general_taxable_base equals $13,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.085

#[test]
declaration scope Test_CB_Tipo_Medio_Con_Anualidades:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Tipo_Medio_Con_Anualidades:
  # El tipo medio del art. 74.2 divide «la cuota obtenida por la aplicación de lo
  # previsto en el apartado anterior», que es la cuota del art. 75 cuando este aplica:
  # 2.084,95 ÷ 30.000,00 = 6,9498… %, que es 0,0695.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0695

#[test]
declaration scope Test_CB_Tipo_Medio_Base_0:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Tipo_Medio_Base_0:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_CB_Tipo_Medio_Base_Negativa:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,550.00` y anualidades de `$10,000.00`: escala(10.000) =
850,00, escala(20.000) = 1.105,00 + 7.000,00 × 11,00 % = 1.875,00 y escala(5.550 + 1.980) =
escala(7.530) = 640,05, luego la cuota es 850,00 + 1.875,00 − 640,05 = 2.084,95.

```catala
#[test]
declaration scope Test_CB_Anualidades_Aplica:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,084.95

#[test]
declaration scope Test_CB_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # «Sin derecho a la aplicación por estos últimos del mínimo por descendientes»: si
  # los hijos tienen ese derecho, no se aplica la especialidad del art. 75 y la cuota
  # es la del art. 74.1.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,818.25

#[test]
declaration scope Test_CB_Anualidades_Iguales_A_La_Base:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Anualidades_Iguales_A_La_Base:
  # «Cuando el importe de aquellas sea inferior a la base liquidable general»: el
  # importe igual a la base no entra en el supuesto (ADR 003 §1.1).
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,818.25

#[test]
declaration scope Test_CB_Anualidades_Un_Centimo_Menos_Que_La_Base:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Anualidades_Un_Centimo_Menos_Que_La_Base:
  # 29.999,99 < 30.000,00 entra en el supuesto: escala(29.999,99) = 1.985,00 +
  # 8.999,99 × 14,50 % = 3.289,99855 → 3.290,00; escala(0,01) = 0,00; escala(7.530) =
  # 640,05, luego la cuota es 3.290,00 + 0,00 − 640,05.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $29,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,649.95

#[test]
declaration scope Test_CB_Anualidades_Cero:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Anualidades_Cero:
  # Sin anualidades satisfechas no hay especialidad que aplicar.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,818.25

#[test]
declaration scope Test_CB_Anualidades_Suelo_No_Negativa:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Anualidades_Suelo_No_Negativa:
  # «Sin que pueda resultar negativa como consecuencia de tal minoración»: con base
  # 30.000,00, mínimo 40.000,00 y anualidades 1.000,00 el mínimo incrementado se
  # recorta a la base (escala(30.000) = 3.290,00) y la cuota sería 85,00 + 3.145,00 −
  # 3.290,00 = −60,00, que se acota en cero.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $40,000.00
  definition result.regional_minimum_in_general_base equals $30,000.00
  definition result.food_annuities_to_children equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 6. Art. 76 LIRPF — escala del ahorro

```catala
#[test]
declaration scope Test_CB_Ahorro_Base_0_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CB_Ahorro_Base_0_01:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_0_01:
  # 0,01 × 9,5 % = 0,00095, que redondea a cero.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CB_Ahorro_Base_5999_99:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_5999_99:
  # 5.999,99 × 9,5 % = 569,99905, que redondea a 570,00.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CB_Ahorro_Base_6000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_6000_00:
  # 6.000 × 9,5 % = 570,00, cuota acumulada del primer límite.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CB_Ahorro_Base_6000_01:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_6000_01:
  # 0,01 × 10,5 % = 0,00105, que redondea a cero.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CB_Ahorro_Base_49999_99:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_49999_99:
  # 570,00 + 43.999,99 × 10,5 % = 570,00 + 4.619,99895 = 5.189,99895, que redondea a
  # 5.190,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CB_Ahorro_Base_50000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_50000_00:
  # 44.000 × 10,5 % = 4.620,00 y 570 + 4.620 = 5.190,00, cuota acumulada del segundo
  # límite.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CB_Ahorro_Base_50000_01:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_50000_01:
  # 0,01 × 11,5 % = 0,00115, que redondea a cero.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CB_Ahorro_Base_199999_99:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_199999_99:
  # 5.190,00 + 149.999,99 × 11,5 % = 5.190,00 + 17.249,99885 = 22.439,99885, que
  # redondea a 22.440,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CB_Ahorro_Base_200000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_200000_00:
  # 150.000 × 11,5 % = 17.250,00 y 5.190 + 17.250 = 22.440,00, cuota acumulada del
  # tercer límite.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CB_Ahorro_Base_200000_01:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_200000_01:
  # 0,01 × 13,5 % = 0,00135, que redondea a cero.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CB_Ahorro_Base_299999_99:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_299999_99:
  # 22.440,00 + 99.999,99 × 13,5 % = 22.440,00 + 13.499,99865 = 35.939,99865, que
  # redondea a 35.940,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CB_Ahorro_Base_300000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_300000_00:
  # 100.000 × 13,5 % = 13.500,00 y 22.440 + 13.500 = 35.940,00, cuota acumulada del
  # cuarto límite.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CB_Ahorro_Base_300000_01:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_300000_01:
  # 0,01 × 15 % = 0,0015, que redondea a cero.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CB_Ahorro_Ultimo_Tramo_400000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Ultimo_Tramo_400000_00:
  # Tramo «En adelante»: 35.940,00 + 100.000,00 × 15 % = 35.940,00 + 15.000,00.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $50,940.00

#[test]
declaration scope Test_CB_Ahorro_Minoracion_Del_Minimo:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Minoracion_Del_Minimo:
  # Art. 76, número 2.º: 2.040,00 − 475,00 = 1.565,00, con escala(5.000) = 475,00.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,000.00
  assertion result.regional_savings_gross_tax = $1,565.00
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

Suma de las dos cuotas con el reparto del mínimo del art. 56.2 hecho una sola vez.

```catala
#[test]
declaration scope Test_CB_Cuota_Integra_General_Y_Ahorro:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_CB_Cuota_Integra_General_Y_Ahorro:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,818.25
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,858.25

#[test]
declaration scope Test_CB_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_CB_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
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
declaration scope Test_CB_Cuota_Integra_Sin_Base_General:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_CB_Cuota_Integra_Sin_Base_General:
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
declaration scope Test_CB_Cuota_Integra_Base_General_Negativa:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_CB_Cuota_Integra_Base_General_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75

#[test]
declaration scope Test_CB_Cuota_Integra_Con_Anualidades:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_CB_Cuota_Integra_Con_Anualidades:
  # La especialidad del art. 75 llega a la suma del art. 73: la cuota general es
  # 2.084,95 y la del ahorro 570,00 + 4.000,00 × 10,5 % = 990,00, luego 3.074,95.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,084.95
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,074.95
```

## 8. Clases de entrada — `negative_money` (ADR 003 §4.1)

El art. 56.2 reparte el mínimo entre las dos bases y el art. 76 resta la cuota de la escala sobre esa
parte. `regional_minimum_in_savings_base` se acota por arriba con la base del ahorro y por abajo con
`$0`: una base del ahorro negativa —dato fuera de dominio de los arts. 50.1 y 50.2 LIRPF— no puede
convertir la minoración del art. 76 en una suma, y un mínimo que supera la base del ahorro deja la
parte del mínimo en toda la base, con cuota cero.

```catala
#[test]
declaration scope Test_CB_Minimo_Base_Ahorro_Negativa:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_CB_Minimo_Base_Ahorro_Negativa:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la parte del mínimo
  # no puede quedarse en un importe negativo. Sin el suelo, el mínimo se repartiría con
  # signo negativo y el art. 76 restaría una cuota negativa.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CB_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_CB_Minimo_Base_Ahorro_Negativa_Cuota_Integra:
  # Con la base del ahorro negativa la cuota del art. 76 es cero —la escala no grava
  # por debajo de $0— y la cuota íntegra autonómica es solo la de la base general
  # (2.818,25 con el mínimo de 5.550 y 30.000 de base, sección 3).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,818.25
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,818.25

#[test]
declaration scope Test_CB_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_CB_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  # Mínimo de 5.550 con base general 0 y base del ahorro 1.000: el resto (5.550)
  # supera la base del ahorro y la parte del mínimo es toda la base, no el resto.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $1,000.00

#[test]
declaration scope Test_CB_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Art. 76, números 1.º y 2.º, con la parte del mínimo igual a toda la base del
  # ahorro: las dos aplicaciones de la escala dan el mismo importe (1.000 × 9,5 % =
  # 95,00) y la cuota es 0.
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_minimum_in_savings_base equals $1,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CB_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_CB_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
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

#[test]
declaration scope Test_CB_General_Base_Negativa_Escala:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_General_Base_Negativa_Escala:
  # Base liquidable general negativa: ningún tramo aporta porque el exceso sobre el
  # límite se acota en $0.
  definition result.general_taxable_base equals -$10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CB_Ahorro_Base_Negativa_Escala:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Ahorro_Base_Negativa_Escala:
  definition result.savings_taxable_base equals -$10,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 9. Fronteras de las amplitudes de las dos tablas del backlog

El fragmento del backlog declara en `boundary_thresholds`, junto a los límites de base liquidable,
las amplitudes de las dos tablas: `$8,000.00`, `$14,200.00`, `$24,800.00` y `$30,000.00` son la
columna «Resto base liquidable – Euros» del art. 1, y `$44,000.00`, `$150,000.00` y `$100,000.00` la
del art. 76. No son límites de base liquidable y la cuota no cambia en su entorno; se prueban de
todos modos como bases, con el mínimo a `$0` para que la cuota sea la de la escala sin minorar,
porque la frontera de `AGENTS.md` §3 se pide para cada umbral que declare el backlog y la cuota de
la escala está definida en todo su dominio. Los tres importes de cada amplitud dan la misma cuota:
el exceso de un céntimo sobre cualquiera de ellos aporta entre 0,00085 y 0,00245 euros y redondea a
`$0.00`.

### Art. 1 — amplitudes 8.000,00 / 14.200,00 / 24.800,00 / 30.000,00

```catala
#[test]
declaration scope Test_CB_Amplitud_8000_00_menos_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_8000_00_menos_001:
  # 7.999,99 × 8,50 % = 679,99915, que redondea a $680.00.
  definition result.general_taxable_base equals $7,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $680.00

#[test]
declaration scope Test_CB_Amplitud_8000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_8000_00:
  # 8.000,00 × 8,50 % = 680,00 exactos.
  definition result.general_taxable_base equals $8,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $680.00

#[test]
declaration scope Test_CB_Amplitud_8000_00_mas_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_8000_00_mas_001:
  # 8.000,01 × 8,50 % = 680,00085, que redondea a $680.00: la cuota no se mueve.
  definition result.general_taxable_base equals $8,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $680.00

#[test]
declaration scope Test_CB_Amplitud_14200_00_menos_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_14200_00_menos_001:
  # 1.105,00 + 1.199,99 × 11,00 % (131,99890 → $132.00) = $1,237.00.
  definition result.general_taxable_base equals $14,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.00

#[test]
declaration scope Test_CB_Amplitud_14200_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_14200_00:
  # 1.105,00 + 1.200,00 × 11,00 % (132,00) = $1,237.00.
  definition result.general_taxable_base equals $14,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.00

#[test]
declaration scope Test_CB_Amplitud_14200_00_mas_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_14200_00_mas_001:
  # 1.105,00 + 1.200,01 × 11,00 % (132,0011 → $132.00) = $1,237.00.
  definition result.general_taxable_base equals $14,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.00

#[test]
declaration scope Test_CB_Amplitud_24800_00_menos_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_24800_00_menos_001:
  # 1.105,00 + 880,00 + 3.799,99 × 14,50 % (550,99855 → $551.00) = $2,536.00.
  definition result.general_taxable_base equals $24,799.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,536.00

#[test]
declaration scope Test_CB_Amplitud_24800_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_24800_00:
  # 1.105,00 + 880,00 + 3.800,00 × 14,50 % (551,00) = $2,536.00.
  definition result.general_taxable_base equals $24,800.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,536.00

#[test]
declaration scope Test_CB_Amplitud_24800_00_mas_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_24800_00_mas_001:
  # 1.105,00 + 880,00 + 3.800,01 × 14,50 % (551,00145 → $551.00) = $2,536.00.
  definition result.general_taxable_base equals $24,800.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,536.00

#[test]
declaration scope Test_CB_Amplitud_30000_00_menos_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_30000_00_menos_001:
  # 1.985,00 + 8.999,99 × 14,50 % (1.304,99855 → $1,305.00) = $3,290.00.
  definition result.general_taxable_base equals $29,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,290.00

#[test]
declaration scope Test_CB_Amplitud_30000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_30000_00:
  # 1.985,00 + 9.000,00 × 14,50 % (1.305,00) = $3,290.00.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,290.00

#[test]
declaration scope Test_CB_Amplitud_30000_00_mas_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_CB_Amplitud_30000_00_mas_001:
  # 1.985,00 + 9.000,01 × 14,50 % (1.305,00145 → $1.305.00) = $3,290.00.
  definition result.general_taxable_base equals $30,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,290.00
```

### Art. 76 — amplitudes 44.000,00 / 150.000,00 / 100.000,00

```catala
#[test]
declaration scope Test_CB_Amplitud_Ahorro_44000_00_menos_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_44000_00_menos_001:
  # 570,00 + 37.999,99 × 10,5 % (3.989,99895 → $3,990.00) = $4,560.00.
  definition result.savings_taxable_base equals $43,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00

#[test]
declaration scope Test_CB_Amplitud_Ahorro_44000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_44000_00:
  # 570,00 + 38.000,00 × 10,5 % (3.990,00) = $4,560.00.
  definition result.savings_taxable_base equals $44,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00

#[test]
declaration scope Test_CB_Amplitud_Ahorro_44000_00_mas_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_44000_00_mas_001:
  # 570,00 + 38.000,01 × 10,5 % (3.990,00105 → $3,990.00) = $4,560.00.
  definition result.savings_taxable_base equals $44,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00

#[test]
declaration scope Test_CB_Amplitud_Ahorro_150000_00_menos_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_150000_00_menos_001:
  # 5.190,00 + 99.999,99 × 11,5 % (11.499,99885 → $11,500.00) = $16,690.00.
  definition result.savings_taxable_base equals $149,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00

#[test]
declaration scope Test_CB_Amplitud_Ahorro_150000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_150000_00:
  # 5.190,00 + 100.000,00 × 11,5 % (11.500,00) = $16,690.00.
  definition result.savings_taxable_base equals $150,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00

#[test]
declaration scope Test_CB_Amplitud_Ahorro_150000_00_mas_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_150000_00_mas_001:
  # 5.190,00 + 100.000,01 × 11,5 % (11.500,00115 → $11,500.00) = $16,690.00.
  definition result.savings_taxable_base equals $150,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00

#[test]
declaration scope Test_CB_Amplitud_Ahorro_100000_00_menos_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_100000_00_menos_001:
  # 5.190,00 + 49.999,99 × 11,5 % (5.749,99885 → $5,750.00) = $10,940.00.
  definition result.savings_taxable_base equals $99,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00

#[test]
declaration scope Test_CB_Amplitud_Ahorro_100000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_100000_00:
  # 5.190,00 + 50.000,00 × 11,5 % (5.750,00) = $10,940.00.
  definition result.savings_taxable_base equals $100,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00

#[test]
declaration scope Test_CB_Amplitud_Ahorro_100000_00_mas_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_CB_Amplitud_Ahorro_100000_00_mas_001:
  # 5.190,00 + 50.000,01 × 11,5 % (5.750,00115 → $5,750.00) = $10,940.00.
  definition result.savings_taxable_base equals $100,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00
```
