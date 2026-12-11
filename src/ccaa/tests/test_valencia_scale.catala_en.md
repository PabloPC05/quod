> Using Valencia_scale
> Using Fiscal_math

# Tests de frontera — `Valencia_scale` (W2-CV-01: art. 2 de la Ley 13/1997 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`ValenciaMinimumAllocation`), la escala autonómica del art. 2 de la Ley 13/1997 con la minoración del
art. 74.1.2.º, la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`ValenciaGeneralScale`), la escala del ahorro del art. 76 (`ValenciaSavingsScale`) y la suma del art. 73
(`ValenciaGrossTax`).

Umbrales: los límites de tramo del texto fijado (art. 2.1, cuerpo del artículo con la redacción de 2026:
`$0`, `$12,000.00`, `$22,000.00`, `$32,000.00`, `$42,000.00`, `$52,000.00`, `$62,000.00`, `$72,000.00`,
`$100,000.00`, `$150,000.00` y `$200,000.00`; art. 76, número 1.º: `$0`, `$6,000.00`, `$50,000.00`,
`$200,000.00` y `$300,000.00`) y el incremento de `$1,980.00` del art. 75, que coinciden con los del
backlog. Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0` y `$0.01`; en
`u = $0` no se evalúa `u - $0.01` porque la base liquidable no puede ser negativa (arts. 50.1 y 50.2
LIRPF).

En las tablas de los arts. 2.1 y 76, número 1.º, los importes esperados son la columna «Cuota íntegra»
del BOE en cada límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del céntimo
desaparece por el redondeo por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores se
calculan desde la tabla del BOE, tramo a tramo, no desde el código del módulo.

Los tipos del 8,8 % al 29,35 % del art. 2.1 son los del **cuerpo** del artículo; la nota «Téngase en
cuenta» del texto consolidado, que da otra escala con efectos 1 de enero de 2027, no se transcribe ni se
prueba (`AGENTS.md` §5.10).

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo autonómico de `$6,105.00` (art. 2 bis.1.a) de la Ley 13/1997, mínimo general del contribuyente).

```catala
#[test]
declaration scope Test_CV_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_CV_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CV_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_CV_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $6,105.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CV_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_CV_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $3,105.00

#[test]
declaration scope Test_CV_Minimo_Sin_Base_General:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_CV_Minimo_Sin_Base_General:
  # Párrafo tercero del art. 56.2: «Cuando no exista base liquidable general, el
  # mínimo personal y familiar formará parte de la base liquidable del ahorro».
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,105.00

#[test]
declaration scope Test_CV_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_CV_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  # El resto del mínimo (5.105,00) excede la base del ahorro (500,00): la parte del
  # mínimo en el ahorro es toda la base del ahorro.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_CV_Minimo_Base_General_Negativa:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_CV_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,105.00
```

## 2. Art. 2.1 y art. 74.1.1.º LIRPF — escala general, límite a límite

Sin mínimo que minorar (`regional_minimum_in_general_base` en `$0.00`), la cuota es la de la escala
sobre toda la base y coincide con la columna «Cuota íntegra» del BOE en cada límite.

```catala
#[test]
declaration scope Test_CV_Escala_General_Tabla_Once_Tramos:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Tabla_Once_Tramos:
  # La tabla del art. 2.1 tiene once tramos: los diez «Resto base liquidable» y el
  # último «en adelante».
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion number of result.regional_general_scale = 11

#[test]
declaration scope Test_CV_Escala_General_Base_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Base_0_01:
  # 0,01 × 8,8 % = 0,00088: el tramo aporta $0.00 y la cuota queda en cero.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Escala_General_Limite_12000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_12000_Menos_0_01:
  # 11.999,99 × 8,8 % = 1.055,99912, que redondea a 1.056,00.
  definition result.general_taxable_base equals $11,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,056.00

#[test]
declaration scope Test_CV_Escala_General_Limite_12000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_12000:
  # 12.000 × 8,8 % = 1.056,00.
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,056.00

#[test]
declaration scope Test_CV_Escala_General_Limite_12000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_12000_Mas_0_01:
  # 1.056,00 + 0,01 × 11,7 % = 1.056,00117: el céntimo del tramo superior aporta $0.00.
  definition result.general_taxable_base equals $12,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,056.00

#[test]
declaration scope Test_CV_Escala_General_Limite_22000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_22000_Menos_0_01:
  # 1.056,00 + 9.999,99 × 11,7 % = 1.056,00 + 1.169,99883 → 1.056,00 + 1.170,00.
  definition result.general_taxable_base equals $21,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,226.00

#[test]
declaration scope Test_CV_Escala_General_Limite_22000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_22000:
  # 1.056,00 + 10.000 × 11,7 % = 2.226,00.
  definition result.general_taxable_base equals $22,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,226.00

#[test]
declaration scope Test_CV_Escala_General_Limite_22000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_22000_Mas_0_01:
  # 2.226,00 + 0,01 × 14,6 % = 2.226,00146: el céntimo aporta $0.00.
  definition result.general_taxable_base equals $22,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,226.00

#[test]
declaration scope Test_CV_Escala_General_Limite_32000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_32000_Menos_0_01:
  # 2.226,00 + 9.999,99 × 14,6 % = 2.226,00 + 1.459,99854 → 2.226,00 + 1.460,00.
  definition result.general_taxable_base equals $31,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,686.00

#[test]
declaration scope Test_CV_Escala_General_Limite_32000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_32000:
  # 2.226,00 + 10.000 × 14,6 % = 3.686,00.
  definition result.general_taxable_base equals $32,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,686.00

#[test]
declaration scope Test_CV_Escala_General_Limite_32000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_32000_Mas_0_01:
  # 3.686,00 + 0,01 × 17 % = 3.686,0017: el céntimo aporta $0.00.
  definition result.general_taxable_base equals $32,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,686.00

#[test]
declaration scope Test_CV_Escala_General_Limite_42000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_42000_Menos_0_01:
  # 3.686,00 + 9.999,99 × 17 % = 3.686,00 + 1.699,9983 → 3.686,00 + 1.700,00.
  definition result.general_taxable_base equals $41,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $5,386.00

#[test]
declaration scope Test_CV_Escala_General_Limite_42000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_42000:
  # 3.686,00 + 10.000 × 17 % = 5.386,00.
  definition result.general_taxable_base equals $42,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $5,386.00

#[test]
declaration scope Test_CV_Escala_General_Limite_42000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_42000_Mas_0_01:
  # 5.386,00 + 0,01 × 19,4 % = 5.386,00194: el céntimo aporta $0.00.
  definition result.general_taxable_base equals $42,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $5,386.00

#[test]
declaration scope Test_CV_Escala_General_Limite_52000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_52000_Menos_0_01:
  # 5.386,00 + 9.999,99 × 19,4 % = 5.386,00 + 1.939,99806 → 5.386,00 + 1.940,00.
  definition result.general_taxable_base equals $51,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,326.00

#[test]
declaration scope Test_CV_Escala_General_Limite_52000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_52000:
  # 5.386,00 + 10.000 × 19,4 % = 7.326,00.
  definition result.general_taxable_base equals $52,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,326.00

#[test]
declaration scope Test_CV_Escala_General_Limite_52000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_52000_Mas_0_01:
  # 7.326,00 + 0,01 × 21,9 % = 7.326,00219: el céntimo aporta $0.00.
  definition result.general_taxable_base equals $52,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,326.00

#[test]
declaration scope Test_CV_Escala_General_Limite_62000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_62000_Menos_0_01:
  # 7.326,00 + 9.999,99 × 21,9 % = 7.326,00 + 2.189,99781 → 7.326,00 + 2.190,00.
  definition result.general_taxable_base equals $61,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,516.00

#[test]
declaration scope Test_CV_Escala_General_Limite_62000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_62000:
  # 7.326,00 + 10.000 × 21,9 % = 9.516,00.
  definition result.general_taxable_base equals $62,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,516.00

#[test]
declaration scope Test_CV_Escala_General_Limite_62000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_62000_Mas_0_01:
  # 9.516,00 + 0,01 × 24,4 % = 9.516,00244: el céntimo aporta $0.00.
  definition result.general_taxable_base equals $62,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,516.00

#[test]
declaration scope Test_CV_Escala_General_Limite_72000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_72000_Menos_0_01:
  # 9.516,00 + 9.999,99 × 24,4 % = 9.516,00 + 2.439,99756 → 9.516,00 + 2.440,00.
  definition result.general_taxable_base equals $71,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,956.00

#[test]
declaration scope Test_CV_Escala_General_Limite_72000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_72000:
  # 9.516,00 + 10.000 × 24,4 % = 11.956,00.
  definition result.general_taxable_base equals $72,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,956.00

#[test]
declaration scope Test_CV_Escala_General_Limite_72000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_72000_Mas_0_01:
  # 11.956,00 + 0,01 × 26,1 % = 11.956,00261: el céntimo aporta $0.00.
  definition result.general_taxable_base equals $72,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,956.00

#[test]
declaration scope Test_CV_Escala_General_Limite_100000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_100000_Menos_0_01:
  # 11.956,00 + 27.999,99 × 26,1 % = 11.956,00 + 7.307,99739 → 11.956,00 + 7.308,00.
  definition result.general_taxable_base equals $99,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $19,264.00

#[test]
declaration scope Test_CV_Escala_General_Limite_100000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_100000:
  # 11.956,00 + 28.000 × 26,1 % = 19.264,00.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $19,264.00

#[test]
declaration scope Test_CV_Escala_General_Limite_100000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_100000_Mas_0_01:
  # 19.264,00 + 0,01 × 27,35 % = 19.264,002735: el céntimo aporta $0.00.
  definition result.general_taxable_base equals $100,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $19,264.00

#[test]
declaration scope Test_CV_Escala_General_Limite_150000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_150000_Menos_0_01:
  # 19.264,00 + 49.999,99 × 27,35 % = 19.264,00 + 13.674,99726… → 19.264,00 + 13.675,00.
  definition result.general_taxable_base equals $149,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $32,939.00

#[test]
declaration scope Test_CV_Escala_General_Limite_150000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_150000:
  # 19.264,00 + 50.000 × 27,35 % = 32.939,00.
  definition result.general_taxable_base equals $150,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $32,939.00

#[test]
declaration scope Test_CV_Escala_General_Limite_150000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_150000_Mas_0_01:
  # 32.939,00 + 0,01 × 28,35 % = 32.939,002835: el céntimo aporta $0.00.
  definition result.general_taxable_base equals $150,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $32,939.00

#[test]
declaration scope Test_CV_Escala_General_Limite_200000_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_200000_Menos_0_01:
  # 32.939,00 + 49.999,99 × 28,35 % = 32.939,00 + 14.174,99716… → 32.939,00 + 14.175,00.
  definition result.general_taxable_base equals $199,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $47,114.00

#[test]
declaration scope Test_CV_Escala_General_Limite_200000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_200000:
  # 32.939,00 + 50.000 × 28,35 % = 47.114,00.
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $47,114.00

#[test]
declaration scope Test_CV_Escala_General_Limite_200000_Mas_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Escala_General_Limite_200000_Mas_0_01:
  # Último tramo, «en adelante» al 29,35 %: 0,01 × 29,35 % = 0,002935 y la cuota no se
  # mueve del límite. El primer céntimo que sí aporta es $0.01 sobre 200.000,04.
  definition result.general_taxable_base equals $200,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $47,114.00
```

## 3. Art. 76 LIRPF — escala del ahorro, límite a límite

La Comunidad Valenciana no tiene escala propia para la base del ahorro: la tabla es la del número 1.º del
art. 76 LIRPF, transcrita del texto estatal fijado. Sin mínimo que minorar
(`regional_minimum_in_savings_base` en `$0.00`), la cuota coincide con la columna «Cuota íntegra» del
BOE en cada límite.

```catala
#[test]
declaration scope Test_CV_Escala_Ahorro_Tabla_Cinco_Tramos:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Tabla_Cinco_Tramos:
  # La tabla del art. 76.1.º tiene cinco tramos: los cuatro «Resto base liquidable del
  # ahorro» y el último «En adelante».
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion number of result.regional_savings_scale = 5

#[test]
declaration scope Test_CV_Escala_Ahorro_Base_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Base_0_01:
  # 0,01 × 9,5 % = 0,00095: el tramo aporta $0.00.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_6000_Menos_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_6000_Menos_0_01:
  # 5.999,99 × 9,5 % = 569,99905, que redondea a 570,00.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_6000:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_6000:
  # 6.000 × 9,5 % = 570,00.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_6000_Mas_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_6000_Mas_0_01:
  # 570,00 + 0,01 × 10,5 % = 570,00105: el céntimo aporta $0.00.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_50000_Menos_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_50000_Menos_0_01:
  # 570,00 + 43.999,99 × 10,5 % = 570,00 + 4.619,99895 → 570,00 + 4.620,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_50000:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_50000:
  # 570,00 + 44.000 × 10,5 % = 5.190,00.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_50000_Mas_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_50000_Mas_0_01:
  # 5.190,00 + 0,01 × 11,5 % = 5.190,00115: el céntimo aporta $0.00.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_200000_Menos_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_200000_Menos_0_01:
  # 5.190,00 + 149.999,99 × 11,5 % = 5.190,00 + 17.249,99885 → 5.190,00 + 17.250,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_200000:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_200000:
  # 5.190,00 + 150.000 × 11,5 % = 22.440,00.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_200000_Mas_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_200000_Mas_0_01:
  # 22.440,00 + 0,01 × 13,5 % = 22.440,00135: el céntimo aporta $0.00.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_300000_Menos_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_300000_Menos_0_01:
  # 22.440,00 + 99.999,99 × 13,5 % = 22.440,00 + 13.499,99865 → 22.440,00 + 13.500,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_300000:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_300000:
  # 22.440,00 + 100.000 × 13,5 % = 35.940,00.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CV_Escala_Ahorro_Limite_300000_Mas_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Escala_Ahorro_Limite_300000_Mas_0_01:
  # Último tramo, «En adelante» al 15 %: 0,01 × 15 % = 0,0015 y la cuota no se mueve.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

## 4. Arts. 74.1.2.º y 76.2.º LIRPF — minoración por el mínimo autonómico

Con base de `$30,000.00` y mínimo de `$5,790.00`: escala(30.000) = 2.226,00 + 8.000 × 14,6 % = 3.394,00
y escala(5.790) = 5.790 × 8,8 % = 509,52, luego la cuota es 3.394,00 − 509,52 = 2.884,48.

```catala
#[test]
declaration scope Test_CV_Minoracion_General_Base_30000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Minoracion_General_Base_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,884.48

#[test]
declaration scope Test_CV_Minoracion_General_Base_12000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Minoracion_General_Base_12000:
  # escala(12.000) = 1.056,00 y escala(5.790) = 509,52: la cuota es 546,48.
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $546.48

#[test]
declaration scope Test_CV_Minoracion_General_Base_Igual_Al_Minimo:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Minoracion_General_Base_Igual_Al_Minimo:
  # La escala se aplica dos veces al mismo importe: la cuota es cero.
  definition result.general_taxable_base equals $5,790.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Minoracion_Ahorro_Base_20000:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Minoracion_Ahorro_Base_20000:
  # escala del ahorro(20.000) = 570,00 + 14.000 × 10,5 % = 2.040,00 y
  # escala del ahorro(5.790) = 5.790 × 9,5 % = 550,05: la cuota es 1.489,95.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,790.00
  assertion result.regional_savings_gross_tax = $1,489.95

#[test]
declaration scope Test_CV_Minoracion_Ahorro_Base_Igual_Al_Minimo:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_CV_Minoracion_Ahorro_Base_Igual_Al_Minimo:
  definition result.savings_taxable_base equals $5,790.00
  definition result.regional_minimum_in_savings_base equals $5,790.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 5. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

El tipo se devuelve como fracción en `[0, 1]` con dos decimales de porcentaje (cuatro de fracción) y
`Absent` cuando no hay base liquidable general.

```catala
#[test]
declaration scope Test_CV_Tipo_Medio_Base_30000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Tipo_Medio_Base_30000:
  # 2.884,48 ÷ 30.000,00 = 9,614933… %, que son 0,0961 en fracción.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0961

#[test]
declaration scope Test_CV_Tipo_Medio_Base_12000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Tipo_Medio_Base_12000:
  # 546,48 ÷ 12.000,00 = 4,554 %: el cuarto decimal es 5, no 4.
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0455

#[test]
declaration scope Test_CV_Tipo_Medio_Base_0:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Tipo_Medio_Base_0:
  # Cociente con denominador cero: la ley no define ningún tipo medio.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_CV_Tipo_Medio_Base_Negativa:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Tipo_Medio_Base_Negativa:
  # Base liquidable general negativa: tampoco hay cociente que expresar.
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
```

## 6. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,790.00` y anualidades de `$10,000.00`: escala(10.000) = 880,00,
escala(20.000) = 1.056,00 + 8.000 × 11,7 % = 1.992,00 y escala(5.790 + 1.980) = escala(7.770) =
683,76, luego la cuota es 880,00 + 1.992,00 − 683,76 = 2.188,24.

```catala
#[test]
declaration scope Test_CV_Anualidades_Aplica:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Anualidades_Aplica:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,188.24

#[test]
declaration scope Test_CV_Anualidades_Base_100000:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Anualidades_Base_100000:
  # escala(10.000) = 880,00 y escala(90.000) = 11.956,00 + 18.000 × 26,1 % = 16.654,00;
  # la cuantía total es 17.534,00 y la minoración del mínimo incrementado, 683,76.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $16,850.24

#[test]
declaration scope Test_CV_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Anualidades_Hijos_Con_Derecho_Al_Minimo:
  # «Sin derecho a la aplicación por estos últimos del mínimo por descendientes»:
  # si los hijos tienen ese derecho, no se aplica la especialidad del art. 75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,884.48

#[test]
declaration scope Test_CV_Anualidades_Iguales_A_La_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Anualidades_Iguales_A_La_Base:
  # «Cuando el importe de aquellas sea inferior a la base liquidable general»: con
  # anualidades iguales a la base no hay resto que gravar por separado y no se aplica.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,884.48

#[test]
declaration scope Test_CV_Anualidades_Base_Menos_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Anualidades_Base_Menos_0_01:
  # Un céntimo por debajo de la base del umbral del art. 75: escala(29.999,99) =
  # 2.226,00 + 7.999,99 × 14,6 % → 3.394,00, el resto de 0,01 aporta $0.00 y la
  # minoración es la del mínimo incrementado, 683,76.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $29,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,710.24

#[test]
declaration scope Test_CV_Anualidades_Minimo_Incrementado_Excede_La_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_CV_Anualidades_Minimo_Incrementado_Excede_La_Base:
  # Con base de 3.000,00 y mínimo de 2.500,00 el mínimo incrementado (4.480,00) excede
  # la base: la escala del número 2.º se aplica solo a la base (art. 74.1.2.º, «la parte
  # de la base liquidable general correspondiente al mínimo»). Cuota: 3.000 × 8,8 % =
  # 264,00 menos 264,00 = 0,00, sin resultado negativo.
  definition result.general_taxable_base equals $3,000.00
  definition result.regional_personal_and_family_allowance equals $2,500.00
  definition result.regional_minimum_in_general_base equals $2,500.00
  definition result.food_annuities_to_children equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 7. Art. 73 LIRPF — cuota íntegra autonómica

La cuota íntegra autonómica es la suma de las cuotas de las dos bases liquidables, y el *scope* publica
además cada sumando por separado, que es lo que el art. 80.2 LIRPF necesita para diferenciar el tipo de
cada tipo de renta.

```catala
#[test]
declaration scope Test_CV_Cuota_Integra_General_Y_Ahorro:
  output result scope Valencia_scale.ValenciaGrossTax

scope Test_CV_Cuota_Integra_General_Y_Ahorro:
  # Cuota de la base general de 2.884,48 y de la del ahorro de 1.489,95.
  definition result.general_base_regional_gross_tax equals $2,884.48
  definition result.savings_base_regional_gross_tax equals $1,489.95
  assertion result.regional_general_gross_tax = $2,884.48
  assertion result.regional_savings_gross_tax = $1,489.95
  assertion result.regional_gross_tax = $4,374.43

#[test]
declaration scope Test_CV_Cuota_Integra_Sin_Base_Del_Ahorro:
  output result scope Valencia_scale.ValenciaGrossTax

scope Test_CV_Cuota_Integra_Sin_Base_Del_Ahorro:
  definition result.general_base_regional_gross_tax equals $2,884.48
  definition result.savings_base_regional_gross_tax equals $0.00
  assertion result.regional_general_gross_tax = $2,884.48
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,884.48
```
