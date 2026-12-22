> Module Madrid_property_general_charge
> Using Madrid_property_general_rate

# MadridPropertyGeneralCharge

###### Artículo 27. Tipos de gravamen.

De acuerdo con lo dispuesto en el artículo 11.1.a) del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por el Real Decreto Legislativo 1/1993, de 24 de septiembre, la cuota tributaria se obtendrá aplicando sobre la base imponible los tipos de gravamen establecidos en los artículos siguientes.

###### Artículo 28. Tipo de gravamen aplicable a inmuebles.

Con carácter general, en la transmisión de inmuebles, así como en la constitución y en la cesión de derechos reales que recaigan sobre los mismos, excepto en los derechos reales de garantía, se aplicará el tipo del 6 por 100.

###### Artículo 29. Tipo de gravamen aplicable a la adquisición de vivienda habitual por familias numerosas.

1\. Se aplicará el tipo impositivo reducido del 4 por 100 a la transmisión de un inmueble que vaya a constituir la vivienda habitual de una familia numerosa, siempre que se cumplan simultáneamente los siguientes requisitos:

a) Que el sujeto pasivo sea titular de una familia numerosa.

b) Que el inmueble constituya la vivienda habitual de la familia numerosa de la que sea titular el sujeto pasivo. Se considerará vivienda habitual la que se ajusta a la definición y requisitos establecidos en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas, y en su normativa de desarrollo, en su redacción vigente desde el 1 de enero de 2013.

c) Que, en el supuesto de que la anterior vivienda habitual fuera propiedad de alguno de los titulares de la familia numerosa, la misma se venda en el plazo de dos años anteriores o posteriores a la adquisición de la nueva vivienda habitual. No será exigible este requisito cuando se adquiera un inmueble contiguo a la vivienda habitual para unirlo a esta, formando una única vivienda de mayor superficie.

2\. A los efectos de lo dispuesto en este artículo, el concepto de familia numerosa es el establecido por la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas. La acreditación de la condición legal de familia numerosa se realizará mediante la presentación del título de familia numerosa, libro de familia u otro documento que pruebe que dicha condición ya concurría en la fecha del devengo.

3\. En el caso de que la vivienda adquirida no llegue a habitarse efectivamente en el plazo de 12 meses desde su adquisición o construcción o no se habite efectivamente durante un plazo mínimo continuado de tres años, salvo que concurran las circunstancias indicadas en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas, y en su normativa de desarrollo, en su redacción vigente desde el 1 de enero de 2013, el adquirente deberá presentar, en el plazo de un mes desde que se produzca el incumplimiento, una autoliquidación complementaria aplicando el tipo impositivo general en la Comunidad de Madrid e incluyendo los correspondientes intereses de demora.

###### Artículo 30. Tipo de gravamen aplicable a la adquisición de viviendas por empresas inmobiliarias.

1\. Se aplicará el tipo impositivo reducido del 2 por 100 a la transmisión de la totalidad o de parte de una o más viviendas y sus anexos a una empresa a la que sean de aplicación las normas de adaptación del Plan General de Contabilidad del sector Inmobiliario, siempre que cumpla los siguientes requisitos:

a) Que incorpore esta vivienda a su activo circulante con la finalidad de venderla.

b) Que su actividad principal sea la construcción de edificios, la promoción inmobiliaria o la compraventa de bienes inmuebles por cuenta propia.

c) Que la transmisión se formalice en documento público en el que se haga constar que la adquisición del inmueble se efectúa con la finalidad de venderlo.

d) Que la venta posterior esté sujeta a la modalidad de Transmisiones Patrimoniales Onerosas.

e) Que la totalidad de la vivienda y sus anexos se venda posteriormente dentro del plazo de tres años desde su adquisición.

2\. En el caso de incumplimiento de alguno de los requisitos regulados en las letras d) y e) del apartado anterior, el adquirente que hubiese aplicado el tipo impositivo reducido vendrá obligado a presentar, en el plazo de un mes desde el incumplimiento, una declaración liquidación complementaria aplicando el tipo impositivo general en la Comunidad de Madrid e incluyendo los correspondientes intereses de demora.

3\. Quedan expresamente excluidas de la aplicación de este tipo impositivo reducido:

a) Las adjudicaciones de inmuebles en subasta judicial.

b) Las transmisiones de valores que incurran en los supuestos a que se refiere el artículo 17.2 del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por el Real Decreto Legislativo 1/1993, de 24 de septiembre.

## Contrato del módulo anterior (solo lectura)

      input property_transfer content boolean
      input right_creation content boolean
      input right_assignment content boolean
      input security_right content boolean
      input special_regime content boolean
      output applicable content boolean
      output rate content optional of decimal

## Alcance e interfaz

Ámbito del art. 28 y cuota del art. 27 para operaciones sujetas, una vez conocidos los hechos, incluidos los posteriores. Transmisión inmobiliaria, constitución y cesión son alternativas; security_right solo para derechos. Calcular las dos excepciones al tipo general por los requisitos de los arts. 29 y 30, solo para transmisiones. documented_large_family acredita titularidad al devengo, habitual_home incluye los requisitos de ocupación y sus salvedades; previous_home_owned se refiere a cualquier titular; sold_within_two_years incluye ambos sentidos temporales; adjoining_union exige finalidad de unión. housing_and_annexes incluye adquisiciones parciales; eligible_company acredita la adaptación contable; las demás entradas se corresponden con las letras del art. 30. Pasar su disyunción a el módulo anterior, campo special_regime y las otras cuatro entradas homónimas. general_rate es el tipo opcional del art. 28. Devolverlo y multiplicar la base monetaria por el tipo presente, con Absent para ambas salidas si no aplica. Los tipos especiales y la regularización de otros artículos son obligaciones distintas. Para extraer el decimal: match general_rate with pattern seguido de ramas -- Absent: Absent y -- Present content r: Present content (taxable_base * r). Para definir general_rate invoca el módulo anterior mediante la expresión Catala (output of Madrid_property_general_rate.MadridPropertyGeneralRate with { -- property_transfer: property_transfer -- right_creation: right_creation -- right_assignment: right_assignment -- security_right: security_right -- special_regime: EXPRESION }).rate. Sustituye EXPRESION por la condición pertinente entre paréntesis. Cada campo empieza por -- y no lleva coma. No declares subámbitos. Usa una definición por cada internal y output, agrupando and/or con paréntesis. Para optional usa Absent o Present content expresión.

```catala-metadata
declaration scope MadridPropertyGeneralCharge:
  input property_transfer content boolean
  input right_creation content boolean
  input right_assignment content boolean
  input security_right content boolean
  input documented_large_family content boolean
  input habitual_home content boolean
  input previous_home_owned content boolean
  input sold_within_two_years content boolean
  input adjoining_union content boolean
  input housing_and_annexes content boolean
  input eligible_company content boolean
  input resale_inventory content boolean
  input principal_real_estate_activity content boolean
  input public_resale_document content boolean
  input resale_taxable content boolean
  input all_resold_within_three_years content boolean
  input judicial_auction content boolean
  input excluded_securities content boolean
  input taxable_base content money
  internal family_exception content boolean
  internal business_exception content boolean
  output general_rate content optional of decimal
  output general_charge content optional of money
```

```catala
scope MadridPropertyGeneralCharge:
  definition family_exception equals (property_transfer and documented_large_family and habitual_home and ((not previous_home_owned) or sold_within_two_years or adjoining_union))
  definition business_exception equals (property_transfer and housing_and_annexes and eligible_company and resale_inventory and principal_real_estate_activity and public_resale_document and resale_taxable and all_resold_within_three_years and (not judicial_auction) and (not excluded_securities))
  definition general_rate equals (output of Madrid_property_general_rate.MadridPropertyGeneralRate with {
    -- property_transfer: property_transfer
    -- right_creation: right_creation
    -- right_assignment: right_assignment
    -- security_right: security_right
    -- special_regime: (family_exception or business_exception)
  }).rate
  definition general_charge equals match general_rate with pattern
    -- Absent: Absent
    -- Present content r: Present content (taxable_base * r)
```
