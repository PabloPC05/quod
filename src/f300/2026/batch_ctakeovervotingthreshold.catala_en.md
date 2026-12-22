> Module Batch_ctakeovervotingthreshold

# F300-142

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:5447-5458`

###### Artículo 527. Cláusulas limitativas del derecho de voto.

En las sociedades anónimas cotizadas las cláusulas estatutarias que, directa o indirectamente, fijen con carácter general el número máximo de votos que pueden emitir un mismo accionista, las sociedades pertenecientes a un mismo grupo o quienes actúen de forma concertada con los anteriores, quedarán sin efecto cuando tras una oferta pública de adquisición, el oferente haya alcanzado un porcentaje igual o superior al 70 por ciento del capital que confiera derechos de voto, salvo que dicho oferente no estuviera sujeto a medidas de neutralización equivalentes o no las hubiera adoptado.

    > <small>Se modifica por la disposición adicional 1.2 de la Ley 1/2012, de 22 de junio. [Ref. BOE-A-2012-8406](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-8406).</small>

    > <small>Se modifica por el art. 2.2 de la Ley 25/2011, de 1 de agosto. [Ref. BOE-A-2011-13240](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-13240).</small>

    > <small>Su anterior numeración era art. 515.</small>

    > <small>El contenido anterior de este art. se deroga por la disposición derogatoria única.</small>

```catala-metadata
declaration scope BatchCTakeoverVotingThreshold:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCTakeoverVotingThreshold:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 70.0000)
```
