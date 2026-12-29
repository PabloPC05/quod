> Module Isd_extremadura_inheritance_business
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-05 — ISD 2026 · Extremadura · Sucesiones · empresa y participaciones

```catala-metadata
declaration scope ExtremaduraIsdInheritanceBusiness:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input equivalent_spouse content boolean
  input exempt_business_value content money
  input adjudicated content boolean
  input wealth_exemption content boolean
  input retained_or_death content boolean
  input fiscal_domicile_maintained content boolean
  input current_contract content boolean
  input service_years content integer
  input continuous_management_years content integer
  input option_valid content boolean
  input payment_valid content boolean
  input unlisted content boolean
  input share_value content money
  input operating_assets content money
  input activity_debts content money
  input net_equity content money
  input individual_share content decimal
  input family_share content decimal
  input paid_director content boolean
  input direction_income_share content decimal
  input acquirer_family_share content decimal
  input special_relationship content boolean
  input active_business content boolean
  input registered_office_maintained content boolean
  input shares_acquired content boolean
  input business_or_shares_elected content boolean
  output family_business_reduction content money
  output family_business_reduction_exact content decimal
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:822-848 -->

###### Artículo 19. Reducción por adquisición por causa de muerte de empresas individuales o negocios profesionales.

1\. En los casos en los que en la base imponible de una adquisición mortis por causa de muerte estuviese incluido el valor de una empresa individual o de un negocio profesional o el valor de derechos de usufructo sobre los mismos, o de derechos económicos derivados de la extinción de dicho usufructo, siempre que con motivo del fallecimiento se consolidara el pleno dominio, o se percibieran los derechos debidos a la finalización del usufructo en forma de participaciones en la empresa o negocio afectado, se aplicará en la base imponible una reducción del 99 % del mencionado valor, siempre que se cumplan los siguientes requisitos:

a) Que el adquirente esté comprendido en los Grupos I, II y III previstos en el artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, o en los supuestos de equiparaciones recogidos en el artículo 31 de esta Ley.

b) Que sea de aplicación la exención regulada en el artículo 4. Ocho de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

c) Que la empresa individual o negocio profesional no tenga como actividad principal la gestión de un patrimonio mobiliario o inmobiliario.

d) Que el adquirente mantenga en su patrimonio los bienes y derechos adquiridos durante los cinco años siguientes al fallecimiento del causante, salvo que falleciere a su vez dentro de ese plazo.

e) Que se mantenga el domicilio fiscal de la empresa o negocio en el territorio de la Comunidad Autónoma de Extremadura durante los cinco años siguientes al fallecimiento del causante.

2\. La reducción se aplicará sobre el valor neto de los bienes y derechos de las personas físicas necesarios para el desarrollo de su actividad calculado conforme al artículo 11 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

Esta reducción se aplica tanto en caso de adquisición de la plena propiedad o de la nuda propiedad como en caso de adquisición de cualquier otra participación o derecho sobre los citados bienes y derechos.

3\. Esta misma reducción, con los mismos requisitos de los apartados anteriores, será aplicable a aquellos adquirentes que estén comprendidos en el Grupo IV del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, y que cumplan, además, los siguientes requisitos:

a) Tener un contrato laboral o de prestación de servicios dentro de la empresa o negocio profesional del causante que esté vigente a la fecha del fallecimiento de éste y acreditar una antigüedad mínima de cinco años en la empresa o negocio profesional.

b) Tener encomendadas tareas de responsabilidad en la gestión o dirección de la empresa o negocio a la fecha del fallecimiento del causante y con una antigüedad mínima de tres años ininterrumpidos en el ejercicio de éstas, inmediatamente anteriores a la fecha del fallecimiento.

Se entenderá que tienen encomendadas estas tareas si acreditan la categoría laboral correspondiente a los grupos 1 y 2 de cotización del Régimen General de la Seguridad Social o si el causante les hubiera otorgado un apoderamiento especial para llevar a cabo las actuaciones habituales de gestión de la empresa.

4\. La reducción regulada en este artículo sólo la podrá aplicar el adquirente que se adjudique la empresa individual o el negocio profesional.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:854-886 -->

###### Artículo 19 bis. Reducción por adquisición por causa de muerte de participaciones en entidades societarias.

1\. En los casos en los que en la base imponible de una adquisición mortis por causa de muerte estuviese incluido el valor de participaciones en entidades societarias o el valor de derechos de usufructo sobre los mismos, o de derechos económicos derivados de la extinción de dicho usufructo, siempre que con motivo del fallecimiento se consolidara el pleno dominio, o se percibieran los derechos debidos a la finalización del usufructo en forma de participaciones en la empresa o negocio afectado, se aplicará en la base imponible una reducción del 99 % del mencionado valor, siempre que se cumplan los siguientes requisitos:

a) Que el adquirente esté comprendido en los Grupos I, II y III previstos en el artículo 20.2 a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, o en los supuestos de equiparaciones recogidos en el artículo 31 de esta Ley.

b) Que sea de aplicación la exención regulada en el artículo 4.Ocho de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

c) Que la entidad societaria no tenga como actividad principal la gestión de un patrimonio mobiliario o inmobiliario.

d) Que la participación del causante en el capital de la entidad sea al menos del 5 % computado de forma individual, o del 20 % del grupo de parentesco formado conjuntamente con su cónyuge, ascendientes, descendientes o colaterales hasta el tercer grado, ya tenga su origen el parentesco en la consanguinidad, en la afinidad o en la adopción, así como en los supuestos de equiparación del artículo 31 de esta Ley.

e) Que el causante o alguna de las personas del grupo de parentesco conforme a lo establecido en la letra anterior, teniendo participaciones en la entidad, ejerza efectivamente funciones de dirección en la entidad percibiendo por ello una remuneración que represente más del 50 por 100 de la totalidad de los rendimientos empresariales, profesionales y de trabajo personal.

f) Que el causahabiente alcance al menos el 50 por 100 del capital social, ya sea computado de forma individual o conjuntamente con su cónyuge, descendientes, ascendientes o parientes colaterales hasta el tercer grado por consanguinidad, así como en los supuestos de equiparación del artículo 31 de esta Ley.

g) Que la entidad no cotice en mercados organizados.

h) Que el adquirente mantenga en su patrimonio las participaciones en la entidad durante los cinco años siguientes al fallecimiento del causante, salvo que falleciere a su vez dentro de ese plazo.

i) Que se mantenga el domicilio fiscal y social de la entidad societaria en el territorio de la Comunidad Autónoma de Extremadura durante los cinco años siguientes al fallecimiento del causante.

2\. El importe de la reducción solo alcanzará al valor de las participaciones, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad, aplicándose estas mismas reglas en la valoración de las participaciones de entidades participadas para determinar el valor de las de su entidad tenedora.

3\. La reducción prevista en este artículo, con los mismos requisitos de los apartados anteriores, será aplicable a aquellos adquirentes que estén comprendidos en el Grupo IV del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones y que cumplan, además, los siguientes requisitos:

a) Tener un contrato laboral o de prestación de servicios dentro de la empresa o negocio profesional del causante que esté vigente a la fecha del fallecimiento de este y acreditar una antigüedad mínima de cinco años en la empresa o negocio.

b) Tener encomendadas tareas de responsabilidad en la gestión o dirección de la empresa o negocio a la fecha del fallecimiento del causante y con una antigüedad mínima de tres años ininterrumpidos en el ejercicio de éstas inmediatamente anteriores a la fecha del fallecimiento.

Se entenderá que tienen encomendadas estas tareas si acreditan la categoría laboral correspondiente a los grupos 1 y 2 de cotización del Régimen General de la Seguridad Social o si el causante les hubiera otorgado un apoderamiento especial para llevar a cabo las actuaciones habituales de gestión de la empresa.

4\. La reducción regulada en este artículo sólo la podrá aplicar el adquirente de las participaciones en entidades societarias.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1220-1224 -->

###### Artículo 32. Reducciones en la base imponible.

1\. En ningún caso podrá ser aplicable sobre un bien o porción del mismo más de una reducción o beneficio fiscal que haya sido establecido por la normativa estatal o autonómica extremeña en consideración a la naturaleza del bien bonificado. En particular, serán incompatibles entre sí, y cada una de ellas con las análogas establecidas en la legislación estatal, las reducciones previstas en los artículos 25 y 28 de esta ley.

2\. En los supuestos de aplicación de las reducciones contempladas en los artículos 25 y 28 el adquirente no podrá realizar actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición. En el caso de incumplimiento de este requisito de permanencia se aplicará lo dispuesto en el artículo 69.2.

## Cálculo · ADR 084 §§1 y 3

```catala
# Por adjudicatario y porción elegida, sin duplicar la ventaja estatal.
# El expediente aporta los dos grupos familiares hasta tercer grado por separado
# y los activos necesarios ya depurados de las participadas. La permanencia y
# los domicilios se acreditan durante cinco años según la vía aplicable.
scope ExtremaduraIsdInheritanceBusiness:
  definition family_business_reduction_exact equals
    let eligible_acquirer equals
      (relationship_group != GroupIV or equivalent_spouse or special_relationship
       or (current_contract and service_years >= 5 and continuous_management_years >= 3)) in
    let common_requirements equals
      eligible_acquirer and adjudicated and wealth_exemption and retained_or_death
      and fiscal_domicile_maintained and option_valid and payment_valid
      and business_or_shares_elected and active_business in
    let qualifying_value equals
      if shares_acquired then
        if unlisted and registered_office_maintained
           and (individual_share >= 5% or family_share >= 20%)
           and paid_director and direction_income_share > 50%
           and acquirer_family_share >= 50% and net_equity > $0.00 then
          let net_assets equals (decimal of operating_assets) - (decimal of activity_debts) in
          (decimal of share_value) * (Decimal.min of 1.0, (Decimal.max of 0.0,
            (net_assets / (decimal of net_equity))))
        else 0.0
      else decimal of exempt_business_value in
    if common_requirements then 99% * (Decimal.max of 0.0, qualifying_value)
    else 0.0

  definition family_business_reduction equals $1.00 * family_business_reduction_exact
```
