> Module Ip_gross_tax
> Using Fiscal_types
> Using Fiscal_math

# W5-IP-17 — Devengo y cuota íntegra: escala estatal del art. 30.2 y escala aprobada por la Comunidad Autónoma

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

### Artículo 29. Devengo del Impuesto.

El Impuesto se devengará el 31 de diciembre de cada año y afectará al patrimonio del cual sea titular el sujeto pasivo en dicha fecha.

### Artículo 30. Cuota íntegra.

La base liquidable del Impuesto será gravada a los tipos de la siguiente escala:

1\. La base liquidable del impuesto será gravada a los tipos de la escala que haya sido aprobada por la Comunidad Autónoma.

2\. Si la Comunidad Autónoma no hubiese aprobado la escala a que se refiere el apartado anterior, la base liquidable del Impuesto será gravada a los tipos de la siguiente escala:

| Base liquidable – Hasta euros | Cuota – Euros | Resto Base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 167.129,45 334.252,88 668.499,75 1.336.999,51 2.673.999,01 5.347.998,03 10.695.996,06 | 0,00 334,26 835,63 2.506,86 8.523,36 25.904,35 71.362,33 183.670,29 | 167.129,45 167.123,43 334.246,87 668.499,76 1.336.999,50 2.673.999,02 5.347.998,03 En adelante | 0,2 0,3 0,5 0,9 1,3 1,7 2,1 3,5 |

3\. En el caso de obligación real de contribuir, la tarifa aplicable será la establecida en el apartado anterior. La misma tarifa será aplicable en el caso de sujetos pasivos no residentes que tributen por obligación personal de contribuir.

```catala-metadata
# Arts. 29 y 30 de la Ley 19/1991: devengo el 31 de diciembre y cuota íntegra del Impuesto sobre el
# Patrimonio. La escala del art. 30.2 se declara como lista de tramos de Fiscal_math y se aplica con
# Fiscal_math.ProgressiveScale; la escala aprobada por la Comunidad Autónoma entra como entrada.
declaration scope IpAccrual:
  # Art. 29 LIP: «El Impuesto se devengará el 31 de diciembre de cada año y afectará al patrimonio
  # del cual sea titular el sujeto pasivo en dicha fecha».
  input tax_year content integer
  output accrual_date content date

declaration scope IpStateScale:
  # Art. 30.1 LIP: «La base liquidable del impuesto será gravada a los tipos de la escala que haya
  # sido aprobada por la Comunidad Autónoma».
  input regional_scale_approved content boolean
  input regional_scale_brackets content list of Fiscal_math.ScaleBracket
  # Art. 30.3 LIP: «En el caso de obligación real de contribuir, la tarifa aplicable será la
  # establecida en el apartado anterior», y lo mismo para los no residentes por obligación personal.
  input taxes_under_real_obligation content boolean
  # Art. 30.3 LIP: «La misma tarifa será aplicable en el caso de sujetos pasivos no residentes que
  # tributen por obligación personal de contribuir».
  input taxpayer_is_non_resident_under_personal_obligation content boolean
  output scale_brackets content list of Fiscal_math.ScaleBracket
  output regional_scale_applied content boolean

declaration scope IpGrossTax:
  # Art. 30.2 LIP: la base liquidable del impuesto, gravada a los tipos de la escala del precepto
  # cuando la Comunidad Autónoma no haya aprobado la suya.
  input liquidable_base content money
  input scale_brackets content list of Fiscal_math.ScaleBracket
  state_scale scope Fiscal_math.ProgressiveScale
  output gross_tax content money
```

```catala
scope IpAccrual:
  definition accrual_date equals Date.of_year_month_day of (tax_year, 12, 31)

scope IpStateScale:
  label regional_scale_when_approved_art_30_1
  definition regional_scale_applied equals regional_scale_approved
  exception regional_scale_when_approved_art_30_1
  definition regional_scale_applied
  under condition taxes_under_real_obligation or taxpayer_is_non_resident_under_personal_obligation
  consequence equals false
  definition scale_brackets equals
    if regional_scale_applied
    then regional_scale_brackets
    else
      [
        Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% };
        Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% };
        Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% };
        Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% };
        Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% };
        Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% };
        Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% };
        Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }
      ]

scope IpGrossTax:
  definition state_scale.scale_brackets equals scale_brackets
  definition state_scale.base_amount equals Money.max of $0, liquidable_base
  definition gross_tax equals state_scale.scale_gross_tax
```
