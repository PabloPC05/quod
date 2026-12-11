> Using Catalonia_scale
> Using Fiscal_math

# Tests de frontera — `Catalonia_scale` (W2-CT-01: art. 611-1 del Decreto Legislativo 1/2024 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`CataloniaMinimumAllocation`), la escala autonómica del art. 611-1 con la minoración del art.
74.1.2.º, la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`CataloniaGeneralScale`), la escala del ahorro del art. 76 (`CataloniaSavingsScale`) y la suma del
art. 73 (`CataloniaGrossTax`).

Umbrales: los de la tabla del texto fijado. Del art. 611-1, los límites de tramo `$0`, `$12,500.00`,
`$22,000.00`, `$33,000.00`, `$53,000.00`, `$90,000.00`, `$120,000.00` y `$175,000.00`, y los importes
de la columna «Resto base liquidable Hasta» —`$12,500.00`, `$9,500.00`, `$11,000.00`, `$20,000.00`,
`$37,000.00`, `$30,000.00` y `$55,000.00`—, que también son importes legales de la tabla y se prueban
como bases; del art. 76, número 1.º, los límites `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y
`$300,000.00` y los restos `$6,000.00`, `$44,000.00`, `$150,000.00` y `$100,000.00`; y el incremento de
`$1,980.00` del art. 75. Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, y la base `$0` en
`$0.00` y `$0.01`; en `$0` no se evalúa `$0 - $0.01` porque la base liquidable no puede ser negativa
(arts. 50.1 y 50.2 LIRPF).

Los importes esperados son la columna «Cuota íntegra» del BOE en cada límite, calculados desde la
tabla tramo a tramo y no desde el código del módulo, y en `u ± $0.01` coinciden con ella: el
incremento por debajo del céntimo desaparece por el redondeo por tramo de `money`
(`src/core/fiscal_math.catala_en.md` §4). Los porcentajes del art. 611-1 (9,50 %, 12,50 %, 16,00 %,
19,00 %, 21,50 %, 23,50 %, 24,50 % y 25,50 %) y los del art. 76 (9,5 %, 10,5 %, 11,5 %, 13,5 % y
15 %) quedan probados por la cuota que producen en cada tramo.

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo autonómico de `$5,550.00` (art. 611-2: «con carácter general, de 5.550 euros anuales»).

```catala
#[test]
declaration scope Test_CT_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_CT_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

```catala
#[test]
declaration scope Test_CT_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_CT_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

```catala
#[test]
declaration scope Test_CT_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_CT_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $2,550.00
```

```catala
#[test]
declaration scope Test_CT_Minimo_Sin_Base_General:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_CT_Minimo_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00
```

```catala
#[test]
declaration scope Test_CT_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_CT_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00
```

```catala
#[test]
declaration scope Test_CT_Minimo_Base_General_Negativa:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_CT_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: una base liquidable general negativa es el supuesto
  # del párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00
```

```catala
#[test]
declaration scope Test_CT_Minimo_Base_Ahorro_Negativa:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_CT_Minimo_Base_Ahorro_Negativa:
  # La base del ahorro no puede ser negativa (arts. 50.1 y 50.2 LIRPF): el suelo
  # de $0 impide que la parte del mínimo que va al ahorro sea negativa.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 2. Art. 611-1 y art. 74.1 LIRPF — escala autonómica de la base liquidable general

Sin mínimo que minorar (`regional_personal_and_family_allowance` y `regional_minimum_in_general_base`
valen `$0`) y sin anualidades por alimentos, la cuota es la columna «Cuota íntegra» del art. 611-1 en
cada límite: `$1,187.50`, `$2,375.00`, `$4,135.00`, `$7,935.00`, `$15,890.00`, `$22,940.00` y
`$36,415.00`.

```catala
#[test]
declaration scope Test_CT_General_Base_0_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_0_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_0_01:
  # 0,01 × 9,50 % = 0,00095, que redondea a cero: la escala es una función
  # escalonada del céntimo.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_12499_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_12499_99:
  definition result.general_taxable_base equals $12,499.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,187.50
```

```catala
#[test]
declaration scope Test_CT_General_Base_12500_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_12500_00:
  definition result.general_taxable_base equals $12,500.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,187.50
```

```catala
#[test]
declaration scope Test_CT_General_Base_12500_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_12500_01:
  definition result.general_taxable_base equals $12,500.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,187.50
```

```catala
#[test]
declaration scope Test_CT_General_Base_21999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_21999_99:
  definition result.general_taxable_base equals $21,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,375.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_22000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_22000_00:
  definition result.general_taxable_base equals $22,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,375.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_22000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_22000_01:
  definition result.general_taxable_base equals $22,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,375.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_32999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_32999_99:
  definition result.general_taxable_base equals $32,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,135.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_33000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_33000_00:
  definition result.general_taxable_base equals $33,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,135.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_33000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_33000_01:
  definition result.general_taxable_base equals $33,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,135.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_52999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_52999_99:
  definition result.general_taxable_base equals $52,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,935.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_53000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_53000_00:
  definition result.general_taxable_base equals $53,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,935.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_53000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_53000_01:
  definition result.general_taxable_base equals $53,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,935.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_89999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_89999_99:
  definition result.general_taxable_base equals $89,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,890.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_90000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_90000_00:
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,890.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_90000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_90000_01:
  definition result.general_taxable_base equals $90,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,890.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_119999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_119999_99:
  definition result.general_taxable_base equals $119,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,940.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_120000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_120000_00:
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,940.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_120000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_120000_01:
  definition result.general_taxable_base equals $120,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,940.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_174999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_174999_99:
  definition result.general_taxable_base equals $174,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $36,415.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_175000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_175000_00:
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $36,415.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_175000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_175000_01:
  definition result.general_taxable_base equals $175,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $36,415.00
```

Los importes de la columna «Resto base liquidable Hasta» son amplitudes del tramo, no bases: se prueban
como bases en el tramo al que pertenecen, con la cuota calculada desde la tabla, para cubrir todos los
importes legales del art. 611-1 con sus dos puntos de frontera.

```catala
#[test]
declaration scope Test_CT_General_Resto_9499_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_9499_99:
  definition result.general_taxable_base equals $9,499.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $902.50
```

```catala
#[test]
declaration scope Test_CT_General_Resto_9500_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_9500_00:
  definition result.general_taxable_base equals $9,500.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $902.50
```

```catala
#[test]
declaration scope Test_CT_General_Resto_9500_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_9500_01:
  definition result.general_taxable_base equals $9,500.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $902.50
```

```catala
#[test]
declaration scope Test_CT_General_Resto_10999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_10999_99:
  definition result.general_taxable_base equals $10,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,045.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_11000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_11000_00:
  definition result.general_taxable_base equals $11,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,045.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_11000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_11000_01:
  definition result.general_taxable_base equals $11,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,045.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_19999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_19999_99:
  definition result.general_taxable_base equals $19,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,125.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_20000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_20000_00:
  definition result.general_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,125.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_20000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_20000_01:
  definition result.general_taxable_base equals $20,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,125.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_36999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_36999_99:
  definition result.general_taxable_base equals $36,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,895.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_37000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_37000_00:
  definition result.general_taxable_base equals $37,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,895.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_37000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_37000_01:
  definition result.general_taxable_base equals $37,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,895.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_29999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_29999_99:
  definition result.general_taxable_base equals $29,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,655.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_30000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_30000_00:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,655.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_30000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_30000_01:
  definition result.general_taxable_base equals $30,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,655.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_54999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_54999_99:
  definition result.general_taxable_base equals $54,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,365.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_55000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_55000_00:
  definition result.general_taxable_base equals $55,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,365.00
```

```catala
#[test]
declaration scope Test_CT_General_Resto_55000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Resto_55000_01:
  definition result.general_taxable_base equals $55,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,365.00
```

## 3. Art. 74.1.2.º LIRPF — minoración por la parte de la base correspondiente al mínimo

La cuota es «escala(base) − escala(parte de la base correspondiente al mínimo)». Con una base de
`$100,000.00` y un mínimo de `$5,550.00`, la escala de la base da `$18,240.00` y la del mínimo
`$527.25`: la cuota es `$17,712.75`, no la escala de la base ya minorada (`$94,450.00`), que daría
`$16,935.75`.

```catala
#[test]
declaration scope Test_CT_General_Minoracion_Del_Minimo:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Minoracion_Del_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,712.75
```

```catala
#[test]
declaration scope Test_CT_General_Minimo_Igual_A_La_Base:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Minimo_Igual_A_La_Base:
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $12,000.00
  definition result.regional_minimum_in_general_base equals $12,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_CT_General_Base_Negativa_Sin_Cuota:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_General_Base_Negativa_Sin_Cuota:
  # Arts. 48.a y 50.3 LIRPF: la escala no grava importe alguno por debajo de $0 y la
  # parte de la base correspondiente al mínimo es $0 (art. 56.2, párrafo tercero).
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 4. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

El tipo es la cuota del apartado 1 dividida por la base liquidable general, como fracción en `[0, 1]`
con cuatro decimales (los dos del porcentaje, ADR 003 §3.e.2), y `Absent` cuando la base es cero o
negativa (ADR 003 §3.e.4).

```catala
#[test]
declaration scope Test_CT_Tipo_Medio_Base_30000:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Tipo_Medio_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1218
```

```catala
#[test]
declaration scope Test_CT_Tipo_Medio_Con_Minimo:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Tipo_Medio_Con_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1771
```

```catala
#[test]
declaration scope Test_CT_Tipo_Medio_Base_0:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Tipo_Medio_Base_0:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

```catala
#[test]
declaration scope Test_CT_Tipo_Medio_Base_Negativa:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

La especialidad exige anualidades del art. 7.k) por importe positivo, hijos sin derecho al mínimo por
descendientes del art. 58 e importe de las anualidades estrictamente inferior a la base liquidable
general. Con una base de `$30,000.00`, anualidades de `$6,000.00` y un mínimo de `$5,550.00`, la cuota
es `escala(6.000) + escala(24.000) − escala(5.550 + 1.980)` = `$570.00 + $2,695.00 − $715.35` =
`$2,549.65`.

```catala
#[test]
declaration scope Test_CT_Anualidades_Aplica:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,549.65
```

```catala
#[test]
declaration scope Test_CT_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # El art. 75 exige que los hijos no tengan derecho al mínimo por descendientes del
  # art. 58: con derecho, se aplica la regla general del art. 74.1.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $3,127.75
```

```catala
#[test]
declaration scope Test_CT_Anualidades_Iguales_A_La_Base:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Anualidades_Iguales_A_La_Base:
  # El precepto exige que el importe de las anualidades sea inferior a la base
  # liquidable general: con anualidades iguales a la base no se aplica.
  definition result.general_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $42.75
```

```catala
#[test]
declaration scope Test_CT_Anualidades_Cero:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Anualidades_Cero:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,127.75
```

```catala
#[test]
declaration scope Test_CT_Anualidades_Sin_Cuota_Negativa:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Anualidades_Sin_Cuota_Negativa:
  # La suma de las dos escalas coincide con la de la base entera, así que la
  # minoración del mínimo incrementado deja la cuota en $0 y el suelo de
  # «sin que pueda resultar negativa» la mantiene ahí.
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $11,000.00
  definition result.regional_minimum_in_general_base equals $11,000.00
  definition result.food_annuities_to_children equals $4,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_CT_Anualidades_Minimo_Incrementado_1979_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Anualidades_Minimo_Incrementado_1979_99:
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $1,979.99
  definition result.regional_minimum_in_general_base equals $1,979.99
  definition result.food_annuities_to_children equals $4,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $763.80
```

```catala
#[test]
declaration scope Test_CT_Anualidades_Minimo_Incrementado_1980_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Anualidades_Minimo_Incrementado_1980_00:
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.00
  definition result.regional_minimum_in_general_base equals $1,980.00
  definition result.food_annuities_to_children equals $4,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $763.80
```

```catala
#[test]
declaration scope Test_CT_Anualidades_Minimo_Incrementado_1980_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_CT_Anualidades_Minimo_Incrementado_1980_01:
  # El incremento de 1.980 euros del art. 75 es exacto: los tres puntos de frontera
  # del mínimo incrementado dan la misma cuota.
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $1,980.01
  definition result.regional_minimum_in_general_base equals $1,980.01
  definition result.food_annuities_to_children equals $4,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $763.80
```

## 6. Art. 76 LIRPF — escala del ahorro

Sin mínimo que minorar, la cuota es la columna «Cuota íntegra» del art. 76, número 1.º, en cada
límite: `$570.00`, `$5,190.00`, `$22,440.00` y `$35,940.00`.

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_0_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_0_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_0_01:
  # 0,01 × 9,5 % = 0,00095, que redondea a cero.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_5999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_5999_99:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_6000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_6000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_6000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_49999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_49999_99:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_50000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_50000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_199999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_199999_99:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_200000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_200000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_200000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_299999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_299999_99:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_300000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Base_300000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Base_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

Los importes de la columna «Resto base liquidable del ahorro» se prueban igual, como bases del tramo al
que pertenecen.

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_43999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_43999_99:
  definition result.savings_taxable_base equals $43,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_44000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_44000_00:
  definition result.savings_taxable_base equals $44,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_44000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_44000_01:
  definition result.savings_taxable_base equals $44,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_149999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_149999_99:
  definition result.savings_taxable_base equals $149,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_150000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_150000_00:
  definition result.savings_taxable_base equals $150,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_150000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_150000_01:
  definition result.savings_taxable_base equals $150,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_99999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_99999_99:
  definition result.savings_taxable_base equals $99,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_100000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_100000_00:
  definition result.savings_taxable_base equals $100,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00
```

```catala
#[test]
declaration scope Test_CT_Ahorro_Resto_100000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Resto_100000_01:
  definition result.savings_taxable_base equals $100,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00
```

Y con un mínimo que minorar, la cuota es `escala(50.000) − escala(5.550)`, que es la lectura del
número 2.º del art. 76: la escala del ahorro se aplica dos veces.

```catala
#[test]
declaration scope Test_CT_Ahorro_Minoracion_Del_Minimo:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_CT_Ahorro_Minoracion_Del_Minimo:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

La cuota íntegra autonómica es la suma de las cuotas de los arts. 74 y 76, y el *scope* publica cada
sumando por separado porque son las magnitudes que el art. 80.2 LIRPF necesita para diferenciar los
tipos de renta (ADR 003 §3.e.5).

```catala
#[test]
declaration scope Test_CT_Cuota_Integra_General_Y_Ahorro:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_CT_Cuota_Integra_General_Y_Ahorro:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,712.75
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $22,902.75
```

```catala
#[test]
declaration scope Test_CT_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_CT_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $747.75
  assertion result.regional_gross_tax = $747.75
```

```catala
#[test]
declaration scope Test_CT_Cuota_Integra_Sin_Base_General:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_CT_Cuota_Integra_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75
```

```catala
#[test]
declaration scope Test_CT_Cuota_Integra_Base_General_Negativa:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_CT_Cuota_Integra_Base_General_Negativa:
  # La base general negativa hace que el mínimo íntegro vaya al ahorro
  # (art. 56.2, párrafo tercero) y la cuota general sea $0.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75
```

```catala
#[test]
declaration scope Test_CT_Cuota_Integra_Con_Anualidades:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_CT_Cuota_Integra_Con_Anualidades:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,549.65
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,589.65
```
