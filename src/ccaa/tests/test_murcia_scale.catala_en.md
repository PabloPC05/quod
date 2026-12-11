> Using Murcia_scale

# Tests de frontera — `Murcia_scale` (W2-MU-01: art. 2 del Decreto Legislativo 1/2010 y arts. 56.2, 73 a 76 LIRPF)

Cubre el reparto del mínimo personal y familiar del art. 56.2 LIRPF (`MurciaMinimumAllocation`), la
escala autonómica del art. 2 con la minoración del art. 74.1.2.º, la especialidad de las anualidades
por alimentos del art. 75 y el tipo medio del art. 74.2 (`MurciaGeneralScale`), la escala del ahorro del
art. 76 con la tabla de `State_gross_tax.StateSavingsScale` (`MurciaSavingsScale`) y la suma del art.
73 (`MurciaGrossTax`).

Umbrales: los límites de tramo del texto fijado (art. 2: `$0`, `$12,450.00`, `$20,200.00`,
`$34,000.00` y `$60,000.00`; art. 76.1.º: `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y
`$300,000.00`) y el incremento de `$1,980.00` del art. 75, que coinciden con los del backlog. Cada
umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0`; en `u = $0` no se evalúa
`u - $0.01` porque la base liquidable no puede ser negativa (arts. 50.1 y 50.2 LIRPF). Los tipos
(`9,50 %`, `11,20 %`, `13,30 %`, `17,90 %`, `22,50 %`, `9,5 %`, `10,5 %`, `11,5 %`, `13,5 %` y `15 %`)
se comprueban con la cuota de cada tramo y con la de una base del último tramo.

En las tablas de los arts. 2 y 76.1.º los importes esperados son la columna «Cuota íntegra» del BOE en
cada límite, y en `u ± $0.01` el mismo importe: el incremento por debajo del céntimo desaparece por el
redondeo por tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Los valores se calculan desde la
tabla del BOE, tramo a tramo, no desde el código del módulo.

## 1. Art. 56.2 LIRPF — reparto del mínimo personal y familiar entre las dos bases

Mínimo estatal de `$5,550.00`, que es el mínimo del contribuyente de los arts. 56.3 y 57.1 LIRPF: la
Región de Murcia no ha aprobado ningún importe que lo incremente o disminuya.

```catala
#[test]
declaration scope Test_MU_Minimo_Base_General_Mayor_Que_El_Minimo:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_MU_Minimo_Base_General_Mayor_Que_El_Minimo:
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  assertion result.minimum_in_general_base = $5,550.00
  assertion result.minimum_in_savings_base = $0.00
```

```catala
#[test]
declaration scope Test_MU_Minimo_Base_General_Igual_Al_Minimo:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_MU_Minimo_Base_General_Igual_Al_Minimo:
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  assertion result.minimum_in_general_base = $5,550.00
  assertion result.minimum_in_savings_base = $0.00
```

```catala
#[test]
declaration scope Test_MU_Minimo_Base_General_Menor_Que_El_Minimo:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_MU_Minimo_Base_General_Menor_Que_El_Minimo:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  assertion result.minimum_in_general_base = $3,000.00
  assertion result.minimum_in_savings_base = $2,550.00
```

```catala
#[test]
declaration scope Test_MU_Minimo_Sin_Base_General:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_MU_Minimo_Sin_Base_General:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $5,550.00
```

```catala
#[test]
declaration scope Test_MU_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_MU_Minimo_Resto_Mayor_Que_La_Base_Del_Ahorro:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  assertion result.minimum_in_general_base = $1,000.00
  assertion result.minimum_in_savings_base = $500.00
```

```catala
#[test]
declaration scope Test_MU_Minimo_Base_General_Negativa:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_MU_Minimo_Base_General_Negativa:
  # Arts. 48.a y 50.3 LIRPF: la base liquidable general negativa es el
  # supuesto del párrafo tercero del art. 56.2 y el mínimo pasa íntegro al ahorro.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $5,550.00
```

```catala
#[test]
declaration scope Test_MU_Minimo_Base_Del_Ahorro_Negativa:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_MU_Minimo_Base_Del_Ahorro_Negativa:
  # Base del ahorro negativa: el resto del mínimo no cabe en ella y la
  # parte del mínimo no puede quedarse en un importe negativo (ADR 003 §4.1).
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00
```

## 2. Art. 2 — escala autonómica sobre la base liquidable general

Sin mínimo que minorar (`minimum_in_general_base` en `$0`), la cuota es la columna «Cuota íntegra» del
art. 2 en cada límite.

```catala
#[test]
declaration scope Test_MU_General_Base_0_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_MU_General_Base_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_0_01:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_MU_General_Base_12449_99:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_12449_99:
  definition result.general_taxable_base equals $12,449.99
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75
```

```catala
#[test]
declaration scope Test_MU_General_Base_12450_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_12450_00:
  definition result.general_taxable_base equals $12,450.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75
```

```catala
#[test]
declaration scope Test_MU_General_Base_12450_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_12450_01:
  definition result.general_taxable_base equals $12,450.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75
```

```catala
#[test]
declaration scope Test_MU_General_Base_20199_99:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_20199_99:
  definition result.general_taxable_base equals $20,199.99
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.75
```

```catala
#[test]
declaration scope Test_MU_General_Base_20200_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_20200_00:
  definition result.general_taxable_base equals $20,200.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.75
```

```catala
#[test]
declaration scope Test_MU_General_Base_20200_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_20200_01:
  definition result.general_taxable_base equals $20,200.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.75
```

```catala
#[test]
declaration scope Test_MU_General_Base_33999_99:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_33999_99:
  definition result.general_taxable_base equals $33,999.99
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,886.15
```

```catala
#[test]
declaration scope Test_MU_General_Base_34000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_34000_00:
  definition result.general_taxable_base equals $34,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,886.15
```

```catala
#[test]
declaration scope Test_MU_General_Base_34000_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_34000_01:
  definition result.general_taxable_base equals $34,000.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,886.15
```

```catala
#[test]
declaration scope Test_MU_General_Base_59999_99:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_59999_99:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,540.15
```

```catala
#[test]
declaration scope Test_MU_General_Base_60000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,540.15
```

```catala
#[test]
declaration scope Test_MU_General_Base_60000_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_60000_01:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,540.15
```

```catala
#[test]
declaration scope Test_MU_General_Base_100000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_100000_00:
  definition result.general_taxable_base equals $100,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,540.15
```

## 3. Art. 74.1.2.º y 74.2 LIRPF — minoración del mínimo y tipo medio

La cuota es `escala(base) − escala(parte de la base correspondiente al mínimo)`; el tipo medio es el
cociente del art. 74.2 como fracción en `[0, 1]` redondeada a cuatro decimales, y `Absent` cuando no
hay base liquidable general.

```catala
#[test]
declaration scope Test_MU_General_Minoracion_Del_Minimo:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Minoracion_Del_Minimo:
  # escala(30.000) = 1.182,75 + 868,00 + 1.303,40 = 3.354,15 y escala(5.550) = 527,25;
  # tipo medio = 2.826,90 ÷ 30.000 = 0,09423 → 0,0942.
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,826.90
  assertion result.regional_general_average_tax_rate = Present content 0.0942
```

```catala
#[test]
declaration scope Test_MU_General_Minimo_Igual_A_La_Base:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Minimo_Igual_A_La_Base:
  # Con el mínimo igual a la base las dos aplicaciones de la escala dan 527,25 y la cuota es
  # cero; el tipo medio es 0,00 y no `Absent`, porque la base liquidable general existe.
  definition result.general_taxable_base equals $5,550.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0
```

```catala
#[test]
declaration scope Test_MU_General_Tipo_Medio_Del_Primer_Tramo:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Tipo_Medio_Del_Primer_Tramo:
  # escala(12.450) = 1.182,75; tipo medio = 1.182,75 ÷ 12.450 = 0,095.
  definition result.general_taxable_base equals $12,450.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75
  assertion result.regional_general_average_tax_rate = Present content 0.095
```

```catala
#[test]
declaration scope Test_MU_General_Sin_Base_Tipo_Medio_Absent:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Sin_Base_Tipo_Medio_Absent:
  # Art. 74.2: sin base liquidable general el cociente no existe y no se inventa un tipo
  # (ADR 003 §3.e.4).
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Absent
```

```catala
#[test]
declaration scope Test_MU_General_Base_Negativa_Tipo_Medio_Absent:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_General_Base_Negativa_Tipo_Medio_Absent:
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF) no se grava y tampoco
  # tiene tipo medio.
  definition result.general_taxable_base equals -$1,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Absent
```

## 4. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

La escala se aplica separadamente a las anualidades y al resto de la base, se minora en la cuota de la
escala sobre el mínimo incrementado en `$1,980.00` y no puede resultar negativa.

```catala
#[test]
declaration scope Test_MU_Anualidades_Anualidades_Aplican:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_Anualidades_Anualidades_Aplican:
  # escala(10.000) = 950,00; escala(20.000) = 1.182,75 + 845,60 = 2.028,35; mínimo
  # incrementado = 7.530,00 y escala = 715,35; cuota = 950,00 + 2.028,35 − 715,35 = 2.263,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,263.00
```

```catala
#[test]
declaration scope Test_MU_Anualidades_Anualidades_Con_Derecho_Al_Minimo_Por_Descendientes:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_Anualidades_Anualidades_Con_Derecho_Al_Minimo_Por_Descendientes:
  # El art. 75 exige que los hijos no tengan derecho al mínimo por descendientes del art. 58:
  # con derecho, se aplica la regla general del art. 74.1 (sección 3).
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,826.90
```

```catala
#[test]
declaration scope Test_MU_Anualidades_Anualidades_Iguales_A_La_Base:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_Anualidades_Anualidades_Iguales_A_La_Base:
  # El precepto exige que las anualidades sean inferiores a la base liquidable general: si son
  # iguales, no hay resto que gravar y se aplica la regla general.
  definition result.general_taxable_base equals $10,000.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $422.75
```

```catala
#[test]
declaration scope Test_MU_Anualidades_Sin_Anualidades:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_Anualidades_Sin_Anualidades:
  # Sin anualidades que satisfacer no hay supuesto de hecho: regla general del art. 74.1.
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,826.90
```

```catala
#[test]
declaration scope Test_MU_Anualidades_Minimo_Incrementado_Sin_Minimo_Que_Minorar:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_Anualidades_Minimo_Incrementado_Sin_Minimo_Que_Minorar:
  # Con la parte de la base correspondiente al mínimo en cero, la minoración del art. 75 es
  # la del mínimo incrementado en 1.980 euros: escala(1.980) = 188,10; cuota = 950,00 + 2.028,35
  # − 188,10 = 2.790,25.
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,790.25
```

```catala
#[test]
declaration scope Test_MU_Anualidades_Suelo_Cero_Art_75:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_Anualidades_Suelo_Cero_Art_75:
  # escala(100) = 9,50; escala(19.900) = 1.182,75 + 834,40 = 2.017,15; mínimo incrementado
  # recortado a la base = 20.000,00 y escala = 2.050,75; la minoración deja −24,10 y el suelo la
  # lleva a 0,00 («sin que pueda resultar negativa como consecuencia de tal minoración»).
  definition result.general_taxable_base equals $20,000.00
  definition result.minimum_in_general_base equals $19,000.00
  definition result.food_annuities_to_children equals $100.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_MU_Anualidades_Suelo_Cero_Por_Debajo_Art_75:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_MU_Anualidades_Suelo_Cero_Por_Debajo_Art_75:
  # El mínimo incrementado (19.980,00) no llega a la base: escala = 2.026,11 y la cuota queda
  # en 9,50 + 2.017,15 − 2.026,11 = 0,54, sin activar el suelo.
  definition result.general_taxable_base equals $20,000.00
  definition result.minimum_in_general_base equals $18,000.00
  definition result.food_annuities_to_children equals $100.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.54
```

## 5. Art. 76 LIRPF — escala del ahorro

La tabla es la del art. 66.1 LIRPF, que publica `State_gross_tax.StateSavingsScale`; la cuota del
número 1.º se minora en la de la escala sobre la parte de la base correspondiente al mínimo (número
2.º).

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_0_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_5999_99:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_5999_99:
  definition result.savings_taxable_base equals $5,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_6000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_6000_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_6000_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_49999_99:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_49999_99:
  definition result.savings_taxable_base equals $49,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_50000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_50000_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_199999_99:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_199999_99:
  definition result.savings_taxable_base equals $199,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_200000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_200000_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_200000_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_299999_99:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_299999_99:
  definition result.savings_taxable_base equals $299,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_300000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_300000_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Base_400000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Base_400000_00:
  definition result.savings_taxable_base equals $400,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $50,940.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Minoracion_Del_Minimo:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Minoracion_Del_Minimo:
  # Art. 76.1.1.º y 2.º: escala(20.000) = 570,00 + 1.470,00 = 2.040,00 y
  # escala(5.000) = 475,00.
  definition result.savings_taxable_base equals $20,000.00
  definition result.minimum_in_savings_base equals $5,000.00
  assertion result.regional_savings_gross_tax = $1,565.00
```

```catala
#[test]
declaration scope Test_MU_Ahorro_Minimo_Igual_A_La_Base:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_MU_Ahorro_Minimo_Igual_A_La_Base:
  # Con la parte del mínimo igual a toda la base del ahorro las dos aplicaciones de la escala
  # dan 95,00 y la cuota es 0,00.
  definition result.savings_taxable_base equals $1,000.00
  definition result.minimum_in_savings_base equals $1,000.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 6. Art. 73 LIRPF — cuota íntegra autonómica

Suma de las dos cuotas con el reparto del mínimo del art. 56.2 hecho una sola vez por
`MurciaGrossTax`.

```catala
#[test]
declaration scope Test_MU_Cuota_Integra_General_Y_Ahorro:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_MU_Cuota_Integra_General_Y_Ahorro:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,826.90
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,866.90
```

```catala
#[test]
declaration scope Test_MU_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_MU_Cuota_Integra_Minimo_Mayor_Que_La_Base_General:
  # Art. 56.2, párrafo segundo: 5.550,00 − 3.000,00 = 2.550,00 pasan a la base del ahorro.
  # La escala general, aplicada dos veces a la misma base, da cuota cero y el ahorro resta
  # 2.040,00 − 242,25 = 1.797,75.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,797.75
  assertion result.regional_gross_tax = $1,797.75
```

```catala
#[test]
declaration scope Test_MU_Cuota_Integra_Sin_Base_General:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_MU_Cuota_Integra_Sin_Base_General:
  # Art. 56.2, párrafo tercero: sin base liquidable general el mínimo pasa íntegro al ahorro
  # y la cuota del ahorro es 2.040,00 − 527,25 = 1.512,75.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75
```

```catala
#[test]
declaration scope Test_MU_Cuota_Integra_Base_General_Negativa:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_MU_Cuota_Integra_Base_General_Negativa:
  # Una base general negativa (arts. 48.a y 50.3 LIRPF) deja el reparto del mínimo en el caso
  # del párrafo tercero del art. 56.2.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,512.75
  assertion result.regional_gross_tax = $1,512.75
```

```catala
#[test]
declaration scope Test_MU_Cuota_Integra_Base_Del_Ahorro_Negativa:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_MU_Cuota_Integra_Base_Del_Ahorro_Negativa:
  # Con la base del ahorro negativa la cuota del art. 76 es cero —la escala no grava por debajo
  # de $0— y la cuota íntegra autonómica es solo la de la base general.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,826.90
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,826.90
```

```catala
#[test]
declaration scope Test_MU_Cuota_Integra_Con_Anualidades:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_MU_Cuota_Integra_Con_Anualidades:
  # La especialidad del art. 75 llega a la suma del art. 73: la cuota general es 2.263,00 y la
  # del ahorro 570,00 + 420,00 = 990,00, luego 3.253,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,263.00
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,253.00
```
