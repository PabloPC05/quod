> Module Isd_andalucia_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-AN-07 · ISD 2026 · Andalucía · Tarifa y coeficientes

El expediente acumula una vez las bases previas del art. 30 LISD dentro de
la ventana de cada modalidad. La escala común produce la íntegra teórica.
El coeficiente y el prorrateo conservan la precisión hasta la cuota actual.
Las bonificaciones reciben `current_tax_exact`.

Fuente literal de los artículos y remisiones del contrato (ADR 083 §3).
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`

###### Artículo 37. Tarifa.

La cuota íntegra del impuesto regulada en el artículo 21.1 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se obtendrá aplicando sobre la base liquidable los tipos de gravamen que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 8.000 | 7 |
| 8.000 | 560 | 7.000 | 8 |
| 15.000 | 1.120 | 15.000 | 10 |
| 30.000 | 2.620 | 20.000 | 12 |
| 50.000 | 5.020 | 20.000 | 14 |
| 70.000 | 7.820 | 30.000 | 16 |
| 100.000 | 12.620 | 50.000 | 18 |
| 150.000 | 21.620 | 50.000 | 20 |
| 200.000 | 31.620 | 200.000 | 22 |
| 400.000 | 75.620 | 400.000 | 24 |
| 800.000 | 171.620 | En adelante | 26 |

###### Artículo 38. Cuota tributaria.

1\. La cuota tributaria prevista en el artículo 22.1 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador que corresponda según los siguientes grupos de parentesco:

| Grupos I y II | Grupo III | Grupo IV |
| --- | --- | --- |
| 1,0 | 1,5 | 1,9 |

2\. Estos coeficientes multiplicadores también se aplicarán en los supuestos de equiparaciones recogidos en el artículo 26.

###### Artículo 26. Mejora de las reducciones de la base imponible, coeficientes multiplicadores y bonificaciones de la cuota mediante equiparaciones.

1\. A los efectos establecidos en el apartado 2 de este artículo, se establecen las siguientes equiparaciones:

a) Las parejas o uniones de hecho inscritas en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras administraciones públicas se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptantes.

Se entiende por acogimiento familiar permanente y guarda con fines de adopción los constituidos con arreglo a la Ley 1/1998, de 20 de abril, de los Derechos y la Atención al Menor o norma que la sustituya y las disposiciones del Código Civil.

2\. Las equiparaciones previstas en el presente artículo se aplicarán a:

a) Las reducciones en la base imponible, coeficientes multiplicadores y bonificaciones en la cuota previstas en el Capítulo III del Título I de la presente Ley.

b) Las reducciones en la base imponible previstas en el artículo 20 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

## Interfaz

```catala-metadata
declaration scope IsdAndaluciaInheritanceScale:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  output theoretical_taxable_base content money
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket
  output gross_tax content money

declaration scope IsdAndaluciaInheritanceTariff:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output multiplier_coefficient content decimal
  output current_tax_exact content decimal
  output tax_liability content money

declaration scope IsdAndaluciaDonationScale:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  output theoretical_taxable_base content money
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket
  output gross_tax content money

declaration scope IsdAndaluciaDonationTariff:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output multiplier_coefficient content decimal
  output current_tax_exact content decimal
  output tax_liability content money
```

## Cálculo

```catala
declaration regional_scale content list of Fiscal_math.ScaleBracket
  equals [
  Fiscal_math.ScaleBracket { -- bracket_floor: $0 -- bracket_width: Present content $8,000 -- applicable_rate: 7% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $8,000 -- bracket_width: Present content $7,000 -- applicable_rate: 8% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $15,000 -- bracket_width: Present content $15,000 -- applicable_rate: 10% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $30,000 -- bracket_width: Present content $20,000 -- applicable_rate: 12% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $50,000 -- bracket_width: Present content $20,000 -- applicable_rate: 14% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $70,000 -- bracket_width: Present content $30,000 -- applicable_rate: 16% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $100,000 -- bracket_width: Present content $50,000 -- applicable_rate: 18% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $150,000 -- bracket_width: Present content $50,000 -- applicable_rate: 20% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $200,000 -- bracket_width: Present content $200,000 -- applicable_rate: 22% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $400,000 -- bracket_width: Present content $400,000 -- applicable_rate: 24% };
  Fiscal_math.ScaleBracket { -- bracket_floor: $800,000 -- bracket_width: Absent -- applicable_rate: 26% }
]

declaration coefficient content decimal
  depends on kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup
  equals
    match kinship with pattern
    -- GroupI: 1.0
    -- GroupII: 1.0
    -- GroupIII: 1.5
    -- GroupIV: 1.9

scope IsdAndaluciaInheritanceScale:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  definition theoretical_taxable_base equals
    $1 * ((decimal of reduced_taxable_base) + (decimal of accumulated_previous_taxable_bases))
  definition regional_scale_brackets equals regional_scale
  definition gross_tax equals
    (output of Fiscal_math.ProgressiveScale with {
      -- base_amount: theoretical_taxable_base
      -- scale_brackets: regional_scale_brackets
    }).scale_gross_tax

scope IsdAndaluciaInheritanceTariff:
  assertion reduced_taxable_base >= $0 and reduced_taxable_base <= theoretical_taxable_base
  assertion gross_tax >= $0
  definition multiplier_coefficient equals coefficient of relationship_group

  label proportional_tax
  definition current_tax_exact equals
    (decimal of gross_tax) * multiplier_coefficient
      * (decimal of reduced_taxable_base) / (decimal of theoretical_taxable_base)
  exception proportional_tax
  definition current_tax_exact under condition theoretical_taxable_base = $0
  consequence equals 0.0

  definition tax_liability equals $1 * current_tax_exact

scope IsdAndaluciaDonationScale:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  definition theoretical_taxable_base equals
    $1 * ((decimal of reduced_taxable_base) + (decimal of accumulated_previous_taxable_bases))
  definition regional_scale_brackets equals regional_scale
  definition gross_tax equals
    (output of Fiscal_math.ProgressiveScale with {
      -- base_amount: theoretical_taxable_base
      -- scale_brackets: regional_scale_brackets
    }).scale_gross_tax

scope IsdAndaluciaDonationTariff:
  assertion reduced_taxable_base >= $0 and reduced_taxable_base <= theoretical_taxable_base
  assertion gross_tax >= $0
  definition multiplier_coefficient equals coefficient of relationship_group

  label proportional_tax
  definition current_tax_exact equals
    (decimal of gross_tax) * multiplier_coefficient
      * (decimal of reduced_taxable_base) / (decimal of theoretical_taxable_base)
  exception proportional_tax
  definition current_tax_exact under condition theoretical_taxable_base = $0
  consequence equals 0.0

  definition tax_liability equals $1 * current_tax_exact
```
