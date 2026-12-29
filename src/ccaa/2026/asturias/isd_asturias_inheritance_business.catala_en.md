> Module Isd_asturias_inheritance_business

```catala-metadata
declaration scope IsdAsturiasInheritanceFamilyBusiness:
  input local_business content boolean
  input wealth_tax_exemption content boolean
  input domicile_kept_five_years content boolean
  input no_substantial_loss content boolean
  input spouse_or_direct_relative content boolean
  input collateral_by_blood content boolean
  input collateral_degree content integer
  input retention_met_five_years content boolean
  input business_value content money
  input no_descendants_or_adoptees content boolean
  input retention_met_ten_years content boolean
  output regional_business_reduction content money

declaration scope IsdAsturiasInheritanceEmployeeBusiness:
  input local_business content boolean
  input wealth_tax_exemption content boolean
  input domicile_kept_five_years content boolean
  input no_substantial_loss content boolean
  input business_value content money
  input unrelated content boolean
  input current_service_contract content boolean
  input service_years content integer
  input management_duties_proven content boolean
  input management_years content integer
  input effective_non_passive_activity content boolean
  input staff_retained_five_years content boolean
  input retention_met_five_years content boolean
  output employee_business_reduction content money
```

###### Artículo 18. Reducción de la base imponible por la adquisición mortis causa de empresas individuales, negocios profesionales y participaciones en entidades por herederos con grado de parentesco con el causante.

1\. Sin perjuicio de las reducciones establecidas en el artículo 20.2 de la Ley del Impuesto sobre Sucesiones y Donaciones, cuando en la base imponible de una adquisición mortis causa esté incluido el valor de una empresa individual, de un negocio profesional o de participaciones en entidades, situados en el Principado de Asturias, para obtener la base liquidable se aplicará en la base imponible una reducción propia del 4 por ciento del mencionado valor, siempre que concurran las siguientes circunstancias:

a) Que sea de aplicación la exención regulada en el artículo 4 Ocho de la Ley del Impuesto sobre el Patrimonio.

b) Que la adquisición corresponda al cónyuge, descendientes o adoptados, ascendientes o adoptantes y colaterales, por consanguinidad, hasta el cuarto grado de la persona fallecida.

c) Que el domicilio fiscal de la empresa individual, negocio profesional o entidad a que corresponda la participación radique en el Principado de Asturias y se mantenga durante los cinco años siguientes al fallecimiento del causante.

d) Que el adquirente mantenga en su patrimonio la adquisición durante los cinco años siguientes a la fecha de transmisión, salvo que fallezca dentro de este plazo. El adquirente no podrá realizar durante el citado plazo actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

2\. La reducción prevista en este artículo será compatible, para una misma adquisición, con la aplicación de las reducciones previstas en el artículo 20.2.c) de la Ley del Impuesto sobre Sucesiones y Donaciones y se aplicará con posterioridad a las mismas.

3\. En caso de incumplimiento de los requisitos anteriores, el adquirente beneficiario de esta reducción deberá comunicar tal circunstancia a la oficina liquidadora competente, dentro del plazo de treinta días hábiles desde la fecha en que se produzca el incumplimiento, y pagar la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los correspondientes intereses de demora.

4\. Cuando no existan descendientes o adoptados, la reducción regulada en el apartado 1 del presente artículo aplicable a los adquirentes del cuarto grado será del 99 por ciento. En este supuesto, el plazo previsto en la letra d) del apartado 1 será de diez años.

###### Artículo 18 ter. Reducción de la base imponible por la adquisición mortis causa de empresas individuales, negocios profesionales y participaciones en entidades por herederos sin grado de parentesco con el causante.

1\. Cuando en la base imponible de una adquisición *mortis causa* esté incluido el valor de una empresa individual, de un negocio profesional o de participaciones en entidades, situados en el Principado de Asturias, para obtener la base liquidable se aplicará en la base imponible una reducción propia del 95 por ciento del mencionado valor, siempre que concurran las siguientes circunstancias:

a) Que sea de aplicación la exención regulada en el artículo 4.Ocho de la Ley del Impuesto sobre el Patrimonio.

b) Que el domicilio fiscal de la empresa individual, negocio profesional o entidad a que corresponda la participación radique en el territorio del Principado de Asturias.

c) Que la adquisición corresponda a personas que, sin tener relación de parentesco con el causante, cumplan las siguientes condiciones:

1.ª Tener una vinculación laboral o de prestación de servicios que esté vigente a la fecha de devengo del impuesto con una antigüedad mínima acreditada de diez años en la empresa individual o negocio profesional.

2.ª Tener encomendadas tareas de responsabilidad en la gestión o dirección de la empresa individual, negocio profesional o entidad a la fecha de devengo del impuesto, con una antigüedad mínima de cinco años. Se entiende que tiene encomendadas estas tareas si acredita una categoría laboral correspondiente a los grupos 1 y 2 de cotización del régimen general de la Seguridad Social o si el causante le había otorgado un apoderamiento especial para llevar a cabo actuaciones habituales de gestión de la empresa.

d) Que el adquirente mantenga en su patrimonio la adquisición durante los cinco años siguientes a la fecha de devengo del impuesto, salvo que fallezca dentro de este plazo. El adquirente no podrá realizar durante el citado plazo actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

e) Que se mantenga el domicilio fiscal de la empresa individual, negocio profesional o entidad en el territorio del Principado de Asturias durante los cinco años siguientes a la fecha de devengo del impuesto.

f) Que se mantenga la plantilla media de trabajadores respecto al año anterior a la adquisición durante un período de cinco años.

2\. Esta reducción no será aplicable a las empresas individuales, negocios profesionales o entidades cuya actividad principal sea la gestión de un patrimonio mobiliario o inmobiliario en los términos establecidos en la Ley del Impuesto sobre el Patrimonio. A los efectos de la presente reducción se exigirá el desarrollo efectivo de actividades económicas, sin que resulte suficiente para su acreditación la mera contratación de una persona empleada con contrato laboral y jornada completa.

3\. En caso de incumplimiento de los requisitos anteriores, el adquirente beneficiario de esta reducción deberá comunicar tal circunstancia a la oficina liquidadora competente, dentro del plazo de treinta días hábiles desde la fecha en que se produzca el incumplimiento, y pagar la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los correspondientes intereses de demora.

```catala
scope IsdAsturiasInheritanceFamilyBusiness:
  assertion business_value >= $0
  assertion collateral_degree >= 0
  assertion not (spouse_or_direct_relative and collateral_by_blood)
  assertion not collateral_by_blood or collateral_degree >= 2

  # El art. 18.4 sustituye también el plazo de la letra d). Si se incumple
  # el plazo especial, no se recupera el 4 % del supuesto ordinario.
  label ordinary_family
  definition regional_business_reduction equals
    if local_business and wealth_tax_exemption
       and domicile_kept_five_years and no_substantial_loss
       and (spouse_or_direct_relative or (collateral_by_blood and collateral_degree <= 4))
       and retention_met_five_years
    then money of ((decimal of business_value) * 4%)
    else $0

  exception ordinary_family
  definition regional_business_reduction
  under condition collateral_by_blood and collateral_degree = 4 and no_descendants_or_adoptees
  consequence equals
    if local_business and wealth_tax_exemption
       and domicile_kept_five_years and no_substantial_loss and retention_met_ten_years
    then money of ((decimal of business_value) * 99%)
    else $0

scope IsdAsturiasInheritanceEmployeeBusiness:
  assertion business_value >= $0
  assertion service_years >= 0 and management_years >= 0

  definition employee_business_reduction equals
    if local_business and wealth_tax_exemption
       and domicile_kept_five_years and no_substantial_loss
       and unrelated and current_service_contract and service_years >= 10
       and management_duties_proven and management_years >= 5
       and effective_non_passive_activity and staff_retained_five_years
       and retention_met_five_years
    then money of ((decimal of business_value) * 95%)
    else $0
```
