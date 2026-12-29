> Module Isd_illes_balears_donation_farm
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-22 · ISD 2026 · Illes Balears · Donaciones · explotación agraria

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1771-1789`

###### Artículo 47 bis. Reducción por adquisiciones de terrenos en suelo rústico o de activos afectos a una explotación agraria.

1\. Cuando en la base imponible correspondiente a una adquisición lucrativa *inter vivos* del cónyuge, de los descendientes o de los colaterales por consanguinidad hasta el tercer grado, esté incluido el valor de un terreno rústico, u otros terrenos que no tengan la condición de edificables, incluidas las construcciones de cualquier naturaleza que en ellos se encuentren, que sean necesarios para el desarrollo de una explotación agraria ubicada en las Illes Balears, así como de cualquier activo afecto a una explotación agraria, para obtener la base liquidable se aplicará a la base imponible una reducción del 100% del valor de la explotación.

2\. La aplicación de esta reducción queda condicionada al cumplimiento de los siguientes requisitos:

a) El adquirente tiene que ser agricultor profesional titular de una explotación agraria, a los efectos de la Ley 19/1995, de 4 de julio, de modernización de las explotaciones agrarias, o socio de una sociedad agraria de transformación, cooperativa o sociedad civil agraria con domicilio fiscal en las Illes Balears, que tenga la condición de explotación prioritaria, o bien ser titular de una explotación agraria siempre que al menos el 50% de sus miembros sean agricultores profesionales titulares de una explotación agraria, de acuerdo con la citada Ley 19/1995.

b) Los bienes adquiridos quedarán afectos a la explotación agraria del adquirente o de la sociedad agraria de transformación, cooperativa o sociedad civil agraria.

c) La actividad agraria o actividad complementaria debe mantenerse durante un periodo de cinco años posteriores a la adquisición, salvo que el adquirente o el arrendatario muera durante este plazo.

d) Más del 50% de las rentas del adquirente deben derivar de la actividad agraria.

e) Los inmuebles accesorios que sean vivienda no podrán tener una superficie superior a 130 metros cuadrados.

Asimismo, no se considerarán accesorios las piscinas ni las instalaciones deportivas.

3\. El incumplimiento del plazo de mantenimiento de la actividad a que se refiere la letra c) del apartado 2 anterior comportará la pérdida del beneficio fiscal, y el contribuyente deberá presentar, en el plazo de un mes desde que se produzca el incumplimiento, una declaración con la parte del impuesto que se ha dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengado.

```catala-metadata
declaration scope BalearicIslandsIsdDonationFarm:
  input farm_value content money
  input qualified_relationship content boolean
  input balearic_farm content boolean
  input affected_assets content boolean
  input farm_income_share content decimal
  input retained_or_death content boolean
  input accessory_home_value content money
  input accessory_area content decimal
  input professional_farmer content boolean
  input eligible_agricultural_partner content boolean
  input professional_member_share content decimal
  output farm_reduction content money
  output farm_reduction_exact content decimal
```

```catala
scope BalearicIslandsIsdDonationFarm:
  definition farm_reduction_exact equals
    let holder_eligible equals
      professional_farmer or eligible_agricultural_partner or professional_member_share >= 50%
    in
    let accessory equals
      if accessory_area <= 130.0 then Decimal.max of 0.0, (decimal of accessory_home_value)
      else 0.0
    in
    if qualified_relationship and balearic_farm and affected_assets and holder_eligible
      and retained_or_death and farm_income_share > 50%
    then (Decimal.max of 0.0, (decimal of farm_value)) + accessory
    else 0.0

  definition farm_reduction equals money of farm_reduction_exact
```
