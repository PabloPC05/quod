> Module Isd_illes_balears_donation_partition
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-20 · ISD 2026 · Illes Balears · Donaciones · exceso en partición hereditaria

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1757-1759`

###### Artículo 45 quater. Reducción por excesos de adjudicación en adquisiciones por causa de muerte.

Se establece una reducción del 100 % de la parte de la base imponible correspondiente a los excesos de adjudicación en adquisiciones inmobiliarias u otros bienes indivisibles por causa de muerte, incluidos los pactos sucesorios, de los sujetos pasivos de los grupos I, II y III, siempre que haya acuerdo de los sujetos pasivos en la partición de estos bienes y no sea posible que el exceso de adjudicación imputable al sujeto pasivo se compense con otros bienes del mismo caudal hereditario.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1983-1985`

###### Artículo 58. Asignación o distribución de bienes determinados y fiducia sucesoria.

A las asignaciones o distribuciones de bienes determinados realizadas por el testador o el heredero distribuidor, a las que se refiere el segundo párrafo del artículo 48 de la Compilación de Derecho Civil de las Illes Balears, así como a las realizadas por el fiduciario en virtud de la fiducia sucesoria regulada en el artículo 71 de la citada compilación, se les aplicará lo establecido en el artículo 27.2 de la Ley del Impuesto sobre Sucesiones y Donaciones y en el artículo 56.2 del Reglamento del Impuesto sobre Sucesiones y Donaciones.

```catala-metadata
declaration scope BalearicIslandsIsdDonationPartition:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input excess_value content money
  input immovable_or_indivisible content boolean
  input agreed_partition content boolean
  input compensable_in_estate content boolean
  output partition_reduction content money
  output partition_reduction_exact content decimal
```

```catala
scope BalearicIslandsIsdDonationPartition:
  definition partition_reduction_exact equals
    if relationship_group != GroupIV and immovable_or_indivisible
      and agreed_partition and (not compensable_in_estate)
    then Decimal.max of 0.0, (decimal of excess_value)
    else 0.0

  definition partition_reduction equals money of partition_reduction_exact
```
