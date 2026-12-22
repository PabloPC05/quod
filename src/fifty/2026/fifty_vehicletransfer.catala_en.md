> Module Fifty_vehicletransfer

# F50-02

`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md:1024-1027`

###### Artículo 47. Tipo de gravamen incrementado para las transmisiones patrimoniales onerosas de determinados bienes muebles.

El tipo aplicable a las transmisiones de vehículos de turismo y vehículos todoterreno que, según las características técnicas, superen los 15 caballos de potencia fiscal, así como a las embarcaciones de recreo con más de ocho metros de eslora y aquellos otros bienes muebles que se puedan considerar como objetos de arte y antigüedades, según la definición que de los mismos se realiza en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, será del 8%.

```catala-metadata
declaration scope FiftyVehicleTransfer:
  input taxable_base content money
  input passenger_vehicle content boolean
  input fiscal_horsepower content decimal
  input recreational_boat content boolean
  input length_metres content decimal
  input art_or_antique content boolean
  output tax_amount content money

```

```catala
scope FiftyVehicleTransfer:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and ((passenger_vehicle and fiscal_horsepower > 15.0) or (recreational_boat and length_metres > 8.0) or art_or_antique)
    then $1.00 * ((decimal of taxable_base) * 0.08000) else $0
```
