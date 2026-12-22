> Module Fifty_farmequipment

# F50-24

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:1377-1384`

###### Artículo 32 quinquies. Deducción aplicable a adquisiciones de maquinaria agraria por parte de titulares de explotaciones agrarias o ganaderas en funcionamiento.

A las transmisiones inter vivos de tractores, remolques, semirremolques y maquinaria agraria se les aplicará una deducción del 100 por ciento de la cuota en los supuestos en que el adquirente sea titular de una explotación agraria o ganadera en funcionamiento y el bien adquirido se afecte al desarrollo de la citada actividad.

Para la aplicación de la deducción habrá de acreditarse el alta en el Censo de Empresarios, Profesionales y Retenedores en el epígrafe correspondiente a la actividad a desarrollar así como que la citada actividad constituye su principal fuente de renta.

    > <small>Se añade por el art. 39.16 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

```catala-metadata
declaration scope FiftyFarmEquipment:
  input gross_tax content money
  input qualifying_equipment content boolean
  input operating_farm content boolean
  input farm_use content boolean
  input census_registration content boolean
  input main_income_source content boolean
  output relief_amount content money

```

```catala
scope FiftyFarmEquipment:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (qualifying_equipment and operating_farm and farm_use and census_registration and main_income_source)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0
```
