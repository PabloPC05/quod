> Using CastileLaMancha_scale
> Using Fiscal_math

# Tests de frontera — `CastileLaMancha_scale` (W2-CM-01: art. 13 bis de la Ley 8/2013 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`CastileLaManchaMinimumAllocation`), la escala autonómica del art. 13 bis con la minoración del art.
74.1.2.º, la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`CastileLaManchaGeneralScale`), la escala del ahorro del art. 76 (`CastileLaManchaSavingsScale`) y la
suma del art. 73 (`CastileLaManchaGrossTax`).

Umbrales del texto legal: los límites de tramo del art. 13 bis (`$0`, `$12,450.00`, `$20,200.00`,
`$35,200.00` y `$60,000.00`) y del art. 76.1.º (`$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y
`$300,000.00`), más el incremento de `$1,980.00` del art. 75 y el mínimo personal y familiar con el que se
prueba, `$5,550.00` (art. 57.1 LIRPF, que es el que Castilla-La Mancha aplica sin importes propios). Cada
umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, y la base `$0` en `$0` y `$0.01`; en `u = $0` no se
evalúa `u - $0.01`, porque la base liquidable no puede ser negativa (arts. 50.1 y 50.2 LIRPF).

En las tablas de los arts. 13 bis y 76.1.º los importes esperados son la columna «Cuota íntegra» del BOE
en cada límite (1.182,75; 2.112,75; 4.362,75; 8.950,75; y 570,00; 5.190,00; 22.440,00; 35.940,00). Los
valores se calculan desde la tabla del BOE, tramo a tramo, no desde el código del módulo. Los cases
`u + $1.00` acreditan además el tipo marginal de cada tramo (9,5 %, 12 %, 15 %, 18,5 % y 22,5 % en el art.
13 bis; 9,5 %, 10,5 %, 11,5 %, 13,5 % y 15 % en el art. 76.1.º), que con `u ± $0.01` no se distingue
porque el incremento por debajo del céntimo desaparece con el redondeo por tramo de `money`
(`src/core/fiscal_math.catala_en.md` §4).

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo personal y familiar de `$5,550.00` (art. 57.1 LIRPF, mínimo general del contribuyente, que
Castilla-La Mancha no incrementa ni disminuye).

```catala
#[test]
declaration scope Test_CM_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CM_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CM_Minimo_Base_General_Igual_Al_Minimo:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CM_Minimo_Base_General_Igual_Al_Minimo:
  # El párrafo primero exige base «superior» al mínimo: en la igualdad el mínimo cabe
  # entero en la base general y no queda resto (ADR 003 §1.1).
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CM_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CM_Minimo_Base_General_Menor_Que_El_Minimo:
  # El mínimo entra en la base general «por el importe de esta última» (3.000,00) y el
  # resto (2.550,00) va a la base del ahorro.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,550.00

#[test]
declaration scope Test_CM_Minimo_Sin_Base_General:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CM_Minimo_Sin_Base_General:
  # Párrafo tercero: «cuando no exista base liquidable general, el mínimo personal y
  # familiar formará parte de la base liquidable del ahorro».
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CM_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CM_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  # El resto del mínimo (4.550,00) no cabe en una base del ahorro de 500,00: la parte
  # correspondiente al mínimo es toda la base del ahorro.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_CM_Minimo_Base_General_Negativa:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CM_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro. Clase
  # `negative_money`.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CM_Minimo_Base_Ahorro_Negativa:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CM_Minimo_Base_Ahorro_Negativa:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la parte del
  # mínimo no puede quedarse en un importe negativo. Sin el suelo, el art. 76 restaría
  # una cuota negativa (ADR 003 §4.1). Clase `negative_money`.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 2. Art. 13 bis — la tabla de la escala autonómica

La tabla del art. 13 bis copiada del texto fijado, tramo a tramo: límite inferior (`bracket_floor`),
amplitud del tramo (`bracket_width`, `Absent` en el último por «En adelante») y tipo (`applicable_rate`).

```catala
#[test]
declaration scope Test_CM_Escala_General_Tabla_Art_13_Bis:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Escala_General_Tabla_Art_13_Bis:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]
```

## 3. Art. 13 bis y art. 74.1 LIRPF — cuota de la base liquidable general

Sin mínimo que minorar (`regional_personal_and_family_allowance` y
`regional_minimum_in_general_base` valen `$0`), la cuota es la columna «Cuota íntegra» del art. 13 bis en
cada límite.

```catala
#[test]
declaration scope Test_CM_General_Base_0_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_0_00:
  # La base cero no se grava: la escala empieza en `$0` y el suelo de cada tramo recorta
  # el exceso.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CM_General_Base_0_01:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_0_01:
  # Por debajo del céntimo de cuota: `$0.01 × 9,5 % = $0.00095` redondea a `$0.00`.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CM_General_Base_12449_99:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_12449_99:
  # 12.449,99 × 9,5 % = 1.182,74905, que redondeado por tramo son 1.182,75.
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75

#[test]
declaration scope Test_CM_General_Base_12450_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_12450_00:
  # 12.450,00 × 9,50 % = 1.182,75: es la columna «Cuota íntegra» del primer límite.
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75

#[test]
declaration scope Test_CM_General_Base_12450_01:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_12450_01:
  # El céntimo que entra en el segundo tramo aporta `$0.01 × 12 % = $0.0012`, que
  # redondea a `$0.00`: la cuota no se mueve.
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75

#[test]
declaration scope Test_CM_General_Base_12451_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_12451_00:
  # Dentro del segundo tramo: 1.182,75 + `$1.00 × 12 %` = 1.182,87. Acredita el tipo del
  # tramo.
  definition result.general_taxable_base equals $12,451.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.87

#[test]
declaration scope Test_CM_General_Base_20199_99:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_20199_99:
  # 1.182,75 + 7.749,99 × 12 % = 1.182,75 + 929,9988 → 1.182,75 + 930,00 = 2.112,75.
  definition result.general_taxable_base equals $20,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,112.75

#[test]
declaration scope Test_CM_General_Base_20200_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_20200_00:
  # 1.182,75 + 7.750,00 × 12,00 % = 1.182,75 + 930,00 = 2.112,75.
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,112.75

#[test]
declaration scope Test_CM_General_Base_20200_01:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_20200_01:
  # `$0.01 × 15 % = $0.0015` redondea a `$0.00`: la cuota no se mueve al pasar el límite.
  definition result.general_taxable_base equals $20,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,112.75

#[test]
declaration scope Test_CM_General_Base_20201_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_20201_00:
  # Dentro del tercer tramo: 2.112,75 + `$1.00 × 15 %` = 2.112,90.
  definition result.general_taxable_base equals $20,201.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,112.90

#[test]
declaration scope Test_CM_General_Base_35199_99:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_35199_99:
  # 2.112,75 + 14.999,99 × 15 % = 2.112,75 + 2.249,9985 → 2.112,75 + 2.250,00 = 4.362,75.
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,362.75

#[test]
declaration scope Test_CM_General_Base_35200_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_35200_00:
  # 2.112,75 + 15.000,00 × 15,00 % = 2.112,75 + 2.250,00 = 4.362,75.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,362.75

#[test]
declaration scope Test_CM_General_Base_35200_01:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_35200_01:
  # `$0.01 × 18,5 % = $0.00185` redondea a `$0.00`: la cuota no se mueve al pasar el límite.
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,362.75

#[test]
declaration scope Test_CM_General_Base_35200_10:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_35200_10:
  # Dentro del cuarto tramo: `$0.10 × 18,5 % = $0.0185` redondea a `$0.02`, que es el
  # redondeo por tramo documentado en `src/core/fiscal_math.catala_en.md` §4.
  definition result.general_taxable_base equals $35,200.10
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,362.77

#[test]
declaration scope Test_CM_General_Base_35201_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_35201_00:
  # Dentro del cuarto tramo: 4.362,75 + `$1.00 × 18,5 %` = 4.362,75 + 0,185 → 4.362,75 +
  # 0,19 = 4.362,94.
  definition result.general_taxable_base equals $35,201.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,362.94

#[test]
declaration scope Test_CM_General_Base_59999_99:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_59999_99:
  # 4.362,75 + 24.799,99 × 18,5 % = 4.362,75 + 4.587,99815 → 4.362,75 + 4.588,00 = 8.950,75.
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,950.75

#[test]
declaration scope Test_CM_General_Base_60000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_60000_00:
  # 4.362,75 + 24.800,00 × 18,50 % = 4.362,75 + 4.588,00 = 8.950,75.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,950.75

#[test]
declaration scope Test_CM_General_Base_60000_01:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_60000_01:
  # El último tramo es «En adelante» y no tiene techo: `$0.01 × 22,5 % = $0.00225`
  # redondea a `$0.00`.
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,950.75

#[test]
declaration scope Test_CM_General_Base_60001_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_60001_00:
  # Dentro del último tramo: 8.950,75 + `$1.00 × 22,5 %` = 8.950,75 + 0,225 → 8.950,75 +
  # 0,23 = 8.950,98.
  definition result.general_taxable_base equals $60,001.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,950.98

#[test]
declaration scope Test_CM_General_Base_100000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_100000_00:
  # 8.950,75 + 40.000,00 × 22,5 % = 8.950,75 + 9.000,00 = 17.950,75.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,950.75
```

## 4. Art. 74.1.2.º LIRPF — minoración por el mínimo autonómico

Mínimo de `$5,550.00` y base de `$30,000.00`: escala(30.000) = 2.112,75 + 9.800,00 × 15,0 % = 3.582,75 y
escala(5.550) = 527,25, luego la cuota es 3.055,50.

```catala
#[test]
declaration scope Test_CM_General_Minoracion_Del_Minimo:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Minoracion_Del_Minimo:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,055.50

#[test]
declaration scope Test_CM_General_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Con la parte del mínimo igual a toda la base, las dos aplicaciones de la escala dan
  # el mismo importe (5.550 × 9,5 % = 527,25) y la cuota del art. 74.1 es cero.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CM_General_Base_Negativa_Sin_Cuota:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_General_Base_Negativa_Sin_Cuota:
  # Una base liquidable general negativa (arts. 48.a y 50.3) no se grava: la escala no
  # aporta nada por debajo de $0. Clase `negative_money`.
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 5. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

El tipo se devuelve como fracción en `[0, 1]` con dos decimales de porcentaje (cuatro de fracción) y
`Absent` cuando no hay base liquidable general.

```catala
#[test]
declaration scope Test_CM_Tipo_Medio_Base_30000:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Tipo_Medio_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # 3.055,50 ÷ 30.000,00 = 10,185 %, que son 0,1019 en fracción.
  assertion result.regional_general_average_tax_rate = Present content 0.1019

#[test]
declaration scope Test_CM_Tipo_Medio_Base_20000:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Tipo_Medio_Base_20000:
  definition result.general_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # La base está dentro del segundo tramo (hasta 20.200,00):
  # escala(20.000) = 1.182,75 + 7.550,00 × 12,0 % = 2.088,75. Cuota 2.088,75 − 527,25 =
  # 1.561,50; 1.561,50 ÷ 20.000,00 = 7,8075 %, que son 0,0781.
  assertion result.regional_general_average_tax_rate = Present content 0.0781

#[test]
declaration scope Test_CM_Tipo_Medio_Base_0:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Tipo_Medio_Base_0:
  # Divisor cero: el cociente no existe y el precepto no fija entonces ningún tipo
  # medio (ADR 003 §3.e.4). Clase `zero_divisor`.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_CM_Tipo_Medio_Base_0_01:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Tipo_Medio_Base_0_01:
  # Con `$0.01` de base el cociente existe —el denominador no es cero— y vale 0,00.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_CM_Tipo_Medio_Base_Negativa:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 6. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,550.00` y anualidades de `$10,000.00`: escala(10.000) = 950,00,
escala(20.000) = 1.182,75 + 7.550,00 × 12,0 % = 2.088,75 y escala(5.550 + 1.980 = 7.530) = 715,35, luego
la cuota es 950,00 + 2.088,75 − 715,35 = 2.323,40.

```catala
#[test]
declaration scope Test_CM_Anualidades_Aplica:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,323.40

#[test]
declaration scope Test_CM_Anualidades_Sin_Minimo_La_Minoracion:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Sin_Minimo_La_Minoracion:
  # Fija el incremento de 1.980 euros del art. 75 sin mínimo que incrementar: la base de
  # la minoración es 0,00 + 1.980,00 = 1.980,00 y escala(1.980) = 188,10, luego
  # 950,00 + 2.088,75 − 188,10 = 2.850,65. Sin el incremento la cuota sería 3.038,75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,850.65

#[test]
declaration scope Test_CM_Anualidades_Minimo_Incrementado_En_El_Limite:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Minimo_Incrementado_En_El_Limite:
  # El mínimo incrementado cae justo en el límite del primer tramo: 10.470,00 + 1.980,00
  # = 12.450,00, y escala(12.450) = 1.182,75. Cuota: 950,00 + 2.088,75 − 1.182,75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $10,470.00
  definition result.regional_minimum_in_general_base equals $10,470.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,856.00

#[test]
declaration scope Test_CM_Anualidades_Minimo_Incrementado_Sobre_El_Limite:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Minimo_Incrementado_Sobre_El_Limite:
  # Un céntimo más en el mínimo incrementado (12.450,01) no cambia la cuota: el céntimo
  # del segundo tramo aporta `$0.0012`, que redondea a `$0.00`.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $10,470.01
  definition result.regional_minimum_in_general_base equals $10,470.01
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,856.00

#[test]
declaration scope Test_CM_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # «Sin derecho a la aplicación por estos últimos del mínimo por descendientes»: si los
  # hijos tienen ese derecho, no se aplica la especialidad del art. 75 y rige el art. 74.1.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $3,055.50

#[test]
declaration scope Test_CM_Anualidades_Iguales_A_La_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Iguales_A_La_Base:
  # «Cuando el importe de aquellas sea inferior a la base liquidable general»: el
  # importe igual a la base no entra en el supuesto (ADR 003 §1.1).
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,055.50

#[test]
declaration scope Test_CM_Anualidades_Cero:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Cero:
  # Sin anualidades no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,055.50

#[test]
declaration scope Test_CM_Anualidades_Negativas_Como_Regla_General:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Negativas_Como_Regla_General:
  # Una anualidad negativa es un dato fuera de dominio: el art. 75 exige que se
  # satisfagan anualidades, y el importe negativo no entra en el supuesto. Clase
  # `negative_money`.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals -$100.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,055.50

#[test]
declaration scope Test_CM_Anualidades_Sin_Cuota_Negativa:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Sin_Cuota_Negativa:
  # «Sin que pueda resultar negativa como consecuencia de tal minoración»: con base de
  # 30.000,00, mínimo de 25.000,00 y anualidades de 20.000,00 la minoración es
  # 2.088,75 + 950,00 − escala(26.980) = 3.038,75 − 3.129,75 = −91,00, y la cláusula la
  # deja en cero.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $25,000.00
  definition result.regional_minimum_in_general_base equals $25,000.00
  definition result.food_annuities_to_children equals $20,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CM_Anualidades_Sin_Cuota_Negativa_Sin_Especialidad:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CM_Anualidades_Sin_Cuota_Negativa_Sin_Especialidad:
  # El mismo caso con hijos con derecho al mínimo por descendientes sale del supuesto del
  # art. 75 y vuelve a la regla del art. 74.1: escala(30.000) − escala(25.000) = 3.582,75
  # − 2.832,75 = 750,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $25,000.00
  definition result.regional_minimum_in_general_base equals $25,000.00
  definition result.food_annuities_to_children equals $20,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $750.00
```

## 7. Art. 76 LIRPF — la tabla de la escala del ahorro

```catala
#[test]
declaration scope Test_CM_Escala_Ahorro_Tabla_Art_76:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Escala_Ahorro_Tabla_Art_76:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 15% }
  ]
```

## 8. Art. 76 LIRPF — cuota de la base liquidable del ahorro

Sin mínimo que minorar (`regional_minimum_in_savings_base` vale `$0`), la cuota es la columna «Cuota
íntegra» del art. 76.1.º en cada límite.

```catala
#[test]
declaration scope Test_CM_Ahorro_0_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_0_00:
  # La base del ahorro cero no se grava.
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CM_Ahorro_0_01:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_0_01:
  # `$0.01 × 9,5 % = $0.00095` redondea a `$0.00`.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CM_Ahorro_5999_99:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_5999_99:
  # 5.999,99 × 9,5 % = 569,99905, que redondeado por tramo son 570,00.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CM_Ahorro_6000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_6000_00:
  # 6.000,00 × 9,5 % = 570,00: es la columna «Cuota íntegra» del primer límite.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CM_Ahorro_6000_01:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_6000_01:
  # `$0.01 × 10,5 % = $0.00105` redondea a `$0.00`: la cuota no se mueve al pasar el límite.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CM_Ahorro_6001_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_6001_00:
  # Dentro del segundo tramo: 570,00 + `$1.00 × 10,5 %` = 570,00 + 0,105 → 570,11.
  definition result.savings_taxable_base equals $6,001.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.11

#[test]
declaration scope Test_CM_Ahorro_49999_99:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_49999_99:
  # 570,00 + 43.999,99 × 10,5 % = 570,00 + 4.619,99895 → 570,00 + 4.620,00 = 5.190,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CM_Ahorro_50000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_50000_00:
  # 570,00 + 44.000,00 × 10,5 % = 570,00 + 4.620,00 = 5.190,00.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CM_Ahorro_50000_01:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_50000_01:
  # `$0.01 × 11,5 % = $0.00115` redondea a `$0.00`: la cuota no se mueve al pasar el límite.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CM_Ahorro_50001_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_50001_00:
  # Dentro del tercer tramo: 5.190,00 + `$1.00 × 11,5 %` = 5.190,00 + 0,115 → 5.190,12.
  definition result.savings_taxable_base equals $50,001.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.12

#[test]
declaration scope Test_CM_Ahorro_199999_99:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_199999_99:
  # 5.190,00 + 149.999,99 × 11,5 % = 5.190,00 + 17.249,99885 → 5.190,00 + 17.250,00 = 22.440,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CM_Ahorro_200000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_200000_00:
  # 5.190,00 + 150.000,00 × 11,5 % = 5.190,00 + 17.250,00 = 22.440,00.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CM_Ahorro_200000_01:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_200000_01:
  # `$0.01 × 13,5 % = $0.00135` redondea a `$0.00`: la cuota no se mueve al pasar el límite.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CM_Ahorro_200001_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_200001_00:
  # Dentro del cuarto tramo: 22.440,00 + `$1.00 × 13,5 %` = 22.440,00 + 0,135 → 22.440,14.
  definition result.savings_taxable_base equals $200,001.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.14

#[test]
declaration scope Test_CM_Ahorro_299999_99:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_299999_99:
  # 22.440,00 + 99.999,99 × 13,5 % = 22.440,00 + 13.499,99865 → 22.440,00 + 13.500,00 = 35.940,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CM_Ahorro_300000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_300000_00:
  # 22.440,00 + 100.000,00 × 13,5 % = 22.440,00 + 13.500,00 = 35.940,00.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CM_Ahorro_300000_01:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_300000_01:
  # El último tramo es «En adelante» y no tiene techo: `$0.01 × 15 % = $0.0015` redondea
  # a `$0.00`.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CM_Ahorro_300001_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_300001_00:
  # Dentro del último tramo: 35.940,00 + `$1.00 × 15 %` = 35.940,15.
  definition result.savings_taxable_base equals $300,001.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.15

#[test]
declaration scope Test_CM_Ahorro_350000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_350000_00:
  # 35.940,00 + 50.000,00 × 15 % = 35.940,00 + 7.500,00 = 43.440,00.
  definition result.savings_taxable_base equals $350,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $43,440.00

#[test]
declaration scope Test_CM_Ahorro_Minoracion_Del_Minimo:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_Minoracion_Del_Minimo:
  # Art. 76, número 2.º: escala(20.000) − escala(5.000) = 2.040,00 − 475,00 = 1.565,00.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,000.00
  assertion result.regional_savings_gross_tax = $1,565.00

#[test]
declaration scope Test_CM_Ahorro_Base_Negativa_Sin_Cuota:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CM_Ahorro_Base_Negativa_Sin_Cuota:
  # Base del ahorro negativa (arts. 48.b y 50.3): la escala no aporta nada por debajo de
  # $0. Clase `negative_money`.
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 9. Art. 73 LIRPF — suma de las dos cuotas

Con base general de `$30,000.00`, base del ahorro de `$20,000.00` y mínimo de `$5,550.00`: el mínimo cabe
entero en la base general, así que la cuota general es 3.055,50 y la del ahorro es escala(20.000) =
2.040,00; la cuota íntegra autonómica es 5.095,50.

```catala
#[test]
declaration scope Test_CM_Cuota_Minimo_En_La_Base_General:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CM_Cuota_Minimo_En_La_Base_General:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,055.50
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $5,095.50

#[test]
declaration scope Test_CM_Cuota_Minimo_Repartido_Entre_Las_Dos_Bases:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CM_Cuota_Minimo_Repartido_Entre_Las_Dos_Bases:
  # Base general de 2.000,00: el mínimo entra en ella por 2.000,00 y los 3.550,00
  # restantes van al ahorro. La cuota general es cero (escala(2.000) − escala(2.000)) y la
  # del ahorro es escala(20.000) − escala(3.550) = 2.040,00 − 337,25 = 1.702,75.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,702.75
  assertion result.regional_gross_tax = $1,702.75

#[test]
declaration scope Test_CM_Cuota_Minimo_Integro_En_El_Ahorro:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CM_Cuota_Minimo_Integro_En_El_Ahorro:
  # Párrafo tercero del art. 56.2: sin base general, el mínimo entero va al ahorro. La
  # cuota del ahorro es escala(20.000) − escala(5.550) = 2.040,00 − 527,25 = 1.512,75.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75

#[test]
declaration scope Test_CM_Cuota_Solo_Base_General:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CM_Cuota_Solo_Base_General:
  # Sin base del ahorro, la suma del art. 73 es la cuota general.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,055.50

#[test]
declaration scope Test_CM_Cuota_Con_Anualidades:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CM_Cuota_Con_Anualidades:
  # La especialidad del art. 75 llega a la suma del art. 73: cuota general 2.323,40 más
  # escala(20.000) = 2.040,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,323.40
  assertion result.regional_gross_tax = $4,363.40

#[test]
declaration scope Test_CM_Cuota_Sin_Bases:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CM_Cuota_Sin_Bases:
  # Sin bases liquidables no hay cuota íntegra autonómica.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_CM_Cuota_Ambas_Bases_Negativas:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CM_Cuota_Ambas_Bases_Negativas:
  # Las dos bases negativas (arts. 48 y 50.3) no producen cuota y el mínimo no se puede
  # repartir en negativo. Clase `negative_money`.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_gross_tax = $0.00
```
