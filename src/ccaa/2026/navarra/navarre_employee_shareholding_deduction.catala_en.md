> Module Navarre_employee_shareholding_deduction

# W2-NA-32 — Deducción por participación de las personas trabajadoras en el capital (art. 62.11)

Spec congelada en `docs/wave2_backlog/navarra.json`; `catala-metadata` reproducida literalmente.

Texto literal copiado de `sources/ccaa/2026/navarra/BON-n-2008-90013.md` en los intervalos fijados en la spec.

11\. Deducción por participación de las personas trabajadoras en el capital de la empresa.

a) Los sujetos pasivos podrán practicar una deducción del 15 por 100 de las cantidades satisfechas para la adquisición o suscripción de acciones o participaciones de la entidad en la que presten sus servicios, o de cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio. Este porcentaje será el 20 por 100 si la persona adquirente es mujer.

En el supuesto de que la adquisición o suscripción de las acciones o participaciones se realice con posterioridad a una transmisión de acciones o participaciones de la misma empresa, o de cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, efectuada en los cinco años anteriores, la base de la deducción estará formada por el importe de la adquisición o suscripción que se corresponda con el aumento de participación en la entidad, respecto a la existente en el momento anterior a la referida transmisión.

No se aplicará lo dispuesto en el párrafo anterior, si la transmisión dio lugar a regularización de la deducción por incumplimiento del plazo de mantenimiento.

b) La deducción aplicada en cada ejercicio no podrá exceder de 1.500 euros, si la persona adquirente es hombre, o de 2.000 euros si es mujer.

Las cantidades no deducidas por exceder los límites señalados o por insuficiencia de cuota podrán aplicarse, respetando los mencionados límites, en los periodos impositivos que finalicen en los cuatro ejercicios siguientes.

c) La suma de los importes deducidos por el sujeto pasivo a lo largo de los sucesivos periodos impositivos no podrá superar el importe de 6.000 euros si se trata de hombres y 8.000 euros si son mujeres.

d) Para poder practicar la deducción habrán de cumplirse los siguientes requisitos:

1.º La persona trabajadora deberá haber trabajado en la entidad, o en su caso en cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, durante un mínimo de tres años de los últimos cinco años anteriores a la adquisición.

Una vez efectuada la adquisición o suscripción, la persona trabajadora deberá seguir prestando sus servicios en la entidad, o en su caso en cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, durante los cinco años siguientes. No se considerará incumplido este requisito si la persona trabajadora falleciese, dejara de trabajar como consecuencia del reconocimiento de una situación de incapacidad total o absoluta o como consecuencia de un despido, o se liquidara la empresa como consecuencia de un procedimiento concursal.

Para el cómputo de los plazos recogidos en este ordinal se considerarán periodos trabajados aquellos en los que la persona trabajadora se encuentre en alguna de esas entidades en situación de excedencia para el cuidado de familiares.

2.º Debe tratarse de acciones o participaciones en entidades que de acuerdo con lo establecido en el artículo 8.2 de la Ley Foral 26/2016, de 28 de diciembre, del Impuesto sobre Sociedades, no tengan la consideración de patrimoniales.

3.º Las acciones o participaciones no deben estar admitidas a negociación en ningún mercado regulado.

4.º Las acciones o participaciones que dan derecho a la deducción deberán mantenerse durante al menos cinco años, salvo que la persona trabajadora fallezca, fuese despedida o si se liquidara la entidad como consecuencia de un procedimiento concursal.

Si se realiza una transmisión de acciones o participaciones con posterioridad a una adquisición o suscripción de acciones o participaciones de la misma empresa, o de cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, efectuada en los cinco años anteriores, se entenderá que se han transmitido en primer lugar las ultimas adquiridas.

5.º Durante el plazo señalado en el ordinal 4.º, la participación, directa e indirecta, en la entidad de cada persona trabajadora conjuntamente con su cónyuge, ascendientes, descendientes y colaterales hasta del tercer grado no podrá ser superior al 20 por 100. Si la entidad forma parte de un grupo, este porcentaje habrá de cumplirse respecto a cada una de las entidades que formen parte del mismo.

6.º Lo previsto en este apartado no será de aplicación cuando la transmisión de las acciones y participaciones se lleve a cabo a través del ejercicio de opciones sobre las mismas.

El incumplimiento de los requisitos establecidos para aplicar la deducción recogida en este apartado, supondrá la obligación para el sujeto pasivo de regularizar su situación tributaria conforme a lo establecido en el artículo 83.4.

```catala-metadata
declaration scope NavarreEmployeeShareholdingDeduction:
  # Art. 62.11.a): 15 por 100 de la adquisición o suscripción, y 20 por 100 si es mujer.
  input acquisition_amount content money
  input is_woman content boolean
  # Art. 62.11.a), párrafo segundo: si hubo transmisión en los cinco años anteriores, la base es
  # solo el aumento de participación.
  input prior_transmission_within_five_years content boolean
  input participation_increase_amount content money
  # Art. 62.11.b) y c): 1.500 euros (2.000 si es mujer) por ejercicio y 6.000 euros (8.000 si es
  # mujer) acumulados, con arrastre de cuatro ejercicios.
  input previously_applied_deduction content money
  # Art. 62.11.d).1.º, 4.º y 5.º: tres años de los cinco anteriores, cinco años de mantenimiento
  # y el 20 % de participación con el grupo familiar.
  input worked_in_company_years content integer
  input maintenance_years content integer
  input family_participation_percentage content decimal
  input shares_are_listed content boolean
  input entity_is_patrimonial content boolean
  internal deduction_rate content decimal
  internal annual_cap content decimal
  internal accumulated_cap content decimal
  output employee_shareholding_deduction content money
  output employee_shareholding_carryforward content money
```

```catala
scope NavarreEmployeeShareholdingDeduction:
  # Art. 62.11.a): the 20 % rate for a woman replaces the 15 % rate.
  definition deduction_rate equals if is_woman then 20% else 15%
  definition annual_cap equals if is_woman then 2000.00 else 1500.00
  definition accumulated_cap equals if is_woman then 8000.00 else 6000.00

  # Art. 62.11.b) and c): one annual ceiling and one cumulative ceiling, with previously applied
  # deductions supplied by the caller for the four-year carryforward window.
  definition employee_shareholding_deduction equals
    let eligible_amount equals
      if prior_transmission_within_five_years then participation_increase_amount
      else acquisition_amount in
    let deduction_amount equals
      Decimal.max of 0.00, ((decimal of eligible_amount) * deduction_rate) in
    let remaining_cap equals
      Decimal.max of 0.00, (accumulated_cap - (decimal of previously_applied_deduction)) in
    let meets_requirements equals
      worked_in_company_years >= 3 and maintenance_years >= 5 and
      family_participation_percentage <= 20% and not shares_are_listed and not entity_is_patrimonial in
    if meets_requirements then
      $1.00 * (Decimal.min of (Decimal.min of deduction_amount, annual_cap), remaining_cap)
    else $0.00

  definition employee_shareholding_carryforward equals
    let eligible_amount equals
      if prior_transmission_within_five_years then participation_increase_amount
      else acquisition_amount in
    let deduction_amount equals
      Decimal.max of 0.00, ((decimal of eligible_amount) * deduction_rate) in
    let remaining_cap equals
      Decimal.max of 0.00, (accumulated_cap - (decimal of previously_applied_deduction)) in
    let meets_requirements equals
      worked_in_company_years >= 3 and maintenance_years >= 5 and
      family_participation_percentage <= 20% and not shares_are_listed and not entity_is_patrimonial in
    if meets_requirements then
      $1.00 * (Decimal.max of 0.00,
        (Decimal.min of
          (deduction_amount - (decimal of employee_shareholding_deduction)),
          (remaining_cap - (decimal of employee_shareholding_deduction))))
    else $0.00
```
