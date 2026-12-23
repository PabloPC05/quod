> Using State_gross_tax_2024
> Using Fiscal_math

# Tests de frontera — `State_gross_tax_2024` (W1-15, arts. 62 a 66 LIRPF)

Cubre la escala general estatal del art. 63.1 con la minoración del mínimo por el número 2.º, el tipo
medio de gravamen del art. 63.2, la especialidad de las anualidades por alimentos del art. 64, la
escala del ahorro del art. 66.1, las dos escalas de los residentes en el extranjero (arts. 65 y 66.2),
el reparto del mínimo personal y familiar del art. 56.2 y la suma del art. 62.

Umbrales: los límites de tramo del texto fijado en `sources/lirpf_35_2006/2024/BOE-A-2006-20764.md`
(art. 63.1: `$0`, `$12,450.00`, `$20,200.00`, `$35,200.00`, `$60,000.00` y `$300,000.00`; art. 66.1 y
art. 66.2: `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`; art. 65: `$0`, `$12,450.00`,
`$20,200.00`, `$35,200.00` y `$60,000.00`). Coinciden con los umbrales del backlog. Cada umbral `u` se
prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0`; en `u = $0` no se evalúa `u - $0.01` porque
la base liquidable no puede ser negativa (arts. 50.1 y 50.2 LIRPF).

En las tablas de los arts. 63.1, 65, 66.1 y 66.2 los importes esperados son la columna «Cuota íntegra»
del BOE en cada límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del céntimo
desaparece por el redondeo por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4).

## 1. Art. 63.1 — escala general estatal

Mínimo personal y familiar de `$5,550.00` (art. 57.1 LIRPF) y `minimum_in_general_base` recortado a la
base, como exige el art. 56.2: la minoración es `escala($5,550.00) = $527.25`.

```catala
#[test]
declaration scope Test_General_Scale_Base_0_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_0_00_2024:
  definition result.general_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $0.00

#[test]
declaration scope Test_General_Scale_Base_12450_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_12450_00_minus_001_2024:
  definition result.general_taxable_base equals $12,449.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $655.50

#[test]
declaration scope Test_General_Scale_Base_12450_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_12450_00_2024:
  definition result.general_taxable_base equals $12,450.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $655.50

#[test]
declaration scope Test_General_Scale_Base_12450_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_12450_00_plus_001_2024:
  definition result.general_taxable_base equals $12,450.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $655.50

#[test]
declaration scope Test_General_Scale_Base_20200_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_20200_00_minus_001_2024:
  definition result.general_taxable_base equals $20,199.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $1,585.50

#[test]
declaration scope Test_General_Scale_Base_20200_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_20200_00_2024:
  definition result.general_taxable_base equals $20,200.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $1,585.50

#[test]
declaration scope Test_General_Scale_Base_20200_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_20200_00_plus_001_2024:
  definition result.general_taxable_base equals $20,200.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $1,585.50

#[test]
declaration scope Test_General_Scale_Base_35200_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_35200_00_minus_001_2024:
  definition result.general_taxable_base equals $35,199.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $3,835.50

#[test]
declaration scope Test_General_Scale_Base_35200_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_35200_00_2024:
  definition result.general_taxable_base equals $35,200.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $3,835.50

#[test]
declaration scope Test_General_Scale_Base_35200_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_35200_00_plus_001_2024:
  definition result.general_taxable_base equals $35,200.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $3,835.50

#[test]
declaration scope Test_General_Scale_Base_60000_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_60000_00_minus_001_2024:
  definition result.general_taxable_base equals $59,999.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $8,423.50

#[test]
declaration scope Test_General_Scale_Base_60000_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_60000_00_2024:
  definition result.general_taxable_base equals $60,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $8,423.50

#[test]
declaration scope Test_General_Scale_Base_60000_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_60000_00_plus_001_2024:
  definition result.general_taxable_base equals $60,000.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $8,423.50

#[test]
declaration scope Test_General_Scale_Base_300000_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_300000_00_minus_001_2024:
  definition result.general_taxable_base equals $299,999.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $62,423.50

#[test]
declaration scope Test_General_Scale_Base_300000_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_300000_00_2024:
  definition result.general_taxable_base equals $300,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $62,423.50

#[test]
declaration scope Test_General_Scale_Base_300000_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_300000_00_plus_001_2024:
  definition result.general_taxable_base equals $300,000.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $62,423.50

```

## 2. Art. 63.1.2.º y art. 63.2 — minoración del mínimo y tipo medio de gravamen

```catala
#[test]
declaration scope Test_General_Scale_Minimum_Added_Back_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Minimum_Added_Back_2024:
  definition result.general_taxable_base equals $30,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $3,055.50

#[test]
declaration scope Test_General_Scale_Base_Below_Minimum_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Base_Below_Minimum_2024:
  definition result.general_taxable_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $0.00

#[test]
declaration scope Test_General_Scale_Without_Minimum_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Scale_Without_Minimum_2024:
  definition result.general_taxable_base equals $12,450.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $1,182.75

```

Tipo medio de gravamen del art. 63.2 (cuota del apartado 1 dividida por la base liquidable general y
expresada como fracción con cuatro decimales, que son los dos decimales del porcentaje que pide el
precepto; ADR 003 §3.e.2 y divergencia D-4):

```catala
#[test]
declaration scope Test_Average_Rate_Art_63_2_Base_12450_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Average_Rate_Art_63_2_Base_12450_00_2024:
  definition result.general_taxable_base equals $12,450.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_average_tax_rate = Present content 0.095

#[test]
declaration scope Test_Average_Rate_Art_63_2_Base_20000_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Average_Rate_Art_63_2_Base_20000_00_2024:
  definition result.general_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_average_tax_rate = Present content 0.0781

#[test]
declaration scope Test_Average_Rate_Art_63_2_Base_10000_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Average_Rate_Art_63_2_Base_10000_00_2024:
  definition result.general_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_average_tax_rate = Present content 0.0423

#[test]
declaration scope Test_Average_Rate_Art_63_2_Base_300000_00_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Average_Rate_Art_63_2_Base_300000_00_2024:
  definition result.general_taxable_base equals $300,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_average_tax_rate = Present content 0.2081

#[test]
declaration scope Test_Average_Rate_Art_63_2_Without_Base_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Average_Rate_Art_63_2_Without_Base_2024:
  definition result.general_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_average_tax_rate = Absent

```

## 3. Art. 64 — anualidades por alimentos a favor de los hijos

```catala
#[test]
declaration scope Test_Food_Annuities_Specialty_Applies_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Food_Annuities_Specialty_Applies_2024:
  definition result.general_taxable_base equals $40,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $3,817.40

#[test]
declaration scope Test_Food_Annuities_Not_Applicable_With_Descendants_Allowance_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Food_Annuities_Not_Applicable_With_Descendants_Allowance_2024:
  definition result.general_taxable_base equals $40,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.general_base_gross_tax = $4,723.50

#[test]
declaration scope Test_Food_Annuities_Not_Applicable_Equals_General_Base_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Food_Annuities_Not_Applicable_Equals_General_Base_2024:
  definition result.general_taxable_base equals $40,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $4,723.50

#[test]
declaration scope Test_Food_Annuities_Applicable_One_Cent_Below_General_Base_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Food_Annuities_Applicable_One_Cent_Below_General_Base_2024:
  definition result.general_taxable_base equals $40,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $4,535.40

#[test]
declaration scope Test_Food_Annuities_Zero_Amount_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Food_Annuities_Zero_Amount_2024:
  definition result.general_taxable_base equals $40,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $4,723.50

#[test]
declaration scope Test_Food_Annuities_Quota_Never_Negative_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Food_Annuities_Quota_Never_Negative_2024:
  definition result.general_taxable_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $0.00

#[test]
declaration scope Test_Food_Annuities_Specialty_At_Lower_Bracket_Limit_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_Food_Annuities_Specialty_At_Lower_Bracket_Limit_2024:
  definition result.general_taxable_base equals $20,200.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_gross_tax = $1,272.40

```

## 4. Art. 66.1 — escala del ahorro estatal

Mínimo aplicado a la base del ahorro: `$5,550.00`, de modo que la minoración es `escala($5,550.00) =
$527.25`.

```catala
#[test]
declaration scope Test_Savings_Scale_Base_0_00_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_0_00_2024:
  definition result.savings_taxable_base equals $0.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $0.00

#[test]
declaration scope Test_Savings_Scale_Base_6000_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_6000_00_minus_001_2024:
  definition result.savings_taxable_base equals $5,999.99
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $42.75

#[test]
declaration scope Test_Savings_Scale_Base_6000_00_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_6000_00_2024:
  definition result.savings_taxable_base equals $6,000.00
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $42.75

#[test]
declaration scope Test_Savings_Scale_Base_6000_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_6000_00_plus_001_2024:
  definition result.savings_taxable_base equals $6,000.01
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $42.75

#[test]
declaration scope Test_Savings_Scale_Base_50000_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_50000_00_minus_001_2024:
  definition result.savings_taxable_base equals $49,999.99
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $4,662.75

#[test]
declaration scope Test_Savings_Scale_Base_50000_00_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_50000_00_2024:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $4,662.75

#[test]
declaration scope Test_Savings_Scale_Base_50000_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_50000_00_plus_001_2024:
  definition result.savings_taxable_base equals $50,000.01
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $4,662.75

#[test]
declaration scope Test_Savings_Scale_Base_200000_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_200000_00_minus_001_2024:
  definition result.savings_taxable_base equals $199,999.99
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $21,912.75

#[test]
declaration scope Test_Savings_Scale_Base_200000_00_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_200000_00_2024:
  definition result.savings_taxable_base equals $200,000.00
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $21,912.75

#[test]
declaration scope Test_Savings_Scale_Base_200000_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_200000_00_plus_001_2024:
  definition result.savings_taxable_base equals $200,000.01
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $21,912.75

#[test]
declaration scope Test_Savings_Scale_Base_300000_00_minus_001_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_300000_00_minus_001_2024:
  definition result.savings_taxable_base equals $299,999.99
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $35,412.75

#[test]
declaration scope Test_Savings_Scale_Base_300000_00_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_300000_00_2024:
  definition result.savings_taxable_base equals $300,000.00
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $35,412.75

#[test]
declaration scope Test_Savings_Scale_Base_300000_00_plus_001_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Test_Savings_Scale_Base_300000_00_plus_001_2024:
  definition result.savings_taxable_base equals $300,000.01
  definition result.minimum_in_savings_base equals $5,550.00
  assertion result.savings_base_gross_tax = $35,412.75

```

## 5. Arts. 65 y 66.2 — escalas de los residentes en el extranjero

La escala extranjera del ahorro del art. 66.2 aplica el 28 % agregado al tramo superior a 300.000 € (cuota acumulada de 71.880 € en ese límite).

Las tablas se aplican con `Fiscal_math.ProgressiveScale`: en cada límite la cuota coincide con la
columna «Cuota íntegra» del BOE. Estas escalas no llevan minoración del mínimo en su artículo, así que
la prueba es la de la tabla frente al texto.

```catala
#[test]
declaration scope Test_Abroad_General_Scale_Base_0_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_0_00_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $0.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_Abroad_General_Scale_Base_12450_00_minus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_12450_00_minus_001_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $12,449.99
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_12450_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_12450_00_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $12,450.00
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_12450_00_plus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_12450_00_plus_001_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $12,450.01
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_20200_00_minus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_20200_00_minus_001_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $20,199.99
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_20200_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_20200_00_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $20,200.00
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_20200_00_plus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_20200_00_plus_001_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $20,200.01
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_35200_00_minus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_35200_00_minus_001_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $35,199.99
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_35200_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_35200_00_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $35,200.00
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_35200_00_plus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_35200_00_plus_001_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $35,200.01
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_60000_00_minus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_60000_00_minus_001_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $59,999.99
  assertion scale.scale_gross_tax = $8,950.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_60000_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_60000_00_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $60,000.00
  assertion scale.scale_gross_tax = $8,950.75

#[test]
declaration scope Test_Abroad_General_Scale_Base_60000_00_plus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_General_Scale_Base_60000_00_plus_001_2024:
  definition scale.scale_brackets equals scales.abroad_general_scale
  definition scale.base_amount equals $60,000.01
  assertion scale.scale_gross_tax = $8,950.75

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_0_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_0_00_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $0.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_6000_00_minus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_6000_00_minus_001_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $5,999.99
  assertion scale.scale_gross_tax = $1,140.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_6000_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_6000_00_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $6,000.00
  assertion scale.scale_gross_tax = $1,140.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_6000_00_plus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_6000_00_plus_001_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $6,000.01
  assertion scale.scale_gross_tax = $1,140.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_50000_00_minus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_50000_00_minus_001_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $49,999.99
  assertion scale.scale_gross_tax = $10,380.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_50000_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_50000_00_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $50,000.00
  assertion scale.scale_gross_tax = $10,380.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_50000_00_plus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_50000_00_plus_001_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $50,000.01
  assertion scale.scale_gross_tax = $10,380.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_200000_00_minus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_200000_00_minus_001_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $199,999.99
  assertion scale.scale_gross_tax = $44,880.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_200000_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_200000_00_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $200,000.00
  assertion scale.scale_gross_tax = $44,880.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_200000_00_plus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_200000_00_plus_001_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $200,000.01
  assertion scale.scale_gross_tax = $44,880.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_300000_00_minus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_300000_00_minus_001_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $299,999.99
  assertion scale.scale_gross_tax = $71,880.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_300000_00_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_300000_00_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $300,000.00
  assertion scale.scale_gross_tax = $71,880.00

#[test]
declaration scope Test_Abroad_Savings_Scale_Base_300000_00_plus_001_2024:
  output scales scope State_gross_tax_2024.AbroadTaxScales2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Abroad_Savings_Scale_Base_300000_00_plus_001_2024:
  definition scale.scale_brackets equals scales.abroad_savings_scale
  definition scale.base_amount equals $300,000.01
  assertion scale.scale_gross_tax = $71,880.00

```

## 6. Art. 56.2 — reparto del mínimo personal y familiar entre las dos bases

```catala
#[test]
declaration scope Test_Minimum_Split_General_Base_Above_Minimum_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_General_Base_Above_Minimum_2024:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $5,550.00
  assertion result.minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Minimum_Split_General_Base_Below_Minimum_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_General_Base_Below_Minimum_2024:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $2,000.00
  assertion result.minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_Minimum_Split_Without_General_Base_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_Without_General_Base_2024:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_Minimum_Split_General_Base_Equals_Minimum_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_General_Base_Equals_Minimum_2024:
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $5,550.00
  assertion result.minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Minimum_Split_Savings_Base_Below_Remainder_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_Savings_Base_Below_Remainder_2024:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $1,000.00
  assertion result.minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_Minimum_Split_Without_Savings_Base_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_Without_Savings_Base_2024:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $2,000.00
  assertion result.minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Minimum_Split_Without_Any_Base_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_Without_Any_Base_2024:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Minimum_Split_Without_Minimum_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_Without_Minimum_2024:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00

```

## 7. Art. 62 — cuota íntegra estatal

```catala
#[test]
declaration scope Test_Gross_Tax_General_And_Savings_Bases_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_General_And_Savings_Bases_2024:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # Art. 62: la cuota íntegra estatal de cada tipo de renta y su suma. La general es
  # escala(30.000) - escala(5.550) = 3.582,75 - 527,25; la del ahorro,
  # 6.000 x 9,5 % + 14.000 x 10,5 % = 570 + 1.470.
  assertion result.general_base_gross_tax = $3,055.50
  assertion result.savings_base_gross_tax = $2,040.00
  assertion result.state_gross_tax = $5,095.50
  assertion result.state_gross_tax
    = result.general_base_gross_tax + result.savings_base_gross_tax

#[test]
declaration scope Test_Gross_Tax_General_Base_Below_Minimum_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_General_Base_Below_Minimum_2024:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.state_gross_tax = $652.75

#[test]
declaration scope Test_Gross_Tax_Without_General_Base_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_Without_General_Base_2024:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  # Art. 62: sin base liquidable general, la cuota de ese tipo de renta es cero y toda
  # la cuota es la del ahorro, 6.000 x 9,5 % + 4.000 x 10,5 % = 570 + 420.
  assertion result.general_base_gross_tax = $0.00
  assertion result.savings_base_gross_tax = $462.75
  assertion result.state_gross_tax = $462.75

#[test]
declaration scope Test_Gross_Tax_Without_Any_Base_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_Without_Any_Base_2024:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.state_gross_tax = $0.00

#[test]
declaration scope Test_Gross_Tax_Without_Minimum_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_Without_Minimum_2024:
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.state_gross_tax = $1,182.75

#[test]
declaration scope Test_Gross_Tax_At_General_Bracket_Limit_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_At_General_Bracket_Limit_2024:
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.state_gross_tax = $655.50

#[test]
declaration scope Test_Gross_Tax_With_Food_Annuities_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_With_Food_Annuities_2024:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.state_gross_tax = $3,817.40

#[test]
declaration scope Test_Gross_Tax_At_Highest_Bracket_Limits_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_At_Highest_Bracket_Limits_2024:
  definition result.general_taxable_base equals $300,000.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.state_gross_tax = $98,363.50

#[test]
declaration scope Test_Gross_Tax_At_Upper_General_Bracket_Limit_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Gross_Tax_At_Upper_General_Bracket_Limit_2024:
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.state_gross_tax = $10,463.50

```


## Base liquidable general negativa (arts. 48.a, 50.3 y 56.2, párrafo tercero)

```catala
#[test]
declaration scope Test_Minimum_Split_Negative_General_Base_2024:
  output result scope State_gross_tax_2024.StateGrossTax2024

scope Test_Minimum_Split_Negative_General_Base_2024:
  # Sin base liquidable general (negativa por el art. 50.3), el mínimo pasa íntegro
  # a la base del ahorro y la cuota de la base general es cero.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $5,550.00
  assertion result.general_base_gross_tax = $0.00
  # Ahorro: escala del art. 66.1 sobre 10.000 menos escala sobre 5.550 (todo al 9,50 %
  # hasta 6.000 y al 10,50 % el resto): 570 + 420 - 527,25 = 462,75.
  assertion result.savings_base_gross_tax = $462.75
```

```catala
#[test]
declaration scope Test_General_Average_Rate_Negative_Base_2024:
  output result scope State_gross_tax_2024.StateGeneralScale2024

scope Test_General_Average_Rate_Negative_Base_2024:
  # ADR 003 D-5: con base liquidable general negativa (art. 50.3) no hay tipo medio.
  definition result.general_taxable_base equals -$5,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_average_tax_rate = Absent
  assertion result.general_base_gross_tax = $0.00
```


## Frontera explícita de la escala estatal del ahorro de 2024 en 300.000 €

La escala estatal termina el tramo anterior con cuota acumulada de 35.940 € y aplica el 14 % desde 300.000 €. Los dos puntos siguientes comprueban la cuota de escala antes de la minoración del mínimo:

```catala
#[test]
declaration scope Test_Savings_Scale_Rate_At_300000_00_2024:
  output scales scope State_gross_tax_2024.StateSavingsScale2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Savings_Scale_Rate_At_300000_00_2024:
  definition scales.savings_taxable_base equals $300,000.00
  definition scales.minimum_in_savings_base equals $0.00
  definition scale.scale_brackets equals scales.state_savings_scale
  definition scale.base_amount equals $300,000.00
  assertion scale.scale_gross_tax = $35,940.00

#[test]
declaration scope Test_Savings_Scale_Rate_At_300000_01_2024:
  output scales scope State_gross_tax_2024.StateSavingsScale2024
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Savings_Scale_Rate_At_300000_01_2024:
  definition scales.savings_taxable_base equals $300,000.01
  definition scales.minimum_in_savings_base equals $0.00
  definition scale.scale_brackets equals scales.state_savings_scale
  definition scale.base_amount equals $300,000.01
  assertion scale.scale_gross_tax = $35,940.00
```
