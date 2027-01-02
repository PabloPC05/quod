> Module Iva_prorrata_special
> Using Fiscal_types

# W4-IVA-10 — Procedimiento de la prorrata general, prorrata definitiva y prorrata especial

Texto literal de la Ley 37/1992 (LIVA), copiado de la instantánea fijada en `sources/MANIFEST.json`. La regla se implementa en los scopes declarados por la catala-metadata congelada.

###### Artículo 105. Procedimiento de la prorrata general.

Uno. Salvo lo dispuesto en los apartados dos y tres de este artículo, el porcentaje de deducción provisionalmente aplicable cada año natural será el fijado como definitivo para el año precedente.

Dos. Podrá solicitarse la aplicación de un porcentaje provisional distinto del establecido en el apartado anterior cuando se produzcan circunstancias susceptibles de alterarlo significativamente.

Tres. En los supuestos de inicio de actividades empresariales o profesionales, y en los de inicio de actividades que vayan a constituir un sector diferenciado respecto de las que se viniesen desarrollando con anterioridad, el porcentaje provisional de deducción aplicable durante el año en que se comience la realización de las entregas de bienes y prestaciones de servicios correspondientes a la actividad de que se trate será el que se hubiese determinado según lo previsto en el apartado dos del artículo 111 de esta Ley.

En los casos en que no se hubiese determinado un porcentaje provisional de deducción según lo dispuesto en el apartado dos del artículo 111 de esta Ley, el porcentaje provisional a que se refiere el párrafo anterior se fijará de forma análoga a lo previsto en dicho precepto.

Cuatro. En la última declaración-liquidación del impuesto correspondiente a cada año natural el sujeto pasivo calculará la prorrata de deducción definitiva en función de las operaciones realizadas en dicho año natural y practicará la consiguiente regularización de las deducciones provisionales.

Cinco. En los supuestos de interrupción durante uno o más años naturales de la actividad empresarial o profesional o, en su caso, de un sector diferenciado de la misma, el porcentaje de deducción definitivamente aplicable durante cada uno de los mencionados años será el que globalmente corresponda al conjunto de los tres últimos años naturales en que se hubiesen realizado operaciones.

Seis. El porcentaje de deducción, determinado con arreglo a lo dispuesto en los apartados anteriores de este artículo, se aplicará a la suma de las cuotas soportadas por el sujeto pasivo durante el año natural correspondiente, excluidas las que no sean deducibles en virtud de lo establecido en los artículos 95 y 96 de esta Ley.

###### Artículo 106. La prorrata especial.

Uno. El ejercicio del derecho a deducir en la prorrata especial se ajustará a las siguientes reglas:

1.ª Las cuotas impositivas soportadas en la adquisición o importación de bienes o servicios utilizados exclusivamente en la realización de operaciones que originen el derecho a la deducción podrán deducirse íntegramente.

2.ª Las cuotas impositivas soportadas en la adquisición o importación de bienes o servicios utilizados exclusivamente en la realización de operaciones que no originen el derecho a deducir no podrán ser objeto de deducción.

3.ª Las cuotas impositivas soportadas en la adquisición o importación de bienes o servicios utilizados sólo en parte en la realización de operaciones que originen el derecho a la deducción podrán ser deducidas en la proporción resultante de aplicar al importe global de las mismas el porcentaje a que se refiere el artículo 104, apartados Dos y siguientes.

La aplicación de dicho porcentaje se ajustará a las normas de procedimiento establecidas en el artículo 105 de esta Ley.

Dos. En ningún caso podrán ser objeto de deducción las cuotas no deducibles en virtud de lo dispuesto en los artículos 95 y 96 de esta Ley.

```catala-metadata
declaration scope IvaProvisionalProrrataPercentage:
  # Art. 105.uno, 105.dos y 105.tres: porcentaje provisional de deducción.
  # -- previous_year_definitive_percentage: el fijado como definitivo para el año precedente
  #    (105.uno); ausente si no hay año precedente.
  # -- significant_circumstances_altering_the_percentage y requested_provisional_percentage:
  #    la solicitud del 105.dos, que solo desplaza el porcentaje del apartado uno.
  # -- activity_start_provisional_percentage: el porcentaje del art. 111.dos —el que
  #    «proponga el empresario o profesional a la Administración», o el que esta fije en su
  #    lugar— aplicable en el año de inicio de la actividad (105.tres, párrafo primero);
  #    ausente si no se ha determinado. El párrafo segundo del 105.tres manda fijarlo «de
  #    forma análoga a lo previsto en dicho precepto», y esa vía es la misma propuesta del
  #    sujeto pasivo o la decisión de la Administración: no se calcula desde las operaciones
  #    del año y por eso no hay entrada para ellas. Que el año sea de inicio y el porcentaje
  #    no esté determinado es error del llamador (ADR 003 §4.4 y ADR 026 §6.1).
  # El año de inicio manda sobre la solicitud del 105.dos, que solo desplaza el porcentaje
  # del 105.uno y en el año de inicio no tiene ninguno que desplazar (ADR 026 §6.2).
  input previous_year_definitive_percentage content optional of integer
  input significant_circumstances_altering_the_percentage content boolean
  input requested_provisional_percentage content optional of integer
  input activity_start_provisional_percentage content optional of integer
  output provisional_deduction_percentage content optional of integer
  output provisional_percentage_is_the_previous_definitive content boolean

declaration scope IvaDefinitiveProrrataAndRegularisation:
  # Art. 105.cuatro y 105.seis: prorrata definitiva del año natural y
  # regularización de las deducciones provisionales.
  # La regularización es la diferencia entre la deducción definitiva y la provisionalmente
  # practicada, con su signo; si no se practicó ninguna —supuesto que el régimen no prevé,
  # porque los apartados uno a tres siempre determinan un porcentaje— es la deducción
  # definitiva entera (ADR 026 §6.3).
  input definitive_deduction_percentage content integer
  input provisional_percentage_applied content optional of integer
  input supported_quotas_amount content money
  input non_deductible_quotas_under_articles_95_and_96 content money
  internal deductible_quotas_amount content money
  internal definitive_share content decimal
  internal provisional_share content decimal
  output definitive_deduction_amount content money
  output provisional_regularisation_amount content money

declaration scope IvaInterruptedActivityProrrata:
  # Art. 105.cinco: interrupción de la actividad durante uno o más años.
  # La ventana de los tres últimos años naturales con operaciones y la exclusión de los años
  # sin operaciones las resuelve el llamador, que entrega los dos agregados ya formados; el
  # módulo no recibe los importes año a año (ADR 026 §6.5).
  input last_three_years_granting_amount content money
  input last_three_years_total_amount content money
  internal fraction content decimal
  output definitive_deduction_percentage content optional of integer

declaration scope IvaSpecialProrrataDeduction:
  # Art. 106.uno y 106.dos: prorrata especial.
  # Las cuotas no deducibles por los arts. 95 y 96 están comprendidas en las tres clases del
  # apartado uno —que reparten por destino— y se restan una sola vez del conjunto antes de
  # aplicar el porcentaje (ADR 026 §6.4).
  input quotas_used_exclusively_in_operations_granting_deduction content money
  input quotas_used_exclusively_in_operations_not_granting_deduction content money
  input quotas_used_only_in_part_in_operations_granting_deduction content money
  input deduction_percentage content integer
  input non_deductible_quotas_under_articles_95_and_96 content money
  internal partial_share content decimal
  internal partially_deductible_amount content money
  output deductible_amount content money
```

```catala
scope IvaProvisionalProrrataPercentage:
  # El inicio de actividad (105.tres) determina la regla provisional antes que la solicitud (105.dos).
  definition provisional_deduction_percentage equals
    match activity_start_provisional_percentage with pattern
    -- Present content start_percentage: Present content start_percentage
    -- Absent:
        if significant_circumstances_altering_the_percentage then
          match requested_provisional_percentage with pattern
          -- Present content requested_percentage: Present content requested_percentage
          -- Absent: previous_year_definitive_percentage
        else previous_year_definitive_percentage

  definition provisional_percentage_is_the_previous_definitive equals
    match activity_start_provisional_percentage with pattern
    -- Present content start_percentage: false
    -- Absent:
        if significant_circumstances_altering_the_percentage then
          match requested_provisional_percentage with pattern
          -- Present content requested_percentage: false
          -- Absent: true
        else true

scope IvaDefinitiveProrrataAndRegularisation:
  # Arts. 105.seis y 106.dos: suelos estrictos en cero para cuotas deducibles.
  definition deductible_quotas_amount equals
    Money.max of $0, (supported_quotas_amount - non_deductible_quotas_under_articles_95_and_96)

  definition definitive_share equals
    Decimal.max of (0.0, Decimal.min of (1.0, (decimal of definitive_deduction_percentage) / 100.0))

  definition provisional_share equals
    match provisional_percentage_applied with pattern
    -- Absent: 0.0
    -- Present content applied_percentage:
        Decimal.max of (0.0, Decimal.min of (1.0, (decimal of applied_percentage) / 100.0))

  definition definitive_deduction_amount equals
    $1.00 * ((decimal of deductible_quotas_amount) * definitive_share)

  definition provisional_regularisation_amount equals
    match provisional_percentage_applied with pattern
    -- Absent: definitive_deduction_amount
    -- Present content applied_percentage:
        definitive_deduction_amount - ($1.00 * ((decimal of deductible_quotas_amount) * provisional_share))

scope IvaInterruptedActivityProrrata:
  definition fraction equals
    let denominator equals Money.max of $0, last_three_years_total_amount in
    if denominator = $0 then 0.0
    else Decimal.max of (0.0, Decimal.min of (1.0,
      (decimal of (Money.max of $0, last_three_years_granting_amount)) / (decimal of denominator)))

  # Art. 105.cinco no define la prorrata si no hubo operaciones en los tres años agregados.
  definition definitive_deduction_percentage equals
    if Money.max of $0, last_three_years_total_amount = $0 then Absent
    else
      let raw_percentage equals fraction * 100.0 in
      Present content (if raw_percentage = decimal of (integer of raw_percentage)
        then integer of raw_percentage else (integer of raw_percentage) + 1)

scope IvaSpecialProrrataDeduction:
  definition partial_share equals
    Decimal.max of (0.0, Decimal.min of (1.0, (decimal of deduction_percentage) / 100.0))

  # La proporción se mantiene en decimal y el importe parcial se redondea una vez.
  definition partially_deductible_amount equals
    $1.00 * ((decimal of (Money.max of $0, quotas_used_only_in_part_in_operations_granting_deduction)) * partial_share)

  # Cuotas no deducibles de arts. 95 y 96 se restan una vez del total resultante; suelo legal $0.
  definition deductible_amount equals
    Money.max of $0,
      ((Money.max of $0, quotas_used_exclusively_in_operations_granting_deduction)
      + partially_deductible_amount
      - (Money.max of $0, non_deductible_quotas_under_articles_95_and_96))
```
