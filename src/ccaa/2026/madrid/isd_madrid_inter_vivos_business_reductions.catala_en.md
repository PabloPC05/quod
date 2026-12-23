> Module Isd_madrid_inter_vivos_business_reductions
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

```catala-metadata
# Art. 22, apartados Tres y Cuatro, del Decreto Legislativo 1/2010 (Madrid): reducciones propias
# del 99 por cien en las adquisiciones gratuitas «inter vivos» de empresa individual o negocio
# profesional y de participaciones en entidades. Son reducciones propias del art. 48.1.a) de la
# Ley 22/2009 e incompatibles con la reducción del art. 20.6 de la Ley 29/1987, que la capa estatal
# calcula por su cuenta: la incompatibilidad se resuelve con la opción del llamador y no sumando
# las dos.
declaration scope IsdMadridInterVivosBusinessReduction:
  # Art. 22.Tres.3: «la reducción se aplicará sobre el valor neto de los bienes y derechos de las
  # personas físicas necesarios para el desarrollo de su actividad, calculado conforme al
  # artículo 11 de la Ley 19/1991». El valor neto lo aporta el llamador ya calculado.
  input business_net_value content money
  # Art. 22.Tres.1.a): grupos I, II y III del art. 20.2.a), «o sea colateral de cuarto grado por
  # consanguinidad o afinidad del donante».
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input donee_is_fourth_degree_collateral_by_consanguinity_or_affinity content boolean
  # Art. 22.Tres.1.b): el donante ejerció la actividad «de forma habitual, personal y directa» y
  # percibió rendimientos que «representen más del 50 por 100 de los rendimientos del trabajo y de
  # actividades económicas»; si el donante está en incapacidad permanente absoluta o gran
  # invalidez, los requisitos de la letra b) los cumple cualquiera de las personas de la letra a).
  input donor_exercised_activity_habitually_personally_and_directly content boolean
  input donor_activity_income_exceeds_half_of_labour_and_economic_income content boolean
  input donor_permanent_absolute_or_greater_disability content boolean
  input requirements_met_by_person_in_letter_a content boolean
  # Art. 22.Tres.1.c): el donatario mantiene los bienes y derechos adquiridos durante los cinco
  # años siguientes, con su afectación a una actividad económica.
  input donee_keeps_assets_and_affectation_five_years content boolean
  # Art. 22.Tres.2: para los adquirentes del grupo IV distintos de los colaterales de cuarto grado,
  # contrato laboral vigente con una antigüedad mínima de diez años y cuatro años ininterrumpidos
  # de funciones de dirección.
  input donee_has_labour_contract_with_ten_years_seniority content boolean
  input donee_exercised_director_functions_four_years content boolean
  # Art. 22.Tres.4: «la opción por la reducción propia prevista en este apartado deberá efectuarse
  # dentro del plazo de presentación de la autoliquidación correspondiente a la donación»; sin
  # opción no hay reducción, porque la del art. 20.6 de la Ley 29/1987 es la alternativa.
  input taxpayer_opted_for_regional_reduction content boolean
  internal eligible_donee content boolean
  internal requirements_met content boolean
  output business_reduction_applies content boolean
  output business_reduction content money

declaration scope IsdMadridInterVivosShareholdingReduction:
  # Art. 22.Cuatro.3: «el importe de la reducción solo alcanzará al valor de las participaciones,
  # en la parte que corresponda a la proporción existente entre los activos necesarios para el
  # ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas
  # derivadas de la misma, y el valor del patrimonio neto de la entidad», con la extensión del
  # párrafo segundo a la tesorería y a los activos representativos de fondos propios y de cesión
  # de capitales. La parte computable del valor de las participaciones llega ya calculada.
  input shares_value_affected_to_business_activity content money
  # Art. 22.Cuatro.1.a) y 22.Cuatro.2: los mismos grupos que en el apartado Tres, con el contrato
  # laboral de diez años y las cuatro anualidades de dirección para el resto del grupo IV.
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input donee_is_fourth_degree_collateral_by_consanguinity_or_affinity content boolean
  input donee_has_labour_contract_with_ten_years_seniority content boolean
  input donee_exercised_director_functions_four_years content boolean
  # Art. 22.Cuatro.1.b): participación del donante en el capital de al menos el 5 por 100
  # computado de forma individual, o del 20 por 100 con el grupo de parentesco.
  input donor_participation_at_least_five_percent_or_twenty_percent_with_family_group content boolean
  # Art. 22.Cuatro.1.c): el donante o una persona del grupo de parentesco ejerce funciones de
  # dirección con retribuciones que representan más del 50 por 100 de los rendimientos del trabajo
  # y de actividades económicas.
  input donor_or_family_member_exercises_director_functions_with_majority_income content boolean
  # Art. 22.Cuatro.1.d): la entidad no tiene por actividad principal la gestión de un patrimonio
  # mobiliario o inmobiliario conforme al art. 4.Ocho.Dos.a) de la Ley 19/1991.
  input entity_main_activity_is_not_asset_management content boolean
  # Art. 22.Cuatro.1.e): el donatario mantiene las participaciones durante los cinco años
  # siguientes, se conserva el carácter económico de la actividad y no se realizan actos de
  # disposición u operaciones societarias que minoren sustancialmente el valor de la adquisición.
  input donee_keeps_shares_five_years_and_entity_keeps_economic_activity content boolean
  input no_disposals_reducing_acquired_value_substantially content boolean
  # Art. 22.Cuatro.4: opción por la reducción propia frente a la del art. 20.6 de la Ley 29/1987.
  input taxpayer_opted_for_regional_reduction content boolean
  internal eligible_donee content boolean
  internal requirements_met content boolean
  output shareholding_reduction_applies content boolean
  output shareholding_reduction content money
```

## Texto legal literal

###### Artículo 22. Reducción propia por la adquisición de bienes y derechos afectos a una actividad económica y de participaciones en entidades.

Uno. Reducción por la adquisición “mortis causa” de empresa individual o negocio profesional.

1\. En los casos en los que en la base imponible de una adquisición mortis causa estuviese incluido el valor de una empresa individual o de un negocio profesional o el valor de derechos de usufructo sobre los mismos, o de derechos económicos derivados de la extinción de dicho usufructo, siempre que con motivo del fallecimiento se consolidara el pleno dominio, o se percibieran los derechos debidos a la finalización del usufructo en forma de participaciones en la empresa o negocio afectado, se aplicará en la base imponible una reducción del 99 % del mencionado valor, siempre que se cumplan los siguientes requisitos:

a) Que el adquirente esté comprendido en los Grupos I, II y III previstos en el artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones o sea colateral de cuarto grado por consanguinidad o afinidad del causante.

b) Que el causante haya ejercido la actividad empresarial o profesional de forma habitual, personal y directa a la fecha del fallecimiento y haya percibido rendimientos netos de la actividad que supongan más del 50 por 100 de los rendimientos del trabajo y de actividades económicas en el impuesto sobre la renta de las personas físicas. Este requisito podrá cumplirse tanto en el período que abarque desde 1 de enero hasta el día del fallecimiento como en el año natural anterior.

A efectos del cálculo anterior, no se computarán entre los rendimientos del trabajo y de actividades económicas los rendimientos derivados de las funciones de dirección a que se refiere el número dos de este artículo.

No obstante, en el caso de que el causante se encontrara en situación de incapacidad permanente absoluta o gran invalidez reconocida a la fecha del fallecimiento, los requisitos previstos en el párrafo b) habrán de cumplirse por cualquiera de las personas contempladas en el párrafo a).

También se aplicará la reducción a los bienes y derechos comunes a ambos miembros del matrimonio o de la unión de hecho equiparada, cuando se utilicen en el desarrollo de la actividad empresarial o profesional de cualquiera de los cónyuges, siempre que se cumplan los requisitos anteriores.

c) Que durante los cinco años siguientes a la fecha de fallecimiento del causante el adquirente mantenga en su patrimonio los bienes y derechos adquiridos, salvo que falleciera dentro de este plazo, manteniendo su afectación a una actividad económica durante el referido plazo.

2\. La reducción prevista en este apartado, con los mismos requisitos establecidos, será aplicable a aquellos adquirentes que estén comprendidos en el Grupo IV del artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones distintos de los colaterales de cuarto grado por consanguinidad y afinidad, y que cumplan, además, los siguientes requisitos:

a) Tener un contrato laboral o de prestación de servicios dentro de la empresa o negocio profesional del causante que esté vigente a la fecha del fallecimiento de este y acreditar una antigüedad mínima de diez años en la empresa o negocio.

b) Ejercer funciones de dirección en la empresa o negocio a la fecha del fallecimiento del causante y con una antigüedad mínima de cuatro años ininterrumpidos en el ejercicio de éstas inmediatamente anteriores a la fecha del fallecimiento.

3\. La reducción se aplicará sobre el valor neto de los bienes y derechos de las personas físicas necesarios para el desarrollo de su actividad, calculado conforme al artículo 11 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

4\. Esta reducción es incompatible con la contemplada en el artículo 20.2 c) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones. La opción por la reducción propia prevista en este apartado deberá efectuarse dentro del plazo de presentación de la autoliquidación correspondiente al fallecimiento del causante.

Dos. Reducción por la adquisición “mortis causa” de participaciones en entidades.

1\. En los casos en los que en la base imponible de una adquisición mortis causa estuviese incluido el valor de participaciones en entidades, o el valor de derechos de usufructo sobre las mismas, o de derechos económicos derivados de la extinción de dicho usufructo, siempre que con motivo del fallecimiento se consolidara el pleno dominio, o se percibieran los derechos debidos a la finalización del usufructo en forma de participaciones en la entidad afectada, se aplicará en la base imponible una reducción del 99 % del valor de los citados derechos, siempre que se cumplan los siguientes requisitos:

a) Que el adquirente esté comprendido en los Grupos I, II y III previstos en el artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, o sea colateral de cuarto grado por consanguinidad o afinidad del causante.

b) Que la participación del causante en el capital de la entidad sea al menos del 5 % computado de forma individual, o del 20 % del grupo de parentesco formado conjuntamente con su cónyuge, ascendientes, descendientes o colaterales hasta el cuarto grado, ya tenga su origen el parentesco en la consanguinidad, en la afinidad o en la adopción.

c) Que el causante o alguna de las personas del grupo de parentesco conforme a lo establecido en la letra anterior, tengan o no participación en la entidad, ejerza efectivamente funciones de dirección en la entidad, percibiendo por ello remuneración que represente más del 50 por 100 de los rendimientos del trabajo y de actividades económicas en el impuesto sobre la renta de las personas físicas, que podrá cumplirse tanto en el período que abarque desde 1 de enero hasta el día del fallecimiento como en el año natural anterior. A efectos del cálculo anterior, no se computarán entre los rendimientos del trabajo y de actividades económicas, los rendimientos de la actividad económica a que se refiere el número uno de este artículo.

d) Que la entidad no tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de conformidad con lo establecido en el artículo 4.Ocho.Dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

e) Que el adquirente mantenga en su patrimonio las participaciones en la entidad durante los cinco años siguientes a la fecha de fallecimiento del causante, salvo que falleciera dentro de este plazo, debiendo conservarse el carácter económico de la actividad de la entidad en los términos señalados en la letra a) del punto Dos, apartado Ocho, del artículo 4 de la Ley 19/1991, del Impuesto sobre el Patrimonio, en el referido plazo.

Asimismo, no podrán realizarse actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

2\. La reducción prevista en este apartado, con los mismos requisitos establecidos, será aplicable a aquellos adquirentes que estén comprendidos en el Grupo IV del artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones distintos de los colaterales de cuarto grado por consanguinidad y afinidad, y que cumplan, además, los siguientes requisitos:

a) Tener un contrato laboral o de prestación de servicios dentro de la entidad que esté vigente a la fecha del fallecimiento de este y acreditar una antigüedad mínima de diez años en la entidad.

b) Ejercer funciones de dirección en la entidad a la fecha del fallecimiento del causante y con una antigüedad mínima de cuatro años ininterrumpidos en el ejercicio de éstas inmediatamente anteriores a la fecha del fallecimiento.

3\. El importe de la reducción solo alcanzará al valor de las participaciones, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad, aplicándose estas mismas reglas en la valoración de las participaciones de entidades participadas para determinar el valor de las de su entidad tenedora.

No obstante, también será aplicable la reducción a la tesorería, los activos representativos de la participación en fondos propios de una entidad y de la cesión de capitales a terceros cuyo precio de adquisición no supere el importe de los beneficios no distribuidos obtenidos por la entidad, siempre que dichos beneficios provengan de la realización de actividades económicas, con el límite del importe de los beneficios obtenidos tanto en el propio ejercicio como en los diez ejercicios anteriores. A estos efectos, se asimilan a los beneficios procedentes de actividades económicas los dividendos y plusvalías que procedan de los valores de entidades participadas cuando los ingresos obtenidos por estas procedan, al menos en el 80 %, de la realización de actividades económicas.

4\. Esta reducción es incompatible con la contemplada en el artículo 20.2 c) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones. La opción por la reducción propia prevista en este apartado deberá efectuarse dentro del plazo de presentación de la autoliquidación correspondiente al fallecimiento del causante.

Tres. Reducción por la adquisición gratuita “inter vivos” de empresa individual o negocio profesional.

1\. En el supuesto de adquisición inter vivos de una empresa individual o negocio profesional se aplicará en la base imponible una reducción del 99 % del valor neto de los citados bienes y derechos, siempre que se cumplan los siguientes requisitos:

a) Que el donatario esté comprendido en los Grupos I, II y III previstos en el artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, o sea colateral de cuarto grado por consanguinidad o afinidad del donante.

b) Que el donante haya ejercido la actividad empresarial o profesional de forma habitual, personal y directa a la fecha de la donación y percibiera rendimientos por dicha actividad, que representen más del 50 por 100 de los rendimientos del trabajo y de actividades económicas en el impuesto sobre la renta de las personas físicas, que podrá cumplirse tanto en el período que abarque desde 1 de enero hasta el día de la transmisión, como en el año natural anterior. A efectos del cálculo anterior, no se computarán entre los rendimientos del trabajo y de actividades económicas, los rendimientos derivados de las funciones de dirección a que se refiere el número cuatro de este artículo.

No obstante, en el caso de que el donante se encontrará en situación de incapacidad permanente en grado de absoluta o gran invalidez reconocida a la fecha del devengo del impuesto, los requisitos previstos en el párrafo b) habrán de cumplirse por cualquiera de las personas contempladas en el párrafo a).

También se aplicará la reducción a los bienes y derechos comunes a ambos miembros del matrimonio o unión de hecho equiparada, cuando se utilicen en el desarrollo de la actividad empresarial o profesional de cualquiera de los cónyuges, siempre que se cumplan los requisitos anteriores.

c) Que el donatario mantenga en su patrimonio los bienes y derechos adquiridos durante los cinco años siguientes a la fecha de la donación, salvo que falleciera dentro de este plazo, manteniendo su afectación a una actividad económica durante el referido plazo.

2\. La reducción prevista en este apartado, con los mismos requisitos establecidos, será aplicable a aquellos adquirentes que estén comprendidos en el Grupo IV del artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones distintos de los colaterales de cuarto grado por consanguinidad y afinidad, y que cumplan, además, los siguientes requisitos:

a) Tener un contrato laboral o de prestación de servicios dentro de la empresa o negocio profesional del donante que esté vigente a la fecha de la donación y acreditar una antigüedad mínima de diez años en la empresa o negocio.

b) Ejercer funciones de dirección en la empresa o negocio a la fecha de la donación y con una antigüedad mínima de cuatro años ininterrumpidos en el ejercicio de éstas inmediatamente anteriores a la fecha de la donación.

3\. La reducción se aplicará sobre el valor neto de los bienes y derechos de las personas físicas necesarios para el desarrollo de su actividad, calculado conforme al artículo 11 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

4\. Esta reducción es incompatible con la contemplada en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones. La opción por la reducción propia prevista en este apartado deberá efectuarse dentro del plazo de presentación de la autoliquidación correspondiente a la donación.

Cuatro. Reducción por la adquisición gratuita “inter vivos” de participaciones en entidades.

1\. En el supuesto de adquisición inter vivos de participaciones en una entidad se aplicará una reducción en la base imponible del 99 % del valor neto de los citados bienes y derechos, siempre que se cumplan los siguientes requisitos:

a) Que el donatario esté comprendido en los Grupos I, II y III previstos en el artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones o sea colateral de cuarto grado por consanguinidad o afinidad del donante.

b) Que la participación del donante en el capital de la entidad sea al menos del 5 % computado de forma individual, o del 20 % del grupo de parentesco formado conjuntamente con su cónyuge, ascendientes, descendientes o colaterales hasta de cuarto grado, ya tenga su origen el parentesco en la consanguinidad, en la afinidad o en la adopción.

c) Que el donante o alguna de las personas del grupo de parentesco conforme a lo establecido en la letra anterior, tengan o no participación en la entidad, ejerza efectivamente funciones de dirección en la entidad, percibiendo por ello retribuciones que representen más del 50 por 100 de los rendimientos del trabajo y de actividades económicas en el impuesto sobre la renta de las personas físicas, que podrá cumplirse tanto en el período que abarque desde 1 de enero hasta el día de la transmisión, como en el año natural anterior. A efectos del cálculo anterior, no se computarán entre los rendimientos del trabajo y de actividades económicas, los rendimientos de actividades económicas a que se refiere el número tres de este artículo.

d) Que la entidad no tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de conformidad con lo establecido en el artículo 4.Ocho. Dos.a) de la Ley 19/1991, del Impuesto sobre el Patrimonio.

e) Que el donatario mantenga en su patrimonio las participaciones en la entidad durante los cinco años siguientes a la fecha de la donación, salvo que falleciera dentro de este plazo, debiendo conservarse el carácter económico de la actividad de la entidad en los términos señalados en la letra a) del punto Dos, apartado Ocho, del artículo 4 de la Ley 19/1991, del Impuesto sobre el Patrimonio, en el referido plazo.

Asimismo, no podrán realizarse actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

2\. La reducción prevista en este apartado, con los mismos requisitos establecidos, será aplicable a aquellos adquirentes que estén comprendidos en el Grupo IV del artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones distintos de los colaterales de cuarto grado por consanguinidad y afinidad, y que cumplan, además, los siguientes requisitos:

a) Tener un contrato laboral o de prestación de servicios dentro de la entidad que esté vigente a la fecha de la donación y acreditar una antigüedad mínima de diez años en la entidad.

b) Ejercer funciones de dirección en la entidad a la fecha de la donación y con una antigüedad mínima de cuatro años ininterrumpidos en el ejercicio de éstas inmediatamente anteriores a la fecha de la donación.

3\. El importe de la reducción solo alcanzará al valor de las participaciones, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad, aplicándose estas mismas reglas en la valoración de las participaciones de entidades participadas para determinar el valor de las de su entidad tenedora.

No obstante, también será aplicable la reducción a la tesorería, los activos representativos de la participación en fondos propios de una entidad y de la cesión de capitales a terceros cuyo precio de adquisición no supere el importe de los beneficios no distribuidos obtenidos por la entidad, siempre que dichos beneficios provengan de la realización de actividades económicas, con el límite del importe de los beneficios obtenidos tanto en el propio ejercicio como en los diez ejercicios anteriores. A estos efectos, se asimilan a los beneficios procedentes de actividades económicas los dividendos y plusvalías que procedan de los valores de entidades participadas cuando los ingresos obtenidos por estas procedan, al menos en el 80 %, de la realización de actividades económicas.

4\. Esta reducción es incompatible con la contemplada en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones. La opción por la reducción propia prevista en este apartado deberá efectuarse dentro del plazo de presentación de la autoliquidación correspondiente a la donación.

Cinco. En el caso de no cumplirse el requisito de permanencia en el patrimonio del adquirente al que se refieren los anteriores apartados del artículo, el adquirente beneficiario de esta reducción deberá declarar tal circunstancia a la Administración Tributaria de la Comunidad de Madrid y pagar la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada junto con los correspondientes intereses de demora dentro del plazo de treinta días hábiles desde que se produzca el hecho determinante del incumplimiento.


```catala
scope IsdMadridInterVivosBusinessReduction:
  definition eligible_donee equals
    relationship_group = GroupI
    or relationship_group = GroupII
    or relationship_group = GroupIII
    or donee_is_fourth_degree_collateral_by_consanguinity_or_affinity
    or (relationship_group = GroupIV
      and donee_has_labour_contract_with_ten_years_seniority
      and donee_exercised_director_functions_four_years)

  # Art. 22.Tres.1.b): recognized absolute permanent disability or great disability
  # replaces the donor's paragraph b) requirements with those met by a person in letter a).
  label donor_activity_requirements_art_22_tres_1_b
  definition requirements_met
  equals donee_keeps_assets_and_affectation_five_years
    and donor_exercised_activity_habitually_personally_and_directly
    and donor_activity_income_exceeds_half_of_labour_and_economic_income

  label disability_substitution_art_22_tres_1_b
  exception donor_activity_requirements_art_22_tres_1_b
  definition requirements_met
  under condition donor_permanent_absolute_or_greater_disability
  consequence equals donee_keeps_assets_and_affectation_five_years
    and requirements_met_by_person_in_letter_a

  definition business_reduction_applies equals
    eligible_donee and requirements_met and taxpayer_opted_for_regional_reduction

  definition business_reduction equals
    if business_reduction_applies then
      $1.00 * (decimal of business_net_value * 99%)
    else $0.00

scope IsdMadridInterVivosShareholdingReduction:
  definition eligible_donee equals
    relationship_group = GroupI
    or relationship_group = GroupII
    or relationship_group = GroupIII
    or donee_is_fourth_degree_collateral_by_consanguinity_or_affinity
    or (relationship_group = GroupIV
      and donee_has_labour_contract_with_ten_years_seniority
      and donee_exercised_director_functions_four_years)

  definition requirements_met equals
    donor_participation_at_least_five_percent_or_twenty_percent_with_family_group
    and donor_or_family_member_exercises_director_functions_with_majority_income
    and entity_main_activity_is_not_asset_management
    and donee_keeps_shares_five_years_and_entity_keeps_economic_activity
    and no_disposals_reducing_acquired_value_substantially

  definition shareholding_reduction_applies equals
    eligible_donee and requirements_met and taxpayer_opted_for_regional_reduction

  definition shareholding_reduction equals
    if shareholding_reduction_applies then
      $1.00 * (decimal of shares_value_affected_to_business_activity * 99%)
    else $0.00
```
