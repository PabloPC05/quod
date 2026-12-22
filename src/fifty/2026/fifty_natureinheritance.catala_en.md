> Module Fifty_natureinheritance

# F50-42

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:843-846`

###### Artículo 631-27. Supuestos de aplicación.

En las adquisiciones por causa de muerte que correspondan al cónyuge, a los descendientes, a los ascendientes o a los colaterales hasta el tercer grado del causante, puede aplicarse en la base imponible una reducción del 95 % del valor de las fincas rústicas de dedicación forestal ubicadas en terrenos incluidos en un espacio integrado en el Plan de espacios de interés natural o en un espacio integrado en la red Natura 2000.

```catala-metadata
declaration scope FiftyNatureInheritance:
  input qualifying_value content money
  input qualifying_relative content boolean
  input forest_land content boolean
  input protected_natural_area content boolean
  input natura_network content boolean
  output reduction_amount content money

```

```catala
scope FiftyNatureInheritance:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (qualifying_relative and forest_land and (protected_natural_area or natura_network))
    then $1.00 * ((decimal of qualifying_value) * 0.95000) else $0
```
