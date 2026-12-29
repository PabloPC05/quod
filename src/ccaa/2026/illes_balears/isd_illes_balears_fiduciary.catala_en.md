> Module Isd_illes_balears_fiduciary

# W8-IB-02 · ISD 2026 · Illes Balears · Distribución y fiducia

La salida selecciona el tratamiento de la asignación. La valoración individual
del bien identificado se efectúa en la liquidación correspondiente.

```catala-metadata
declaration scope BalearicIslandsIsdFiduciary:
  input civil_section_applies content boolean
  input designated_assets content boolean
  input distribution_by_testator_or_heir content boolean
  input fiduciary_assignment content boolean
  output specific_assignment_rules content boolean
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1983-1985`

###### Artículo 58. Asignación o distribución de bienes determinados y fiducia sucesoria.

A las asignaciones o distribuciones de bienes determinados realizadas por el testador o el heredero distribuidor, a las que se refiere el segundo párrafo del artículo 48 de la Compilación de Derecho Civil de las Illes Balears, así como a las realizadas por el fiduciario en virtud de la fiducia sucesoria regulada en el artículo 71 de la citada compilación, se les aplicará lo establecido en el artículo 27.2 de la Ley del Impuesto sobre Sucesiones y Donaciones y en el artículo 56.2 del Reglamento del Impuesto sobre Sucesiones y Donaciones.

Fuente `sources/isd_29_1987/2026/BOE-A-1987-28141.md:621-627`

###### Artículo 27. Partición y excesos de adjudicación.

1\. En las sucesiones por causa de muerte, cualesquiera que sean las particiones y adjudicaciones que los interesados hagan, se considerará para los efectos del impuesto como si se hubiesen hecho con estricta igualdad y con arreglo a las normas reguladoras de la sucesión, estén o no los bienes sujetos al pago del impuesto por la condición del territorio o por cualquier otra causa y, en consecuencia, los aumentos que en la comprobación de valores resulten se prorratearán entre los distintos adquirentes o herederos.

2\. Si los bienes en cuya comprobación resultare aumento de valores o a los que deba aplicarse la no sujeción fuesen atribuidos específicamente por el testador a persona determinada o adjudicados en concepto distinto del de herencia, los aumentos o disminuciones afectarán sólo al que adquiera dichos bienes.

3\. Se liquidarán excesos de adjudicación, según las normas establecidas en el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados cuando existan diferencias, según el valor declarado, en las adjudicaciones efectuadas a los herederos o legatarios, en relación con el título hereditario; también se liquidarán los excesos de adjudicación cuando el valor comprobado de lo adjudicado a uno de los herederos o legatarios exceda del 50 por 100 del valor que le correspondería en virtud de su título, salvo en el supuesto de que los valores declarados sean iguales o superiores a los que resultarían de la aplicación de las reglas del Impuesto sobre el Patrimonio Neto.

## Cálculo

```catala
scope BalearicIslandsIsdFiduciary:
  definition specific_assignment_rules equals
    civil_section_applies and designated_assets and
    (distribution_by_testator_or_heir or fiduciary_assignment)
```
