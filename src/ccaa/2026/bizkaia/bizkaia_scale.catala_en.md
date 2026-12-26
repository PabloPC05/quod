> Module Bizkaia_scale
> Using Fiscal_types
> Using Fiscal_math

```catala-metadata
declaration scope BizkaiaGeneralScale:
  # Art. 75.1: escala de ocho filas. Art. 75.2: tipo medio general en fracción, dos decimales.
  input general_taxable_base content money
  progressive_scale scope Fiscal_math.ProgressiveScale
  output general_scale content list of Fiscal_math.ScaleBracket
  output general_gross_tax content money
  output general_average_tax_rate content optional of decimal

declaration scope BizkaiaSavingsScale:
  # Art. 76.1: escala del ahorro de nueve filas. Art. 76.2: tipo medio del ahorro.
  input savings_taxable_base content money
  progressive_scale scope Fiscal_math.ProgressiveScale
  output savings_scale content list of Fiscal_math.ScaleBracket
  output savings_gross_tax content money
  output savings_average_tax_rate content optional of decimal

declaration scope BizkaiaGrossTax:
  # Art. 74: suma de la escala general, la del ahorro y, cuando proceda, el gravamen especial de
  # la disposición adicional vigesimocuarta. La minoración del art. 77 la aplica W2-BI-17 sobre la
  # parte general: aquí la escala general llega sin minorar.
  input general_gross_tax content money
  input savings_gross_tax content money
  input listed_securities_special_levy content money
  output gross_tax content money
```

## Artículos 74, 75 y 76. Cuota íntegra, escala general y escala del ahorro

Con carácter general, la cuota íntegra será la suma de las siguientes cantidades:

- La resultante de aplicar escala de gravamen del apartado 1 del artículo siguiente a la base liquidable general. Este importe se reducirá conforme a lo previsto en el artículo 77 de esta Norma Foral y en ningún caso podrá resultar negativo.

- La resultante de aplicar la escala de gravamen a que se refiere el apartado 1 del artículo 76 a la base liquidable del ahorro.

- La resultante, cuando proceda, de aplicar lo dispuesto en la disposición adicional vigesimocuarta.

1. La base liquidable general será gravada a los tipos que se indican en la siguiente escala:

| Base liquidable | Cuota íntegra | Resto base liquidable hasta | Tipo aplicable |
| Euros | Euros | Euros | % |
| 0,00 |  | 18.080,00 | 23,00 |
| 18.080,00 | 4.158,40 | 18.080,00 | 28,00 |
| 36.160,00 | 9.220,80 | 18.080,00 | 35,00 |
| 54.240,00 | 15.548,80 | 23.210,00 | 40,00 |
| 77.450,00 | 24.832,80 | 29.810,00 | 45,00 |
| 107.260,00 | 38.247,30 | 35.700,00 | 46,00 |
| 142.960,00 | 54.669,30 | 65.430,00 | 47,00 |
| 208.390,00 | 85.421,40 | En adelante | 49,00 |

2. Se entenderá por tipo medio de gravamen general el resultado de multiplicar por cien el cociente obtenido de dividir la cuota resultante de la aplicación de lo dispuesto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general se expresará con dos decimales.

3. Cuando el tipo medio de gravamen general del contribuyente a que se refiere el apartado anterior resulte superior al tipo general del Impuesto sobre Sociedades, la cuota íntegra se reducirá en la cuantía resultante de aplicar la diferencia entre el citado tipo medio y el tipo general del Impuesto sobre Sociedades al importe de las ganancias patrimoniales que formen parte del rendimiento neto positivo de las actividades económicas.

A efectos de la aplicación de lo dispuesto en el párrafo anterior, del importe de las ganancias patrimoniales se deducirá, en su caso, el de las pérdidas patrimoniales que se hubiesen tenido en cuenta para la determinación del rendimiento neto de la actividad.

1. La base liquidable del ahorro será gravada a los tipos que se indican en la siguiente escala:

| Base liquidable ahorro | Cuota íntegra | Resto base liquidable | Tipo aplicable |
| hasta € | € | hasta € | %. |
| 0,00 | 0,00 | 7.500,00 | 19,00 |
| 7.500,00 | 1.425,00 | 7.500,00 | 20,00 |
| 15.000,00 | 2.925,00 | 15.000,00 | 22,00 |
| 30.000,00 | 6.225,00 | 20.000,00 | 24,00 |
| 50.000,00 | 11.025,00 | 40.000,00 | 25,50 |
| 90.000,00 | 21.225,00 | 30.000,00 | 26,00 |
| 120.000,00 | 29.025,00 | 120.000,00 | 26,50 |
| 240.000,00 | 60.825,00 | 60.000,00 | 27,00 |
| 300.000,00 | 77.025,00 | en adelante | 28,00 |

2. Se entenderá por tipo medio de gravamen del ahorro el resultado de multiplicar por cien el cociente obtenido de dividir la cuota resultante de la aplicación de lo dispuesto en el apartado anterior por la base liquidable del ahorro. El tipo medio de gravamen del ahorro se expresará con dos decimales.

## Implementación

```catala
scope BizkaiaGeneralScale:
  definition general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $18,080.00 -- applicable_rate: 23% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $18,080.00 -- bracket_width: Present content $18,080.00 -- applicable_rate: 28% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $36,160.00 -- bracket_width: Present content $18,080.00 -- applicable_rate: 35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $54,240.00 -- bracket_width: Present content $23,210.00 -- applicable_rate: 40% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $77,450.00 -- bracket_width: Present content $29,810.00 -- applicable_rate: 45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $107,260.00 -- bracket_width: Present content $35,700.00 -- applicable_rate: 46% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $142,960.00 -- bracket_width: Present content $65,430.00 -- applicable_rate: 47% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $208,390.00 -- bracket_width: Absent -- applicable_rate: 49% }
  ]
  definition progressive_scale.scale_brackets equals general_scale
  definition progressive_scale.base_amount equals general_taxable_base
  definition general_gross_tax equals progressive_scale.scale_gross_tax
  definition general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else Present content (Decimal.round_to_decimal of
      ((decimal of general_gross_tax) / (decimal of general_taxable_base)), 4)

scope BizkaiaSavingsScale:
  definition savings_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,500.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,500.00 -- bracket_width: Present content $7,500.00 -- applicable_rate: 20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,000.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 22% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 24% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 25.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 26% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $120,000.00 -- applicable_rate: 26.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $240,000.00 -- bracket_width: Present content $60,000.00 -- applicable_rate: 27% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 28% }
  ]
  definition progressive_scale.scale_brackets equals savings_scale
  definition progressive_scale.base_amount equals savings_taxable_base
  definition savings_gross_tax equals progressive_scale.scale_gross_tax
  definition savings_average_tax_rate equals
    if savings_taxable_base <= $0 then Absent
    else Present content (Decimal.round_to_decimal of
      ((decimal of savings_gross_tax) / (decimal of savings_taxable_base)), 4)

scope BizkaiaGrossTax:
  definition gross_tax equals
    general_gross_tax + savings_gross_tax + listed_securities_special_levy
```
