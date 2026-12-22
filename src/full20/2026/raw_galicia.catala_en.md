> Module Raw_galicia

# R20-13

###### Artículo 13 quater. Bonificación en la cuota íntegra.

Sobre la cuota íntegra del impuesto se aplicará una bonificación del 50 % de su importe.

    > <small>Se modifica por el art. 6 de la Ley 7/2022, de 27 de diciembre. [Ref. BOE-A-2023-6382](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-6382)</small>

    > <small>Se añade por el art. 2.1 de la Ley 18/2021, de 27 de diciembre. [Ref. BOE-A-2022-3415](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-3415)</small>

### CAPÍTULO IV. Impuesto sobre transmisiones patrimoniales y actos jurídicos documentados

#### Sección 1.ª Tipos de gravamen

```catala-metadata
declaration scope RawGalicia:
  input gross_tax content money
  input solidarity_tax content money
  input other_deductions content money
  output suspended content boolean
  output ordinary_rebate content money
  output rebate content money
  output remaining_deductions content money

```

```catala
scope RawGalicia:
  definition suspended equals true
  definition ordinary_rebate equals $1.00 * ((decimal of gross_tax) * 0.50000000)
  label ordinary_rebate
  definition rebate equals ordinary_rebate
  exception ordinary_rebate
  definition rebate under condition suspended
  consequence equals Money.max of ($0, ordinary_rebate - solidarity_tax)
  label ordinary_remaining_deductions
  definition remaining_deductions equals other_deductions
  exception ordinary_remaining_deductions
  definition remaining_deductions under condition suspended and solidarity_tax > ordinary_rebate
  consequence equals Money.max of ($0, other_deductions - (solidarity_tax - ordinary_rebate))
```
