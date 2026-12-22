> Module Batch_freductioncanariasart23bis

# F300-256

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1093-1100`

###### Artículo 23 bis. Reducción por la adquisición de bienes integrantes del Patrimonio Natural.

1\. En los casos en los que en la base imponible de una adquisición mortis causa que corresponda a los cónyuges, descendientes o adoptados de la persona fallecida estuviese incluido el valor de fincas rústicas ubicadas en algunos de los espacios a que se refiere el artículo 48 del Decreto Legislativo 1/2000, de 8 de mayo, por el que se aprueba el texto refundido de las Leyes de Ordenación del Territorio de Canarias y de Espacios Naturales de Canarias, se podrá aplicar a la base imponible una reducción del 97 por ciento del valor de tales bienes.

2\. La aplicación de la reducción a que se refiere el presente artículo queda condicionada al mantenimiento de los bienes adquiridos en el patrimonio del adquirente durante los cinco años siguientes al fallecimiento del causante, salvo que el adquirente falleciera en este plazo, o los bienes sean adquiridos por la Comunidad Autónoma de Canarias o por un Cabildo o Ayuntamiento de Canarias.

    > <small>Se añade por el art. 46 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

```catala-metadata
declaration scope BatchFReductionCanariasArt23Bis:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFReductionCanariasArt23Bis:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.97000000)) else $0
```
