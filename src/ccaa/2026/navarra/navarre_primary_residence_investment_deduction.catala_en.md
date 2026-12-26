> Module Navarre_primary_residence_investment_deduction
Catala-metadata congelada por el Planner en `docs/wave2_backlog/navarra.json` (huella `a84c67b70625dc70d82a924feea8aa085e769869a2d73508f0a2948997503723`):

```catala-metadata
declaration scope NavarrePrimaryResidenceInvestmentDeduction:
  # Disposición transitoria decimoquinta.1: cantidades satisfechas por la adquisición,
  # rehabilitación, ampliación o construcción de la vivienda habitual, o por las obras de
  # adecuación, iniciadas o abonadas antes del 1 de enero de 2013.
  input amounts_paid_in_period content money
  input acquisition_or_works_before_2013 content boolean
  # Disposición transitoria decimoquinta.2: base máxima de 7.000 euros en individual y de 15.000
  # euros en conjunta.
  input joint_filing content boolean
  # Disposiciones adicionales trigésima tercera y trigésima quinta: cinco puntos más (20 %, 23 % y
  # 35 %) para viviendas de precio libre limitado y de protección oficial, solo los diez primeros
  # períodos.
  input price_limited_or_protected_housing content boolean
  input periods_since_first_payment content integer
  input financial_entity_financed_amount content money
  internal deduction_rate content decimal
  internal basis_cap content decimal
  output primary_residence_investment_deduction content money
```

## Disposición adicional trigésima tercera. Deducción por inversión en vivienda habitual para adquisición de viviendas de precio libre limitado.

1\. A los efectos de la deducción por inversión en vivienda habitual, en el supuesto de cantidades satisfechas en el periodo impositivo por el primer adquirente de la vivienda que cumpla los requisitos para ser calificada como vivienda de precio libre limitado, se aplicará lo dispuesto en la disposición transitoria decimoquinta y los porcentajes de deducción establecidos en las letras a) y g) del artículo 62.1 se incrementarán en cinco puntos porcentuales y pasarán a ser, respectivamente, el 20 por 100, el 23 por 100 y el 35 por 100.

Dicho incremento de cinco puntos porcentuales solamente podrá aplicarse en el primer período impositivo en el que tenga lugar el pago de cantidades por el adquirente de la vivienda y en los nueve periodos impositivos inmediatos siguientes.

2\. El Departamento de Vivienda y Ordenación del Territorio acreditará que la vivienda cumple los requisitos para ser calificada como de precio libre limitado y, en particular, que se trata de la primera transmisión de vivienda nueva del promotor a persona física.

3\. La deducción prevista en la presente disposición adicional será de aplicación respecto de las viviendas de precio libre limitado cuyos contratos de compraventa hayan sido diligenciados administrativamente hasta el 31 de diciembre de 2011.

## Disposición adicional trigésima quinta. Deducción por inversión en vivienda habitual para adquisición de viviendas protegidas calificadas como de protección oficial o de precio tasado.

1\. A los efectos de la deducción por inversión en vivienda habitual, en el supuesto de cantidades satisfechas en el periodo impositivo por el adquirente de la vivienda que cumpla los requisitos para ser calificada como vivienda de protección oficial o de precio tasado, se aplicará lo dispuesto en la disposición transitoria decimoquinta y los porcentajes de deducción establecidos en la letras a) y g) del artículo 62.1 se incrementarán en cinco puntos porcentuales y pasarán a ser, respectivamente, el 20 por 100, el 23 por 100 y el 35 por 100.

Dicho incremento de cinco puntos porcentuales solamente podrá aplicarse en el primer periodo impositivo en el que tenga lugar el pago de cantidades por el adquirente de la vivienda y en los nueve periodos impositivos inmediatos siguientes.

2\. El Departamento de Vivienda y Ordenación del Territorio acreditará que la vivienda cumple los requisitos para ser calificada como de protección oficial o de precio tasado.

## Disposición transitoria decimoquinta. Régimen transitorio aplicable a la deducción por inversión en vivienda habitual: viviendas adquiridas o rehabilitadas antes del 1 de enero de 2013 así como obras iniciadas y cantidades abonadas antes de esa fecha.

1\. El sujeto pasivo podrá aplicar la deducción por inversión en vivienda habitual a partir del 1 de enero de 2016 con arreglo a las condiciones y requisitos vigentes a 31 de diciembre de 2012 y conforme a lo dispuesto en el apartado 2 siguiente, por las cantidades que satisfaga por alguno de los siguientes motivos:

a) Por la adquisición o rehabilitación de la vivienda habitual, siempre que ésta hubiera sido adquirida o rehabilitada antes del 1 de enero de 2013.

b) Por las obras de rehabilitación o de ampliación de la vivienda habitual, siempre que antes del 1 de enero de 2013 se hubiesen iniciado las mencionadas obras.

c) Por las obras de construcción de la vivienda habitual, siempre que antes del 1 de enero de 2013 se hubiesen iniciado las obras o antes de esa fecha se hubiesen satisfecho cantidades a cuenta al promotor de aquéllas.

d) Por las obras e instalaciones de adecuación de la vivienda a que se refiere el artículo 62.1.f) siempre que las mencionadas obras e instalaciones se hubiesen iniciado antes del 1 de enero de 2013.

e) En los supuestos de nulidad matrimonial, divorcio o separación judicial por la adquisición de la que fue, durante la vigencia del matrimonio, la vivienda habitual del sujeto pasivo y continúe teniendo tal condición para los hijos comunes y para el progenitor en cuya compañía queden, siempre que la vivienda hubiese sido adquirida antes del 1 de enero de 2013.

2\. La base máxima de la deducción será de 7.000 euros anuales en tributación individual y de 15.000 euros anuales en el supuesto de tributación conjunta.

## Implementación

```catala
scope NavarrePrimaryResidenceInvestmentDeduction:
  definition basis_cap equals
    if joint_filing then 15000.0 else 7000.0
  definition deduction_rate equals
    if acquisition_or_works_before_2013
      and price_limited_or_protected_housing
      and periods_since_first_payment >= 0
      and periods_since_first_payment < 10
    then 20%
    else if acquisition_or_works_before_2013 then 15% else 0%
  definition primary_residence_investment_deduction equals
    $1.00 * (
      ((decimal of (Money.min of (Money.max of $0, amounts_paid_in_period), ($1.00 * basis_cap))) * deduction_rate)
      + (if acquisition_or_works_before_2013
         then ((decimal of (Money.min of (Money.min of (Money.max of $0, amounts_paid_in_period), ($1.00 * basis_cap)), (Money.max of $0, financial_entity_financed_amount))) * 3%)
         else 0.0)
    )
```
