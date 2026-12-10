> Using Madrid_regional_gross_tax

# Tests de frontera — `Madrid_regional_gross_tax` (W2-M-01, art. 1 del Decreto Legislativo 1/2010 y arts. 73 a 76 LIRPF)

Cubre la escala autonómica del art. 1 en sus cuatro límites de tramo, la minoración del mínimo del
art. 74.1.2.º, el tipo medio de gravamen autonómico del art. 74.2, la especialidad de las anualidades
por alimentos a favor de los hijos del art. 75, la escala del ahorro del art. 76, el reparto del
mínimo autonómico del art. 56.2 y la suma del art. 73.

Umbrales del texto fijado: `$0`, `$13,362.22`, `$19,004.63`, `$35,425.68` y `$57,320.40`. Cada
umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, y `$0` en `$0.00` y `$0.01`, como pide
`AGENTS.md` §3; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no puede ser negativa
(arts. 50.1 y 50.2 LIRPF). En los cuatro límites de tramo el importe esperado es la columna «Cuota
íntegra» del art. 1 (1.135,79; 1.739,53; 3.841,42; 7.651,10) y en `u ± $0.01` el mismo importe: el
incremento por debajo del céntimo desaparece por el redondeo por tramo de `money`
(`src/core/fiscal_math.catala_en.md` §4).

Las clases de entrada del ticket (`negative_money` y `zero_divisor`) se cubren en las secciones 3 y
6: una base general negativa y las bases a `$0`, que son el supuesto en que el tipo medio del art.
74.2 no existe.

## 1. Art. 1 — escala autonómica sobre la base liquidable general

`minimum_in_general_base` a `$0.00` para aislar la tabla: la cuota es la de la propia escala, que es
la columna «Cuota íntegra» del art. 1 en cada límite.

```catala
#[test]
declaration scope Test_Art_1_Scale_Base_Zero:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_Zero:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Art_1_Scale_Base_One_Cent:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_One_Cent:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Art_1_Scale_Base_13362_21:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_13362_21:
  definition result.general_taxable_base equals $13,362.21
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,135.79

#[test]
declaration scope Test_Art_1_Scale_Base_13362_22:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_13362_22:
  definition result.general_taxable_base equals $13,362.22
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,135.79

#[test]
declaration scope Test_Art_1_Scale_Base_13362_23:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_13362_23:
  definition result.general_taxable_base equals $13,362.23
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,135.79

#[test]
declaration scope Test_Art_1_Scale_Base_19004_62:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_19004_62:
  definition result.general_taxable_base equals $19,004.62
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,739.53

#[test]
declaration scope Test_Art_1_Scale_Base_19004_63:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_19004_63:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,739.53

#[test]
declaration scope Test_Art_1_Scale_Base_19004_64:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_19004_64:
  definition result.general_taxable_base equals $19,004.64
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,739.53

#[test]
declaration scope Test_Art_1_Scale_Base_35425_67:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_35425_67:
  definition result.general_taxable_base equals $35,425.67
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,841.42

#[test]
declaration scope Test_Art_1_Scale_Base_35425_68:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_35425_68:
  definition result.general_taxable_base equals $35,425.68
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,841.42

#[test]
declaration scope Test_Art_1_Scale_Base_35425_69:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_35425_69:
  definition result.general_taxable_base equals $35,425.69
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,841.42

#[test]
declaration scope Test_Art_1_Scale_Base_57320_39:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_57320_39:
  definition result.general_taxable_base equals $57,320.39
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $7,651.10

#[test]
declaration scope Test_Art_1_Scale_Base_57320_40:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_57320_40:
  definition result.general_taxable_base equals $57,320.40
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $7,651.10

#[test]
declaration scope Test_Art_1_Scale_Base_57320_41:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_1_Scale_Base_57320_41:
  definition result.general_taxable_base equals $57,320.41
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $7,651.10

```

## 2. Art. 74.1.2.º — minoración por el mínimo personal y familiar autonómico

Mínimo del contribuyente de la Comunidad de Madrid: `$5,956.65` (art. 2.a) del Decreto Legislativo
1/2010), de modo que la minoración es `escala($5,956.65) = $506.32`. En todos los casos el mínimo no
excede de la base liquidable general, que es la precondición del art. 56.2.

```catala
#[test]
declaration scope Test_Art_74_1_Minimum_Subtraction_Base_5956_65:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_1_Minimum_Subtraction_Base_5956_65:
  definition result.general_taxable_base equals $5,956.65
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Art_74_1_Minimum_Subtraction_Base_6000_00:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_1_Minimum_Subtraction_Base_6000_00:
  definition result.general_taxable_base equals $6,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3.68

#[test]
declaration scope Test_Art_74_1_Minimum_Subtraction_Base_10000_00:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_1_Minimum_Subtraction_Base_10000_00:
  definition result.general_taxable_base equals $10,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $343.68

#[test]
declaration scope Test_Art_74_1_Minimum_Subtraction_Base_13362_22:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_1_Minimum_Subtraction_Base_13362_22:
  definition result.general_taxable_base equals $13,362.22
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $629.47

#[test]
declaration scope Test_Art_74_1_Minimum_Subtraction_Base_35425_68:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_1_Minimum_Subtraction_Base_35425_68:
  definition result.general_taxable_base equals $35,425.68
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,335.10

#[test]
declaration scope Test_Art_74_1_Minimum_Subtraction_Base_57320_40:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_1_Minimum_Subtraction_Base_57320_40:
  definition result.general_taxable_base equals $57,320.40
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $7,144.78

#[test]
declaration scope Test_Art_74_1_Minimum_Subtraction_Base_120000_00:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_1_Minimum_Subtraction_Base_120000_00:
  definition result.general_taxable_base equals $120,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $19,994.10

```

## 3. Art. 74.2 — tipo medio de gravamen general autonómico

El tipo se devuelve como fracción en `[0, 1]` con cuatro decimales (ADR 003 §3.e.2) y es `Absent`
cuando la base liquidable general es cero, porque el cociente no existe y el precepto no fija
entonces ningún tipo (ADR 003 §3.e.4). Una base negativa —que los arts. 50.1 y 50.3 LIRPF excluyen—
tampoco produce un tipo: el *scope* no la convierte en un `0.0`.

```catala
#[test]
declaration scope Test_Art_74_2_Average_Rate_Base_13362_22:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_2_Average_Rate_Base_13362_22:
  definition result.general_taxable_base equals $13,362.22
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,135.79
  assertion result.general_average_tax_rate = Present content 0.0850

#[test]
declaration scope Test_Art_74_2_Average_Rate_Base_35425_68:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_2_Average_Rate_Base_35425_68:
  definition result.general_taxable_base equals $35,425.68
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,841.42
  assertion result.general_average_tax_rate = Present content 0.1084

#[test]
declaration scope Test_Art_74_2_Average_Rate_Base_57320_40:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_2_Average_Rate_Base_57320_40:
  definition result.general_taxable_base equals $57,320.40
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $7,651.10
  assertion result.general_average_tax_rate = Present content 0.1335

#[test]
declaration scope Test_Art_74_2_Average_Rate_Base_60000_00:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_2_Average_Rate_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $8,200.42
  assertion result.general_average_tax_rate = Present content 0.1367

#[test]
declaration scope Test_Art_74_2_Average_Rate_One_Cent_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_2_Average_Rate_One_Cent_Base:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00
  assertion result.general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Art_74_2_Average_Rate_Without_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_2_Average_Rate_Without_Base:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00
  assertion result.general_average_tax_rate = Absent

#[test]
declaration scope Test_Art_74_2_Average_Rate_Negative_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_74_2_Average_Rate_Negative_Base:
  definition result.general_taxable_base equals -$1,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_average_tax_rate = Absent

```

## 4. Art. 75 — anualidades por alimentos a favor de los hijos

Base liquidable general de `$40,000.00`, mínimo del contribuyente de `$5,956.65` y anualidades de
`$10,000.00`. Con la especialidad: `escala($10,000.00) + escala($30,000.00) −
escala($5,956.65 + $1,980.00)`, donde `escala($7,936.65) = $674.62`; sin ella, `escala($40,000.00) −
escala($5,956.65) = $4,131.03`.

```catala
# aplica: anualidades positivas, hijos sin derecho al mínimo por descendientes y anualidades inferiores a la base
#[test]
declaration scope Test_Art_75_Specialty_Applies:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_75_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,322.32

# no aplica: los hijos tienen derecho al mínimo por descendientes del art. 58
#[test]
declaration scope Test_Art_75_Not_Applicable_With_Descendants_Allowance:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_75_Not_Applicable_With_Descendants_Allowance:
  definition result.general_taxable_base equals $40,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.general_base_regional_gross_tax = $4,131.03

# no aplica: el importe de las anualidades no es inferior a la base liquidable general
#[test]
declaration scope Test_Art_75_Not_Applicable_Annuities_Equal_General_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_75_Not_Applicable_Annuities_Equal_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $4,131.03

# aplica: un céntimo por debajo de la base liquidable general
#[test]
declaration scope Test_Art_75_Applies_One_Cent_Below_General_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_75_Applies_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,962.73

# no aplica: no se satisfacen anualidades
#[test]
declaration scope Test_Art_75_Not_Applicable_Zero_Annuities:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_75_Not_Applicable_Zero_Annuities:
  definition result.general_taxable_base equals $40,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $4,131.03

# la cuantía total no puede resultar negativa como consecuencia de la minoración
#[test]
declaration scope Test_Art_75_Specialty_Quota_Never_Negative:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_75_Specialty_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00

# especialidad en el límite inferior del segundo tramo
#[test]
declaration scope Test_Art_75_Specialty_At_Lower_Bracket_Limit:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_75_Specialty_At_Lower_Bracket_Limit:
  definition result.general_taxable_base equals $13,362.22
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $461.17

# la base de la minoración se recorta a la base liquidable general cuando el mínimo incrementado la supera
#[test]
declaration scope Test_Art_75_Minimum_Increase_Exceeds_General_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Art_75_Minimum_Increase_Exceeds_General_Base:
  definition result.general_taxable_base equals $6,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00

```

## 5. Art. 76 — escala del ahorro sobre la base liquidable del ahorro

La tabla es la del art. 66.1 LIRPF, que publica `State_gross_tax.StateSavingsScale`; sus límites son
`$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`. `minimum_in_savings_base` a `$0.00`
para aislar la tabla, y un caso con mínimo autonómico de `$5,956.65` sobre una base de `$100,000.00`
para cubrir la minoración del número 2.º.

```catala
#[test]
declaration scope Test_Art_76_Savings_Scale_Base_0_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_0_01:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_5999_99:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_5999_99:
  definition result.savings_taxable_base equals $5,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $570.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_6000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $570.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_6000_01:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_6000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $570.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_49999_99:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_49999_99:
  definition result.savings_taxable_base equals $49,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $5,190.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_50000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $5,190.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_50000_01:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $5,190.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_199999_99:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_199999_99:
  definition result.savings_taxable_base equals $199,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $22,440.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_200000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $22,440.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_200000_01:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_200000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $22,440.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_299999_99:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_299999_99:
  definition result.savings_taxable_base equals $299,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $35,940.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_300000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $35,940.00

#[test]
declaration scope Test_Art_76_Savings_Scale_Base_300000_01:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Scale_Base_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $35,940.00

#[test]
declaration scope Test_Art_76_Savings_Minimum_Subtraction_100000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Minimum_Subtraction_100000_00:
  definition result.savings_taxable_base equals $100,000.00
  definition result.minimum_in_savings_base equals $5,956.65
  assertion result.savings_base_regional_gross_tax = $10,374.12

```

## 6. Arts. 56.2 y 73 — reparto del mínimo autonómico y cuota íntegra autonómica

Mínimos autonómicos de Madrid: contribuyente `$5,956.65` (art. 2.a), primer descendiente
`$2,575.85` (art. 2 bis.a, `$0.00` en los casos sin descendientes), ascendientes `$0.00` y
discapacidad `$0.00` salvo en el caso que la incluye. La suma de los cuatro es el mínimo del art.
56.3 que se reparte por el art. 56.2.

```catala
# base liquidable general superior al mínimo: el mínimo forma parte íntegro de la base general
#[test]
declaration scope Test_Art_56_2_Minimum_In_General_Base:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Art_56_2_Minimum_In_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $8,532.50
  assertion result.minimum_in_general_base = $8,532.50
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $3,912.09
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $4,902.09

# base liquidable general inferior al mínimo: el resto pasa a la base del ahorro
#[test]
declaration scope Test_Art_56_2_Minimum_Split_Between_Bases:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Art_56_2_Minimum_Split_Between_Bases:
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $30,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $8,532.50
  assertion result.minimum_in_general_base = $5,000.00
  assertion result.minimum_in_savings_base = $3,532.50
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $2,754.41
  assertion result.regional_gross_tax = $2,754.41

# sin base liquidable general: el mínimo pasa íntegro al ahorro, recortado a la base del ahorro
#[test]
declaration scope Test_Art_56_2_No_General_Base:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Art_56_2_No_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $8,532.50
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $2,000.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

# base liquidable general negativa (arts. 48.a y 50.3): el mínimo no forma parte de ella
#[test]
declaration scope Test_Art_56_2_Negative_General_Base:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Art_56_2_Negative_General_Base:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $8,532.50
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

# los cuatro mínimos del art. 56.3 suman el mínimo personal y familiar autonómico
#[test]
declaration scope Test_Art_56_3_Four_Minimums:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Art_56_3_Four_Minimums:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $1,234.26
  definition result.regional_disability_allowance equals $3,219.81
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $12,986.57
  assertion result.minimum_in_general_base = $12,986.57
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $3,533.49
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $4,523.49

# el art. 73 suma la cuota general del art. 75 y la del ahorro del art. 76
#[test]
declaration scope Test_Art_73_Regional_Gross_Tax_With_Annuities:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Art_73_Regional_Gross_Tax_With_Annuities:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $8,532.50
  assertion result.minimum_in_general_base = $8,532.50
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $3,103.38
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $4,093.38

```

## 7. Saneamiento de la tanda 2B (ADR 003 §4.1) — la parte del mínimo del ahorro nunca es negativa

El art. 56.2 reparte el mínimo autonómico entre las dos bases y el art. 76 resta la cuota de la escala
sobre la parte del ahorro. `minimum_in_savings_base` se acota por arriba con la base del ahorro y por
abajo con `$0`: una base del ahorro negativa —dato fuera de dominio de los arts. 50.1 y 50.2 LIRPF— no
puede convertir la minoración del art. 76 en una suma, y un mínimo que supera la base del ahorro deja
la parte del mínimo en toda la base, con cuota cero.

```catala
#[test]
declaration scope Test_Art_56_2_Negative_Savings_Base:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Art_56_2_Negative_Savings_Base:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la parte del mínimo
  # no puede quedarse en un importe negativo. Sin el suelo, el importe que resta el
  # art. 76 sería negativo y la cuota del ahorro se sumaría a la general.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $8,532.50
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Art_76_Savings_Negative_Base:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Savings_Negative_Base:
  # La escala del art. 66.1 no grava por debajo de $0: la base negativa deja la cuota
  # del ahorro en cero.
  definition result.savings_taxable_base equals -$2,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Art_56_2_Minimum_Exceeding_Savings_Base:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Art_56_2_Minimum_Exceeding_Savings_Base:
  # Mínimo de 8.532,50 con base general 0 y base del ahorro 1.000: el resto (8.532,50)
  # supera la base del ahorro y la parte del mínimo es toda la base, no el resto.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $1,000.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Art_76_Minimum_Equals_Savings_Base:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Art_76_Minimum_Equals_Savings_Base:
  # Art. 76.1.º y 2.º con la parte del mínimo igual a toda la base del ahorro: las dos
  # aplicaciones de la escala dan 1.000 × 9,5 % = 95,00 y la cuota es 0.
  definition result.savings_taxable_base equals $1,000.00
  definition result.minimum_in_savings_base equals $1,000.00
  assertion result.savings_base_regional_gross_tax = $0.00
```
