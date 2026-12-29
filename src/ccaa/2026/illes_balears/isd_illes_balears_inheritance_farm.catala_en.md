> Module Isd_illes_balears_inheritance_farm

# W8-IB-10 · ISD 2026 · Illes Balears · Sucesiones · explotación agraria

El llamador acredita el parentesco, incluida la consanguinidad hasta tercer grado.
`farm_value` incluye la vivienda accesoria y excluye piscinas e instalaciones
deportivas. En participaciones se toma la porción atribuible. `retained_or_death`
controla el quinquenio y `income_met_before_fourth_year_end` la fecha de la renta.

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceFarm:
  input farm_value content money
  input qualified_relationship content boolean
  input balearic_farm content boolean
  input affected_assets content boolean
  input farm_income_share content decimal
  input retained_or_death content boolean
  input accessory_home_value content money
  input accessory_area content decimal
  input registry_notified content boolean
  input income_met_before_fourth_year_end content boolean
  output farm_reduction content money
  output farm_reduction_exact content decimal
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1463-1483`

###### Artículo 32. Reducción por adquisición de determinados bienes, participaciones societarias o elementos afectos a una explotación agraria.

1\. Cuando en la base imponible de una adquisición por causa de muerte, incluidos los pactos sucesorios, que corresponda al cónyuge, a los ascendientes, a los descendientes o a los colaterales por consanguinidad hasta el tercer grado del causante, esté incluido el valor de un terreno rústico, u otros terrenos que no tengan la condición de edificables, incluidas las construcciones de cualquier naturaleza que en ellos se encuentren y que sean necesarios para el desarrollo de una explotación agraria, así como los valores de elementos afectos a una explotación agraria, todos ellos ubicados en las Illes Balears, para obtener la base liquidable se aplicará a la base imponible una reducción del 100% del valor de estos bienes.

2\. El mismo porcentaje de reducción previsto en el apartado anterior se aplicará a las adquisiciones por causa de muerte, incluidos los pactos sucesorios, de participaciones en entidades y sociedades mercantiles cuyo activo esté constituido por terrenos rústicos, u otros terrenos que no tengan la condición de edificables, incluidas las construcciones de cualquier naturaleza que en ellos se encuentren, que sean necesarios para el desarrollo de una explotación agraria, así como los activos afectos a una explotación agraria, todos ellos ubicados en las Illes Balears.

3\. La aplicación de esta reducción queda condicionada al cumplimiento de los siguientes requisitos:

a) El adquirente deberá comunicar al registro insular agrario el cambio de titularidad de la explotación agraria, mediante la presentación de los documentos justificativos correspondientes.

b) Los bienes adquiridos deberán quedar afectos a la explotación agraria.

c) La actividad agraria o actividad complementaria deberá mantenerse durante un periodo de cinco años posteriores a la adquisición, salvo que el adquirente muera durante este plazo.

d) Más del 50% de las rentas del adquirente deberán derivar de la actividad agraria con anterioridad a la finalización del cuarto año desde la adquisición.

e) Los inmuebles accesorios que sean vivienda no podrán tener una superficie superior a 130 metros cuadrados.

Asimismo, no se considerarán accesorios las piscinas ni las instalaciones deportivas.

4\. El incumplimiento de los plazos a que se refieren las letras c) y d) del apartado 3 anterior comportará la pérdida del beneficio fiscal, y el contribuyente deberá presentar, en el plazo de un mes desde que se produzca el incumplimiento, una declaración con la parte del impuesto que se ha dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

## Cálculo

```catala
scope BalearicIslandsIsdInheritanceFarm:
  definition farm_reduction_exact equals
    let excluded_home equals
      if accessory_area > 130.0 then Decimal.max of 0.0, (decimal of accessory_home_value)
      else 0.0
    in
    if qualified_relationship and balearic_farm and affected_assets and registry_notified
       and retained_or_death and income_met_before_fourth_year_end and farm_income_share > 50%
    then Decimal.max of 0.0, ((decimal of farm_value) - excluded_home)
    else 0.0
  definition farm_reduction equals money of farm_reduction_exact
```
