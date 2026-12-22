> Module Batch_cordinarymeetingquorum

# F300-110

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2009-2014`

###### Artículo 193. Constitución de la junta de la sociedad anónima.

1\. En las sociedades anónimas la junta general de accionistas quedará validamente constituida en primera convocatoria cuando los accionistas presentes o representados posean, al menos, el veinticinco por ciento del capital suscrito con derecho de voto. Los estatutos podrán fijar un quórum superior.

2\. En segunda convocatoria, será válida la constitución de la junta cualquiera que sea el capital concurrente a la misma, salvo que los estatutos fijen un quórum determinado, el cual, necesariamente, habrá de ser inferior al que aquellos hayan establecido o exija la ley para la primera convocatoria.

```catala-metadata
declaration scope BatchCOrdinaryMeetingQuorum:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCOrdinaryMeetingQuorum:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 25.0000)
```
