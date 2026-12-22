> Module Batch_freductioncanariasart26quinquies

# F300-262

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1331-1338`

###### Artículo 26 quinquies. Reducción por aportaciones a patrimonios protegidos de personas con discapacidad.

1\. En las aportaciones realizadas al patrimonio protegido de las personas con discapacidad, regulado en la Ley 41/2003, de 18 de noviembre, de Protección Patrimonial de las Personas con Discapacidad y de Modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad, a la parte que por exceder del importe máximo fijado por la ley para tener la consideración de rendimientos del trabajo personal para el contribuyente con discapacidad quede sujeta al Impuesto sobre Sucesiones y Donaciones, se le podrá aplicar en la base imponible de este Impuesto una reducción del 95 por ciento del importe excedente.

2\. La aplicación de la presente reducción queda condicionada a que las aportaciones cumplan los requisitos y formalidades establecidos por la citada Ley 41/2003, de 18 de noviembre.

    > <small>Se añade por el art. 46 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

```catala-metadata
declaration scope BatchFReductionCanariasArt26Quinquies:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFReductionCanariasArt26Quinquies:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.95000000)) else $0
```
