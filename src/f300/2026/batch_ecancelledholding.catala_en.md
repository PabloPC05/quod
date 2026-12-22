> Module Batch_ecancelledholding

# F300-228

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:2884-2889`

###### Artículo 82. Participaciones en el capital de la entidad transmitente y de la entidad adquirente.

1\. Cuando la entidad adquirente participe en el capital o en los fondos propios de la entidad transmitente en, al menos un 5 por ciento, no se integrará en la base imponible de aquella la renta positiva o negativa derivada de la anulación de la participación. Tampoco se producirá dicha integración con ocasión de la transmisión de la participación que ostente la entidad transmitente en el capital de la adquirente cuando sea, al menos, de un 5 por ciento del capital o de los fondos propios.

2\. Cuando la entidad adquirente participe en el capital de la entidad transmitente en un porcentaje inferior al 5 por ciento, se integrará en la base imponible de aquella la renta positiva o negativa derivada de la anulación de la participación. Dicha integración se producirá, igualmente, con ocasión de la transmisión de la participación que ostente la entidad transmitente en el capital de la adquirente cuando sea inferior al 5 por ciento del capital o de los fondos propios.

```catala-metadata
declaration scope BatchECancelledHolding:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchECancelledHolding:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 5.0000)
```
