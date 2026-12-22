> Module Batch_ceuropeanagendarequest

# F300-132

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:4913-4920`

###### Artículo 494. Inclusión de nuevos asuntos en el orden del día.

Los accionistas minoritarios que sean titulares de, al menos, el cinco por ciento del capital social podrán solicitar la inclusión de asuntos en el orden del día de la junta general ya convocada, así como solicitar la convocatoria de la junta general extraordinaria, conforme a lo establecido en esta ley. El complemento de la convocatoria deberá publicarse con quince días de antelación como mínimo a la fecha establecida para la reunión de la junta.

## TÍTULO XIV. Sociedades anónimas cotizadas

### CAPÍTULO I. Disposiciones generales

```catala-metadata
declaration scope BatchCEuropeanAgendaRequest:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCEuropeanAgendaRequest:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 5.0000)
```
