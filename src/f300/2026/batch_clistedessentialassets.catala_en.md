> Module Batch_clistedessentialassets

# F300-140

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:5147-5168`

###### Artículo 511 bis. Competencias adicionales.

1\. En las sociedades cotizadas constituyen materias reservadas a la competencia de la junta general, además de las reconocidas en el artículo 160, las siguientes:

a) La transferencia a entidades dependientes de actividades esenciales desarrolladas hasta ese momento por la propia sociedad, aunque esta mantenga el pleno dominio de aquellas.

b) Las operaciones cuyo efecto sea equivalente al de la liquidación de la sociedad.

c) La política de remuneraciones de los consejeros en los términos establecidos en esta ley.

2\. Se presumirá el carácter esencial de las actividades y de los activos operativos cuando el volumen de la operación supere el veinticinco por ciento del total de activos del balance.

    > <small>Se añade por el art. único.31 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

#### Sección 2.ª El reglamento de la junta general

    > <small>Se renumera por el art. único.32 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

    > <small>Su anterior numeración era «Sección 1.ª»</small>

    > <small>Se añade por el art. 2.1 de la Ley 25/2011, de 1 de agosto. [Ref. BOE-A-2011-13240](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-13240).</small>

```catala-metadata
declaration scope BatchCListedEssentialAssets:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCListedEssentialAssets:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure > 25.0000)
```
