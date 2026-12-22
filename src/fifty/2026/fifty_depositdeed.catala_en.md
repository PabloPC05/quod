> Module Fifty_depositdeed

# F50-32

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:1886-1889`

###### Artículo 642-5. Bonificación de los actos notariales en que se formalizan los depósitos de arras penitenciales y demás documentos notariales que se puedan otorgar para su cancelación registral.

Pueden disfrutar de una bonificación del 100 % de la cuota gradual del impuesto en la modalidad de actos jurídicos documentados los instrumentos públicos notariales en los que se formalicen los depósitos de arras penitenciales a que se refiere el artículo 621-8 del Código civil de Cataluña, así como el resto de documentos notariales que puedan otorgarse para su cancelación registral.

```catala-metadata
declaration scope FiftyDepositDeed:
  input gross_tax content money
  input qualifying_deposit content boolean
  input registry_cancellation content boolean
  output relief_amount content money

```

```catala
scope FiftyDepositDeed:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (qualifying_deposit or registry_cancellation)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0
```
