> Module Isd_cataluna_inheritance_heritage
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-15 — ISD 2026 · Cataluña · Sucesiones · patrimonio cultural

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:833-835`

###### Artículo 631-25. Supuestos de aplicación.

En las adquisiciones por causa de muerte que correspondan al cónyuge, a los descendientes, a los ascendientes o a los colaterales hasta el tercer grado del causante, puede aplicarse en la base imponible una reducción del 95 % del valor de los bienes culturales de interés nacional y de los bienes muebles catalogados que hayan sido calificados e inscritos de acuerdo con la Ley 9/1993, de 30 de septiembre, del patrimonio cultural catalán; una reducción del 95 % del valor de los bienes integrantes del patrimonio histórico o cultural de otras comunidades autónomas que hayan sido calificados e inscritos de acuerdo con la correspondiente normativa específica; una reducción del 95 % del valor de los bienes a que se refieren los apartados 1 y 3 del artículo 4 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, y una reducción del 95 % del valor de la obra propia de los artistas a que se refiere el artículo 4.3.b) de la citada Ley 19/1991, si el causante es el mismo artista.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:837-839`

###### Artículo 631-26. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida por esta subsección queda condicionado al mantenimiento de los bienes adquiridos en el patrimonio del adquirente durante los cinco años siguientes a la muerte del causante, salvo que dentro de este plazo fallezca el adquirente o los bienes sean adquiridos a título gratuito por la Generalitat o por un ente local territorial de Cataluña.

```catala-metadata
declaration scope CataloniaIsdInheritanceHeritage:
  input heritage_value content money
  input eligible_relative content boolean
  input registered_or_exempt_asset content boolean
  input retention_met content boolean
  input gratuitous_public_transfer content boolean
  input qualifying_own_work content boolean
  output historical_heritage_reduction content money
  output historical_heritage_reduction_exact content decimal
```

```catala
scope CataloniaIsdInheritanceHeritage:
  definition historical_heritage_reduction_exact equals
    if eligible_relative and (registered_or_exempt_asset or qualifying_own_work)
       and (retention_met or gratuitous_public_transfer)
    then (decimal of (Money.max of $0, heritage_value)) * 95%
    else 0.0
  definition historical_heritage_reduction equals $1.00 * historical_heritage_reduction_exact
```
