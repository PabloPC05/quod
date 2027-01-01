> Module Navarre_business_estimation

## Catala-metadata congelada

```catala-metadata
declaration scope NavarreBusinessNetIncome:
  # Art. 35.1.1.ª: primas a mutualidades de previsión social, límite anual de 4.500 euros.
  input mutualidad_premiums content money
  # Art. 35.1.4.ª: gastos de restauración, hostelería y viajes, 5 % del volumen de ingresos.
  input hospitality_and_travel_expenses content money
  input activity_volume_of_income content money
  # Art. 35.1.5.ª: seguro de enfermedad, 500 euros por persona y 1.500 con discapacidad.
  input health_insurance_premium content money
  input insured_person_has_disability content boolean
  # Art. 36.A).1 y B).1: ámbitos por cifra de negocios (600.000, 350.000 y 250.000 euros).
  input net_turnover_previous_year content money
  input simplified_modality_eligible_activity content boolean
  input special_modality_eligible_activity content boolean
  # Art. 36.A).3 y B).4: reducciones del 5 %, 10 %, 35 % y 45 %.
  input positive_net_income content money
  input activity_is_transport_of_goods content boolean
  input non_exempt_subsidies content money
  internal applicable_reduction_rate content decimal
  internal expenses_cap content decimal
  output deductible_business_expenses content money
  output reduction_rate content decimal
  output net_business_income content money
```

```catala
scope NavarreBusinessNetIncome:
  definition expenses_cap equals
    decimal of (Money.min of $4,500.00, mutualidad_premiums)
    + (Decimal.min of (decimal of hospitality_and_travel_expenses),
        ((decimal of activity_volume_of_income) * 0.05))
    + decimal of (Money.min of health_insurance_premium,
        if insured_person_has_disability then $1,500.00 else $500.00)

  definition deductible_business_expenses equals
    money of (Decimal.max of 0.0, expenses_cap)

  definition applicable_reduction_rate equals
    if special_modality_eligible_activity and activity_is_transport_of_goods
      and net_turnover_previous_year <= $250,000.00 then 0.45
    else if special_modality_eligible_activity and activity_is_transport_of_goods = false
      and net_turnover_previous_year <= $350,000.00 then 0.35
    else if simplified_modality_eligible_activity
      and net_turnover_previous_year <= $600,000.00 then 0.05
    else 0.0

  definition reduction_rate equals applicable_reduction_rate

  definition net_business_income equals
    if positive_net_income > $0.00 then
      money of (((decimal of positive_net_income) - decimal of deductible_business_expenses
        - decimal of non_exempt_subsidies) * (1.0 - applicable_reduction_rate)
        + decimal of non_exempt_subsidies)
    else money of ((decimal of positive_net_income) - decimal of deductible_business_expenses)
```

## Texto legal literal (fuente fijada)

###### Artículo 35. Normas para la determinación del rendimiento neto en estimación directa.

1\. En la determinación del rendimiento neto de las actividades empresariales o profesionales en estimación directa serán de aplicación las normas del Impuesto sobre Sociedades, teniendo en cuenta, además, las siguientes reglas especiales:

1.ª No tendrán la consideración de gasto deducible las aportaciones a mutualidades de previsión social del propio empresario o profesional, sin perjuicio de lo previsto en el artículo 55.1 de esta ley foral.

No obstante, tendrán la consideración de gasto deducible las cantidades abonadas en concepto de primas o cotizaciones por virtud de contratos de seguro concertados con mutualidades de previsión social por profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos, de acuerdo con lo establecido en las disposiciones adicionales decimoctava y decimonovena del Texto Refundido de la Ley General de la Seguridad Social, en la parte que tenga por objeto la cobertura de contingencias atendidas por la Seguridad Social, con el límite anual de 4.500 euros.

2.ª Cuando resulte debidamente acreditado, existiendo el oportuno contrato laboral y la afiliación al régimen correspondiente de la Seguridad Social, que el cónyuge o los hijos menores de edad del sujeto pasivo que convivan con él, trabajan habitualmente y con continuidad en las actividades empresariales o profesionales desarrolladas por el mismo, se deducirán, para la determinación del rendimiento, las retribuciones estipuladas con cada uno de ellos, siempre que no sean superiores a las de mercado correspondientes a su cualificación profesional y trabajo desempeñado.

Dichas cantidades se considerarán obtenidas por el cónyuge o los hijos menores en concepto de rendimientos de trabajo.

3.ª Cuando el cónyuge o los hijos menores de edad del sujeto pasivo que convivan con él, cedan bienes o derechos que sirvan al objeto de la actividad de que se trate, se deducirá, para la determinación del rendimiento del titular de la actividad, la contraprestación estipulada, siempre que no exceda del valor de mercado y, a falta de aquélla, podrá deducirse este último. La contraprestación o el valor de mercado se considerará rendimiento del capital del cónyuge o los hijos menores.

Lo dispuesto en esta regla no será de aplicación cuando se trate de bienes y derechos que sean comunes a ambos cónyuges.

4.ª Serán deducibles, en la cuantía y con los requisitos que se establecen en la normativa del Impuesto sobre Sociedades, los gastos relacionados con la actividad económica desarrollada por el sujeto pasivo por relaciones públicas relativos a servicios de restauración, hostelería, viajes y desplazamientos, con el límite máximo para el conjunto de esos conceptos del 5 por 100 del volumen de ingresos del sujeto pasivo en el periodo impositivo, determinado por cada una de las actividades.

5.ª Tendrán la consideración de gasto deducible para la determinación del rendimiento neto en estimación directa las primas de seguro de enfermedad satisfechas por el sujeto pasivo en la parte correspondiente a su propia cobertura y a la de su cónyuge, así como a la de los descendientes por los que aquel tenga derecho a deducción por mínimo familiar. El gasto deducible máximo será de 500 euros por cada una de las personas señaladas anteriormente o de 1.500 euros por cada una de ellas con discapacidad.

2\. Incompatibilidad de los regímenes de determinación del rendimiento.

a) Los sujetos pasivos que determinen el rendimiento de alguna actividad empresarial o profesional por las modalidades normal o simplificada, determinarán el rendimiento neto de todas sus actividades empresariales o profesionales, en la modalidad correspondiente.

b) Los sujetos pasivos que determinen el rendimiento de alguna de sus actividades empresariales o profesionales por la modalidad normal, determinarán el rendimiento neto de todas sus actividades por esta modalidad.

c) En el supuesto en que el sujeto pasivo iniciara una nueva actividad, se aplicarán las siguientes reglas:

1.º Si el rendimiento de las actividades que se venían desarrollando con anterioridad se determina por la modalidad normal, esta será de aplicación a la nueva actividad.

2.º Si el rendimiento de las actividades que se venían desarrollando con anterioridad se determina por la modalidad simplificada, no será de aplicación para ese año la incompatibilidad a que se refiere la letra b).

3.º Si el rendimiento de las actividades que se venían desarrollando con anterioridad se determina por la modalidad especial y se iniciara durante el año alguna actividad empresarial o profesional no incluida en la misma o por la que se renuncie a dicha modalidad, la incompatibilidad a que se refiere la letra a) no surtirá efectos para ese año respecto a las actividades que se venían realizando con anterioridad.





###### Artículo 36. Determinación del rendimiento neto en estimación directa simplificada y en estimación directa especial.

A) Estimación directa simplificada.

1\. Aplicarán esta modalidad, salvo que renuncien a la misma en los términos establecidos reglamentariamente, los sujetos pasivos que ejerzan actividades empresariales o profesionales cuyo importe neto de la cifra de negocios no supere 600.000 euros en el año inmediatamente anterior y no determinen el rendimiento neto en la modalidad especial.

2\. El rendimiento neto se determinará según las normas contenidas en los artículos 34 y 35, con las especialidades siguientes:

a) Las amortizaciones del inmovilizado material y de las inversiones inmobiliarias se practicarán únicamente por el método de tablas, establecido en el artículo 26 del Reglamento del Impuesto sobre la Renta de las personas físicas aprobado por Decreto Foral 174/1999, de 24 de mayo.

b) No serán deducibles las provisiones ni las pérdidas por deterioro.

3\. Del rendimiento neto positivo calculado de acuerdo con lo dispuesto en el apartado A).2 se deducirá el 5 por 100 del mismo.

B) Estimación directa especial.

1\. Aplicarán esta modalidad, salvo que renuncien a la misma:

a) Los sujetos pasivos que ejerzan actividades agrícolas, ganaderas, forestales o pesqueras, siempre que el importe neto de su cifra de negocios no haya superado 350.000 euros en el año inmediatamente anterior.

b) Los sujetos pasivos que ejerzan actividades empresariales a las que resulte de aplicación el régimen especial del recargo de equivalencia o el régimen especial simplificado del Impuesto sobre el Valor Añadido, siempre que el importe neto de su cifra de negocios no haya superado 250.000 euros en el año inmediatamente anterior.

c) No podrán aplicar esta modalidad los sujetos pasivos que renuncien al régimen simplificado o al régimen especial de la agricultura, ganadería y pesca, del Impuesto sobre el Valor Añadido.

2\. A los efectos del cómputo del importe neto de la cifra de negocios deberán tenerse en cuenta no solo las operaciones correspondientes a las actividades empresariales desarrolladas por el sujeto pasivo sino también las correspondientes a las desarrolladas por el cónyuge, los descendientes y los ascendientes, por las entidades en régimen de atribución de rentas en las que participen cualquiera de los anteriores, así como por las entidades vinculadas con el sujeto pasivo en los términos establecidos en el artículo 28 de la Ley Foral 26/2016, de 28 de diciembre, del Impuesto sobre Sociedades, en las que concurran las siguientes circunstancias:

a) Que las actividades empresariales desarrolladas sean idénticas o similares. A estos efectos, se entenderán que son idénticas o similares las clasificadas en el mismo grupo en el Impuesto sobre Actividades Económicas.

b) Que exista una dirección común de tales actividades, compartiéndose medios personales o materiales.

3\. El rendimiento neto se determinará según las normas contenidas en los artículos 34 y 35, con las especialidades siguientes:

a) No serán deducibles las provisiones, las pérdidas por deterioro ni las amortizaciones,

b) No serán deducibles las cantidades en concepto de gastos de arrendamiento o de cesión de elementos de transporte o de maquinaria agrícola

4\. Del rendimiento neto positivo calculado de acuerdo con lo dispuesto en el apartado B).3 se deducirá:

a) Con carácter general, el 10 por 100 del mismo.

b) Tratándose de actividades agrícolas, ganaderas, forestales o pesqueras, el 35 por 100 del mismo.

c) Tratándose de actividades de transporte de mercancías por carretera, el 45 por 100 del mismo. A estos efectos se entenderán por actividades de transporte de mercancías por carretera las incluidas en el epígrafe 722 de las Tarifas del Impuesto sobre Actividades Económicas, aprobadas mediante la Ley Foral 7/1996, de 28 de mayo.

5\. La renuncia a la estimación directa especial, así como su revocación, se realizarán en la forma y tendrán los efectos establecidos reglamentariamente.

6\. Los sujetos pasivos que desarrollen actividades empresariales cuyo rendimiento se determine en esta modalidad especial de estimación directa estarán obligados a llevar los libros registro establecidos en las letras a) y b) del artículo 61.3 del Reglamento del Impuesto sobre la Renta de las Personas Físicas, aprobado por Decreto Foral 174/1999, de 24 de mayo, salvo que lleven contabilidad de acuerdo a lo previsto en el código de comercio.

7\. Entidades en régimen de atribución de rentas.

a) La modalidad especial del régimen de estimación directa será aplicable para la determinación del rendimiento neto de las actividades empresariales desarrolladas por las entidades a que se refiere el artículo 11, siempre que cumplan los requisitos establecidos en esta letra B) y todos sus socios, herederos, comuneros o partícipes sean personas físicas sujetos pasivos de este Impuesto.

b) La renuncia a esta modalidad, que deberá efectuarse de acuerdo a lo establecido en el apartado 5 de esta letra B), se formulará por todos los socios, herederos, comuneros o partícipes.

c) La aplicación de esta modalidad se efectuará con independencia de las circunstancias que concurran individualmente en los socios, herederos, comuneros o partícipes.

No obstante, a los efectos de la determinación de la magnitud del volumen de ingresos, deberán tenerse en cuenta no sólo las operaciones correspondientes a las actividades empresariales desarrolladas por la propia entidad en régimen de atribución, sino también las correspondientes a las desarrolladas por sus socios, herederos, comuneros o partícipes; por los cónyuges, descendientes y ascendientes de estos; así como por otras entidades en régimen de atribución de rentas en las que participe cualquiera de las personas anteriores o por entidades vinculadas con dichas personas en los términos establecidos en el artículo 28 de la Ley Foral 26/2016 del Impuesto sobre Sociedades, siempre que concurran en ellas las siguientes circunstancias:

1.ª Que las actividades empresariales desarrolladas sean idénticas o similares. A estos efectos, se entenderá que son idénticas o similares las clasificadas en el mismo grupo a efectos del Impuesto sobre Actividades Económicas.

2.ª Que exista una dirección común de tales actividades, compartiéndose medios personales o materiales.

C) El importe neto de la cifra de negocios vendrá determinado por los importes de la venta de los productos y de la prestación de servicios u otros ingresos correspondientes a las actividades ordinarias del sujeto pasivo, incluida en su caso la compensación del régimen especial de la agricultura ganadería y pesca, deducidas las bonificaciones y demás reducciones sobre las ventas, así como el Impuesto sobre el Valor Añadido, excepto en el caso de sujetos pasivos acogidos al régimen de recargo equivalencia, y otros impuestos directamente relacionados con la mencionada cifra de negocios. Igualmente se computarán las ayudas y subvenciones corrientes y de capital, así como las indemnizaciones percibidas para compensar pérdidas de ingresos de la actividad, incluidos los importes que hayan tenido la consideración de exentos. Tratándose de comisionistas se tendrá en cuenta el importe íntegro de las comisiones.

Cuando en el año inmediato anterior se hubiese iniciado la actividad, el importe neto de la cifra de negocios se elevará al año.

D) El importe correspondiente a ingresos por ayudas o subvenciones no exentas se integrará en el rendimiento neto sin aplicación de las reducciones recogidas en las letras A).3 y B).4.
