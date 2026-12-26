> Module Ip_business_and_shareholding_exemption

# W5-IP-04 — Exención de los bienes afectos a la actividad y de las participaciones en entidades (art. 4.8)

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

Que más de la mitad de su activo no esté afecto a actividades económicas.

A los efectos previstos en esta letra:

Para determinar si existe actividad económica o si un elemento patrimonial se encuentra afecto a ella, se estará a lo dispuesto en el Impuesto sobre la Renta de las Personas Físicas.

Tanto el valor del activo como el de los elementos patrimoniales no afectos a actividades económicas será el que se deduzca de la contabilidad, siempre que ésta refleje fielmente la verdadera situación patrimonial de la sociedad.

A efectos de determinar la parte del activo que está constituida por valores o elementos patrimoniales no afectos:

1.º No se computarán los valores siguientes:

Los poseídos para dar cumplimiento a obligaciones legales y reglamentarias.

Los que incorporen derechos de crédito nacidos de relaciones contractuales establecidas como consecuencia del desarrollo de actividades económicas.

Los poseídos por sociedades de valores como consecuencia del ejercicio de la actividad constitutiva de su objeto.

Los que otorguen, al menos, el cinco por ciento de los derechos de voto y se posean con la finalidad de dirigir y gestionar la participación siempre que, a estos efectos, se disponga de la correspondiente organización de medios materiales y personales, y la entidad participada no esté comprendida en esta letra.

2.º No se computarán como valores ni como elementos no afectos a actividades económicas aquellos cuyo precio de adquisición no supere el importe de los beneficios no distribuidos obtenidos por la entidad, siempre que dichos beneficios provengan de la realización de actividades económicas, con el límite del importe de los beneficios obtenidos tanto en el propio año como en los últimos 10 años anteriores. A estos efectos, se asimilan a los beneficios procedentes de actividades económicas los dividendos que procedan de los valores a que se refiere el último inciso del párrafo anterior, cuando los ingresos obtenidos por la entidad participada procedan, al menos en el 90 por ciento, de la realización de actividades económicas.

b) Que la participación del sujeto pasivo en el capital de la entidad sea al menos del 5 por 100 computado de forma individual, o del 20 por 100 conjuntamente con su cónyuge, ascendientes, descendientes o colaterales de segundo grado, ya tenga su origen el parentesco en la consanguinidad, en la afinidad o en la adopción.

c) Que el sujeto pasivo ejerza efectivamente funciones de dirección en la entidad, percibiendo por ello una remuneración que represente más del 50 por 100 de la totalidad de los rendimientos empresariales, profesionales y de trabajo personal.

A efectos del cálculo anterior, no se computarán entre los rendimientos empresariales, profesionales y de trabajo personal, los rendimientos de la actividad empresarial a que se refiere el número uno de este apartado.

Cuando la participación en la entidad sea conjunta con alguna o algunas personas a las que se refiere la letra anterior, las funciones de dirección y las remuneraciones derivadas de la misma deberán de cumplirse al menos en una de las personas del grupo de parentesco, sin perjuicio de que todas ellas tengan derecho a la exención.

La exención sólo alcanzará al valor de las participaciones, determinado conforme a las reglas que se establecen en el artículo 16.uno de esta Ley, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad, aplicándose estas mismas reglas en la valoración de las participaciones de entidades participadas para determinar el valor de las de su entidad tenedora.

Tres. Reglamentariamente se determinarán:

a) Los requisitos que deban concurrir para que sea aplicable la exención en cuanto a los bienes, derechos y deudas necesarios para el desarrollo de una actividad empresarial o profesional.

b) Las condiciones que han de reunir las participaciones en entidades.

Nueve. La vivienda habitual del contribuyente, según se define en el artículo 68.1.3.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, hasta un importe máximo de 300.000 euros.

```catala-metadata
# Art. 4.8 de la Ley 19/1991: exención de los bienes y derechos afectos a la actividad
# empresarial o profesional (apartado Uno) y de las participaciones en entidades (apartado Dos).
# Los requisitos de participación, dirección y remuneración se comparan con los umbrales del
# texto; el cómputo del activo de la entidad y el de la principal fuente de renta entran como
# hechos del llamador con su cita (duda A-4).
declaration scope IpBusinessAssetsExemption:
  # Art. 4.8.Uno LIP: bienes y derechos «necesarios para el desarrollo de su actividad empresarial
  # o profesional», valorados por W5-IP-08 (art. 11).
  input business_assets_value content money
  input activity_exercised_habitually_personally_and_directly content boolean
  # Art. 4.8.Uno LIP: la actividad debe «constituya su principal fuente de renta». Se compara lo
  # que produce la actividad con el resto de rentas, sin las remuneraciones de las funciones de
  # dirección de las entidades del número dos ni las que traigan causa de esa participación.
  input activity_income content money
  input other_income_excluding_participation_remuneration content money
  # Art. 4.8.Uno, párr. 2 LIP: «También estarán exentos los bienes y derechos comunes a ambos
  # miembros del matrimonio, cuando se utilicen en el desarrollo de la actividad».
  input spouse_common_assets_used_in_activity content boolean
  output business_assets_exempt_value content money
  output activity_is_main_income_source content boolean

declaration scope IpShareholdingExemption:
  # Art. 4.8.Dos LIP: «La plena propiedad, la nuda propiedad y el derecho de usufructo vitalicio
  # sobre las participaciones en entidades, con o sin cotización en mercados organizados».
  input shareholding_value content money
  # Art. 4.8.Dos.a) LIP: la entidad «no tenga por actividad principal la gestión de un patrimonio
  # mobiliario o inmobiliario». Las dos condiciones alternativas del párrafo y sus exclusiones
  # exigen contabilidad y valores de mercado del devengo: entra ya calificado (duda A-4).
  input entity_is_asset_management_company content boolean
  input asset_management_days content integer
  # Art. 4.8.Dos.b) LIP: «la participación del sujeto pasivo en el capital de la entidad sea al
  # menos del 5 por 100 computado de forma individual, o del 20 por 100 conjuntamente con su
  # cónyuge, ascendientes, descendientes o colaterales de segundo grado».
  input taxpayer_individual_stake content decimal
  input family_group_stake content decimal
  # Art. 4.8.Dos.c) LIP: «ejerza efectivamente funciones de dirección en la entidad, percibiendo
  # por ello una remuneración que represente más del 50 por 100 de la totalidad de los
  # rendimientos empresariales, profesionales y de trabajo personal».
  input taxpayer_directs_entity content boolean
  input director_remuneration content money
  input business_and_professional_income content money
  # Art. 4.8.Dos.c) LIP: el denominador incluye los rendimientos del trabajo personal; se excluyen
  # solo los rendimientos de la actividad del apartado Uno.
  input personal_work_income content money
  # Art. 4.8.Dos.c), párr. 3 LIP: con participación conjunta, las funciones de dirección y las
  # remuneraciones deben cumplirse «al menos en una de las personas del grupo de parentesco».
  input family_group_member_directs_and_is_remunerated content boolean
  # Art. 4.8.Dos, párr. 5 LIP: «la proporción existente entre los activos necesarios para el
  # ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas
  # derivadas de la misma, y el valor del patrimonio neto de la entidad».
  input business_assets_net_of_debts_value content money
  input entity_net_equity_value content money
  # Art. 4.8.Dos, párr. 5 LIP: el valor de las participaciones es el del art. 16.uno, que publica
  # W5-IP-10; la exención se aplica sobre ese valor.
  input shares_valued_per_article_16_1 content money
  internal shareholding_conditions_met_by_entity content boolean
  internal shareholding_conditions_met_by_stake content boolean
  internal shareholding_conditions_met_by_direction content boolean
  output shareholding_exempt_value content money
  output exempt_proportion content decimal
  output shareholding_conditions_met content boolean
```

```catala
scope IpBusinessAssetsExemption:
  label business_activity_is_main_income_source_art_4_8_one
  definition activity_is_main_income_source equals activity_income > other_income_excluding_participation_remuneration
  label business_assets_exemption_art_4_8_one
  definition business_assets_exempt_value equals
    if activity_exercised_habitually_personally_and_directly and activity_is_main_income_source
    then business_assets_value
    else if spouse_common_assets_used_in_activity and activity_is_main_income_source
    then business_assets_value else $0.00

scope IpShareholdingExemption:
  label entity_qualifies_for_shareholding_exemption_art_4_8_two_a
  definition shareholding_conditions_met_by_entity equals not (entity_is_asset_management_company and asset_management_days > 90)
  label individual_stake_threshold_art_4_8_two_b
  definition shareholding_conditions_met_by_stake equals taxpayer_individual_stake >= 5% or family_group_stake >= 20%
  label direction_and_remuneration_threshold_art_4_8_two_c
  definition shareholding_conditions_met_by_direction equals
    (taxpayer_directs_entity and (decimal of director_remuneration) > (((decimal of business_and_professional_income) + (decimal of personal_work_income)) * 50%))
    or family_group_member_directs_and_is_remunerated
  definition shareholding_conditions_met equals shareholding_conditions_met_by_entity and shareholding_conditions_met_by_stake and shareholding_conditions_met_by_direction
  definition exempt_proportion equals
    if entity_net_equity_value = $0.00 then 0.0
    else (decimal of business_assets_net_of_debts_value) / (decimal of entity_net_equity_value)
  definition shareholding_exempt_value equals
    if shareholding_conditions_met then shares_valued_per_article_16_1 * exempt_proportion else $0.00
```
