> Module Fifty_sportsgoods

# F50-11

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1045-1050`

###### Artículo 14 ter. Tipo de gravamen reducido aplicable en caso de transmisiones de determinados bienes de carácter deportivo.

El tipo aplicable a las transmisiones onerosas de bienes muebles imprescindibles para la práctica del deporte es del 1% cuando dichos bienes sean incorporados por la parte adquirente a una empresa, actividad o proyecto de carácter deportivo, siempre que la persona que adquiere el bien lo mantenga en su patrimonio, afecto a la empresa, la actividad o el proyecto deportivo, durante por lo menos cinco años desde su adquisición.

    > <small>Se añade por la disposición final 1.2 de la Ley 6/2015, de 30 de marzo. [Ref. BOE-A-2015-4791](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-4791).</small>

```catala-metadata
declaration scope FiftySportsGoods:
  input taxable_base content money
  input essential_sports_goods content boolean
  input sports_project content boolean
  input holding_years content integer
  output tax_amount content money

```

```catala
scope FiftySportsGoods:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (essential_sports_goods and sports_project and (holding_years >= 5))
    then $1.00 * ((decimal of taxable_base) * 0.01000) else $0
```
