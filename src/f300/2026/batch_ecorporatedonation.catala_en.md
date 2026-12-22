> Module Batch_ecorporatedonation

# F300-208

`sources/aux/2026/BOE-A-2002-25039.md:532-545`

###### Artículo 20. Deducción de la cuota del Impuesto sobre Sociedades.

1\. Los sujetos pasivos del Impuesto sobre Sociedades tendrán derecho a deducir de la cuota íntegra, minorada en las deducciones y bonificaciones previstas en los Capítulos II, III y IV del Título VI de la Ley 43/1995, de 27 de diciembre, del Impuesto sobre Sociedades, el 40 % de la base de la deducción determinada según lo dispuesto en el artículo 18. Las cantidades correspondientes al período impositivo no deducidas podrán aplicarse en las liquidaciones de los períodos impositivos que concluyan en los 10 años inmediatos y sucesivos.

Si en los dos períodos impositivos inmediatos anteriores se hubieran realizado donativos, donaciones o aportaciones con derecho a deducción en favor de una misma entidad, siendo el importe del donativo, donación o aportación de este período impositivo y el del período impositivo anterior, por importe igual o superior, en cada uno de ellos, al del período impositivo inmediato anterior, el porcentaje de deducción aplicable a la base de la deducción en favor de esa misma entidad será el 50 %.

2\. La base de esta deducción no podrá exceder del 15 % de la base imponible del período impositivo. Las cantidades que excedan de este límite se podrán aplicar en los períodos impositivos que concluyan en los diez años inmediatos y sucesivos.

    > <small>Se modifica por el art. 129.7 del Real Decreto-ley 6/2023, de 19 de diciembre. [Ref. BOE-A-2023-25758#a1-41](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-25758)</small>

    > <small>Véase, sobre elevación de los límites y porcentajes de las deducciones en algunas de las actividades para el año 2020, el art. 5 del Real Decreto-ley 18/2019, de 27 de diciembre. [Ref. BOE-A-2019-18611#a5](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-18611)</small>

    > <small>Se modifica el apartado 1, con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2015, por la disposición final 5.2 de la Ley 27/2014, de 27 de noviembre. [Ref. BOE-A-2014-12328](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12328).</small>

```catala-metadata
declaration scope BatchECorporateDonation:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchECorporateDonation:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.40000000)) else $0
```
