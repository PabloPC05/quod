> Module Isd_cataluna_donation_relocation
> Using Fiscal_types

# W8-CT-31 — ISD 2026 · Cataluña · Donaciones · vivienda por violencia machista

```catala-metadata
declaration scope CataloniaIsdDonationRelocation:
  input gift_value content money
  input prior_relief content money
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input income_tax_bases content money
  input personal_and_family_allowance content money
  input purpose_in_deed content boolean
  input cash_gift content boolean
  input land_for_construction content boolean
  input first_gift_date content date
  input delivery_date content date
  input deed_date content date
  input acquisition_date content date
  input completion_date content optional of date
  input occupation_date content optional of date
  input parking_spaces content integer
  input residence_three_years content boolean
  input forced_move content boolean
  input eligible_relationship content boolean
  input descendant content boolean
  input victim_status_proven content boolean
  input necessary_relocation content boolean
  input dependent_minor content boolean
  input first_home content boolean
  output relocation_reduction content money
  output relocation_reduction_exact content decimal
```

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1239-1243`

###### Artículo 632-25. Supuesto de aplicación.

1\. En las donaciones a ascendientes, descendentes y colaterales de segundo grado, que tengan la condición de víctimas de violencia machista de acuerdo con la Ley 5/2008, de 24 de abril, del derecho de las mujeres a erradicar la violencia machista, de una vivienda que tiene que constituir su vivienda habitual o de dinero destinado a la adquisición de esta vivienda habitual, se puede aplicar una reducción del 95 % del valor de la vivienda o el importe donado, con una reducción máxima de 100.000 euros, límite que se fija en 200.000 euros para las donatarias que tengan un grado de discapacidad igual o superior al 65 % o con algún hijo o hija menor a cargo. También se aplica la reducción en el caso que la donación sea de un terreno o de dinero para adquirirlo para que, en ambos casos, la descendiente construya su primera vivienda habitual.

2\. Los importes máximos que fija el apartado 1 se aplican tanto en el caso de una única donación como en el caso de donaciones sucesivas o simultáneas que, a tal efecto, son acumulables, tanto si son exclusivamente dinerarias como si combinan donación de vivienda o terreno y donación de dinero, y tanto si provienen del mismo ascendiente como si provienen de diferentes ascendientes. En las donaciones de dinero, la reducción solo se puede aplicar, con los límites mencionados, a las que se han hecho dentro de los seis meses anteriores a la adquisición de la vivienda o terreno, de acuerdo con lo establecido por la letra d del apartado 1 del artículo 632-21.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1249-1273`

###### Artículo 632-26. Requisitos.

1\. Para poder disfrutar de la reducción que establece esta subsección, hace falta que se cumplan los siguientes requisitos:

a) La condición de víctima de violencia machista en el ámbito de la pareja se acredita por alguno de los medios de prueba establecidos en la Ley 5/2008, de 24 de abril, del derecho de las mujeres a erradicar la violencia machista.

b) La adquisición de la vivienda debe obedecer a la necesidad de cambio de domicilio de la persona víctima de violencia machista y producirse como consecuencia de esta circunstancia.

c) La donación se debe formalizar en escritura pública, en la que se debe hacer constar de manera expresa la finalidad, en cada caso, de la donación:

– Que la vivienda constituirá la vivienda habitual del donatario.

– Que el terreno se destinará a la construcción de esta vivienda habitual.

– Que el dinero recibido se destinará a la adquisición del terreno o de la vivienda habitual del donatario. En el caso de donación dineraria, la escritura pública debe otorgarse en el plazo de un mes, a contar desde la entrega del dinero.

d) La suma general de las bases imponibles y del ahorro de la última declaración del impuesto sobre la renta de las personas físicas presentada por la donataria no puede ser superior, restando los mínimos personal y familiar, a 36.000 euros.

e) En el caso de donaciones de dinero, la donataria debe adquirir la vivienda en el plazo de seis meses, a contar de la fecha de la donación o, si hay sucesivas, a contar de la fecha de la primera donación.

2\. Al efecto de la aplicación de la reducción se debe estar a lo establecido en las letras a), b), c) y d) del apartado 2 del artículo 632-21.

3\. Esta reducción se entiende concedida con carácter provisional y queda condicionada al cumplimiento de los requisitos temporales establecidos en el apartado 2 de este artículo.

4\. En el caso de incumplimiento de los requisitos a que está condicionada la aplicación de esta reducción, el sujeto pasivo debe presentar e ingresar, en el plazo de un mes, a contar des del día siguiente al de la fecha en que se produjo el incumplimiento, la autoliquidación correspondiente por la parte del impuesto que haya dejado de ingresar como consecuencia de la reducción aplicada, junto con los intereses de demora que se hayan devengado.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1139-1171`

###### Artículo 632-21. Requisitos.

1\. Para poder disfrutar de la reducción que establece esta subsección, es necesario que se cumplan los siguientes requisitos:

a) La donación debe formalizarse en escritura pública, en la que debe hacerse constar de manera expresa la finalidad, en cada caso, de la donación:

– Que la vivienda constituirá la primera vivienda habitual del donatario.

– Que el terreno se destinará a la construcción de esta primera vivienda habitual.

– Que el dinero recibido se destinará a la adquisición del terreno o de la primera vivienda habitual del donatario. En caso de donación dineraria, la escritura pública debe otorgarse en el plazo de un mes, a contar desde la entrega del dinero.

b) El donatario no puede tener más de treinta y seis años, salvo que tenga un grado de discapacidad igual o superior al 65 %.

c) La suma de las bases imponibles general y del ahorro de la última declaración del impuesto sobre la renta de las personas físicas presentada por el donatario no puede ser superior, restando los mínimos personal y familiar, a 36.000 euros.

d) En caso de donaciones de dinero, el donatario debe adquirir la vivienda en el plazo de seis meses, a contar de la fecha de la donación o, si hay donaciones sucesivas, a contar de la fecha de la primera donación.

2\. A efectos de la aplicación de la reducción establecida en esta subsección:

a) Se considera vivienda habitual tanto la vivienda como un trastero y hasta dos plazas de aparcamiento que hayan sido adquiridos simultáneamente en unidad de acto o estén situados en el mismo edificio o complejo urbanístico, y siempre que, en ambos casos, en el momento de la transmisión se encuentren a disposición del donante, sin haber sido cedidos a terceras personas.

b) Para considerar que la vivienda constituye la vivienda habitual del contribuyente debe haber sido habitada de forma efectiva y permanente por el contribuyente en el plazo de doce meses, contados a partir de la fecha de adquisición de la vivienda o de finalización de las obras de construcción. En este último caso, las obras deben finalizar dentro de un plazo de tres años, a contar desde la donación.

c) Se considera vivienda habitual la vivienda en la que el contribuyente resida durante un plazo continuado de tres años. Se entiende que la vivienda tiene también este carácter cuando, a pesar de no haber transcurrido el plazo de tres años, concurran circunstancias que necesariamente exijan el cambio de vivienda, como la celebración de matrimonio, separación matrimonial, constitución de pareja estable, extinción de pareja estable, traslado laboral, obtención de primer empleo o de empleo más ventajoso u otras análogas.

d) Si la vivienda ha sido habitada de forma efectiva y permanente por el contribuyente en el plazo de doce meses, contados a partir de la fecha de adquisición o de finalización de las obras, el plazo de tres años al que se refiere la letra *c* se computa desde esta última fecha.

e) Se considera adquisición de la primera vivienda habitual la adquisición en plena propiedad de la totalidad de la vivienda o, en caso de cónyuges o futuros contrayentes, de una parte indivisa de la vivienda.

3\. Esta reducción se entiende concedida con carácter provisional y está condicionada al cumplimiento de los requisitos temporales establecidos en las letras b), c) y d) del apartado 2.

4\. En caso de incumplimiento de los requisitos a que está condicionada la aplicación de esta reducción, el sujeto pasivo debe presentar e ingresar, en el plazo de un mes, a contar des del día siguiente al de la fecha en que se produjo el incumplimiento, la autoliquidación correspondiente por la parte del impuesto que haya dejado de ingresar como consecuencia de la reducción aplicada, junto con los intereses de demora que se hayan devengado.

```catala
scope CataloniaIsdDonationRelocation:
  definition relocation_reduction_exact equals
    let severe_disability equals taxpayer_disability_level = AtLeast65 in
    let ceiling equals if severe_disability or dependent_minor then 200000.0 else 100000.0 in
    let remaining equals Decimal.max of 0.0, (ceiling - (Decimal.max of 0.0, (decimal of prior_relief))) in
    let cash_in_time equals
      first_gift_date <= delivery_date and delivery_date <= deed_date
      and deed_date <= (Date.add_round_down of delivery_date, 1 month)
      and delivery_date <= acquisition_date
      and acquisition_date <= (Date.add_round_down of first_gift_date, 6 month)
    in
    # Una fecha pendiente admite concesión provisional. El expediente aporta el incumplimiento.
    let occupation_start equals
      if land_for_construction then completion_date else Present content acquisition_date
    in
    let dates_met equals
      match occupation_start with pattern
      -- Absent: occupation_date = Absent
      -- Present content start_date:
        start_date >= acquisition_date
        and (not land_for_construction or start_date <= (Date.add_round_down of delivery_date, 3 year))
        and (match occupation_date with pattern
             -- Absent: true
             -- Present content occupied:
               occupied >= start_date and occupied <= (Date.add_round_down of start_date, 12 month))
    in
    if eligible_relationship and victim_status_proven and necessary_relocation
       and (not land_for_construction or (descendant and first_home))
       and purpose_in_deed and (not cash_gift or cash_in_time)
       and (decimal of income_tax_bases) - (decimal of personal_and_family_allowance) <= 36000.0
       and parking_spaces >= 0 and parking_spaces <= 2 and dates_met
       and (residence_three_years or forced_move)
    then Decimal.min of remaining, ((Decimal.max of 0.0, (decimal of gift_value)) * 95%)
    else 0.0

  definition relocation_reduction equals money of relocation_reduction_exact
```
