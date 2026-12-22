> Module Madrid_notarial_general_charge
> Using Madrid_notarial_residual_rate
> Using Madrid_notarial_vat_waiver

# MadridNotarialGeneralCharge

###### Artículo 31. Tipos de gravamen.

De acuerdo con lo dispuesto en el artículo 31.2 del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por el Real Decreto Legislativo 1/1993, de 24 de septiembre, la cuota tributaria se obtendrá aplicando sobre la base imponible los tipos de gravamen establecidos en los artículos siguientes.

###### Artículo 32. Tipos de gravamen aplicables a documentos notariales en los que se formalicen adquisiciones de viviendas.

1\. Los tipos aplicables a las primeras copias de escrituras y actas notariales que documenten transmisiones de viviendas cuando el adquirente sea persona física serán los siguientes:

a) Se aplicará el tipo del 0,2 por 100 cuando se transmitan viviendas de protección pública reguladas en la Ley 6/1997, de 8 de enero, de Protección Pública a la Vivienda de la Comunidad de Madrid, con una superficie útil máxima de 90 metros cuadrados, que no cumplan los requisitos para gozar de la exención en esta modalidad del Impuesto.

Cuando el adquirente de la vivienda de protección pública sea un titular de familia numerosa, se aplicará el límite máximo incrementado de superficie construida que resulte de lo dispuesto en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas, y en sus normas de desarrollo.

b) Se aplicará el tipo del 0,4 por 100 cuando se transmitan viviendas cuyo valor real sea igual o inferior a 120.000 euros.

c) Se aplicará el tipo del 0,5 por 100 cuando se transmitan viviendas cuyo valor real sea igual o inferior a 180.000 euros y superior a 120.000 euros.

d) Se aplicará el tipo del 0,75 por 100 cuando se transmitan viviendas cuyo valor real sea superior a 180.000 euros.

2\. En la determinación del valor real de la vivienda transmitida se incluirán los anejos y plazas de garaje que se transmitan conjuntamente con aquella, aun cuando constituyan fincas registrales independientes.

###### Artículo 33. Tipos de gravamen aplicables a documentos notariales en los que se constituyan hipotecas en garantía de préstamos para la adquisición de viviendas.

1\. Los tipos aplicables a las primeras copias de escrituras y actas notariales que documenten la constitución de hipoteca en garantía de préstamos para la adquisición de vivienda cuando el prestatario sea persona física serán los siguientes:

a) Se aplicará el tipo 0,4 por 100 cuando el valor real del derecho que se constituya sea igual o inferior a 120.000 euros.

b) Se aplicará el tipo 0,5 por 100 cuando el valor real del derecho que se constituya sea igual o inferior a 180.000 euros y superior a 120.000 euros.

c) Se aplicará el tipo 0,75 por 100 cuando el valor real del derecho que se constituya sea superior a 180.000 euros.

2\. A los efectos de las letras a), b) y c) del apartado anterior se determinará el valor real del derecho que se constituya de acuerdo con lo previsto en el artículo 10.2.c) del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por el Real Decreto Legislativo 1/1993, de 24 de septiembre.

###### Artículo 34. Tipo de gravamen aplicable a documentos notariales que formalicen derechos reales de garantía a favor de Sociedades de Garantía Recíproca.

1\. En las primeras copias de escrituras y actas notariales que documenten la constitución y modificación de derechos reales de garantía a favor de sociedades de garantía recíproca con domicilio fiscal en el territorio de la Comunidad de Madrid se aplicará el tipo 0,1 por 100.

2\. Este tipo de gravamen será también aplicable a la alteración registral mediante posposición, igualación, permuta o reserva de rango hipotecarios cuando participen estas Sociedades de Garantía Recíproca.

###### Artículo 35. Tipo de gravamen aplicable a los documentos notariales que formalicen transmisiones de inmuebles con renuncia a la exención del Impuesto sobre el Valor Añadido.

En las primeras copias de escrituras y actas notariales que documenten transmisiones de bienes inmuebles respecto de las cuales se haya renunciado a la exención contenida en el artículo 20.Dos de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido, se aplicará el tipo de gravamen del 1,5 por 100.

###### Artículo 36. Tipo de gravamen aplicable a otros documentos notariales.

Se aplicará el tipo del 0,75 por 100 en las primeras copias de escrituras y actas notariales que documenten actos o contratos distintos de los recogidos en los artículos anteriores de esta Subsección.

## Contrato del módulo anterior (solo lectura)

      input first_copy content boolean
      input deed content boolean
      input notarial_record content boolean
      input covered_by_previous_article content boolean
      output applicable content boolean
      output rate content optional of decimal

## Alcance e interfaz

Arts. 36 y 31, para operaciones sujetas y no exentas. Identificar los supuestos de los arts. 32 a 35 que desplazan el tipo residual, sin calcular sus tipos. home_loan_mortgage significa constitución de hipoteca por préstamo para adquisición de vivienda. qualifying_sgr significa sociedad de garantía recíproca con domicilio fiscal en Madrid beneficiaria de la garantía o participante en la alteración de rango. rank_change indica una de las alteraciones del art. 34.2. vat_exemption_waived se refiere al art. 20.Dos. Pasar la disyunción de las cuatro exclusiones a el módulo anterior, campo covered_by_previous_article y las otras tres entradas homónimas. residual_rate es el tipo opcional del art. 36. Devolverlo y calcular cuota solo cuando esté presente; usar match residual_rate with pattern seguido de ramas -- Absent: Absent y -- Present content r: Present content (taxable_base * r). Para definir residual_rate invoca el módulo anterior mediante la expresión Catala (output of Madrid_notarial_residual_rate.MadridNotarialResidualRate with { -- first_copy: first_copy -- deed: deed -- notarial_record: notarial_record -- covered_by_previous_article: EXPRESION }).rate. Sustituye EXPRESION por la condición pertinente entre paréntesis. Cada campo empieza por -- y no lleva coma. No declares subámbitos. Usa una definición por cada internal y output, agrupando and/or con paréntesis. Para optional usa Absent o Present content expresión.

```catala-metadata
declaration scope MadridNotarialGeneralCharge:
  input first_copy content boolean
  input deed content boolean
  input notarial_record content boolean
  input housing_transfer content boolean
  input individual_buyer content boolean
  input home_loan_mortgage content boolean
  input individual_borrower content boolean
  input security_creation_or_change content boolean
  input qualifying_sgr content boolean
  input rank_change content boolean
  input property_transfer content boolean
  input vat_exemption_waived content boolean
  input taxable_base content money
  internal covered_32 content boolean
  internal covered_33 content boolean
  internal covered_34 content boolean
  internal covered_35 content boolean
  output residual_rate content optional of decimal
  output residual_charge content optional of money
```

```catala
scope MadridNotarialGeneralCharge:
  definition covered_32 equals (housing_transfer and individual_buyer)
  definition covered_33 equals (home_loan_mortgage and individual_borrower)
  definition covered_34 equals (qualifying_sgr and (security_creation_or_change or rank_change))
  definition covered_35 equals
    (output of Madrid_notarial_vat_waiver.MadridNotarialVatWaiver with {
      -- first_copy: first_copy
      -- deed: deed
      -- notarial_record: notarial_record
      -- real_estate_transfer: property_transfer
      -- vat_article_20_two_waived: vat_exemption_waived
    }).applicable
  definition residual_rate equals (output of Madrid_notarial_residual_rate.MadridNotarialResidualRate with {
    -- first_copy: first_copy
    -- deed: deed
    -- notarial_record: notarial_record
    -- covered_by_previous_article: (covered_32 or covered_33 or covered_34 or covered_35)
  }).rate
  definition residual_charge equals match residual_rate with pattern
    -- Absent: Absent
    -- Present content r: Present content (taxable_base * r)
```
