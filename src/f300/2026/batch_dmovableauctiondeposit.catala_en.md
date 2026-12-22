> Module Batch_dmovableauctiondeposit

# F300-198

`sources/lgt_58_2003/2026/BOE-A-2005-14803.md:2140-2159`

###### Artículo 103 bis. El Depósito obligatorio.

1\. Todo licitador, para ser admitido como tal, deberá constituir el siguiente depósito:

a) Un depósito del 10 por ciento del tipo de subasta cuando los bienes o lotes por los que desee pujar sean exclusivamente bienes muebles.

b) Un depósito del 5 por ciento del tipo de subasta cuando los bienes o los lotes por los que desee pujar sean bienes inmuebles o contengan al menos un bien inmueble.

2\. Al realizar la puja, el licitador deberá declarar si desea que su depósito quede reservado para el caso de que el mejor postor de la subasta no cumpliera la obligación de ingresar el resto del precio de adjudicación en el plazo concedido a estos efectos. En ese caso el bien podrá adjudicarse en favor de los que le sigan por el orden de sus respectivas posturas y, si fueran iguales, por el orden cronológico en que hubieran sido realizadas.

3\. En todo caso cuando el licitador realice una puja inferior o igual a la que fuera la mayor oferta existente hasta ese momento, el depósito quedará reservado en los términos previstos en el apartado anterior.

4\. Finalizado el período de presentación de ofertas quedarán disponibles para los licitadores, cuyos depósitos no hubieran quedado reservados conforme a los apartados anteriores, las cantidades depositadas excepto la que corresponda al mejor postor, la cual quedará reservada como garantía del cumplimiento de la obligación de satisfacer el resto del precio de adjudicación y, en su caso, como parte del precio de venta.

Las cantidades depositadas que hubieran sido reservadas quedarán disponibles una vez cumplida la obligación por el rematante o adjudicatario de satisfacer el resto del precio de adjudicación.

    > <small>Se modifica el apartado 1 por la disposición final 2.10 del Real Decreto 117/2024, de 30 de enero. [Ref. BOE-A-2024-1771#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1771)</small>

    > <small>Se añade por el art. único.23 del Real Decreto 1071/2017, de 29 de diciembre. [Ref. BOE-A-2017-15839](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-15839)</small>

```catala-metadata
declaration scope BatchDMovableAuctionDeposit:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchDMovableAuctionDeposit:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.10000000)) else $0
```
