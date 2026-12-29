> Module Isd_aragon_donation_family

# W8-AR-16 · ISD 2026 · Aragón · Donaciones · familia y primera vivienda

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1311-1321`

###### Artículo 132-2. Reducción en la base imponible del impuesto a favor del cónyuge y de los hijos del donante.

1\. Sin perjuicio de las reducciones de la base imponible previstas en la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, y de cualquier otra aplicable por disposición dictada por la Comunidad Autónoma de Aragón, las donaciones a favor del cónyuge y de los hijos otorgarán al donatario el derecho a la aplicación de una reducción del 100 por 100 de la base imponible del impuesto, conforme al siguiente régimen:

a) El importe de esta reducción, haya una o varias donaciones, de uno o varios donantes, sumado al de las restantes reducciones aplicadas por el contribuyente por el concepto "Donaciones" en los últimos cinco años, no podrá exceder de 100.000 euros. En caso contrario, se aplicará esta reducción en la cuantía correspondiente hasta alcanzar dicho límite.

b) La autoliquidación correspondiente a la donación, en la que se aplique este beneficio, deberá presentarse dentro del plazo para el pago del impuesto en período voluntario.

c) La reducción tiene el carácter de propia a los efectos previstos en el artículo 48 de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía.

2\. Los nietos del donante podrán gozar de la reducción de este artículo cuando hubiera premuerto su progenitor y este fuera hijo del donante.

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1463-1483`

###### Artículo 132-8. Reducción en la base imponible del impuesto a favor de los hijos del donante para la adquisición de vivienda habitual.

1\. Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, las donaciones a favor de los hijos de dinero para la adquisición de primera vivienda habitual o de un bien inmueble para su destino como primera vivienda habitual, en alguno de los municipios de la Comunidad Autónoma de Aragón en ambos casos, otorgarán al donatario el derecho a la aplicación de una reducción del 100 por 100 de la base imponible del impuesto, conforme a las siguientes condiciones:

a) El importe de esta reducción, haya una o varias donaciones, de uno o varios donantes, sumado al de las restantes reducciones aplicadas por el contribuyente por el concepto "Donaciones" en los últimos cinco años, no podrá exceder de la cantidad de 300.000 euros. En caso contrario, se aplicará esta reducción en la cuantía correspondiente hasta alcanzar dicho límite.

b) El patrimonio preexistente del contribuyente no podrá exceder de 100.000 euros.

c) El inmueble adquirido o recibido deberá reunir las condiciones de vivienda habitual, fijadas por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual en el Impuesto sobre la Renta de las Personas Físicas.

d) En caso de donación de dinero, la adquisición de la vivienda deberá haberse realizado o realizarse en el período comprendido entre los doce meses anteriores a la donación y los doce meses posteriores a la misma.

e) La vivienda habitual adquirida o recibida mediante la donación deberá mantenerse, en tal condición, durante los cinco años posteriores a la adquisición.

f)  La autoliquidación correspondiente a la donación en la que se aplique este beneficio deberá presentarse dentro del plazo establecido para ello.

g) Si en los cinco años posteriores a la donación se produjera la sucesión en la que coincidiesen donante y donatario en calidad de causante y causahabiente, respectivamente, la cuantía de la reducción aplicada en virtud del presente artículo se integrará en el cómputo de los límites para la aplicación, en su caso, de la reducción prevista en el artículo 131-5.

Los nietos del donante podrán gozar de la reducción de este artículo cuando hubiera premuerto su progenitor y este fuera hijo de aquel.

2\. Los hijos del donante podrán aplicarse esta reducción, en la adquisición de vivienda habitual, cuando hubieran perdido la primera vivienda habitual como consecuencia de la dación en pago o de un procedimiento de ejecución hipotecaria y se encuentren en alguna de las situaciones de vulnerabilidad o especial vulnerabilidad por circunstancias socioeconómicas a que se refiere el artículo 17 de la Ley 10/2016, de 1 de diciembre, de medidas de emergencia en relación con las prestaciones económicas del Sistema Público de Servicios Sociales y con el acceso a la vivienda en la Comunidad Autónoma de Aragón.


```catala-metadata
declaration scope AragonIsdDonationFamily:
  input taxable_base content money
  input spouse content boolean
  input equivalent_spouse content boolean
  input child_or_orphaned_grandchild content boolean
  input timely_filing content boolean
  input prior_gift_reductions content money
  input other_current_reductions content money
  input preexisting_wealth content money
  input eligible_home_amount content money
  input first_home_in_aragon content boolean
  input vulnerable_child_after_foreclosure content boolean
  input cash_gift content boolean
  input accrual_date content date
  input purchase_date content date
  input home_retained content boolean
  input home_elected_first content boolean
  input replacement_in_aragon content boolean
  output family_reduction content money
  output family_reduction_exact content decimal
  output first_home_reduction content money
  output first_home_reduction_exact content decimal
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration home_entitlement content decimal
  depends on child content boolean, timely content boolean, wealth content money,
    first_home content boolean, vulnerable content boolean, replacement content boolean,
    cash content boolean, accrued content date, purchased content date, retained content boolean,
    eligible_amount content money, remaining content decimal, used content decimal
  equals
    # El año natural evita la resta de doce meses desde enero en Catala C 1.3.2.
    let within_window equals
      purchased >= (Date.sub_round_down of accrued, 1 year)
      and purchased <= (Date.add_round_down of accrued, 1 year) in
    if child and timely and wealth <= $100,000 and retained
      and (first_home or (vulnerable and replacement)) and (not cash or within_window)
    then Decimal.max of 0.0,
      (Decimal.min of (decimal of eligible_amount), (Decimal.min of remaining, (300000.0 - used)))
    else 0.0

scope AragonIsdDonationFamily:
  # Para la segunda opción se descuenta también lo aplicado por la primera.
  definition family_reduction_exact equals
    let prior equals positive of prior_gift_reductions in
    let current equals positive of other_current_reductions in
    let available equals (decimal of taxable_base) - current in
    let home_first equals if home_elected_first then
      home_entitlement of child_or_orphaned_grandchild, timely_filing, preexisting_wealth,
        first_home_in_aragon, vulnerable_child_after_foreclosure, replacement_in_aragon,
        cash_gift, accrual_date, purchase_date, home_retained, eligible_home_amount,
        available, (prior + current)
      else 0.0 in
    if timely_filing and (spouse or equivalent_spouse or child_or_orphaned_grandchild)
    then Decimal.max of 0.0,
      ((Decimal.min of available, (100000.0 - prior - current)) - home_first)
    else 0.0

  definition first_home_reduction_exact equals
    let current equals (positive of other_current_reductions)
      + (if home_elected_first then 0.0 else family_reduction_exact) in
    home_entitlement of child_or_orphaned_grandchild, timely_filing, preexisting_wealth,
      first_home_in_aragon, vulnerable_child_after_foreclosure, replacement_in_aragon,
      cash_gift, accrual_date, purchase_date, home_retained, eligible_home_amount,
      ((decimal of taxable_base) - current), ((positive of prior_gift_reductions) + current)
  definition family_reduction equals money of family_reduction_exact
  definition first_home_reduction equals money of first_home_reduction_exact
```
