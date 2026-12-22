> Module Fifty_notarialcharge

# F50-12

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1115-1120`

###### Artículo 15. Tipo de gravamen general para los documentos notariales.

Con carácter general, las primeras copias de escrituras y actas notariales, cuando tengan por objeto una cantidad o cosa evaluable y contengan actos o contratos inscribibles en los registros de la propiedad, de bienes muebles, mercantil o de la propiedad industrial no sujetos al impuesto sobre sucesiones y donaciones o a los conceptos comprendidos en los números 1.º y 2.º del apartado 1 del artículo 1 del texto refundido de la Ley del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, tributarán, además de por la cuota fija prevista en el artículo 31.1 de dicha norma, al tipo de gravamen del 1,5%.

    > <small>Se modifica por la disposición final 2.3 de la Ley 19/2019, de 30 de diciembre. [Ref. BOE-A-2020-850](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-850)</small>

```catala-metadata
declaration scope FiftyNotarialCharge:
  input taxable_base content money
  input first_copy content boolean
  input valuable_object content boolean
  input registrable content boolean
  input outside_other_taxes content boolean
  output tax_amount content money

```

```catala
scope FiftyNotarialCharge:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (first_copy and valuable_object and registrable and outside_other_taxes)
    then $1.00 * ((decimal of taxable_base) * 0.01500) else $0
```
