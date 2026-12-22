> Module Raw_bullion

# R20-05

###### Artículo 51 bis. Concepto de oro de inversión.

A efectos de lo dispuesto en el apartado noveno del anexo de la Ley del Impuesto, se considerará que se ajustan en la forma aceptada por los mercados de lingotes los siguientes pesos:

a) Para los lingotes de 12,5 kilogramos, aquellos cuyo contenido en oro puro oscile entre 350 y 430 onzas.

b) Para los restantes pesos mencionados, las piezas cuyos pesos reales no difieran de aquellos en más de un 2 por 100.

    > <small>Se añade por el art. 1.9 del Real Decreto 3422/2000, de 15 de diciembre. [Ref. BOE-A-2000-22718](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-22718)</small>

```catala-metadata
declaration scope RawBullion:
  input weight_unit content integer
  input nominal_weight content decimal
  input actual_weight content decimal
  input pure_gold content decimal
  input is_bar content boolean
  input fineness content decimal
  output listed_weight content boolean
  output accepted_weight content boolean
  output investment_gold content boolean

```

```catala
scope RawBullion:
  definition listed_weight equals (weight_unit = 1 and nominal_weight = 12.50000000) or (weight_unit = 1 and nominal_weight = 1.00000000) or (weight_unit = 2 and nominal_weight = 500.00000000) or (weight_unit = 2 and nominal_weight = 250.00000000) or (weight_unit = 2 and nominal_weight = 100.00000000) or (weight_unit = 2 and nominal_weight = 50.00000000) or (weight_unit = 2 and nominal_weight = 20.00000000) or (weight_unit = 2 and nominal_weight = 10.00000000) or (weight_unit = 2 and nominal_weight = 5.00000000) or (weight_unit = 2 and nominal_weight = 2.50000000) or (weight_unit = 2 and nominal_weight = 2.00000000) or (weight_unit = 3 and nominal_weight = 100.00000000) or (weight_unit = 3 and nominal_weight = 10.00000000) or (weight_unit = 3 and nominal_weight = 5.00000000) or (weight_unit = 3 and nominal_weight = 1.00000000) or (weight_unit = 3 and nominal_weight = 0.50000000) or (weight_unit = 3 and nominal_weight = 0.25000000) or (weight_unit = 4 and nominal_weight = 10.00000000) or (weight_unit = 4 and nominal_weight = 5.00000000) or (weight_unit = 4 and nominal_weight = 1.00000000) or (weight_unit = 5 and nominal_weight = 10.00000000)
  label ordinary_accepted_weight
  definition accepted_weight equals listed_weight and actual_weight >= nominal_weight * 0.98000000 and actual_weight <= nominal_weight * 1.02000000
  exception ordinary_accepted_weight
  definition accepted_weight under condition weight_unit = 1 and nominal_weight = 12.50000000
  consequence equals is_bar and pure_gold >= 350.00000000 and pure_gold <= 430.00000000
  definition investment_gold equals accepted_weight and fineness >= 995.00000000
```
