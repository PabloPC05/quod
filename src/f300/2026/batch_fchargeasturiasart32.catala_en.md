> Module Batch_fchargeasturiasart32

# F300-293

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:1326-1333`

###### Artículo 32. Tipos de gravamen aplicables a la transmisión onerosa de bienes muebles.

La cuota tributaria en la modalidad de transmisiones patrimoniales onerosas de bienes muebles se obtendrá aplicando sobre la base liquidable los siguientes tipos de gravamen:

a) El tipo general aplicable a las transmisiones de bienes muebles y semovientes, así como la constitución y cesión de derechos reales sobre los mismos, excepto los derechos reales de garantía, será del 4 por ciento.

b) No obstante lo dispuesto en la letra anterior, el tipo aplicable a las transmisiones de vehículos de turismo y vehículos todo terreno que superen los 15 caballos de potencia fiscal, según la clasificación establecida en las órdenes de precios medios de venta establecidos anualmente en Orden Ministerial, así como de embarcaciones de recreo con más de ocho metros de eslora y de aquellos otros bienes muebles que se puedan considerar como objetos de arte y antigüedades según la definición que de los mismos se realiza en la Ley del Impuesto sobre el Patrimonio, será del 8 por ciento.

```catala-metadata
declaration scope BatchFChargeAsturiasArt32:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFChargeAsturiasArt32:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.04000000)) else $0
```
