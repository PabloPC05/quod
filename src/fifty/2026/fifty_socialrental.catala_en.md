> Module Fifty_socialrental

# F50-29

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:1722-1727`

###### Artículo 641-9. Bonificación de los arrendamientos de viviendas del parque público destinado a alquiler social.

1\. Pueden disfrutar de una bonificación del 99 % de la cuota del impuesto en la modalidad de transmisiones patrimoniales onerosas los contratos de arrendamiento de viviendas del parque público destinado a alquiler social.

2\. A los efectos de lo establecido en el apartado 1, son viviendas del parque público destinados a alquiler social las que están adscritas al Fondo de Vivienda en Alquiler destinado a políticas sociales que coordina la Agencia de la Vivienda de Cataluña.

```catala-metadata
declaration scope FiftySocialRental:
  input gross_tax content money
  input lease content boolean
  input public_social_housing content boolean
  output relief_amount content money

```

```catala
scope FiftySocialRental:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (lease and public_social_housing)
    then $1.00 * ((decimal of gross_tax) * 0.99000) else $0
```
