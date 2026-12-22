> Module Fifty_lightvehicle

# F50-08

`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1444-1449`

###### Artículo 45. Tipo de gravamen reducido para las transmisiones patrimoniales onerosas de determinados bienes muebles.

El tipo aplicable a las transmisiones de vehículos comerciales e industriales ligeros usados de hasta 3.500 kg de masa máxima autorizada, será del 4 %, siempre que la adquisición se efectúe por parte de contribuyentes que realicen actividades económicas sujetas al Impuesto sobre la Renta de las Personas Físicas o al Impuesto sobre Sociedades y que se afecten a la actividad.

#### Sección 2.ª Actos jurídicos documentados

```catala-metadata
declaration scope FiftyLightVehicle:
  input taxable_base content money
  input used_commercial_vehicle content boolean
  input maximum_mass_kg content integer
  input qualifying_business content boolean
  input business_use content boolean
  output tax_amount content money

```

```catala
scope FiftyLightVehicle:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (used_commercial_vehicle and (maximum_mass_kg <= 3500) and qualifying_business and business_use)
    then $1.00 * ((decimal of taxable_base) * 0.04000) else $0
```
