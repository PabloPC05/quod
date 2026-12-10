> Using Fiscal_math

# Tests de frontera — escala progresiva genérica (`Fiscal_math`)

Cubre `ProgressiveScale` con las tablas del BOE: en cada límite de tramo la cuota calculada debe
coincidir **exactamente** con la columna «Cuota íntegra – Euros» de la tabla, y alrededor de cada
límite (`u - $0.01`, `u`, `u + $0.01`) la cuota debe ser la que resulta de la aritmética de la
escala. Los límites se toman del texto fijado en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`,
no de los umbrales orientativos del backlog.

## 1. Las escalas del BOE que alimentan los tests

Tablas copiadas literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`.

### Artículo 63. Escala general del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta Ley será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | 240.000,00 | 22,50 |
| 300.000,00 | 62.950,75 | En adelante | 24,50 |

### Artículo 65. Escala aplicable a los residentes en el extranjero.

En el caso de los contribuyentes que tuviesen su residencia habitual en el extranjero por concurrir alguna de las circunstancias a las que se refieren el apartado 2 del artículo 8 y el apartado 1 del artículo 10 de esta Ley, las escalas aplicables serán la establecida en el apartado 1 del artículo 63 y la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | En adelante | 22,50 |

### Artículo 66. Tipos de gravamen del ahorro.

1\. La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta ley será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

2\. En el caso de los contribuyentes que tuviesen su residencia habitual en el extranjero por concurrir alguna de las circunstancias a las que se refieren el apartado 2 del artículo 8 y el apartado 1 del artículo 10 de esta ley, la parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta ley será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 19 |
| 6.000,00 | 1.140 | 44.000 | 21 |
| 50.000,00 | 10.380 | 150.000 | 23 |
| 200.000,00 | 44.880 | 100.000 | 27 |
| 300.000,00 | 71.880 | En adelante | 30 |

## 2. Las escalas como datos

Cada escala se declara una sola vez como lista de tramos (`ScaleBracket`); los tests de frontera la
reutilizan, de modo que la tabla del BOE aparece en un único sitio y cualquier errata de
transcripción rompe todos los tests de esa escala. La columna «Cuota íntegra – Euros» **no** se
transcribe: es la que se comprueba.

```catala
declaration scope Art_63_1_Scale:
  output brackets content list of Fiscal_math.ScaleBracket
```

```catala
scope Art_63_1_Scale:
  definition brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Present content $240,000.00 -- applicable_rate: 22.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 24.5% }
  ]
```

```catala
declaration scope Art_65_Second_Scale:
  output brackets content list of Fiscal_math.ScaleBracket
```

```catala
scope Art_65_Second_Scale:
  definition brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]
```

```catala
declaration scope Art_66_1_Savings_Scale:
  output brackets content list of Fiscal_math.ScaleBracket
```

```catala
scope Art_66_1_Savings_Scale:
  definition brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 15% }
  ]
```

```catala
declaration scope Art_66_2_Abroad_Savings_Scale:
  output brackets content list of Fiscal_math.ScaleBracket
```

```catala
scope Art_66_2_Abroad_Savings_Scale:
  definition brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 21% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 23% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 27% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 30% }
  ]
```

## 3. Art. 63.1 — escala general estatal

Límites `$0`, `$12,450.00`, `$20,200.00`, `$35,200.00`, `$60,000.00` y `$300,000.00`; para cada uno,
`u - $0.01`, `u` y `u + $0.01`. En `u = $0` no se evalúa `u - $0.01` porque el art. 50.1 y el
art. 50.2 LIRPF impiden que la base liquidable sea negativa.

```catala
#[test]
declaration scope Test_ProgressiveScale_Art63_Base_0_00:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_0_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_0_01:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_0_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.01
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_12449_99:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_12449_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,449.99
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_12450_00:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_12450_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,450.00
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_12450_01:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_12450_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,450.01
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_20199_99:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_20199_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $20,199.99
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_20200_00:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_20200_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $20,200.00
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_20200_01:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_20200_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $20,200.01
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_35199_99:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_35199_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $35,199.99
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_35200_00:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_35200_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $35,200.00
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_35200_01:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_35200_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $35,200.01
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_59999_99:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_59999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $59,999.99
  assertion scale.scale_gross_tax = $8,950.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_60000_00:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_60000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $60,000.00
  assertion scale.scale_gross_tax = $8,950.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_60000_01:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_60000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $60,000.01
  assertion scale.scale_gross_tax = $8,950.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_299999_99:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_299999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $299,999.99
  assertion scale.scale_gross_tax = $62,950.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_300000_00:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_300000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $300,000.00
  assertion scale.scale_gross_tax = $62,950.75

#[test]
declaration scope Test_ProgressiveScale_Art63_Base_300000_01:
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_300000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $300,000.01
  assertion scale.scale_gross_tax = $62,950.75
```

## 4. Art. 66.1 — escala del ahorro

Límites `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` con la misma rejilla.

```catala
#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_0_00:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_0_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_0_01:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_0_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.01
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_5999_99:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_5999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $5,999.99
  assertion scale.scale_gross_tax = $570.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_6000_00:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_6000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $6,000.00
  assertion scale.scale_gross_tax = $570.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_6000_01:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_6000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $6,000.01
  assertion scale.scale_gross_tax = $570.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_49999_99:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_49999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $49,999.99
  assertion scale.scale_gross_tax = $5,190.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_50000_00:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_50000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $50,000.00
  assertion scale.scale_gross_tax = $5,190.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_50000_01:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_50000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $50,000.01
  assertion scale.scale_gross_tax = $5,190.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_199999_99:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_199999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $199,999.99
  assertion scale.scale_gross_tax = $22,440.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_200000_00:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_200000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $200,000.00
  assertion scale.scale_gross_tax = $22,440.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_200000_01:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_200000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $200,000.01
  assertion scale.scale_gross_tax = $22,440.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_299999_99:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_299999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $299,999.99
  assertion scale.scale_gross_tax = $35,940.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_300000_00:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_300000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $300,000.00
  assertion scale.scale_gross_tax = $35,940.00

#[test]
declaration scope Test_ProgressiveScale_Art66_1_Base_300000_01:
  output holder scope Art_66_1_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_1_Base_300000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $300,000.01
  assertion scale.scale_gross_tax = $35,940.00
```

## 5. Art. 66.2 — escala del ahorro de los residentes en el extranjero

Segunda escala del art. 66, con los mismos límites y la misma rejilla.

```catala
#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_0_00:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_0_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_0_01:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_0_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.01
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_5999_99:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_5999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $5,999.99
  assertion scale.scale_gross_tax = $1,140.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_6000_00:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_6000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $6,000.00
  assertion scale.scale_gross_tax = $1,140.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_6000_01:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_6000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $6,000.01
  assertion scale.scale_gross_tax = $1,140.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_49999_99:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_49999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $49,999.99
  assertion scale.scale_gross_tax = $10,380.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_50000_00:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_50000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $50,000.00
  assertion scale.scale_gross_tax = $10,380.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_50000_01:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_50000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $50,000.01
  assertion scale.scale_gross_tax = $10,380.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_199999_99:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_199999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $199,999.99
  assertion scale.scale_gross_tax = $44,880.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_200000_00:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_200000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $200,000.00
  assertion scale.scale_gross_tax = $44,880.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_200000_01:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_200000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $200,000.01
  assertion scale.scale_gross_tax = $44,880.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_299999_99:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_299999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $299,999.99
  assertion scale.scale_gross_tax = $71,880.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_300000_00:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_300000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $300,000.00
  assertion scale.scale_gross_tax = $71,880.00

#[test]
declaration scope Test_ProgressiveScale_Art66_2_Base_300000_01:
  output holder scope Art_66_2_Abroad_Savings_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art66_2_Base_300000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $300,000.01
  assertion scale.scale_gross_tax = $71,880.00
```

## 6. Art. 65 — segunda escala de los residentes en el extranjero

Límites `$0`, `$12,450.00`, `$20,200.00`, `$35,200.00` y `$60,000.00`; el último tramo es «En
adelante» al 22,50 %, sin el 24,50 % que la escala general añade a partir de `$300,000.00`.

```catala
#[test]
declaration scope Test_ProgressiveScale_Art65_Base_0_00:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_0_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_0_01:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_0_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.01
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_12449_99:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_12449_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,449.99
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_12450_00:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_12450_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,450.00
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_12450_01:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_12450_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,450.01
  assertion scale.scale_gross_tax = $1,182.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_20199_99:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_20199_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $20,199.99
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_20200_00:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_20200_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $20,200.00
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_20200_01:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_20200_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $20,200.01
  assertion scale.scale_gross_tax = $2,112.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_35199_99:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_35199_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $35,199.99
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_35200_00:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_35200_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $35,200.00
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_35200_01:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_35200_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $35,200.01
  assertion scale.scale_gross_tax = $4,362.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_59999_99:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_59999_99:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $59,999.99
  assertion scale.scale_gross_tax = $8,950.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_60000_00:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_60000_00:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $60,000.00
  assertion scale.scale_gross_tax = $8,950.75

#[test]
declaration scope Test_ProgressiveScale_Art65_Base_60000_01:
  output holder scope Art_65_Second_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art65_Base_60000_01:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $60,000.01
  assertion scale.scale_gross_tax = $8,950.75
```

## 7. Estructura de la lista de tramos

### 7.1 Un solo tramo

El primer tramo del art. 63.1 aislado (`$0`, «En adelante», 9,50 %) es una escala de tipo único:
mientras la base no pase de `$12,450.00` su cuota coincide al céntimo con la de la escala general,
y sirve para comprobar que el cálculo no depende del número de tramos.

```catala
declaration scope Single_Bracket_Scale:
  output brackets content list of Fiscal_math.ScaleBracket
```

```catala
scope Single_Bracket_Scale:
  definition brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 9.5% }
  ]
```

```catala
#[test]
declaration scope Test_ProgressiveScale_Single_Bracket_Base_10000:
  output holder scope Single_Bracket_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Single_Bracket_Base_10000:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $10,000.00
  assertion scale.scale_gross_tax = $950.00
```

```catala
#[test]
declaration scope Test_ProgressiveScale_Single_Bracket_Base_0:
  # Base 0 con la lista de un solo tramo.
  output holder scope Single_Bracket_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Single_Bracket_Base_0:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0
  assertion scale.scale_gross_tax = $0
```

### 7.2 Los tramos encadenan

La amplitud de cada tramo («Resto base liquidable») debe llevar al límite del tramo siguiente: todo
techo `bracket_floor + bracket_width` tiene que ser el `bracket_floor` de otro tramo. Es la
aritmética interna de la tabla del BOE y la única condición que el *scope* exige de la lista.

```catala
#[test]
declaration scope Test_ProgressiveScale_Art63_Brackets_Chain:
  output holder scope Art_63_1_Scale
  internal every_ceiling_is_a_floor content boolean

scope Test_ProgressiveScale_Art63_Brackets_Chain:
  definition every_ceiling_is_a_floor equals
    for all bracket among holder.brackets we have
      match bracket.bracket_width with pattern
      -- Absent: true
      -- Present content width:
          exists other among holder.brackets such that
            other.bracket_floor = bracket.bracket_floor + width
  assertion every_ceiling_is_a_floor = true
```

## 8. Redondeo de `money` por operación

`scale_gross_tax` suma importes que ya están redondeados a céntimos uno a uno
(`src/core/fiscal_types.catala_en.md` §4), no redondea una suma exacta. Los límites del §3 no
sufren desviación porque todos los productos de las tablas del BOE son exactos en céntimos; estos
casos fijan el efecto del redondeo fuera de los límites, con la escala general estatal:

```catala
#[test]
declaration scope Test_ProgressiveScale_Art63_Base_12450_04:
  # Un exceso de 4 céntimos en un tramo al 12 % es 0,0048 €: se redondea a $0.00 y la cuota
  # no se mueve respecto de la del límite.
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_12450_04:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,450.04
  assertion scale.scale_gross_tax = $1,182.75
```

```catala
#[test]
declaration scope Test_ProgressiveScale_Art63_Base_12450_05:
  # Un exceso de 5 céntimos al 12 % es 0,006 €: redondeo a céntimos alejándose de cero, $0.01.
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_12450_05:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,450.05
  assertion scale.scale_gross_tax = $1,182.76
```

```catala
#[test]
declaration scope Test_ProgressiveScale_Art63_Base_12450_25:
  # Cuatro céntimos de exceso al 12 % son 0,0048 € por cada céntimo: el tramo aporta $0.03 y no
  # $0.0300, porque se redondea una vez por tramo.
  output holder scope Art_63_1_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Art63_Base_12450_25:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,450.25
  assertion scale.scale_gross_tax = $1,182.78
```

### 8.1 Desviación de un céntimo cuando la amplitud no es un euro entero

Ninguna escala de los arts. 63.1, 65, 66.1 y 66.2 tiene amplitudes con céntimos, así que el modelo
no se desvía del BOE. Si una escala futura las tuviera, varios tramos podrían aportar fracciones de
céntimo y la suma de los importes redondeados diferiría del redondeo de la suma exacta. No hay en
`sources/` ninguna regla de la AEAT que fije ese redondeo y no se inventa (`AGENTS.md` §1.1): el
caso siguiente fija el comportamiento real para que quede a la vista. La escala es artificial (no
es ninguna escala legal); su base `$0.04` reparte `$0.02` al 10 % y `$0.02` al 20 %, es decir
0,006 € exactos, que redondeados una sola vez darían `$0.01` y por tramos dan `$0.00`.

```catala
declaration scope Artificial_Subcent_Scale:
  output brackets content list of Fiscal_math.ScaleBracket
```

```catala
scope Artificial_Subcent_Scale:
  definition brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $0.02 -- applicable_rate: 10% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.02 -- bracket_width: Present content $0.02 -- applicable_rate: 20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.04 -- bracket_width: Absent -- applicable_rate: 30% }
  ]
```

```catala
#[test]
declaration scope Test_ProgressiveScale_Artificial_Subcent_Base_0_04:
  output holder scope Artificial_Subcent_Scale
  output scale scope Fiscal_math.ProgressiveScale

scope Test_ProgressiveScale_Artificial_Subcent_Base_0_04:
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $0.04
  assertion scale.scale_gross_tax = $0.00
```
