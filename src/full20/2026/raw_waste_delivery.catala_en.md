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
  definition suspended equals true
  definition taxable_event equals if landfill_in_region and for_disposal and delivered then exception ExemptionsNotDetermined else false
  definition accrued equals false
  definition accrual_date equals delivery_date
  definition accrual_second equals delivery_second

# The tax is suspended from 1 January 2023 under Additional Provision 1; therefore it is suspended throughout 2026.
# Article 6 exemptions cannot be assessed from the supplied inputs. The underlying taxable event requires delivery or deposit for disposal at a landfill in La Rioja.
# Article 12 accrual occurs when the delivery constituting the taxable event takes place; dates are placeholders when no effective accrual occurs.
```
