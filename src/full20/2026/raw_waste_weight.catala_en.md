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
  definition suspended equals (Date.get_year of delivery_date) >= 2023
  definition taxable_event equals landfill_in_region and for_disposal and delivered
  definition nominal_base equals if taxable_event then weight / 1000.0 else 0.0
  label ordinary_effective_base
  definition effective_base equals nominal_base
  exception ordinary_effective_base
  definition effective_base under condition suspended
  consequence equals 0.0
```
