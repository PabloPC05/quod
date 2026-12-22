> Module Fifty_industrialland

# F50-27

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:888-895`

###### Artículo 27 ter. Bonificación en la cuota por actuaciones en suelo industrial y terciario.

1\. Se establece una bonificación en la cuota del impuesto del 50 por ciento aplicable en la modalidad de Actos Jurídicos Documentados para las primeras copias de escrituras y actas notariales que documenten los actos de agrupación, agregación, segregación y división que se efectúen sobre suelos destinados a uso industrial o terciario.

2\. La aplicación de la bonificación prevista requerirá que en la escritura o acta notarial que documenta el acto de agrupación, agregación, segregación o división quede expresamente recogido que el suelo sobre el que se actúa está destinado a uso industrial o terciario.

    > <small>Se añade por el art. 1.7 de la Ley 4/2024, de 9 de mayo. [Ref. BOE-A-2024-14546](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-14546)</small>

```catala-metadata
declaration scope FiftyIndustrialLand:
  input gross_tax content money
  input first_copy content boolean
  input qualifying_reorganisation content boolean
  input industrial_or_tertiary_use content boolean
  input expressly_recorded content boolean
  output relief_amount content money

```

```catala
scope FiftyIndustrialLand:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (first_copy and qualifying_reorganisation and industrial_or_tertiary_use and expressly_recorded)
    then $1.00 * ((decimal of gross_tax) * 0.50000) else $0
```
