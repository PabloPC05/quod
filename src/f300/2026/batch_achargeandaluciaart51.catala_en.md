> Module Batch_achargeandaluciaart51

# F300-049

`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md:1074-1085`

###### Artículo 51. Tipo de gravamen reducido para determinadas operaciones en las que participen las sociedades de garantía recíproca o las sociedades mercantiles del sector público estatal o andaluz cuyo objeto sea la prestación de garantías.

En la modalidad de actos jurídicos documentados del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados se aplicará el tipo de gravamen reducido del 0,1% en las siguientes operaciones cuando en las mismas participen sociedades de garantía recíproca o sociedades mercantiles del sector público estatal o andaluz cuyo fin sea la prestación de garantías destinadas a la financiación de actividades de creación, conservación o mejora de la riqueza forestal, agrícola, ganadera o pesquera de la Comunidad Autónoma de Andalucía:

a) Los documentos notariales que formalicen la constitución y cancelación de derechos reales de garantía cuyo sujeto pasivo resulten ser las citadas sociedades.

b) Los documentos notariales que formalicen la novación del préstamo, así como el mantenimiento del rango registral o su alteración mediante posposición, igualación, permuta o reserva del mismo, cuando en dichas operaciones participen las citadas sociedades.

### CAPÍTULO II. Tributos sobre el juego

#### Sección 1.ª Tasa fiscal sobre los juegos de suerte, envite o azar

```catala-metadata
declaration scope BatchAChargeAndaluciaArt51:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAChargeAndaluciaArt51:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.00100000)) else $0
```
