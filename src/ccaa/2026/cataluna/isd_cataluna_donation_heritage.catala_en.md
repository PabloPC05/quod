> Module Isd_cataluna_donation_heritage

# W8-CT-26 — ISD 2026 · Cataluña · Donaciones · patrimonio cultural

```catala-metadata
declaration scope CataloniaIsdDonationHeritage:
  input heritage_value content money
  input eligible_relative content boolean
  input registered_or_exempt_asset content boolean
  input retention_met content boolean
  input gratuitous_public_transfer content boolean
  output historical_heritage_reduction content money
  output historical_heritage_reduction_exact content decimal
```

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1085-1087`

###### Artículo 632-14. Supuestos de aplicación.

En las donaciones o cualquier otro negocio jurídico gratuito equiparable entre vivos a favor del cónyuge o de los descendientes, puede aplicarse en la base imponible una reducción del 95 % del valor de los bienes culturales de interés nacional y de los bienes muebles catalogados que hayan sido calificados e inscritos de acuerdo con la Ley 9/1993, de 30 de septiembre, del patrimonio cultural catalán; una reducción del 95 % del valor de los bienes integrantes del patrimonio histórico o cultural de otras comunidades autónomas que hayan sido calificados e inscritos de acuerdo con la normativa específica correspondiente, y una reducción del 95 % del valor de los bienes a que se refieren los apartados 1 y 3 del artículo 4 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1089-1091`

###### Artículo 632-15. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento de los bienes objeto de la donación en el patrimonio del donatario durante los cinco años siguientes a la donación, o al negocio jurídico equiparable, salvo que en este plazo fallezca el donatario o los bienes sean adquiridos a título gratuito por la Generalitat o por un ente local territorial de Cataluña.

```catala
scope CataloniaIsdDonationHeritage:
  definition historical_heritage_reduction_exact equals
    if eligible_relative and registered_or_exempt_asset and (retention_met or gratuitous_public_transfer)
    then (Decimal.max of 0.0, (decimal of heritage_value)) * 95%
    else 0.0

  definition historical_heritage_reduction equals money of historical_heritage_reduction_exact
```
