> Module Isd_asturias_inheritance_personal
> Using Isd_state_tariff_and_tax

```catala-metadata
declaration scope IsdAsturiasInheritanceHome:
  input habitual_home_value content money
  input home_direct_relative_or_spouse content boolean
  input collateral_relative content boolean
  input completed_age content integer
  input cohabitation_years content integer
  input home_retention_met content boolean
  input whole_home_value content money
  output home_rate content decimal
  output habitual_home_reduction content money

declaration scope IsdAsturiasInheritanceBase:
  input taxable_base content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input state_relationship_reduction content money
  input state_disability_reduction content money
  input life_insurance_reduction content money
  input habitual_home_reduction content money
  input family_business_reduction content money
  input other_compatible_reductions content money
  output relationship_reduction content money
  output reduced_taxable_base content money
```

###### Artículo 17. Mejora de la reducción de la base imponible para contribuyentes de los grupos I y II de parentesco.

La reducción aplicable a los grupos I y II de parentesco prevista en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, será de 300.000 euros.

###### Artículo 17 bis. Mejora de la reducción de la base imponible por la adquisición mortis causa de la vivienda habitual.

1\. El porcentaje de reducción previsto en el artículo 20.2.c) de la Ley del Impuesto sobre Sucesiones y Donaciones será el que resulte de aplicar la siguiente escala:

| Valor real inmueble – Euros | Porcentaje de reducción |
| --- | --- |
| Hasta 90.000 | 99 |
| De 90.000,01 a 120.000 | 98 |
| De 120.000,01 a 180.000 | 97 |
| De 180.000,01 a 240.000 | 96 |
| Más de 240.000 | 95 |

2\. Este porcentaje será de aplicación cuando la adquisición se mantenga durante los tres años siguientes al fallecimiento del causante, salvo que falleciera el adquirente dentro de este plazo. Los restantes límites y requisitos serán los establecidos en la legislación estatal.

###### Artículo 24. Régimen de equiparaciones.

1\. A los efectos de las reducciones en la base imponible previstas en el artículo 20 de la Ley del Impuesto sobre Sucesiones y Donaciones, se establecen las siguientes equiparaciones:

a) Las parejas estables definidas en los términos de la Ley del Principado de Asturias 4/2002, de 23 de mayo, de Parejas Estables, se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente o preadoptivo se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente o preadoptivo se equipararán a los adoptantes.

2\. Se entiende por acogimiento familiar permanente o preadoptivo el constituido con arreglo a la Ley 1/1995, de 27 de enero, de Protección del Menor, y a las disposiciones del Código Civil.

3\. Las mencionadas equiparaciones regirán también para la aplicación de los coeficientes multiplicadores a que se refiere el artículo 22 de la citada Ley del Impuesto sobre Sucesiones y Donaciones.

```catala
scope IsdAsturiasInheritanceHome:
  assertion habitual_home_value >= $0 and whole_home_value >= habitual_home_value
  assertion completed_age >= 0 and cohabitation_years >= 0
  assertion not (home_direct_relative_or_spouse and collateral_relative)

  definition home_rate equals
    if whole_home_value <= $90,000 then 99%
    else if whole_home_value <= $120,000 then 98%
    else if whole_home_value <= $180,000 then 97%
    else if whole_home_value <= $240,000 then 96%
    else 95%

  # El expediente acredita los tres años de mantenimiento o el fallecimiento.
  definition habitual_home_reduction equals
    if home_retention_met and
       (home_direct_relative_or_spouse or
        (collateral_relative and completed_age > 65 and cohabitation_years >= 2))
    then money of (Decimal.min of 122606.47, ((decimal of habitual_home_value) * home_rate))
    else $0

scope IsdAsturiasInheritanceBase:
  assertion state_relationship_reduction >= $0 and state_disability_reduction >= $0
  assertion life_insurance_reduction >= $0 and habitual_home_reduction >= $0
  assertion family_business_reduction >= $0 and other_compatible_reductions >= $0

  label state_amount
  definition relationship_reduction equals state_relationship_reduction
  exception state_amount
  definition relationship_reduction
  under condition relationship_group = GroupI or relationship_group = GroupII
  consequence equals $300,000

  definition reduced_taxable_base equals
    money of (Decimal.max of 0.0,
      ((decimal of taxable_base) - (decimal of relationship_reduction)
       - (decimal of state_disability_reduction) - (decimal of life_insurance_reduction)
       - (decimal of habitual_home_reduction) - (decimal of family_business_reduction)
       - (decimal of other_compatible_reductions)))
```
