> Module Fifty_culturalgoods

# F50-10

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1039-1044`

###### Artículo 14 bis. Tipo de gravamen aplicable a las transmisiones onerosas de determinados bienes muebles de carácter cultural.

El tipo de gravamen aplicable a las transmisiones onerosas de bienes muebles inscritos en el Catálogo General del Patrimonio Histórico de las Illes Balears o en el Registro de Bienes de Interés Cultural de las Illes Balears es del 1 % cuando el adquirente incorpore los bienes mencionados a una empresa, actividad o proyecto de carácter cultural, científico o de desarrollo tecnológico, en los términos que prevé la Ley 3/2015, de 23 de marzo, por la que se regula el consumo cultural y el mecenazgo cultural, científico y de desarrollo tecnológico, y se establecen medidas tributarias.

    > <small>Se añade por la disposición final 2.3 de la Ley 3/2015, de 23 de marzo. [Ref. BOE-A-2015-4331#dfsegunda-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-4331).</small>

```catala-metadata
declaration scope FiftyCulturalGoods:
  input taxable_base content money
  input registered_goods content boolean
  input cultural_project content boolean
  output tax_amount content money

```

```catala
scope FiftyCulturalGoods:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (registered_goods and cultural_project)
    then $1.00 * ((decimal of taxable_base) * 0.01000) else $0
```
