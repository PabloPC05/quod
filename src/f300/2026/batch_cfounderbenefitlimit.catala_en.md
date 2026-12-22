> Module Batch_cfounderbenefitlimit

# F300-101

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:453-460`

###### Artículo 27. Ventajas de los fundadores de las sociedades anónimas.

1\. En los estatutos de las sociedades anónimas los fundadores y los promotores de la sociedad podrán reservarse derechos especiales de contenido económico, cuyo valor en conjunto, cualquiera que sea su naturaleza, no podrá exceder del diez por ciento de los beneficios netos obtenidos según balance, una vez deducida la cuota destinada a la reserva legal y por un período máximo de diez años. Los estatutos habrán de prever un sistema de liquidación para los supuestos de extinción anticipada de estos derechos especiales.

2\. Estos derechos podrán incorporarse a títulos nominativos distintos de las acciones, cuya transmisibilidad podrá restringirse en los estatutos sociales.

    > <small>Redactado el apartado 2 conforme a la corrección de errores publicada en BOE núm. 210, de 30 de agosto de 2010. [Ref. BOE-A-2010-13539](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-13539)</small>

```catala-metadata
declaration scope BatchCFounderBenefitLimit:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchCFounderBenefitLimit:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.10000000)) else $0
```
