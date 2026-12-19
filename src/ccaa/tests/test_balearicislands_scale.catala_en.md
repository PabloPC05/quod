> Using BalearicIslands_scale
> Using Fiscal_math

# Tests de frontera — `BalearicIslands_scale` (W2-IB-01: art. 1 del Decreto Legislativo 1/2014 y arts. 56.2 y 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar autonómico del art. 56.2 LIRPF
(`BalearicIslandsMinimumAllocation`), la escala autonómica del art. 1 con la minoración del
art. 74.1.2.º, la especialidad de las anualidades por alimentos del art. 75 y el tipo medio del art. 74.2
(`BalearicIslandsGeneralScale`), la escala del ahorro del art. 76 (`BalearicIslandsSavingsScale`) y la
suma del art. 73 (`BalearicIslandsGrossTax`).

Umbrales: los límites de tramo del texto fijado (art. 1: `$0`, `$10,000.00`, `$18,000.00`,
`$30,000.00`, `$48,000.00`, `$70,000.00`, `$90,000.00`, `$120,000.00` y `$175,000.00`; art. 76, número
1.º: `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`) y el incremento de `$1,980.00` del
art. 75, que coinciden con los del backlog. Cada umbral `u` se prueba en `u - $0.01`, `u` y
`u + $0.01`, más la base `$0` y `$0.01`; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable
no puede ser negativa (arts. 50.1 y 50.2 LIRPF).

En las tablas del art. 1 y del art. 76, número 1.º, los importes esperados son la columna «Cuota
íntegra» del BOE en cada límite menos la escala del mínimo (o la propia cuota del ahorro), y en
`u ± $0.01` el mismo importe: el incremento por debajo del céntimo desaparece por el redondeo por
tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores se calculan desde la tabla del
BOE, tramo a tramo, no desde el código del módulo. Los porcentajes del backlog (9 %, 11,25 %, 14,25 %,
17,50 %, 19 %, 21,75 %, 22,75 %, 23,75 % y 24,75 %) son el tipo marginal de cada tramo de la tabla y
quedan fijados por los importes de la columna «Cuota íntegra», que es el producto de esos tipos por las
amplitudes del tramo (`docs/ADR/003-convenciones-de-modelado.md` §1.2).

Las dos clases de entrada del ticket se cubren así: `negative_money`, con una base liquidable general
negativa (arts. 48.a y 50.3), una base del ahorro negativa y un mínimo autonómico que no cabe en
ninguna de las dos; y `zero_divisor`, con la base liquidable general, la base del ahorro y el mínimo
autonómico a `$0`, que es el denominador del tipo medio del art. 74.2 y el caso en que la ley no fija
tipo medio (`Absent`, ADR 003 §3.e.4).

## 1. Art. 56.2 LIRPF — reparto del mínimo autonómico entre las dos bases

Mínimo autonómico de `$5,550.00` (mínimo general del contribuyente, sin el 10 % del art. 2 del
Decreto Legislativo 1/2014, fijado en `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §4).

```catala
#[test]
declaration scope Test_W2IB01_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_W2IB01_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_W2IB01_Minimo_Base_General_Igual_Al_Minimo:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_W2IB01_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_W2IB01_Minimo_Base_General_Un_Centimo_Menos_Que_El_Minimo:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_W2IB01_Minimo_Base_General_Un_Centimo_Menos_Que_El_Minimo:
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_W2IB01_Minimo_Base_General_Cero:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_W2IB01_Minimo_Base_General_Cero:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_W2IB01_Minimo_Base_General_Un_Centimo:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_W2IB01_Minimo_Base_General_Un_Centimo:
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.01
  assertion result.regional_minimum_in_savings_base = $5,549.99

#[test]
declaration scope Test_W2IB01_Minimo_Minimo_Mayor_Que_Las_Dos_Bases:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_W2IB01_Minimo_Minimo_Mayor_Que_Las_Dos_Bases:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $1,000.00

#[test]
declaration scope Test_W2IB01_Minimo_Base_General_Negativa:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_W2IB01_Minimo_Base_General_Negativa:
  definition result.general_taxable_base equals -$1,234.56
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_W2IB01_Minimo_Base_Ahorro_Negativa:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_W2IB01_Minimo_Base_Ahorro_Negativa:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals -$500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

```

## 2. Art. 1 — escala autonómica sobre la base liquidable general

Mínimo autonómico de `$5,550.00`, cuya aplicación a la escala es `$499.50` (5.550,00 × 9 %), y
base liquidable general en cada límite `u` en `u - $0.01`, `u` y `u + $0.01`. Los importes
esperados son la columna «Cuota íntegra» del BOE en cada límite menos esos `$499.50`, y coinciden
en los tres puntos porque el incremento de un céntimo desaparece en el redondeo por tramo de
`money` (`src/core/fiscal_math.catala_en.md` §4).

```catala
#[test]
declaration scope Test_W2IB01_General_Base_0_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_0_00:
  # Base `$0`: la escala no grava nada y el mínimo no cabe en la base general.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_W2IB01_General_Base_0_01:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_0_01:
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_W2IB01_General_Base_10000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_10000_menos_001:
  definition result.general_taxable_base equals $9,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $400.50

#[test]
declaration scope Test_W2IB01_General_Base_10000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_10000_00:
  # Cuota acumulada del límite: 900.00 — 10.000,00 × 9,00 % → $900.00; menos escala(5.550,00) = $499.50 → $400.50.
  definition result.general_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $400.50

#[test]
declaration scope Test_W2IB01_General_Base_10000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_10000_mas_001:
  definition result.general_taxable_base equals $10,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $400.50

#[test]
declaration scope Test_W2IB01_General_Base_18000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_18000_menos_001:
  definition result.general_taxable_base equals $17,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,300.50

#[test]
declaration scope Test_W2IB01_General_Base_18000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_18000_00:
  # Cuota acumulada del límite: 1.800,00 — 900,00 + 8.000,00 × 11,25 % → $1,800.00; menos escala(5.550,00) = $499.50 → $1,300.50.
  definition result.general_taxable_base equals $18,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,300.50

#[test]
declaration scope Test_W2IB01_General_Base_18000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_18000_mas_001:
  definition result.general_taxable_base equals $18,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,300.50

#[test]
declaration scope Test_W2IB01_General_Base_30000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_30000_menos_001:
  definition result.general_taxable_base equals $29,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_W2IB01_General_Base_30000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_30000_00:
  # Cuota acumulada del límite: 3.510,00 — 1.800,00 + 12.000,00 × 14,25 % → $3,510.00; menos escala(5.550,00) = $499.50 → $3,010.50.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_W2IB01_General_Base_30000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_30000_mas_001:
  definition result.general_taxable_base equals $30,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_W2IB01_General_Base_48000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_48000_menos_001:
  definition result.general_taxable_base equals $47,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,160.50

#[test]
declaration scope Test_W2IB01_General_Base_48000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_48000_00:
  # Cuota acumulada del límite: 6.660,00 — 3.510,00 + 18.000,00 × 17,50 % → $6,660.00; menos escala(5.550,00) = $499.50 → $6,160.50.
  definition result.general_taxable_base equals $48,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,160.50

#[test]
declaration scope Test_W2IB01_General_Base_48000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_48000_mas_001:
  definition result.general_taxable_base equals $48,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,160.50

#[test]
declaration scope Test_W2IB01_General_Base_70000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_70000_menos_001:
  definition result.general_taxable_base equals $69,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $10,340.50

#[test]
declaration scope Test_W2IB01_General_Base_70000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_70000_00:
  # Cuota acumulada del límite: 10.840,00 — 6.660,00 + 22.000,00 × 19,00 % → $10,840.00; menos escala(5.550,00) = $499.50 → $10,340.50.
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $10,340.50

#[test]
declaration scope Test_W2IB01_General_Base_70000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_70000_mas_001:
  definition result.general_taxable_base equals $70,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $10,340.50

#[test]
declaration scope Test_W2IB01_General_Base_90000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_90000_menos_001:
  definition result.general_taxable_base equals $89,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,690.50

#[test]
declaration scope Test_W2IB01_General_Base_90000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_90000_00:
  # Cuota acumulada del límite: 15.190,00 — 10.840,00 + 20.000,00 × 21,75 % → $15,190.00; menos escala(5.550,00) = $499.50 → $14,690.50.
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,690.50

#[test]
declaration scope Test_W2IB01_General_Base_90000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_90000_mas_001:
  definition result.general_taxable_base equals $90,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,690.50

#[test]
declaration scope Test_W2IB01_General_Base_120000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_120000_menos_001:
  definition result.general_taxable_base equals $119,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $21,515.50

#[test]
declaration scope Test_W2IB01_General_Base_120000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_120000_00:
  # Cuota acumulada del límite: 22.015,00 — 15.190,00 + 30.000,00 × 22,75 % → $22,015.00; menos escala(5.550,00) = $499.50 → $21,515.50.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $21,515.50

#[test]
declaration scope Test_W2IB01_General_Base_120000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_120000_mas_001:
  definition result.general_taxable_base equals $120,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $21,515.50

#[test]
declaration scope Test_W2IB01_General_Base_175000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_175000_menos_001:
  definition result.general_taxable_base equals $174,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $34,578.00

#[test]
declaration scope Test_W2IB01_General_Base_175000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_175000_00:
  # Cuota acumulada del límite: 35.077,50 — 22.015,00 + 55.000,00 × 23,75 % → $35,077.50; menos escala(5.550,00) = $499.50 → $34,578.00.
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $34,578.00

#[test]
declaration scope Test_W2IB01_General_Base_175000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_175000_mas_001:
  definition result.general_taxable_base equals $175,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $34,578.00

#[test]
declaration scope Test_W2IB01_General_Base_200000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_200000_00:
  # Último tramo «En adelante»: 35.077,50 + 25.000,00 × 24,75 % = 41.265,00; menos 499,50 = 40.765,50.
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $40,765.50

#[test]
declaration scope Test_W2IB01_General_Base_Negativa:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_General_Base_Negativa:
  # Base liquidable general negativa (arts. 48.a y 50.3 LIRPF): la escala no aporta nada por debajo de `$0`.
  definition result.general_taxable_base equals -$1,234.56
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

```

## 3. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Con base de `$30,000.00`, mínimo de `$5,550.00` y anualidades de `$10,000.00`: escala(10.000) =
900,00, escala(20.000) = 1.800,00 + 2.000,00 × 14,25 % = 2.085,00 y escala(5.550 + 1.980) =
escala(7.530) = 677,70, luego la cuota es 900,00 + 2.085,00 − 677,70 = 2.307,30. La regla general
daría escala(30.000) − escala(5.550) = 3.510,00 − 499,50 = 3.010,50.

```catala
#[test]
declaration scope Test_W2IB01_Anualidades_Aplica:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Anualidades_Aplica:
  # 900,00 + 2.085,00 − 677,70 = 2.307,30.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,307.30

#[test]
declaration scope Test_W2IB01_Anualidades_Hijos_Con_Derecho_Al_Minimo_Por_Descendientes:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Anualidades_Hijos_Con_Derecho_Al_Minimo_Por_Descendientes:
  # Con derecho al mínimo por descendientes no se aplica el art. 75: 3.510,00 − 499,50.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_W2IB01_Anualidades_Anualidades_Iguales_A_La_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Anualidades_Anualidades_Iguales_A_La_Base:
  # La anualidad no es inferior a la base liquidable general: regla general.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_W2IB01_Anualidades_Anualidades_Un_Centimo_Menos_Que_La_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Anualidades_Anualidades_Un_Centimo_Menos_Que_La_Base:
  # escala(29.999,99) = 1.800,00 + 11.999,99 × 14,25 % = 3.510,00; escala(0,01) = 0,00; 3.510,00 − 677,70 = 2.832,30.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $29,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,832.30

#[test]
declaration scope Test_W2IB01_Anualidades_Anualidades_Cero:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Anualidades_Anualidades_Cero:
  # Sin anualidades satisfechas no hay especialidad: 3.510,00 − 499,50.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_W2IB01_Anualidades_Anualidades_Un_Centimo:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Anualidades_Anualidades_Un_Centimo:
  # escala(0,01) = 0,00 y escala(29.999,99) = 3.510,00: la cuota no se mueve frente al caso anterior.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.01
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,832.30

#[test]
declaration scope Test_W2IB01_Anualidades_Minimo_Incrementado_Mayor_Que_La_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Anualidades_Minimo_Incrementado_Mayor_Que_La_Base:
  # escala(1.000) = 90,00, escala(4.000) = 360,00 y el mínimo incrementado se recorta a la base (5.000): 90,00 + 360,00 − 450,00 = 0,00, sin que la minoración pueda dar un importe negativo.
  definition result.general_taxable_base equals $5,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,000.00
  definition result.food_annuities_to_children equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

```

## 4. Art. 74.2 LIRPF — tipo medio de gravamen general autonómico

El tipo se devuelve como fracción en `[0, 1]` con dos decimales de porcentaje (cuatro de fracción)
y `Absent` cuando no hay base liquidable general.

```catala
#[test]
declaration scope Test_W2IB01_Tipo_Medio_Base_48000:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Tipo_Medio_Base_48000:
  # $6,160.50 ÷ $48,000.00 = 0.128344 → 0.1283 en fracción.
  definition result.general_taxable_base equals $48,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1283

#[test]
declaration scope Test_W2IB01_Tipo_Medio_Base_70000:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Tipo_Medio_Base_70000:
  # $10,340.50 ÷ $70,000.00 = 0.147721 → 0.1477 en fracción.
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1477

#[test]
declaration scope Test_W2IB01_Tipo_Medio_Base_90000:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Tipo_Medio_Base_90000:
  # $14,690.50 ÷ $90,000.00 = 0.163228 → 0.1632 en fracción.
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1632

#[test]
declaration scope Test_W2IB01_Tipo_Medio_Base_120000:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Tipo_Medio_Base_120000:
  # $21,515.50 ÷ $120,000.00 = 0.179296 → 0.1793 en fracción.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1793

#[test]
declaration scope Test_W2IB01_Tipo_Medio_Base_175000:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Tipo_Medio_Base_175000:
  # $34,578.00 ÷ $175,000.00 = 0.197589 → 0.1976 en fracción.
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1976

#[test]
declaration scope Test_W2IB01_Tipo_Medio_Base_0:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Tipo_Medio_Base_0:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_W2IB01_Tipo_Medio_Base_Negativa:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Tipo_Medio_Base_Negativa:
  definition result.general_taxable_base equals -$1,234.56
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent

```

## 5. Art. 76 LIRPF — escala del ahorro

Tabla del texto estatal fijado, sin mínimo autonómico en la base salvo cuando se prueba el número
2.º del artículo.

```catala
#[test]
declaration scope Test_W2IB01_Ahorro_Base_0_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_0_01:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_6000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_6000_menos_001:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_6000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_6000_00:
  # Cuota acumulada: 570,00 — 6.000,00 × 9,5 %.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_6000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_6000_mas_001:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_50000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_50000_menos_001:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_50000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_50000_00:
  # Cuota acumulada: 5.190,00 — 570,00 + 44.000,00 × 10,5 %.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_50000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_50000_mas_001:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_200000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_200000_menos_001:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_200000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_200000_00:
  # Cuota acumulada: 22.440,00 — 5.190,00 + 150.000,00 × 11,5 %.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_200000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_200000_mas_001:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_300000_menos_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_300000_menos_001:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_300000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_300000_00:
  # Cuota acumulada: 35.940,00 — 22.440,00 + 100.000,00 × 13,5 %.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_300000_mas_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_300000_mas_001:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_W2IB01_Ahorro_Base_400000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_400000_00:
  # Último tramo: 35.940,00 + 100.000,00 × 15 % = 50.940,00.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $50,940.00

#[test]
declaration scope Test_W2IB01_Ahorro_Minoracion_Del_Minimo:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Minoracion_Del_Minimo:
  # Art. 76, número 2.º: escala(20.000) = 2.040,00 y escala(5.000) = 475,00 → 1.565,00.
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_minimum_in_savings_base equals $5,000.00
  assertion result.regional_savings_gross_tax = $1,565.00

#[test]
declaration scope Test_W2IB01_Ahorro_Minoracion_Minimo_General:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Minoracion_Minimo_General:
  # 570,00 − 527,25 = 42,75, con escala(5.550) = 5.550,00 × 9,5 % = 527,25.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_W2IB01_Ahorro_Base_Negativa:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Ahorro_Base_Negativa:
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

```

## 6. Art. 73 LIRPF — cuota íntegra autonómica

Suma de las dos cuotas con el reparto del mínimo del art. 56.2 hecho una sola vez.

```catala
#[test]
declaration scope Test_W2IB01_Cuota_Suma:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_W2IB01_Cuota_Suma:
  # El mínimo cabe entero en la base general, así que la base del ahorro no lleva parte del mínimo: 3.010,50 + 5.190,00 = 8.200,50.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $8,200.50

#[test]
declaration scope Test_W2IB01_Cuota_Minimo_Repartido_Entre_Las_Dos_Bases:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_W2IB01_Cuota_Minimo_Repartido_Entre_Las_Dos_Bases:
  # Mínimo de 5.550,00 con base general de 2.000,00: la base general lleva 2.000,00 y el ahorro los 3.550,00 restantes. La cuota general es escala(2.000) − escala(2.000) = 0 y la del ahorro escala(10.000) − escala(3.550) = 990,00 − 337,25 = 652,75.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_gross_tax = $652.75

#[test]
declaration scope Test_W2IB01_Cuota_Sin_Bases:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_W2IB01_Cuota_Sin_Bases:
  # Sin base liquidable general el mínimo pasa íntegro al ahorro, pero el ahorro es cero: no hay cuota.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_W2IB01_Cuota_Solo_Base_Ahorro:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_W2IB01_Cuota_Solo_Base_Ahorro:
  # Párrafo tercero del art. 56.2: el mínimo íntegro (5.550,00) va al ahorro; escala(10.000) − escala(5.550) = 990,00 − 527,25 = 462,75.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_W2IB01_Cuota_Base_General_Negativa:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_W2IB01_Cuota_Base_General_Negativa:
  # La base general negativa no recibe parte del mínimo; el ahorro recibe min(5.550, 5.000) = 5.000 y su cuota es escala(5.000) − escala(5.000) = 0.
  definition result.general_taxable_base equals -$1,234.56
  definition result.savings_taxable_base equals $5,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_W2IB01_Cuota_Minimo_Mayor_Que_Las_Dos_Bases:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_W2IB01_Cuota_Minimo_Mayor_Que_Las_Dos_Bases:
  # El mínimo cubre las dos bases: 5.550,00 > 1.000,00 + 1.000,00, y las dos cuotas de escala se anulan.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_W2IB01_Cuota_Con_Anualidades:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_W2IB01_Cuota_Con_Anualidades:
  # La especialidad del art. 75 llega al total del art. 73: 900,00 + 2.085,00 − 677,70 = 2.307,30.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,307.30
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,307.30

```


## 7. Contrato del llamador — fuera de dominio el signo se conserva

El art. 74.1.2.º resta dos aplicaciones de la misma escala y la ley no le añade la cláusula de no
negatividad que sí lleva el art. 75: la cuota no puede ser negativa porque la parte del mínimo nunca
supera la base a la que se aplica. `regional_minimum_in_general_base` y
`regional_minimum_in_savings_base` no son datos libres del contribuyente: las publica
`BalearicIslandsMinimumAllocation` acotadas a `Money.max of $0, base` y a la base misma (art. 56.2
LIRPF). Un mínimo mayor que la base es un error de quien llama (ADR 003 §4.4), no un supuesto
regulado: el *scope* no lo corrige ni inventa un recorte, y publica el signo para que se vea. Los dos
casos siguientes fijan ese contrato; si alguien añade un `Money.max of $0` arbitrario en la rama
general —donde el texto no lo manda— fallan, y el cambio hay que justificarlo con el BOE.

```catala
#[test]
declaration scope Test_W2IB01_Contrato_Minimo_Por_Encima_De_La_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_W2IB01_Contrato_Minimo_Por_Encima_De_La_Base:
  # Entrada fuera de contrato: base 0,00 y parte del mínimo 0,06, que ningún llamador puede
  # producir. escala(0,06) = 0,06 × 9 % = 0,0054 → 0,01, y la cuota es 0,00 − 0,01 = −0,01.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.06
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = -$0.01

#[test]
declaration scope Test_W2IB01_Contrato_Minimo_De_Ahorro_Por_Encima_De_La_Base:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_W2IB01_Contrato_Minimo_De_Ahorro_Por_Encima_De_La_Base:
  # El mismo contrato en la escala del ahorro: escala(0,06) = 0,06 × 9,5 % = 0,0057 → 0,01, y la
  # cuota es 0,00 − 0,01 = −0,01.
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.06
  assertion result.regional_savings_gross_tax = -$0.01
```
