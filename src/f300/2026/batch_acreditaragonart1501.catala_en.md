> Module Batch_acreditaragonart1501

# F300-042

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1779-1788`

###### Artículo 150-1. Bonificación de los patrimonios especialmente protegidos de contribuyentes con discapacidad.

Los contribuyentes de este impuesto que sean titulares del patrimonio protegido regulado en la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad, podrán aplicarse una bonificación del 99 por 100 en la parte de la cuota que proporcionalmente corresponda a los bienes o derechos incluidos en dicho patrimonio con un límite de 300.000 euros; para el resto del patrimonio, no cabrá bonificación alguna.

    > <small>Se modifica por el art. 4 de la Ley 2/2016, de 28 de enero. [Ref. BOE-A-2016-2408](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-2408).</small>

    > <small>Se añade por el art. 5 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>

    > <small>Se suprime por el art. 5.2 de la Ley 10/2012, de 27 de diciembre. [Ref. BOE-A-2013-1424](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-1424).</small>

```catala-metadata
declaration scope BatchACreditAragonArt1501:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchACreditAragonArt1501:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
