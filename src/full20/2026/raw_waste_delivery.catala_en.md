> Module Raw_waste_delivery

# R20-19

###### Artículo 12. Devengo.

El impuesto se devengará en el momento en que se produzca la entrega de residuos que constituye el hecho imponible.

#### Sección 6.ª Gestión del impuesto

```catala-metadata
declaration scope RawWasteDelivery:
  input landfill_in_region content boolean
  input for_disposal content boolean
  input delivered content boolean
  input delivery_date content date
  input delivery_second content integer
  output suspended content boolean
  output taxable_event content boolean
  output accrued content boolean
  output accrual_date content date
  output accrual_second content integer

```

```catala
scope RawWasteDelivery:
  definition suspended equals (Date.get_year of delivery_date) >= 2023
  definition taxable_event equals landfill_in_region and for_disposal and delivered
  label ordinary_accrued
  definition accrued equals taxable_event
  exception ordinary_accrued
  definition accrued under condition suspended
  consequence equals false
  definition accrual_date equals delivery_date
  definition accrual_second equals delivery_second
```
