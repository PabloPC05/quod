> Module Batch_cspecialmeetingquorum

# F300-111

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2015-2026`

###### Artículo 194. Quórum de constitución reforzado en casos especiales.

1\. En las sociedades anónimas, para que la junta general ordinaria o extraordinaria pueda acordar válidamente el aumento o la reducción del capital y cualquier otra modificación de los estatutos sociales, la emisión de obligaciones, la supresión o la limitación del derecho de adquisición preferente de nuevas acciones, así como la transformación, la fusión, la escisión o la cesión global de activo y pasivo, será necesaria, en primera convocatoria, la concurrencia de accionistas presentes o representados que posean, al menos, el cincuenta por ciento del capital suscrito con derecho de voto.

2\. En segunda convocatoria será suficiente la concurrencia del veinticinco por ciento de dicho capital.

3\. Los estatutos sociales podrán elevar los quórum previstos en los apartados anteriores.

    > <small>Se modifica el apartado 1 por la disposición final 3.2 del Real Decreto-ley 5/2023, de 28 de junio. [Ref. BOE-A-2023-15135#df-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-15135)</small>

    > <small>Redactado el apartado 3 conforme a la corrección de errores publicada en BOE núm. 210, de 30 de agosto de 2010. [Ref. BOE-A-2010-13539](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-13539)</small>

```catala-metadata
declaration scope BatchCSpecialMeetingQuorum:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCSpecialMeetingQuorum:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 50.0000)
```
