> Module Batch_achargeandaluciaart49

# F300-047

`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md:1038-1041`

###### Artículo 49. Tipo de gravamen general para los documentos notariales.

En la modalidad de actos jurídicos documentados del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, las primeras copias de escrituras y actas notariales, cuando tengan por objeto cantidad o cosa valuable, contengan actos o contratos inscribibles en los Registros de la Propiedad, Mercantil, de la Propiedad Industrial y de Bienes Muebles y no sujetos al impuesto sobre sucesiones y donaciones o a los conceptos comprendidos en los números 1.º y 2.º del apartado 1 del artículo 1 del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por Real Decreto Legislativo 1/1993, de 24 de septiembre, tributarán, además de por la cuota fija prevista en el artículo 31.1 de dicha norma, al tipo de gravamen del 1,2%, en cuanto a tales actos o contratos.

```catala-metadata
declaration scope BatchAChargeAndaluciaArt49:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAChargeAndaluciaArt49:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.01200000)) else $0
```
