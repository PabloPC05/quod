> Module Batch_cmemberinformationshare

# F300-112

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2037-2044`

###### Artículo 196. Derecho de información en la sociedad de responsabilidad limitada.

1\. Los socios de la sociedad de responsabilidad limitada podrán solicitar por escrito, con anterioridad a la reunión de la junta general o verbalmente durante la misma, los informes o aclaraciones que estimen precisos acerca de los asuntos comprendidos en el orden del día.

2\. El órgano de administración estará obligado a proporcionárselos, en forma oral o escrita de acuerdo con el momento y la naturaleza de la información solicitada, salvo en los casos en que, a juicio del propio órgano, la publicidad de ésta perjudique el interés social.

3\. No procederá la denegación de la información cuando la solicitud esté apoyada por socios que representen, al menos, el veinticinco por ciento del capital social.

```catala-metadata
declaration scope BatchCMemberInformationShare:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCMemberInformationShare:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 25.0000)
```
