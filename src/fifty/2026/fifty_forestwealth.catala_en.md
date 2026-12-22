> Module Fifty_forestwealth

# F50-28

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:511-524`

###### Artículo 622-2. Bonificación de las propiedades forestales.

1\. El contribuyente puede aplicar una bonificación del 95 % en la parte de la cuota que corresponda proporcionalmente a las propiedades forestales, siempre y cuando dispongan de un instrumento de ordenación debidamente aprobado por la Administración forestal competente de Cataluña.

2\. En la aplicación de esta bonificación se tiene en cuenta tanto el valor del terreno como, si procede, el de las construcciones ubicadas en la finca forestal y que sean para su utilidad exclusiva.

## TÍTULO III. Impuesto sobre sucesiones y donaciones (artículo 631-1 - artículo 634-5)

### CAPÍTULO I. Adquisiciones por causa de muerte

#### Sección I. Reducciones de la base imponible

##### Subsección preliminar. Régimen general

```catala-metadata
declaration scope FiftyForestWealth:
  input gross_tax content money
  input forest_property content boolean
  input approved_management_plan content boolean
  output relief_amount content money

```

```catala
scope FiftyForestWealth:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (forest_property and approved_management_plan)
    then $1.00 * ((decimal of gross_tax) * 0.95000) else $0
```
