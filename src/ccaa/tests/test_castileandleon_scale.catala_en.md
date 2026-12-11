> Using CastileAndLeon_scale
> Using Fiscal_math

# Tests de frontera — `CastileAndLeon_scale` (W2-CL-01: art. 1 y art. 1 bis del Decreto Legislativo 1/2013 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`CastileAndLeonMinimumAllocation`), la escala autonómica del art. 1 con la minoración del art.
74.1.2.º, la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`CastileAndLeonGeneralScale`), la escala del ahorro del art. 76 (`CastileAndLeonSavingsScale`) y la
suma del art. 73 (`CastileAndLeonGrossTax`).

Umbrales del texto legal: los límites de tramo del art. 1 (`$0`, `$12,450.00`, `$20,200.00`,
`$35,200.00` y `$53,407.20`) y del art. 76.1.º (`$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y
`$300,000.00`), más el incremento de `$1,980.00` del art. 75 y el mínimo autonómico de `$5,550.00` del
art. 1 bis.1.a). Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01` y la base `$0` en `$0` y
`$0.01`; en `u = $0` no se evalúa `u - $0.01`, porque la base liquidable no puede ser negativa (arts.
50.1 y 50.2 LIRPF).

En las tablas de los arts. 1 y 76.1.º los importes esperados son la columna «Cuota íntegra» del BOE en
cada límite (1.120,50; 2.050,50; 4.150,50; 7.518,83; y 570,00; 5.190,00; 22.440,00; 35.940,00) y en
`u ± $0.01` el mismo importe: el incremento por debajo del céntimo desaparece con el redondeo por tramo
de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores se calculan desde la tabla del BOE,
tramo a tramo, no desde el código del módulo.

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo autonómico de `$5,550.00` (art. 1 bis.1.a) del Decreto Legislativo 1/2013, mínimo general del
contribuyente).

```catala
#[test]
declaration scope Test_CL_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CL_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CL_Minimo_Base_General_Igual_Al_Minimo:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CL_Minimo_Base_General_Igual_Al_Minimo:
  # El párrafo primero exige base «superior» al mínimo: en la igualdad el mínimo cabe
  # entero en la base general y no queda resto (ADR 003 §1.1).
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CL_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CL_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,550.00

#[test]
declaration scope Test_CL_Minimo_Sin_Base_General:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CL_Minimo_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CL_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CL_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_CL_Minimo_Base_General_Negativa:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CL_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CL_Minimo_Base_Ahorro_Negativa:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CL_Minimo_Base_Ahorro_Negativa:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la parte del
  # mínimo no puede quedarse en un importe negativo. Sin el suelo, el art. 76 restaría
  # una cuota negativa (ADR 003 §4.1).
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 2. Art. 1 y art. 74.1 LIRPF — escala autonómica de la base liquidable general

Sin mínimo que minorar (`regional_personal_and_family_allowance` y
`regional_minimum_in_general_base` valen `$0`), la cuota es la columna «Cuota íntegra» del art. 1 en
cada límite.

```catala

#[test]
declaration scope Test_CL_General_Base_0_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_0_00:
  # La base cero no se grava: la escala empieza en `$0` y el suelo de cada tramo recorta el exceso.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CL_General_Base_0_01:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_0_01:
  # Por debajo del céntimo de cuota: `$0.01 × 9 % = $0.0009` redondea a `$0.00`.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CL_General_Base_12449_99:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_12449_99:
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_CL_General_Base_12450_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_12450_00:
  # 12.450,00 × 9,0 % = 1.120,50: es la columna «Cuota íntegra» del primer límite.
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_CL_General_Base_12450_01:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_12450_01:
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_CL_General_Base_20199_99:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_20199_99:
  definition result.general_taxable_base equals $20,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.50

#[test]
declaration scope Test_CL_General_Base_20200_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_20200_00:
  # 1.120,50 + 7.750,00 × 12,0 % = 1.120,50 + 930,00 = 2.050,50.
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.50

#[test]
declaration scope Test_CL_General_Base_20200_01:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_20200_01:
  definition result.general_taxable_base equals $20,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.50

#[test]
declaration scope Test_CL_General_Base_35199_99:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_35199_99:
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,150.50

#[test]
declaration scope Test_CL_General_Base_35200_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_35200_00:
  # 2.050,50 + 15.000,00 × 14,0 % = 2.050,50 + 2.100,00 = 4.150,50.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,150.50

#[test]
declaration scope Test_CL_General_Base_35200_01:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_35200_01:
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,150.50

#[test]
declaration scope Test_CL_General_Base_35200_10:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_35200_10:
  # Dentro del cuarto tramo: `$0.10 × 18,5 % = $0.0185` redondea a `$0.02`, que es el redondeo por tramo documentado en `src/core/fiscal_math.catala_en.md` §4.
  definition result.general_taxable_base equals $35,200.10
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,150.52

#[test]
declaration scope Test_CL_General_Base_53407_19:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_53407_19:
  definition result.general_taxable_base equals $53,407.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,518.83

#[test]
declaration scope Test_CL_General_Base_53407_20:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_53407_20:
  # 4.150,50 + 18.207,20 × 18,5 % = 4.150,50 + 3.368,332, que redondeado por tramo son 3.368,33, luego 7.518,83: la columna «Cuota íntegra» del quinto límite cierra al céntimo.
  definition result.general_taxable_base equals $53,407.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,518.83

#[test]
declaration scope Test_CL_General_Base_53407_21:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_53407_21:
  definition result.general_taxable_base equals $53,407.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,518.83

```

## 3. Art. 74.1.2.º LIRPF — minoración por el mínimo autonómico

Mínimo autonómico de `$5,550.00` y base de `$30,000.00`: escala(30.000) = 2.050,50 + 9.800,00 × 14,0 % =
3.422,50 y escala(5.550) = 499,50, luego la cuota es 2.923,00.

```catala
#[test]
declaration scope Test_CL_General_Minoracion_Del_Minimo:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Minoracion_Del_Minimo:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,923.00

#[test]
declaration scope Test_CL_General_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Con la parte del mínimo igual a toda la base, las dos aplicaciones de la escala dan
  # el mismo importe (5.550 × 9,0 % = 499,50) y la cuota del art. 74.1 es cero.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CL_General_Base_Negativa_Sin_Cuota:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_General_Base_Negativa_Sin_Cuota:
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
declaration scope Test_CL_Tipo_Medio_Base_30000:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Tipo_Medio_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # 2.923,00 ÷ 30.000,00 = 9,7433… %, que son 0,0974 en fracción.
  assertion result.regional_general_average_tax_rate = Present content 0.0974

#[test]
declaration scope Test_CL_Tipo_Medio_Base_0:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Tipo_Medio_Base_0:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_CL_Tipo_Medio_Base_0_01:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Tipo_Medio_Base_0_01:
  # Con `$0.01` de base el cociente existe —el denominador no es cero— y vale 0,09.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_CL_Tipo_Medio_Base_Negativa:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,550.00` y anualidades de `$10,000.00`: escala(10.000) = 900,00,
escala(20.000) = 1.120,50 + 7.550,00 × 12,0 % = 2.026,50 y escala(5.550 + 1.980 = 7.530) = 677,70, luego
la cuota es 900,00 + 2.026,50 − 677,70 = 2.248,80.

```catala
#[test]
declaration scope Test_CL_Anualidades_Aplica:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,248.80

#[test]
declaration scope Test_CL_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # «Sin derecho a la aplicación por estos últimos del mínimo por descendientes»:
  # si los hijos tienen ese derecho, no se aplica la especialidad del art. 75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,923.00

#[test]
declaration scope Test_CL_Anualidades_Iguales_A_La_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Anualidades_Iguales_A_La_Base:
  # «Cuando el importe de aquellas sea inferior a la base liquidable general»: el
  # importe igual a la base no entra en el supuesto (ADR 003 §1.1).
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,923.00

#[test]
declaration scope Test_CL_Anualidades_Cero:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Anualidades_Cero:
  # Sin anualidades no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,923.00

#[test]
declaration scope Test_CL_Anualidades_Sin_Cuota_Negativa:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Anualidades_Sin_Cuota_Negativa:
  # «Sin que pueda resultar negativa como consecuencia de tal minoración»: con base de
  # 30.000,00, mínimo de 25.000,00 y anualidades de 20.000,00 la minoración es
  # 2.026,50 + 900,00 − escala(26.980) = 2.026,50 + 900,00 − 2.999,70 = −73,20, y la
  # cláusula la deja en cero.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $25,000.00
  definition result.regional_minimum_in_general_base equals $25,000.00
  definition result.food_annuities_to_children equals $20,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CL_Anualidades_Sin_Cuota_Negativa_Sin_Especialidad:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CL_Anualidades_Sin_Cuota_Negativa_Sin_Especialidad:
  # El mismo caso con hijos con derecho al mínimo por descendientes sale del supuesto
  # del art. 75 y vuelve a la regla del art. 74.1: escala(30.000) − escala(25.000) =
  # 3.422,50 − 2.722,50 = 700,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $25,000.00
  definition result.regional_minimum_in_general_base equals $25,000.00
  definition result.food_annuities_to_children equals $20,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $700.00
```
## 6. Art. 76 LIRPF — escala del ahorro

Sin mínimo que minorar (`regional_minimum_in_savings_base` vale `$0`), la cuota es la columna «Cuota
íntegra» del art. 76.1.º en cada límite.

```catala

#[test]
declaration scope Test_CL_Ahorro_0_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_0_00:
  # La base del ahorro cero no se grava.
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CL_Ahorro_0_01:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_0_01:
  # `$0.01 × 9,5 % = $0.00095` redondea a `$0.00`.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CL_Ahorro_5999_99:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_5999_99:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CL_Ahorro_6000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_6000_00:
  # 6.000,00 × 9,5 % = 570,00: es la columna «Cuota íntegra» del primer límite.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CL_Ahorro_6000_01:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_6000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CL_Ahorro_49999_99:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_49999_99:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CL_Ahorro_50000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_50000_00:
  # 570,00 + 44.000,00 × 10,5 % = 570,00 + 4.620,00 = 5.190,00.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CL_Ahorro_50000_01:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CL_Ahorro_199999_99:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_199999_99:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CL_Ahorro_200000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_200000_00:
  # 5.190,00 + 150.000,00 × 11,5 % = 5.190,00 + 17.250,00 = 22.440,00.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CL_Ahorro_200000_01:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_200000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CL_Ahorro_299999_99:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_299999_99:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CL_Ahorro_300000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_300000_00:
  # 22.440,00 + 100.000,00 × 13,5 % = 22.440,00 + 13.500,00 = 35.940,00.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CL_Ahorro_300000_01:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CL_Ahorro_Minoracion_Del_Minimo:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_Minoracion_Del_Minimo:
  # Art. 76.1.1.º y 2.º: escala(20.000) − escala(3.550) = 2.040,00 − 337,25 = 1.702,75.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $3,550.00
  assertion result.regional_savings_gross_tax = $1,702.75

#[test]
declaration scope Test_CL_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_Minimo_Igual_A_La_Base_Sin_Cuota:
  # Con la parte del mínimo igual a toda la base del ahorro, las dos aplicaciones dan
  # el mismo importe (1.000 × 9,5 % = 95,00) y la cuota es cero.
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_minimum_in_savings_base equals $1,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CL_Ahorro_Base_Negativa_Sin_Cuota:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CL_Ahorro_Base_Negativa_Sin_Cuota:
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

Suma de las dos cuotas con el reparto del mínimo del art. 56.2 hecho una sola vez.

```catala
#[test]
declaration scope Test_CL_Cuota_Integra_General_Y_Ahorro:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CL_Cuota_Integra_General_Y_Ahorro:
  # General: 3.422,50 − 499,50 = 2.923,00. Ahorro: escala(20.000) − escala(0) =
  # 570,00 + 14.000,00 × 10,5 % = 2.040,00. Suma: 4.963,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,923.00
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,963.00

#[test]
declaration scope Test_CL_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CL_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  # Art. 56.2, párrafo segundo: 5.550,00 − 2.000,00 = 3.550,00 pasan a la base del
  # ahorro. La escala general, aplicada dos veces a la misma base, da cuota cero.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,702.75
  assertion result.regional_gross_tax = $1,702.75

#[test]
declaration scope Test_CL_Cuota_Integra_Sin_Base_General:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CL_Cuota_Integra_Sin_Base_General:
  # Art. 56.2, párrafo tercero: sin base liquidable general el mínimo pasa íntegro al
  # ahorro y la cuota es 2.040,00 − 5.550 × 9,5 % = 2.040,00 − 527,25 = 1.512,75.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75

#[test]
declaration scope Test_CL_Cuota_Integra_Base_General_Negativa:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CL_Cuota_Integra_Base_General_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75

#[test]
declaration scope Test_CL_Cuota_Integra_Con_Anualidades:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CL_Cuota_Integra_Con_Anualidades:
  # La especialidad del art. 75 llega a la suma del art. 73: la cuota general es
  # 2.248,80 (sección 5) y la del ahorro 570,00 + 4.000,00 × 10,5 % = 990,00, luego
  # 3.238,80.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,248.80
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,238.80

#[test]
declaration scope Test_CL_Cuota_Integra_Base_Ahorro_Negativa:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CL_Cuota_Integra_Base_Ahorro_Negativa:
  # Con la base del ahorro negativa la cuota del art. 76 es cero —la escala no grava
  # por debajo de $0— y la cuota íntegra autonómica es solo la de la base general.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,923.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,923.00
```

## 8. Saneamiento (ADR 003 §4.1) — el mínimo que supera la base del ahorro

El art. 56.2 reparte el mínimo entre las dos bases y el art. 76 resta la cuota de la escala sobre esa
parte. La parte se acota por arriba con la base del ahorro y por abajo con `$0`, de modo que un mínimo
que supera la base del ahorro deja la parte en toda la base y la cuota en cero, en lugar de restar un
importe que la ley no autoriza.

```catala
#[test]
declaration scope Test_CL_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CL_Minimo_Resto_Igual_Que_La_Base_Del_Ahorro:
  # Mínimo de 5.550 con base general 0 y base del ahorro 1.000: el resto (5.550) supera
  # la base del ahorro y la parte del mínimo es toda la base, no el resto.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $1,000.00

#[test]
declaration scope Test_CL_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CL_Minimo_Mayor_Que_La_Base_Del_Ahorro_Cuota_Integra:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```
