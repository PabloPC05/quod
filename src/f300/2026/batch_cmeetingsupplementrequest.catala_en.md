> Module Batch_cmeetingsupplementrequest

# F300-109

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:1815-1822`

###### Artículo 172. Complemento de convocatoria.

1\. En la sociedad anónima, los accionistas que representen, al menos, el cinco por ciento del capital social, podrán solicitar que se publique un complemento a la convocatoria de una junta general de accionistas incluyendo uno o más puntos en el orden del día. El ejercicio de este derecho deberá hacerse mediante notificación fehaciente que habrá de recibirse en el domicilio social dentro de los cinco días siguientes a la publicación de la convocatoria.

2\. El complemento de la convocatoria deberá publicarse con quince días de antelación como mínimo a la fecha establecida para la reunión de la junta.

La falta de publicación del complemento de la convocatoria en el plazo legalmente fijado será causa de nulidad de la junta.

```catala-metadata
declaration scope BatchCMeetingSupplementRequest:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCMeetingSupplementRequest:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 5.0000)
```
