> Module Batch_cconvertibleexpertexemption

# F300-138

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:5123-5128`

###### Artículo 510. Emisión de obligaciones convertibles.

En las sociedades cotizadas, la emisión de obligaciones convertibles en acciones no exigirá los informes de experto independiente contemplados en el apartado 2 del artículo 414 y en la letra b) del apartado 2 del artículo 417 cuando esta no alcance el veinte por ciento del capital. La sociedad cotizada podrá, no obstante, obtener voluntariamente dichos informes. El informe de los administradores deberá justificar la razonabilidad de las condiciones financieras de la emisión y la idoneidad de la relación de conversión y sus fórmulas de ajuste para evitar la dilución de la participación económica de los accionistas.

    > <small>Se modifica por el art. 3.12 de la Ley 5/2021, de 12 de abril. [Ref. BOE-A-2021-5773#at](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-5773)</small>

```catala-metadata
declaration scope BatchCConvertibleExpertExemption:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCConvertibleExpertExemption:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure < 20.0000)
```
