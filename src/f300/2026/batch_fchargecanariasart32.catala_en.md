> Module Batch_fchargecanariasart32

# F300-298

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1471-1486`

###### Artículo 32. Tipo de gravamen reducido en la adquisición de vivienda habitual por familias numerosas.

El tipo de gravamen aplicable a la transmisión de un inmueble que vaya a constituir la vivienda habitual de una familia numerosa es del 1%, siempre y cuando se cumplan simultáneamente todos y cada uno de los requisitos siguientes:

a) Que el contribuyente tenga la consideración de miembro de una familia numerosa. Tendrán la consideración de familia numerosa las que define como tales la Ley 40/2003, de 18 de noviembre, de Protección de las Familias Numerosas, o la normativa estatal que la sustituya, en su caso.

b) Que la suma de las bases imponibles en el impuesto sobre la renta de las personas físicas correspondientes a los miembros de la familia numerosa no exceda de 46.455 euros, cantidad que deberá incrementarse en 18.200 euros por cada hijo que exceda del número que la legislación vigente establezca como mínimo para que una familia tenga la consideración legal de numerosa.

c) En el momento del devengo de la entrega de la nueva vivienda, el contribuyente no podrá ser propietario ni nudo propietario ni usufructuario de otra vivienda. En caso de que lo fuera, deberá proceder a la transmisión en escritura pública de dichos bienes o dichos derechos en un plazo de dos años desde el citado devengo.

    > <small>Se modifica la letra b), con efectos de 1 de enero de 2025, por la disposición final 11.20 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

    > <small>Se modifica la letra c) por la disposición final 7.10 de la Ley 19/2019, de 30 de diciembre. [Ref. BOE-A-2020-1566](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1566)</small>

    > <small>Se modifica por el art. 1.5 de la Ley 4/2018, de 30 de noviembre. [Ref. BOE-A-2019-283](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-283)</small>

```catala-metadata
declaration scope BatchFChargeCanariasArt32:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFChargeCanariasArt32:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.01000000)) else $0
```
