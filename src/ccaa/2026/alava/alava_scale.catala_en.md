> Module Alava_scale
> Using Fiscal_math

```catala-metadata
declaration scope AlavaGeneralScale:
  # Art. 75. Tipo medio en fracción y ajuste separado de la cuota de tarifa.
  input general_taxable_base content money
  input corporate_tax_rate content decimal
  input business_gains_in_positive_net_income content money
  input business_losses_already_deducted content money
  input business_loss_offset content money
  output general_scale content list of Fiscal_math.ScaleBracket
  output general_gross_tax content money
  output general_average_tax_rate content optional of decimal
  output business_tax_reduction content money

declaration scope AlavaSavingsScale:
  # Art. 76. Base no positiva sin cuota ni tipo medio definido.
  input savings_taxable_base content money
  output savings_scale content list of Fiscal_math.ScaleBracket
  output savings_gross_tax content money
  output savings_average_tax_rate content optional of decimal
```

## NF-33-2013 · 2323-2379

Artículo 75. Escala aplicable a la base liquidable general.

1. (16) (24) (28) (29) (32) (37) La base liquidable general será gravada a los tipos que se indican en la siguiente escala:

RESTO

| BASE | BASE |
| CUOTA | TIPO |
| LIQUIDABLE | LIQUIDABLE |
| ÍNTEGRA | APLICABLE |
| GENERAL / | / |
| EUROS | PORCENTAJE |
| HASTA EUROS | HASTA |

EUROS

| 0,00 | 0,00 | 18.080,00 | 23,00 |
| 18.080,00 | 4.158,40 | 18.080,00 | 28,00 |
| 36.160,00 | 9.220,80 | 18.080,00 | 35,00 |
| 54.240,00 | 15.548,80 | 23.210,00 | 40,00 |
| 77.450,00 | 24.832,80 | 29.810,00 | 45,00 |
| 107.260,00 | 38.247,30 | 35.700,00 | 46,00 |
| 142.960,00 | 54.669,30 | 65.430,00 | 47,00 |
| 208.390,00 | 85.421,40 | en adelante | 49,00 |

2. Se entenderá por tipo medio de gravamen general el resultado de multiplicar por cien el cociente obtenido de dividir la cuota resultante de la aplicación de lo dispuesto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general se expresará con dos decimales.

3. Cuando el tipo medio de gravamen general del contribuyente a que se refiere el apartado anterior resulte superior al tipo general del Impuesto sobre Sociedades, la cuota íntegra se reducirá en la cuantía resultante de aplicar la diferencia entre el citado tipo medio y el tipo general del Impuesto sobre Sociedades al importe de las ganancias patrimoniales que formen parte del rendimiento neto positivo de las actividades económicas.

A efectos de la aplicación de lo dispuesto en el párrafo anterior, del importe de las ganancias patrimoniales se deducirá, en su caso, el de las pérdidas patrimoniales que se hubiesen tenido en cuenta para la determinación del rendimiento neto de la actividad.

(29) Además, cuando de acuerdo con lo dispuesto en la normativa del Impuesto sobre Sociedades se compensen saldos negativos de actividades económicas de años anteriores, la diferencia entre el tipo medio de gravamen general y el tipo general del Impuesto sobre Sociedades referido en el primer párrafo de este apartado se aplicará al resultado de minorar el importe de las ganancias patrimoniales que formen parte del rendimiento neto positivo de las actividades económicas en el importe de la compensación aplicada.

Artículo 76. Escala aplicable a la base liquidable del ahorro.

1. (35) La base liquidable del ahorro será gravada a los tipos que se indican en la siguiente escala:

| BASE | RESTO BASE |
| CUOTA | TIPO |
| LIQUIDABLE | LIQUIDABLE/ |
| ÍNTEGRA/ | APLICABLE/ |

DEL AHORRO/ HASTA

| EUROS | PORCENTAJE |
| HASTA EUROS | EUROS |
| 0,00 | 0,00 | 7.500,00 | 19,00 por ciento |
| 7.500,00 | 1.425,00 | 7.500,00 | 20,00 por ciento |
| 15.000,00 | 2.925,00 | 15.000,00 | 22,00 por ciento |
| 30.000,00 | 6.225,00 | 20.000,00 | 24,00 por ciento |
| 50.000,00 | 11.025,00 | 40.000,00 | 25,50 por ciento |
| 90.000,00 | 21.225,00 | 30.000,00 | 26,00 por ciento |
| 120.000,00 | 29.025,00 | 120.000,00 | 26,50 por ciento |
| 240.000,00 | 60.825,00 | 60.000,00 | 27,00 por ciento |
| 300.000,00 | 77.025,00 | en adelante | 28,00 por ciento |

2. Se entenderá por tipo medio de gravamen del ahorro el resultado de multiplicar por cien el cociente obtenido de dividir la cuota resultante de la aplicación de lo dispuesto en el apartado anterior por la base liquidable del ahorro. El tipo medio de gravamen del ahorro se expresará con dos decimales.

## W2-VI-08 · Tarifas general y del ahorro, tipos medios y ajuste por actividad

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope AlavaGeneralScale:
  definition general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $18080.00 -- applicable_rate: 23% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $18080.00 -- bracket_width: Present content $18080.00 -- applicable_rate: 28% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $36160.00 -- bracket_width: Present content $18080.00 -- applicable_rate: 35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $54240.00 -- bracket_width: Present content $23210.00 -- applicable_rate: 40% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $77450.00 -- bracket_width: Present content $29810.00 -- applicable_rate: 45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $107260.00 -- bracket_width: Present content $35700.00 -- applicable_rate: 46% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $142960.00 -- bracket_width: Present content $65430.00 -- applicable_rate: 47% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $208390.00 -- bracket_width: Absent -- applicable_rate: 49% }
  ]
  definition general_gross_tax equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: general_scale
      -- base_amount: Money.max of $0, general_taxable_base
    }).scale_gross_tax
  definition general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else Present content (Decimal.round_to_decimal of
      ((decimal of general_gross_tax) / (decimal of general_taxable_base)), 4)
  definition business_tax_reduction equals
    match general_average_tax_rate with pattern
    -- Absent: $0
    -- Present content rate:
      (let gains equals (positive of business_gains_in_positive_net_income)
         - (positive of business_losses_already_deducted) - (positive of business_loss_offset) in
       $1 * ((Decimal.max of 0.0, gains) * (Decimal.max of 0.0, (rate - corporate_tax_rate))))

scope AlavaSavingsScale:
  definition savings_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7500.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7500.00 -- bracket_width: Present content $7500.00 -- applicable_rate: 20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15000.00 -- bracket_width: Present content $15000.00 -- applicable_rate: 22% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30000.00 -- bracket_width: Present content $20000.00 -- applicable_rate: 24% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50000.00 -- bracket_width: Present content $40000.00 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90000.00 -- bracket_width: Present content $30000.00 -- applicable_rate: 26% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120000.00 -- bracket_width: Present content $120000.00 -- applicable_rate: 26.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $240000.00 -- bracket_width: Present content $60000.00 -- applicable_rate: 27% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300000.00 -- bracket_width: Absent -- applicable_rate: 28% }
  ]
  definition savings_gross_tax equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: savings_scale
      -- base_amount: Money.max of $0, savings_taxable_base
    }).scale_gross_tax
  definition savings_average_tax_rate equals
    if savings_taxable_base <= $0 then Absent
    else Present content (Decimal.round_to_decimal of
      ((decimal of savings_gross_tax) / (decimal of savings_taxable_base)), 4)
```
