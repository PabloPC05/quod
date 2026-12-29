> Module Isd_cantabria_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CB-04 · ISD 2026 · Cantabria · tarifa y selección de base

## `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:695-733`

###### Artículo 6. Tipo de gravamen.

1\. De acuerdo con lo previsto en el artículo 48.1.b) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, y en orden a la aplicación de lo dispuesto en el artículo 21.1 de la Ley 28/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, la cuota íntegra del impuesto se obtendrá aplicando a la base liquidable, calculada según lo dispuesto en el apartado anterior, la escala siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 |  | 7.993,46 | 7,65 |
| 7.993,46 | 611,50 | 7.987,45 | 8,50 |
| 15.980,91 | 1.290,43 | 7.987,45 | 9,35 |
| 23.968,36 | 2.037,26 | 7.987,45 | 10,20 |
| 31.955,81 | 2.851,98 | 7.987,45 | 11,05 |
| 39.943,26 | 3.734,59 | 7.987,46 | 11,90 |
| 47.930,72 | 4.685,10 | 7.987,45 | 12,75 |
| 55.918,17 | 5.703,50 | 7.987,45 | 13,60 |
| 63.905,62 | 6.789,79 | 7.987,45 | 14,45 |
| 71.893,07 | 7.943,98 | 7.987,45 | 15,30 |
| 79.880,52 | 9.166,06 | 39.877,15 | 16,15 |
| 119.757,67 | 15.606,22 | 39.877,16 | 18,70 |
| 159.634,83 | 23.063,25 | 79.754,30 | 21,25 |
| 239.389,13 | 40.011,04 | 159.388,41 | 25,50 |
| 398.777,54 | 80.655,08 | 398.777,54 | 29,75 |
| 797.555,08 | 199.291,40 | en adelante | 34,00 |

2\. Sin perjuicio de lo dispuesto en el apartado anterior, la cuota íntegra del impuesto sobre sucesiones y donaciones en las transmisiones lucrativas “inter vivos” a favor de contribuyentes de los grupos I y II que define el artículo 5 se obtiene como resultado de aplicar a la base liquidable la siguiente escala:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 |  | 50.000 | 1 |
| 50.000 | 500 | 50.000 | 10 |
| 100.000 | 5.500 | 300.000 | 20 |
| 400.000 | 65.500 | en adelante | 30 |

3\. Las donaciones y demás transmisiones “inter vivos” equiparables que se otorguen por un mismo donante a un mismo donatario dentro del plazo de tres años, a contar desde la fecha de cada una, se considerarán como una sola transmisión a los efectos de la liquidación del impuesto. Para determinar la cuota tributaria se aplicará a la base liquidable de la actual adquisición el tipo medio correspondiente a la base liquidable teórica del total de las adquisiciones acumuladas.

Lo dispuesto en el apartado anterior, a efectos de la determinación de la cuota tributaria, será igualmente aplicable a las donaciones y demás transmisiones “inter vivos” equiparables acumulables a la sucesión que se cause por el donante a favor del donatario, siempre que el plazo que medie entre esta y aquellas no exceda de cuatro años.

A estos efectos, se entenderá por base liquidable teórica del total de las adquisiciones acumuladas la suma de las bases liquidables de las donaciones y demás transmisiones “inter vivos” equiparables anteriores y la de la adquisición actual.

4\. A efectos de la aplicación de los tipos de gravamen regulados en este artículo, se asimilarán a los descendientes incluidos en el Grupo II a aquellas personas llamadas a la herencia y pertenecientes a los Grupos III y IV, vinculadas al causante con discapacidad como tutor o curador o guardador de hecho judicialmente declarados o, en este último caso, reconocido administrativamente, protocolizada dicha figura a instancia del causante o que acredite la convivencia con el causante al menos los dos años inmediatamente anteriores a su fallecimiento.

```catala-metadata
declaration scope IsdCantabriaTariff:
  input is_inheritance content boolean
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input inheritance_base content money
  input donation_base content money
  input inheritance_theoretical_base content money
  input donation_theoretical_base content money
  output reduced_taxable_base content money
  output theoretical_taxable_base content money
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money
```

```catala
scope IsdCantabriaTariff:
  assertion if is_inheritance then donation_base = $0 and donation_theoretical_base = $0
            else inheritance_base = $0 and inheritance_theoretical_base = $0

  definition reduced_taxable_base equals
    Money.positive of (if is_inheritance then inheritance_base else donation_base)
  definition theoretical_taxable_base equals
    Money.positive of (if is_inheritance then inheritance_theoretical_base else donation_theoretical_base)

  # ADR 082 §1.5. La cuota fija de cada fila se toma de la segunda columna.

  label general_applicable_scale
  definition applicable_scale equals [
      Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,987.45 -- applicable_rate: 8.50% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $15,980.91 -- bracket_width: Present content $7,987.45 -- applicable_rate: 9.35% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $23,968.36 -- bracket_width: Present content $7,987.45 -- applicable_rate: 10.20% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $31,955.81 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.05% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $39,943.26 -- bracket_width: Present content $7,987.46 -- applicable_rate: 11.90% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $47,930.72 -- bracket_width: Present content $7,987.45 -- applicable_rate: 12.75% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $55,918.17 -- bracket_width: Present content $7,987.45 -- applicable_rate: 13.60% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $63,905.62 -- bracket_width: Present content $7,987.45 -- applicable_rate: 14.45% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $71,893.07 -- bracket_width: Present content $7,987.45 -- applicable_rate: 15.30% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $79,880.52 -- bracket_width: Present content $39,877.15 -- applicable_rate: 16.15% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $119,757.67 -- bracket_width: Present content $39,877.16 -- applicable_rate: 18.70% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $159,634.83 -- bracket_width: Present content $79,754.30 -- applicable_rate: 21.25% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $239,389.13 -- bracket_width: Present content $159,388.41 -- applicable_rate: 25.50% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 29.75% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 34.00% }
    ]

  label general_gross_tax
  definition gross_tax equals
    let base_amount equals decimal of theoretical_taxable_base in
    money of (
      if base_amount < 7993.46 then 0.00 + (base_amount - 0.00) * 7.65%
      else if base_amount < 15980.91 then 611.50 + (base_amount - 7993.46) * 8.50%
      else if base_amount < 23968.36 then 1290.43 + (base_amount - 15980.91) * 9.35%
      else if base_amount < 31955.81 then 2037.26 + (base_amount - 23968.36) * 10.20%
      else if base_amount < 39943.26 then 2851.98 + (base_amount - 31955.81) * 11.05%
      else if base_amount < 47930.72 then 3734.59 + (base_amount - 39943.26) * 11.90%
      else if base_amount < 55918.17 then 4685.10 + (base_amount - 47930.72) * 12.75%
      else if base_amount < 63905.62 then 5703.50 + (base_amount - 55918.17) * 13.60%
      else if base_amount < 71893.07 then 6789.79 + (base_amount - 63905.62) * 14.45%
      else if base_amount < 79880.52 then 7943.98 + (base_amount - 71893.07) * 15.30%
      else if base_amount < 119757.67 then 9166.06 + (base_amount - 79880.52) * 16.15%
      else if base_amount < 159634.83 then 15606.22 + (base_amount - 119757.67) * 18.70%
      else if base_amount < 239389.13 then 23063.25 + (base_amount - 159634.83) * 21.25%
      else if base_amount < 398777.54 then 40011.04 + (base_amount - 239389.13) * 25.50%
      else if base_amount < 797555.08 then 80655.08 + (base_amount - 398777.54) * 29.75%
      else 199291.40 + (base_amount - 797555.08) * 34.00%)

  exception general_applicable_scale
  definition applicable_scale
  under condition is_inheritance = false and (relationship_group = GroupI or relationship_group = GroupII)
  consequence equals [
      Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 1% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 10% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $100,000.00 -- bracket_width: Present content $300,000.00 -- applicable_rate: 20% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $400,000.00 -- bracket_width: Absent -- applicable_rate: 30% }
    ]

  exception general_gross_tax
  definition gross_tax
  under condition is_inheritance = false and (relationship_group = GroupI or relationship_group = GroupII)
  consequence equals
    let base_amount equals decimal of theoretical_taxable_base in
    money of (
      if base_amount < 50000.00 then 0.00 + (base_amount - 0.00) * 1%
      else if base_amount < 100000.00 then 500.00 + (base_amount - 50000.00) * 10%
      else if base_amount < 400000.00 then 5500.00 + (base_amount - 100000.00) * 20%
      else 65500.00 + (base_amount - 400000.00) * 30%)
```
