> Module Isd_canarias_donation_protected

# W8-CA-13 · ISD 2026 · Canarias · Donaciones · patrimonio protegido

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1331-1335`

###### Artículo 26 quinquies. Reducción por aportaciones a patrimonios protegidos de personas con discapacidad.

1\. En las aportaciones realizadas al patrimonio protegido de las personas con discapacidad, regulado en la Ley 41/2003, de 18 de noviembre, de Protección Patrimonial de las Personas con Discapacidad y de Modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad, a la parte que por exceder del importe máximo fijado por la ley para tener la consideración de rendimientos del trabajo personal para el contribuyente con discapacidad quede sujeta al Impuesto sobre Sucesiones y Donaciones, se le podrá aplicar en la base imponible de este Impuesto una reducción del 95 por ciento del importe excedente.

2\. La aplicación de la presente reducción queda condicionada a que las aportaciones cumplan los requisitos y formalidades establecidos por la citada Ley 41/2003, de 18 de noviembre.

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1163-1183`

###### Artículo 25. Base liquidable.

1\. En los términos previstos en el artículo 48 de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, en las adquisiciones lucrativas inter vivos sujetas al Impuesto sobre Sucesiones y Donaciones cuyo rendimiento se entienda producido en el territorio de la Comunidad Autónoma de Canarias, la base liquidable del Impuesto estará constituida por el resultado de aplicar en la base imponible las siguientes reducciones:

a) La reducción por donación de una empresa individual o un negocio profesional, que se establece en el artículo 26 del presente texto refundido, que mejora la reducción análoga del Estado establecida en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

b) La reducción por donación de participaciones en entidades, que se establece en el artículo 26 bis del presente texto refundido, que mejora la reducción análoga del Estado establecida en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

c) La reducción por donación de bienes del Patrimonio Histórico o Cultural, que se establece en el artículo 20.7 de la citada Ley 29/1987, de 18 de diciembre.

d) Las siguientes reducciones propias de la Comunidad Autónoma de Canarias:

– La reducción por la donación de cantidades en metálico con destino a la adquisición o rehabilitación de la vivienda habitual, establecida por el artículo 26 ter del presente texto refundido.

– La reducción por la donación de cantidades en metálico con destino a la constitución o adquisición de una empresa individual o un negocio familiar o para adquirir participaciones en entidades, establecida por el artículo 26 quater del presente texto refundido.

– La reducción por aportaciones a patrimonios protegidos de personas con discapacidad, establecida por el artículo 26 quinquies del presente texto refundido.

2\. No puede aplicarse en ningún caso sobre un mismo bien, o sobre la misma porción de un bien, más de una reducción, ni pueden añadirse a la reducción que se aplique otros beneficios fiscales establecidos precisamente en consideración a la naturaleza del bien bonificado.

3\. No obstante lo anterior, siempre serán de aplicación las reducciones establecidas en la normativa estatal reguladora del Impuesto cuando las mismas determinen unas condiciones más favorables para el obligado tributario.

```catala-metadata
declaration scope IsdCanariasProtectedGift:
  input protected_taxable_excess content money
  input protected_estate_formalities content boolean
  output protected_reduction content money
```

```catala
scope IsdCanariasProtectedGift:
  assertion protected_taxable_excess >= $0
  definition protected_reduction equals
    if protected_estate_formalities then money of ((decimal of protected_taxable_excess) * 95%)
    else $0
```
