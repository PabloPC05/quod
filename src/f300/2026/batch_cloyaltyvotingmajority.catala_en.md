> Module Batch_cloyaltyvotingmajority

# F300-143

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:5485-5492`

###### Artículo 527 quater. Mayorías necesarias para su aprobación.

1\. Para que la junta general pueda acordar válidamente la inclusión de la previsión estatutaria de voto doble por lealtad será necesario el voto favorable de, al menos, el sesenta por ciento del capital presente o representado en la junta si asisten accionistas que representen el cincuenta por ciento o más del capital total suscrito con derecho a voto y el voto favorable del setenta y cinco por ciento del capital presente o representado si concurren accionistas que representen el veinticinco por ciento o más del capital, lo que será en todo caso necesario, sin alcanzar el cincuenta por ciento.

2\. Los estatutos sociales podrán elevar las mayorías y quorums previstos en el apartado anterior.

    > <small>Se añade por el art. 3.20 de la Ley 5/2021, de 12 de abril. [Ref. BOE-A-2021-5773#at](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-5773)</small>

```catala-metadata
declaration scope BatchCLoyaltyVotingMajority:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCLoyaltyVotingMajority:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 60.0000)
```
