> Module Fifty_localheritagegift

# F50-49

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1763-1766`

###### Artículo 46. Reducción por adquisición de bienes integrantes del patrimonio histórico o cultural de las Illes Balears.

Cuando en la base imponible correspondiente a una adquisición lucrativa entre vivos del cónyuge o de los descendientes se incluyan bienes comprendidos en el patrimonio histórico o cultural de las Illes Balears, se aplicará sobre dichos bienes una reducción del 99 % de su valor, con los mismos requisitos de permanencia señalados en el artículo 44 de este texto refundido, salvo que los bienes sean donados a una administración pública territorial o institucional en los términos previstos en el segundo párrafo del artículo 20.7 de la Ley del Impuesto sobre Sucesiones y Donaciones.

```catala-metadata
declaration scope FiftyLocalHeritageGift:
  input qualifying_value content money
  input spouse_or_descendant content boolean
  input local_heritage content boolean
  input retention_met content boolean
  input qualifying_public_donation content boolean
  output reduction_amount content money

```

```catala
scope FiftyLocalHeritageGift:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (spouse_or_descendant and local_heritage and retention_met)
    then $1.00 * ((decimal of qualifying_value) * 0.99000) else $0

  exception article_amount
  definition reduction_amount under condition (qualifying_value > $0) and (spouse_or_descendant and local_heritage and qualifying_public_donation)
  consequence equals $1.00 * ((decimal of qualifying_value) * 0.99000)
```
