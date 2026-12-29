> Module Isd_aragon_inheritance_personal
> Using Fiscal_types

# W8-AR-05 · ISD 2026 · Aragón · Sucesiones · hijos, discapacidad y víctimas

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1043-1045`

###### Artículo 131-1. Reducción en la adquisición «mortis causa» por hijos del causante menores de edad.

Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, se aplicará en el Impuesto sobre Sucesiones y Donaciones una reducción de la base imponible del 100 por 100 del valor de ésta a las adquisiciones hereditarias que correspondan a los hijos del causante menores de edad. El importe de esta reducción no podrá exceder de 3.000.000 euros.

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1051-1053`

###### Artículo 131-2. Reducción en la adquisición mortis causa por personas con discapacidad.

Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, se aplicará en el Impuesto sobre Sucesiones y Donaciones una reducción de la base imponible del 100 por 100 del valor de esta a las adquisiciones hereditarias que correspondan a personas con un grado de discapacidad igual o superior al 65 por 100, de conformidad con el Real Decreto 1971/1999, de 23 de diciembre, de procedimiento para el reconocimiento, declaración y calificación del grado de discapacidad, o en la normativa aplicable en esta materia vigente en cada momento.

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1261-1263`

###### Artículo 131-11. Reducción en la adquisición mortis causa por descendientes, ascendientes y cónyuge del causante fallecido por actos de terrorismo o violencia de género.

Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, se aplicará en el Impuesto sobre Sucesiones y Donaciones una reducción de la base imponible del 100 por 100 del valor de esta a las adquisiciones hereditarias que correspondan a los descendientes, ascendientes y cónyuge del causante fallecido como consecuencia de actos de terrorismo o de violencia de género. La condición de víctima de terrorismo o de violencia de género será la reconocida en la normativa vigente aplicable en el momento del hecho causante.


```catala-metadata
declaration scope AragonIsdInheritancePersonal:
  input taxable_base content money
  input completed_age content integer
  input child content boolean
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input spouse_or_direct_relative content boolean
  input recognized_fatal_violence_or_terrorism content boolean
  output minor_reduction content money
  output minor_reduction_exact content decimal
  output disability_reduction content money
  output disability_reduction_exact content decimal
  output victim_reduction content money
  output victim_reduction_exact content decimal
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope AragonIsdInheritancePersonal:
  # Derechos por concepto. AR-12 limita su suma a la base disponible.
  definition minor_reduction_exact equals
    if child and completed_age >= 0 and completed_age < 18
    then Decimal.min of 3000000.0, (positive of taxable_base) else 0.0
  definition disability_reduction_exact equals
    if taxpayer_disability_level = AtLeast65 then positive of taxable_base else 0.0
  definition victim_reduction_exact equals
    if spouse_or_direct_relative and recognized_fatal_violence_or_terrorism
    then positive of taxable_base else 0.0
  definition minor_reduction equals money of minor_reduction_exact
  definition disability_reduction equals money of disability_reduction_exact
  definition victim_reduction equals money of victim_reduction_exact
```
