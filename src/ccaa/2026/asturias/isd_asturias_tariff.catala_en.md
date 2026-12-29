> Module Isd_asturias_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

```catala-metadata
declaration scope IsdAsturiasInheritanceScale:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output theoretical_taxable_base content money
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket
  output gross_tax content money

declaration scope IsdAsturiasInheritanceTariff:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  input state_coefficient content decimal
  input state_excess_reduction content money
  output multiplier_coefficient content decimal
  output current_tax_exact content decimal
  output tax_liability content money

declaration scope IsdAsturiasDonationScale:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input public_document_in_time content boolean
  input wealth_excluding_home content money
  input cash_or_article_12_assets content boolean
  input source_and_delivery_proven content boolean
  input additional_decennial_bases content money
  output theoretical_taxable_base content money
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket
  output gross_tax content money

declaration scope IsdAsturiasDonationTariff:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input state_coefficient content decimal
  input state_excess_reduction content money
  output multiplier_coefficient content decimal
  output current_tax_exact content decimal
  output tax_liability content money

declaration scope IsdAsturiasDonationSettlement:
  input current_tax_exact content decimal
  input state_deductions content money
  output net_tax content money
```

###### Artículo 21. Tarifa del impuesto.

La cuota íntegra del impuesto regulada en el artículo 21.1 de la Ley del Impuesto sobre Sucesiones y Donaciones, se obtendrá aplicando sobre la base liquidable los siguientes tipos de gravamen:

1\. Tarifa aplicable con carácter general:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 8.000,00 | 7,65 |
| 8.000,00 | 612,00 | 8.000,00 | 8,50 |
| 16.000,00 | 1.292,00 | 8.000,00 | 9,35 |
| 24.000,00 | 2.040,00 | 8.000,00 | 10,20 |
| 32.000,00 | 2.856,00 | 8.000,00 | 11,05 |
| 40.000,00 | 3.740,00 | 8.000,00 | 11,90 |
| 48.000,00 | 4.692,00 | 8.000,00 | 12,75 |
| 56.000,00 | 5.712,00 | 8.000,00 | 13,60 |
| 64.000,00 | 6.800,00 | 8.000,00 | 14,45 |
| 72.000,00 | 7.956,00 | 8.000,00 | 15,30 |
| 80.000,00 | 9.180,00 | 40.000,00 | 16,15 |
| 120.000,00 | 15.640,00 | 40.000,00 | 18,70 |
| 160.000,00 | 23.120,00 | 80.000,00 | 21,25 |
| 240.000,00 | 40.120,00 | 160.000,00 | 25,50 |
| 400.000,00 | 80.920,00 | 400.000,00 | 31,25 |
| 800.000,00 | 205.920,00 | En adelante | 36,50 |

2\. Tarifa aplicable a las sucesiones de contribuyentes de los Grupos I y II de parentesco:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 56.000,00 | 21,25 |
| 56.000,00 | 11.900,00 | 160.000,00 | 25,50 |
| 216.000,00 | 52.700,00 | 400.000,00 | 31,25 |
| 616.000,00 | 177.700,00 | En adelante | 36,50 |

3\. Tarifa aplicable a las donaciones a favor de contribuyentes de los grupos I y II de parentesco que estén en todo caso formalizadas en documento público antes de que expire el plazo de autoliquidación del impuesto:

| Base liquidable (Hasta euros) | Cuota íntegra (Euros) | Resto base liquidable (Hasta euros) | Tipo aplicable (Porcentaje) |
| --- | --- | --- | --- |
|  |  | 150 000,00 | 2,00 |
| 150 000,00 | 3 000,00 | 150 000,00 | 15,00 |
| 300 000,00 | 25 500,00 | 150 000,00 | 25,00 |
| 450 000,00 | 63 000,00 | 150 000,00 | 30,00 |
| 600 000,00 | 108 000,00 | En adelante | 36,50 |

La presente tarifa resultará de aplicación siempre que el patrimonio del donatario a la fecha de la donación no sea superior a 402 678,11 euros, con exclusión de la vivienda habitual.

Cuando dentro del plazo de diez años se otorgue más de una donación por parte de un donante a un mismo donatario, se considerarán como una sola transmisión a los efectos de la liquidación del impuesto.

Cuando los bienes donados consistan en metálico o en cualquiera de los contemplados en el artículo 12 de la Ley del Impuesto sobre el Patrimonio, deberá justificarse la procedencia de los bienes que el donante transmite y los medios efectivos en virtud de los cuales se produce la entrega de lo donado.

###### Artículo 22. Coeficientes del patrimonio preexistente.

1\. En el caso de adquisiciones «mortis causa», los coeficientes multiplicadores aplicables a la cuota íntegra en función de la cuantía del patrimonio preexistente serán los siguientes para el Grupo I:

|  |  |
| --- | --- |
| Patrimonio preexistente – Euros | Grupo I |
| De 0 a 402.678,11 | 0,0000 |
| De más de 402.678,11 a 2.007.380,43 | 0,0200 |
| De más de 2.007.380,43 a 4.020.770,98 | 0,0300 |
| Más de 4.020.770,98 | 0,0400 |

2\. En lo demás resultará de aplicación lo establecido en el artículo 22 de la Ley del Impuesto sobre Sucesiones y Donaciones.

###### Artículo 24. Régimen de equiparaciones.

1\. A los efectos de las reducciones en la base imponible previstas en el artículo 20 de la Ley del Impuesto sobre Sucesiones y Donaciones, se establecen las siguientes equiparaciones:

a) Las parejas estables definidas en los términos de la Ley del Principado de Asturias 4/2002, de 23 de mayo, de Parejas Estables, se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente o preadoptivo se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente o preadoptivo se equipararán a los adoptantes.

2\. Se entiende por acogimiento familiar permanente o preadoptivo el constituido con arreglo a la Ley 1/1995, de 27 de enero, de Protección del Menor, y a las disposiciones del Código Civil.

3\. Las mencionadas equiparaciones regirán también para la aplicación de los coeficientes multiplicadores a que se refiere el artículo 22 de la citada Ley del Impuesto sobre Sucesiones y Donaciones.

```catala
# Las amplitudes completas de las tres escalas dan cuotas exactas en céntimos.
declaration general_scale content list of Fiscal_math.ScaleBracket
  equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $8,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $16,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $32,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $40,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $56,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $64,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $72,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $80,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $160,000.00 -- bracket_width: Present content $80,000.00 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $240,000.00 -- bracket_width: Present content $160,000.00 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $400,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 31.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Absent -- applicable_rate: 36.50% }
  ]

declaration special_gift_scale content boolean
  depends on original_group content Isd_state_tariff_and_tax.IsdRelationshipGroup,
    documented content boolean, wealth content money,
    requires_proof content boolean, proven content boolean
  equals (original_group = GroupI or original_group = GroupII)
    and documented and wealth <= $402,678.11 and (not requires_proof or proven)

# ADR 083 §1. El cociente se calcula después de la corrección del exceso.
declaration current_tax content decimal
  depends on gross content money, coefficient content decimal, excess content money,
    current_base content money, total_base content money
  equals
    if total_base = $0 then 0.0
    else
      let corrected equals Decimal.max of 0.0,
        ((decimal of gross) * coefficient - (decimal of excess)) in
      corrected * (decimal of current_base) / (decimal of total_base)

scope IsdAsturiasInheritanceScale:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  definition theoretical_taxable_base equals reduced_taxable_base + accumulated_previous_taxable_bases

  label ordinary_scale
  definition regional_scale_brackets equals general_scale
  exception ordinary_scale
  definition regional_scale_brackets
  under condition relationship_group = GroupI or relationship_group = GroupII
  consequence equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $56,000.00 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $56,000.00 -- bracket_width: Present content $160,000.00 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $216,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 31.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $616,000.00 -- bracket_width: Absent -- applicable_rate: 36.50% }
  ]

  definition gross_tax equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: regional_scale_brackets
      -- base_amount: theoretical_taxable_base
    }).scale_gross_tax

scope IsdAsturiasInheritanceTariff:
  assertion reduced_taxable_base >= $0 and theoretical_taxable_base >= reduced_taxable_base
  assertion gross_tax >= $0 and state_coefficient >= 0.0 and state_excess_reduction >= $0

  # En la cuota se recibe el grupo equiparado del art. 24.
  label state_multiplier
  definition multiplier_coefficient equals state_coefficient
  exception state_multiplier
  definition multiplier_coefficient
  under condition relationship_group = GroupI
  consequence equals
    if preexisting_wealth <= $402,678.11 then 0.0
    else if preexisting_wealth <= $2,007,380.43 then 0.02
    else if preexisting_wealth <= $4,020,770.98 then 0.03
    else 0.04

  definition current_tax_exact equals
    current_tax of gross_tax, multiplier_coefficient,
      (if relationship_group = GroupI then $0 else state_excess_reduction),
      reduced_taxable_base, theoretical_taxable_base
  definition tax_liability equals money of current_tax_exact

scope IsdAsturiasDonationScale:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  assertion additional_decennial_bases >= $0

  label ordinary_accumulation
  definition theoretical_taxable_base equals reduced_taxable_base + accumulated_previous_taxable_bases
  exception ordinary_accumulation
  definition theoretical_taxable_base
  under condition special_gift_scale of relationship_group, public_document_in_time,
    wealth_excluding_home, cash_or_article_12_assets, source_and_delivery_proven
  consequence equals money of ((decimal of reduced_taxable_base)
    + (decimal of accumulated_previous_taxable_bases) + (decimal of additional_decennial_bases))

  label ordinary_scale
  definition regional_scale_brackets equals general_scale
  exception ordinary_scale
  definition regional_scale_brackets
  under condition special_gift_scale of relationship_group, public_document_in_time,
    wealth_excluding_home, cash_or_article_12_assets, source_and_delivery_proven
  consequence equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 2.00% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $150,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 15.00% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 25.00% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $450,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 30.00% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $600,000.00 -- bracket_width: Absent -- applicable_rate: 36.50% }
  ]

  definition gross_tax equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: regional_scale_brackets
      -- base_amount: theoretical_taxable_base
    }).scale_gross_tax

scope IsdAsturiasDonationTariff:
  assertion reduced_taxable_base >= $0 and theoretical_taxable_base >= reduced_taxable_base
  assertion gross_tax >= $0 and state_coefficient >= 0.0 and state_excess_reduction >= $0

  definition multiplier_coefficient equals state_coefficient
  definition current_tax_exact equals
    current_tax of gross_tax, multiplier_coefficient, state_excess_reduction,
      reduced_taxable_base, theoretical_taxable_base
  definition tax_liability equals money of current_tax_exact

scope IsdAsturiasDonationSettlement:
  assertion current_tax_exact >= 0.0 and state_deductions >= $0
  definition net_tax equals money of
    (Decimal.max of 0.0, (current_tax_exact - (decimal of state_deductions)))
```
