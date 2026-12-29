> Module Isd_cataluna_inheritance_nature
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-16 — ISD 2026 · Cataluña · Sucesiones · patrimonio natural

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:843-845`

###### Artículo 631-27. Supuestos de aplicación.

En las adquisiciones por causa de muerte que correspondan al cónyuge, a los descendientes, a los ascendientes o a los colaterales hasta el tercer grado del causante, puede aplicarse en la base imponible una reducción del 95 % del valor de las fincas rústicas de dedicación forestal ubicadas en terrenos incluidos en un espacio integrado en el Plan de espacios de interés natural o en un espacio integrado en la red Natura 2000.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:847-849`

###### Artículo 631-28. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento del bien en el patrimonio del adquirente durante los diez años siguientes a la fecha de la muerte del causante, salvo que el adquirente fallezca en este plazo.

```catala-metadata
declaration scope CataloniaIsdInheritanceNature:
  input reduction_base content decimal
  input eligible_relative content boolean
  input forest_land content boolean
  input protected_area content boolean
  input retention_met content boolean
  output nature_reduction content money
  output nature_reduction_exact content decimal
```

```catala
scope CataloniaIsdInheritanceNature:
  definition nature_reduction_exact equals
    if eligible_relative and forest_land and protected_area and retention_met
    then (Decimal.max of 0.0, reduction_base) * 95%
    else 0.0
  definition nature_reduction equals $1.00 * nature_reduction_exact
```
