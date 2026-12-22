> Module Fifty_vehicleregistration

# F50-06

`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1884-1897`

###### Artículo 17. Tipos impositivos del Impuesto Especial sobre Determinados Medios de Transporte.

Los tipos impositivos aplicables, en ejercicio de la competencia normativa reconocida en el artículo 51 de la Ley 22/2009 de 18 de diciembre, por la que se regula el sistema de financiación de las comunidades autónomas de régimen común y ciudades con estatuto de autonomía y se modifican determinadas normas tributarias, serán los siguientes:

a) Vehículos comprendidos en el Epígrafe 4.º del artículo 70.1 de la Ley 38/1992, de 28 de diciembre de Impuestos Especiales: 16 por 100

b) Vehículos comprendidos en el epígrafe 9.º del artículo 70.1 de la Ley 38/1992, de 28 de diciembre de Impuestos Especiales: 16 por 100.

    > <small>Se añade por el art. 18 de la Ley 13/2016, de 29 de diciembre. [Ref. BOE-A-2017-1291](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-1291).</small>

### CAPÍTULO VII. Impuesto sobre el Depósito de Residuos en Vertederos, la Incineración y la Coincineración de residuos

    > <small>Se añade por el art. 26 de la Ley 8/2022, de 29 de diciembre. [Ref. BOE-A-2023-5482](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-5482)</small>

```catala-metadata
declaration scope FiftyVehicleRegistration:
  input taxable_base content money
  input epigraph content integer
  output tax_amount content money

```

```catala
scope FiftyVehicleRegistration:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and ((epigraph = 4) or (epigraph = 9))
    then $1.00 * ((decimal of taxable_base) * 0.16000) else $0
```
