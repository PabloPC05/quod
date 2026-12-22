> Module Raw_waste_weight

# R20-18

###### Artículo 9. Base imponible.

La base imponible del impuesto estará constituida por el peso de los residuos depositados expresado en toneladas métricas.

```catala-metadata
declaration scope RawWasteWeight:
  input landfill_in_region content boolean
  input for_disposal content boolean
  input delivered content boolean
  input delivery_date content date
  input weight content decimal
  output suspended content boolean
  output taxable_event content boolean
  output nominal_base content decimal
  output effective_base content decimal

```

```catala
scope RawWasteWeight:
  input landfill_in_region content boolean
  input for_disposal content boolean
  input delivered content boolean
  input delivery_date content date
  input weight content decimal
  output suspended content boolean
  output taxable_event content boolean
  output nominal_base content decimal
  output effective_base content decimal

  definition suspended equals true

  definition taxable_event equals delivered and for_disposal and landfill_in_region

  definition nominal_base equals
    if taxable_event then decimal of (weight / 1000) else 0

  definition effective_base equals
    if suspended then 0 else nominal_base

# Article 6 exemptions cannot be determined from the available inputs.
```
