> Module Batch_cabsolutemajoritytrigger

# F300-113

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2117-2128`

###### Artículo 201. Mayorías.

1\. En las sociedades anónimas, los acuerdos sociales se adoptarán por mayoría simple de los votos de los accionistas presentes o representados en la junta, entendiéndose adoptado un acuerdo cuando obtenga más votos a favor que en contra del capital presente o representado.

2\. Para la adopción de los acuerdos a que se refiere el artículo 194, si el capital presente o representado supera el cincuenta por ciento bastará con que el acuerdo se adopte por mayoría absoluta. Sin embargo, se requerirá el voto favorable de los dos tercios del capital presente o representado en la junta cuando en segunda convocatoria concurran accionistas que representen el veinticinco por ciento o más del capital suscrito con derecho de voto sin alcanzar el cincuenta por ciento.

3\. Los estatutos sociales podrán elevar las mayorías previstas en los apartados anteriores.

    > <small>Se modifica por el art. único.6 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

### CAPÍTULO VIII. El acta de la junta

```catala-metadata
declaration scope BatchCAbsoluteMajorityTrigger:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCAbsoluteMajorityTrigger:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure > 50.0000)
```
