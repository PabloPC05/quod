> Module Batch_dinformationrequestminimum

# F300-185

`sources/lgt_58_2003/2026/BOE-A-2007-15984.md:2818-2831`

###### Artículo 55. Disposiciones generales.

1\. Los requerimientos individualizados de información que realice la Administración tributaria deberán ser notificados al obligado tributario requerido e incluirán:

a) El nombre y apellidos o razón social o denominación completa y número de identificación fiscal del obligado tributario que debe suministrar la información.

b) El periodo de tiempo a que se refiere la información requerida.

c) Los datos relativos a los hechos respecto de los que se requiere la información.

2\. En los requerimientos de información se concederá un plazo no inferior a 10 días, contados a partir del día siguiente al de la notificación del requerimiento, para aportar la información solicitada.

No obstante, cuando las actuaciones de obtención de información se realicen por los órganos de inspección o de recaudación podrán iniciarse inmediatamente, incluso sin previo requerimiento escrito, en caso de que lo justifique la naturaleza de los datos a obtener o de las actuaciones a realizar y el órgano actuante se limite a examinar documentos, elementos o justificantes que deban estar a su disposición. Cuando se trate de documentos, elementos o justificantes que no deban estar a disposición de dichos órganos, se concederá a las personas o entidades requeridas un plazo no inferior a 10 días, contados a partir del día siguiente al de la notificación del requerimiento, para aportar la información solicitada o dar las facilidades necesarias a los órganos de inspección o de recaudación actuantes para que puedan obtenerla directamente.

```catala-metadata
declaration scope BatchDInformationRequestMinimum:
  input measure content integer
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchDInformationRequestMinimum:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 10)
```
