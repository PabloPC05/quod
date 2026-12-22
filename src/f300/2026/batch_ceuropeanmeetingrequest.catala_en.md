> Module Batch_ceuropeanmeetingrequest

# F300-131

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:4899-4908`

###### Artículo 492. Convocatoria de la junta general en el sistema dual.

1\. En el sistema dual de administración, la competencia para la convocatoria de la junta general corresponde a la dirección. La dirección deberá convocar la junta general cuando lo soliciten accionistas que sean titulares de, al menos, el cinco por ciento del capital social.

2\. Si las juntas no fueran convocadas dentro de los plazos establecidos por el Reglamento (CE) n.º 2157/2001 o los estatutos, podrán serlo por el consejo de control o, a petición de cualquier socio, por el Registrador mercantil del domicilio social conforme a lo previsto para las juntas generales en esta Ley.

3\. El Consejo de control podrá convocar la junta general de accionistas cuando lo estime conveniente para el interés social.

    > <small>Se modifica el apartado 2 por la disposición final 14.7 de la Ley 15/2015, de 2 de julio. [Ref. BOE-A-2015-7391#dfdecimocuaa](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-7391).</small>

```catala-metadata
declaration scope BatchCEuropeanMeetingRequest:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCEuropeanMeetingRequest:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 5.0000)
```
