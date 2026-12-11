> Using Asturias_scale
> Using Fiscal_math

# Tests de frontera — `Asturias_scale` (W2-AS-01: art. 2 del Decreto Legislativo 2/2014 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`AsturiasMinimumAllocation`), la escala autonómica del art. 2 con la minoración del art. 74.1.2.º,
la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`AsturiasGeneralScale`), la escala del ahorro del art. 76 (`AsturiasSavingsScale`) y la suma del
art. 73 con la composición del mínimo del art. 56.3 (`AsturiasGrossTax`).

Umbrales: los límites de tramo del art. 2 (`$0`, `$12,450.00`, `$17,707.20`, `$33,007.20`,
`$53,407.20`, `$70,000.00`, `$90,000.00` y `$175,000.00`), sus amplitudes (`$12,450.00`,
`$5,257.20`, `$15,300.00`, `$20,400.00`, `$16,592.80`, `$20,000.00` y `$85,000.00`) y los del
art. 76.1.º LIRPF (`$0`, `$6,000.00`, `$44,000.00`, `$50,000.00`, `$150,000.00`, `$200,000.00`,
`$100,000.00` y `$300,000.00`), más `$100,000.00` como base de control. Cada umbral `u` se prueba en
`u - $0.01`, `u` y `u + $0.01`, y `$0` en `$0` y `$0.01`: en `u = $0` no se evalúa `u - $0.01` porque
la base liquidable no puede ser negativa (arts. 50.1 y 50.2 LIRPF).

Los importes esperados están calculados a mano desde las dos tablas del BOE, tramo a tramo, y no
desde el código del módulo. En el art. 2, la columna «Cuota íntegra» cierra al céntimo hasta el
límite de `$53,407.20` y difiere en un céntimo por debajo en `$70,000.00` (`$11,377.61` frente a
11.377,62), `$90,000.00` y `$175,000.00`: es el redondeo por tramo que fija el `ADR 007` §5, con el
caso de control de la base `$70,000.00` y sin mínimo. En las bases intermedias que acumulan las dos
fracciones de céntimo de la tabla (5.257,20 × 12,00 % = 630,864 y 16.592,80 × 21,50 % = 3.567,452) el
modelo se separa igualmente del acumulado exacto: la base `$20,000.00` da `$2,072.35` y no 2.072,36.
En `u ± $0.01` la cuota es la misma que en `u` porque el céntimo adicional, a los tipos de la tabla,
no llega a redondear un céntimo de cuota (`src/core/fiscal_math.catala_en.md` §4.2): la cuota es una
función escalonada del céntimo.

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo autonómico de `$6,105.00` (art. 2 bis.1 del Decreto Legislativo 2/2014, mínimo general del
contribuyente, que publica `Asturias_taxpayer_and_ascendants_minimum`, W2-AS-02).

```catala
#[test]
declaration scope Test_AS_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_AS_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_AS_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_AS_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $6,105.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_AS_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_AS_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $3,105.00

#[test]
declaration scope Test_AS_Minimo_Sin_Base_General:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_AS_Minimo_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,105.00

#[test]
declaration scope Test_AS_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_AS_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $500.00

#[test]
declaration scope Test_AS_Minimo_Base_General_Negativa:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_AS_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el supuesto del
  # párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,105.00
```

## 2. Art. 2 y art. 74.1 LIRPF — escala de la base liquidable general, límites de tramo

Sin mínimo que minorar (`regional_personal_and_family_allowance` y
`regional_minimum_in_general_base` valen `$0`), la cuota es la que resulta de aplicar la tabla del
art. 2 a la base, tramo a tramo.

```catala
#[test]
declaration scope Test_AS_General_Base_0_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AS_General_Base_0_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_0_01:
  # 0,01 × 9,00 % = 0,0009, que redondea a cero.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AS_General_Base_12_449_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_12_449_99:
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_AS_General_Base_12_450_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_12_450_00:
  # 12.450,00 × 9,00 % = 1.120,50, cuota íntegra del primer límite.
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_AS_General_Base_12_450_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_12_450_01:
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_AS_General_Base_17_707_19:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_17_707_19:
  definition result.general_taxable_base equals $17,707.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,751.36

#[test]
declaration scope Test_AS_General_Base_17_707_20:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_17_707_20:
  # 1.120,50 + 5.257,20 × 12,00 % = 1.120,50 + 630,86 = 1.751,36, cuota íntegra del
  # segundo límite con el producto del tramo ya redondeado al céntimo (ADR 007 §5).
  definition result.general_taxable_base equals $17,707.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,751.36

#[test]
declaration scope Test_AS_General_Base_17_707_21:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_17_707_21:
  definition result.general_taxable_base equals $17,707.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,751.36

#[test]
declaration scope Test_AS_General_Base_33_007_19:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_33_007_19:
  definition result.general_taxable_base equals $33,007.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,893.36

#[test]
declaration scope Test_AS_General_Base_33_007_20:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_33_007_20:
  # 1.751,36 + 15.300,00 × 14,00 % = 1.751,36 + 2.142,00 = 3.893,36.
  definition result.general_taxable_base equals $33,007.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,893.36

#[test]
declaration scope Test_AS_General_Base_33_007_21:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_33_007_21:
  definition result.general_taxable_base equals $33,007.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,893.36

#[test]
declaration scope Test_AS_General_Base_53_407_19:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_53_407_19:
  definition result.general_taxable_base equals $53,407.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,810.16

#[test]
declaration scope Test_AS_General_Base_53_407_20:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_53_407_20:
  # 3.893,36 + 20.400,00 × 19,20 % = 3.893,36 + 3.916,80 = 7.810,16: el último límite en
  # que la cuota del modelo coincide al céntimo con la columna del art. 2 (ADR 007 §5).
  definition result.general_taxable_base equals $53,407.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,810.16

#[test]
declaration scope Test_AS_General_Base_53_407_21:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_53_407_21:
  definition result.general_taxable_base equals $53,407.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,810.16

#[test]
declaration scope Test_AS_General_Base_69_999_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_69_999_99:
  definition result.general_taxable_base equals $69,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,377.61

#[test]
declaration scope Test_AS_General_Base_70_000_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_70_000_00:
  # Caso de control del ADR 007 §5: 1.120,50 + 630,86 + 2.142,00 + 3.916,80 +
  # 16.592,80 × 21,50 % = 1.120,50 + 630,86 + 2.142,00 + 3.916,80 + 3.567,45 = 11.377,61,
  # un céntimo por debajo de los 11.377,62 de la columna «Cuota íntegra» del art. 2.
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,377.61

#[test]
declaration scope Test_AS_General_Base_70_000_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_70_000_01:
  definition result.general_taxable_base equals $70,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,377.61

#[test]
declaration scope Test_AS_General_Base_89_999_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_89_999_99:
  definition result.general_taxable_base equals $89,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,877.61

#[test]
declaration scope Test_AS_General_Base_90_000_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_90_000_00:
  # 11.377,61 + 20.000,00 × 22,50 % = 11.377,61 + 4.500,00 = 15.877,61, frente a los
  # 15.877,62 de la columna del BOE (ADR 007 §5).
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,877.61

#[test]
declaration scope Test_AS_General_Base_90_000_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_90_000_01:
  definition result.general_taxable_base equals $90,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,877.61

#[test]
declaration scope Test_AS_General_Base_174_999_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_174_999_99:
  definition result.general_taxable_base equals $174,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $37,127.61

#[test]
declaration scope Test_AS_General_Base_175_000_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_175_000_00:
  # 15.877,61 + 85.000,00 × 25,00 % = 15.877,61 + 21.250,00 = 37.127,61, frente a los
  # 37.127,62 de la columna del BOE (ADR 007 §5).
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $37,127.61

#[test]
declaration scope Test_AS_General_Base_175_000_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_175_000_01:
  definition result.general_taxable_base equals $175,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $37,127.61
```

## 3. Art. 2 — amplitudes de tramo y bases de control

Las amplitudes de la columna «Resto base liquidable» y las cuotas acumuladas que el BOE publica no
son límites de tramo, pero el backlog las declara umbrales: se prueban como base de la escala, en
`u - $0.01`, `u` y `u + $0.01`, con la cuota que sale de aplicar la tabla del art. 2 a esa base.

```catala
#[test]
declaration scope Test_AS_General_Base_5_257_19:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_5_257_19:
  definition result.general_taxable_base equals $5,257.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $473.15

#[test]
declaration scope Test_AS_General_Base_5_257_20:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_5_257_20:
  definition result.general_taxable_base equals $5,257.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $473.15

#[test]
declaration scope Test_AS_General_Base_5_257_21:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_5_257_21:
  definition result.general_taxable_base equals $5,257.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $473.15

#[test]
declaration scope Test_AS_General_Base_15_299_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_15_299_99:
  definition result.general_taxable_base equals $15,299.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,462.50

#[test]
declaration scope Test_AS_General_Base_15_300_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_15_300_00:
  definition result.general_taxable_base equals $15,300.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,462.50

#[test]
declaration scope Test_AS_General_Base_15_300_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_15_300_01:
  definition result.general_taxable_base equals $15,300.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,462.50

#[test]
declaration scope Test_AS_General_Base_16_592_79:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_16_592_79:
  # En el segundo tramo un céntimo de base sí mueve la cuota: el exceso entra al 12,00 % y
  # 1.120,50 + 4.142,79 × 12,00 % = 1.120,50 + 497,1348 → 1.120,50 + 497,13 = 1.617,63, un
  # céntimo menos que con 16.592,80.
  definition result.general_taxable_base equals $16,592.79
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,617.63

#[test]
declaration scope Test_AS_General_Base_16_592_80:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_16_592_80:
  definition result.general_taxable_base equals $16,592.80
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,617.64

#[test]
declaration scope Test_AS_General_Base_16_592_81:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_16_592_81:
  definition result.general_taxable_base equals $16,592.81
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,617.64

#[test]
declaration scope Test_AS_General_Base_19_999_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_19_999_99:
  definition result.general_taxable_base equals $19,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,072.35

#[test]
declaration scope Test_AS_General_Base_20_000_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_20_000_00:
  # 1.120,50 + 630,86 + 2.292,80 × 14,00 % = 1.120,50 + 630,86 + 320,99 = 2.072,35, frente
  # a los 2.072,36 del cálculo acumulado exacto: la divergencia del ADR 007 §5 no se limita
  # a los límites publicados.
  definition result.general_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,072.35

#[test]
declaration scope Test_AS_General_Base_20_000_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_20_000_01:
  definition result.general_taxable_base equals $20,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,072.35

#[test]
declaration scope Test_AS_General_Base_20_399_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_20_399_99:
  definition result.general_taxable_base equals $20,399.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,128.35

#[test]
declaration scope Test_AS_General_Base_20_400_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_20_400_00:
  definition result.general_taxable_base equals $20,400.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,128.35

#[test]
declaration scope Test_AS_General_Base_20_400_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_20_400_01:
  definition result.general_taxable_base equals $20,400.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,128.35

#[test]
declaration scope Test_AS_General_Base_84_999_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_84_999_99:
  definition result.general_taxable_base equals $84,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,752.61

#[test]
declaration scope Test_AS_General_Base_85_000_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_85_000_00:
  definition result.general_taxable_base equals $85,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,752.61

#[test]
declaration scope Test_AS_General_Base_85_000_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_85_000_01:
  definition result.general_taxable_base equals $85,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,752.61

#[test]
declaration scope Test_AS_General_Base_99_999_99:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_99_999_99:
  definition result.general_taxable_base equals $99,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,377.61

#[test]
declaration scope Test_AS_General_Base_100_000_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_100_000_00:
  # 15.877,61 + 10.000,00 × 25,00 % = 15.877,61 + 2.500,00 = 18.377,61.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,377.61

#[test]
declaration scope Test_AS_General_Base_100_000_01:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Base_100_000_01:
  definition result.general_taxable_base equals $100,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,377.61
```

## 4. Art. 74.1.1.º y 74.1.2.º LIRPF — minoración por el mínimo personal y familiar

La cuota es la escala aplicada a la base menos la escala aplicada a la parte de la base que
corresponde al mínimo autonómico.

```catala
#[test]
declaration scope Test_AS_General_Con_Minimo_Base_70_000_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Con_Minimo_Base_70_000_00:
  # 11.377,61 − 6.105,00 × 9,00 % = 11.377,61 − 549,45 = 10.828,16.
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $10,828.16

#[test]
declaration scope Test_AS_General_Con_Minimo_Base_33_007_20:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Con_Minimo_Base_33_007_20:
  # 3.893,36 − 549,45 = 3.343,91.
  definition result.general_taxable_base equals $33,007.20
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,343.91

#[test]
declaration scope Test_AS_General_Minimo_Igual_A_La_Base:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Minimo_Igual_A_La_Base:
  # El mínimo agota la base: 549,45 − 549,45 = 0,00. La cuota no es negativa porque el
  # art. 74.1.2.º solo alcanza a la parte de la base correspondiente al mínimo.
  definition result.general_taxable_base equals $6,105.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AS_General_Minimo_Mayor_Que_La_Base:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_General_Minimo_Mayor_Que_La_Base:
  # Base de 3.000,00 con mínimo de 6.105,00: el art. 56.2 hace que la parte del mínimo que
  # cae en la base general sea la base entera, de modo que la minoración la anula.
  definition result.general_taxable_base equals $3,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $3,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 5. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

La especialidad exige anualidades positivas, hijos sin derecho al mínimo por descendientes del
art. 58 y anualidades inferiores a la base liquidable general.

```catala
#[test]
declaration scope Test_AS_Anualidades_Aplica:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Anualidades_Aplica:
  # Escala(10.000,00) = 900,00; escala(30.000,00) = 1.120,50 + 630,86 + 1.720,99 = 3.472,35;
  # mínimo incrementado: min(5.000,00 + 1.980,00, 40.000,00) = 6.980,00, escala = 628,20.
  # Cuota = 900,00 + 3.472,35 − 628,20 = 3.744,15.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.regional_minimum_in_general_base equals $5,000.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,744.15

#[test]
declaration scope Test_AS_Anualidades_Sin_Derecho_Al_Minimo_Por_Descendientes:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Anualidades_Sin_Derecho_Al_Minimo_Por_Descendientes:
  # Con derecho de los hijos al mínimo por descendientes no hay especialidad:
  # 5.235,98 − 450,00 = 4.785,98.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.regional_minimum_in_general_base equals $5,000.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,785.98

#[test]
declaration scope Test_AS_Anualidades_Iguales_A_La_Base:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Anualidades_Iguales_A_La_Base:
  # «cuando el importe de aquellas sea inferior a la base liquidable general»: con
  # anualidades iguales a la base no procede la especialidad y la cuota es la del art. 74.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.regional_minimum_in_general_base equals $5,000.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,785.98

#[test]
declaration scope Test_AS_Anualidades_Un_Centimo_Menos_Que_La_Base:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Anualidades_Un_Centimo_Menos_Que_La_Base:
  # Frontera inferior del supuesto: 39.999,99 < 40.000,00 y la especialidad sí procede.
  # Escala(39.999,99) = 5.235,98; el resto de la base, 0,01, aporta 0,00; mínimo
  # incrementado 6.980,00 → 628,20. Cuota = 5.235,98 + 0,00 − 628,20 = 4.607,78.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.regional_minimum_in_general_base equals $5,000.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,607.78

#[test]
declaration scope Test_AS_Anualidades_Superiores_A_La_Base:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Anualidades_Superiores_A_La_Base:
  # 10.000,01 > 10.000,00: fuera del supuesto, cuota del art. 74 = 900,00 − 450,00.
  definition result.general_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.regional_minimum_in_general_base equals $5,000.00
  definition result.food_annuities_to_children equals $10,000.01
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $450.00

#[test]
declaration scope Test_AS_Anualidades_Sin_Importe:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Anualidades_Sin_Importe:
  # Sin anualidades satisfechas no hay especialidad: cuota del art. 74.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.regional_minimum_in_general_base equals $5,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,785.98

#[test]
declaration scope Test_AS_Anualidades_Sin_Cuota_Negativa:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Anualidades_Sin_Cuota_Negativa:
  # «sin que pueda resultar negativa como consecuencia de tal minoración»:
  # 1.932,35 + 90,00 − 2.072,35 = −50,00, que se acota a 0,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $20,000.00
  definition result.regional_minimum_in_general_base equals $20,000.00
  definition result.food_annuities_to_children equals $19,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 6. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

Se devuelve como fracción en `[0, 1]` con cuatro decimales (los dos decimales del porcentaje) y
`Absent` cuando la base liquidable general es cero o negativa.

```catala
#[test]
declaration scope Test_AS_Tipo_Medio_Base_70_000_00_Sin_Minimo:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Tipo_Medio_Base_70_000_00_Sin_Minimo:
  # 11.377,61 / 70.000,00 = 0,162537… → 0,1625, es decir, 16,25 %.
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1625
  assertion result.regional_general_gross_tax = $11,377.61

#[test]
declaration scope Test_AS_Tipo_Medio_Base_70_000_00_Con_Minimo:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Tipo_Medio_Base_70_000_00_Con_Minimo:
  # 10.828,16 / 70.000,00 = 0,154688… → 0,1547 (15,47 %).
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1547

#[test]
declaration scope Test_AS_Tipo_Medio_Base_33_007_20:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Tipo_Medio_Base_33_007_20:
  # 3.893,36 / 33.007,20 = 0,117955… → 0,1180 (11,80 %).
  definition result.general_taxable_base equals $33,007.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1180

#[test]
declaration scope Test_AS_Tipo_Medio_Base_100_000_00_Con_Minimo:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Tipo_Medio_Base_100_000_00_Con_Minimo:
  # (18.377,61 − 1.158,90) / 100.000,00 = 17.218,71 / 100.000,00 = 0,1722 (17,22 %).
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $12,770.00
  definition result.regional_minimum_in_general_base equals $12,770.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1722

#[test]
declaration scope Test_AS_Tipo_Medio_Base_0_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Tipo_Medio_Base_0_00:
  # Sin base liquidable general el cociente del art. 74.2 no existe y la ley no fija ningún
  # tipo medio (ADR 003 §3.e.4). Es la clase de entrada zero_divisor del ticket.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AS_Tipo_Medio_Base_Negativa:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_AS_Tipo_Medio_Base_Negativa:
  # Base liquidable general negativa (arts. 48.a y 50.3 LIRPF): no hay cociente ni cuota.
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

## 7. Art. 76 LIRPF — escala de la base liquidable del ahorro, límites de tramo

Sin mínimo repartido a la base del ahorro (`regional_minimum_in_savings_base` = `$0`), la cuota es
la columna «Cuota íntegra» del art. 76.1.º en cada límite.

```catala
#[test]
declaration scope Test_AS_Ahorro_Base_0_00:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_AS_Ahorro_Base_0_01:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_0_01:
  # 0,01 × 9,5 % = 0,00095, que redondea a cero.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_AS_Ahorro_Base_5_999_99:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_5_999_99:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AS_Ahorro_Base_6_000_00:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_6_000_00:
  # 6.000,00 × 9,5 % = 570,00, cuota íntegra del primer límite.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AS_Ahorro_Base_6_000_01:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_6_000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_AS_Ahorro_Base_43_999_99:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_43_999_99:
  definition result.savings_taxable_base equals $43,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00

#[test]
declaration scope Test_AS_Ahorro_Base_44_000_00:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_44_000_00:
  # 570,00 + 44.000,00 × 10,5 % = 570,00 + 4.620,00 = 5.190,00.
  definition result.savings_taxable_base equals $44,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00

#[test]
declaration scope Test_AS_Ahorro_Base_44_000_01:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_44_000_01:
  definition result.savings_taxable_base equals $44,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00

#[test]
declaration scope Test_AS_Ahorro_Base_49_999_99:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_49_999_99:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AS_Ahorro_Base_50_000_00:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_50_000_00:
  # 570,00 + 44.000,00 × 10,5 % = 5.190,00, cuota íntegra del segundo límite.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AS_Ahorro_Base_50_000_01:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_50_000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_AS_Ahorro_Base_99_999_99:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_99_999_99:
  definition result.savings_taxable_base equals $99,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00

#[test]
declaration scope Test_AS_Ahorro_Base_100_000_00:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_100_000_00:
  # 5.190,00 + 50.000,00 × 11,5 % = 5.190,00 + 5.750,00 = 10.940,00.
  definition result.savings_taxable_base equals $100,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00

#[test]
declaration scope Test_AS_Ahorro_Base_100_000_01:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_100_000_01:
  definition result.savings_taxable_base equals $100,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00

#[test]
declaration scope Test_AS_Ahorro_Base_149_999_99:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_149_999_99:
  definition result.savings_taxable_base equals $149,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00

#[test]
declaration scope Test_AS_Ahorro_Base_150_000_00:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_150_000_00:
  # 5.190,00 + 100.000,00 × 11,5 % = 5.190,00 + 11.500,00 = 16.690,00.
  definition result.savings_taxable_base equals $150,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00

#[test]
declaration scope Test_AS_Ahorro_Base_150_000_01:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_150_000_01:
  definition result.savings_taxable_base equals $150,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00

#[test]
declaration scope Test_AS_Ahorro_Base_199_999_99:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_199_999_99:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AS_Ahorro_Base_200_000_00:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_200_000_00:
  # 5.190,00 + 150.000,00 × 11,5 % = 5.190,00 + 17.250,00 = 22.440,00.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AS_Ahorro_Base_200_000_01:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_200_000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_AS_Ahorro_Base_299_999_99:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_299_999_99:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AS_Ahorro_Base_300_000_00:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_300_000_00:
  # 22.440,00 + 100.000,00 × 13,5 % = 22.440,00 + 13.500,00 = 35.940,00.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AS_Ahorro_Base_300_000_01:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Base_300_000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_AS_Ahorro_Con_Minimo_Repartido:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_AS_Ahorro_Con_Minimo_Repartido:
  # Art. 76.2.º: 5.190,00 − 3.105,00 × 9,5 % = 5.190,00 − 294,98 = 4.895,02.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $3,105.00
  assertion result.regional_savings_gross_tax = $4,895.02
```

## 8. Art. 56.3 y 73 LIRPF — composición del mínimo y cuota íntegra autonómica

```catala
#[test]
declaration scope Test_AS_Cuota_General_Y_Ahorro:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_AS_Cuota_General_Y_Ahorro:
  # Base general 70.000,00 con mínimo del contribuyente 6.105,00: 11.377,61 − 549,45 =
  # 10.828,16. Base del ahorro 50.000,00 sin mínimo: 5.190,00. Art. 73: 16.018,16.
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $10,828.16
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $16,018.16

#[test]
declaration scope Test_AS_Cuota_Suma_De_Los_Cuatro_Minimos:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_AS_Cuota_Suma_De_Los_Cuatro_Minimos:
  # Art. 56.3: 6.105,00 + 1.265,00 + 2.400,00 + 3.000,00 = 12.770,00. La base general de
  # 100.000,00 menos el mínimo: 18.377,61 − 1.158,90 = 17.218,71.
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $1,265.00
  definition result.regional_descendants_minimum equals $2,400.00
  definition result.regional_disability_minimum equals $3,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $12,770.00
  assertion result.regional_general_gross_tax = $17,218.71
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $17,218.71

#[test]
declaration scope Test_AS_Cuota_Minimo_Repartido_Entre_Las_Dos_Bases:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_AS_Cuota_Minimo_Repartido_Entre_Las_Dos_Bases:
  # Base general 3.000,00 < mínimo 6.105,00: el mínimo entra en la base general por 3.000,00
  # y los 3.105,00 restantes en la del ahorro. La cuota general se anula; la del ahorro es
  # 5.190,00 − 294,98 = 4.895,02.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $4,895.02
  assertion result.regional_gross_tax = $4,895.02

#[test]
declaration scope Test_AS_Cuota_Sin_Minimos:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_AS_Cuota_Sin_Minimos:
  # Art. 73 con las dos cuotas de escala sin mínimo que minorar: 3.893,36 + 570,00.
  definition result.general_taxable_base equals $33,007.20
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_taxpayer_minimum equals $0.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $0.00
  assertion result.regional_general_gross_tax = $3,893.36
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_gross_tax = $4,463.36

#[test]
declaration scope Test_AS_Cuota_Con_Base_General_Negativa:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_AS_Cuota_Con_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: sin base liquidable general el mínimo pasa íntegro al ahorro y
  # la cuota del ahorro es 990,00 − 581,03 = 408,97.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $408.97
  assertion result.regional_gross_tax = $408.97

#[test]
declaration scope Test_AS_Cuota_Con_Anualidades:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_AS_Cuota_Con_Anualidades:
  # La especialidad del art. 75 atraviesa `AsturiasGrossTax`: 900,00 + 3.472,35 − 628,20.
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_minimum equals $5,000.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $5,000.00
  assertion result.regional_general_gross_tax = $3,744.15
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,744.15
```
