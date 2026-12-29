> Module Isd_canarias_donation_startup

# W8-CA-12 · ISD 2026 · Canarias · Donaciones · inversión en negocio o participaciones

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1297-1325`

###### Artículo 26 quáter. Reducción por la donación de cantidades en metálico con destino a la constitución o adquisición de una empresa individual o un negocio profesional o para adquirir participaciones en entidades.

1\. La base imponible correspondiente a la donación de una cantidad en metálico realizada por un ascendiente en favor de sus descendientes o adoptados menores de 40 años en el momento del otorgamiento de la escritura pública a que se refiere la letra b) siguiente, con el límite de 100.000 euros, se reducirá en un 85 por ciento, siempre y cuando concurran las condiciones siguientes:

a) Que la cantidad en metálico donada se destine a la constitución o adquisición de una empresa individual o un negocio profesional o para adquirir participaciones en entidades, siempre y cuando la empresa, el negocio o la entidad tengan su domicilio social y fiscal en la Comunidad Autónoma de Canarias.

b) La constitución o la adquisición de la empresa individual o el negocio profesional o la adquisición de las participaciones debe producirse en el plazo de seis meses a contar desde la fecha de formalización de la donación.

c) El patrimonio neto del donatario en la fecha de formalización de la donación no puede ser superior a 300.000 euros.

d) La empresa, el negocio o la entidad no pueden tener como actividad principal la gestión de un patrimonio mobiliario o inmobiliario.

e) En caso de adquisición de una empresa o un negocio o de adquisición de participaciones en entidades, no puede haber ninguna vinculación entre la empresa, el negocio o la entidad y el donatario, en los términos establecidos en el artículo 16 del texto refundido de la Ley del impuesto sobre sociedades, aprobado por el Real decreto legislativo 4/2004, de 5 de marzo.

f) En caso de adquisición de una empresa o un negocio, el importe de la cifra de negocios neto del último ejercicio cerrado antes de la fecha de adquisición no puede superar los siguientes límites:

– Tres millones de euros, en caso de adquisición de una empresa individual.

– Un millón de euros, en caso de adquisición de un negocio profesional.

g) En caso de adquisición de participaciones en una entidad, exceptuando las empresas de economía social, las cooperativas de trabajo asociado y las sociedades laborales, además del límite del importe de la cifra de negocio neto que establece la letra f) para una empresa individual, es preciso cumplir los siguientes requisitos:

– Las participaciones adquiridas por el donatario deben constituir al menos el 50% del capital social de la entidad.

– El donatario debe ejercer efectivamente funciones de dirección en la entidad.

2\. El importe máximo fijado en el apartado anterior se aplica tanto en caso de una única donación de dinero como en caso de donaciones sucesivas o simultáneas, que a tal efecto son acumulables, tanto si provienen del mismo ascendiente como si provienen de distintos ascendientes. En caso de donaciones sucesivas, sólo puede aplicarse la reducción, con los mencionados límites, a las que se hayan realizado en los seis meses anteriores a la constitución o adquisición de la empresa o negocio o a la adquisición de las participaciones.

3\. La aplicación de la reducción a que se refiere el presente artículo queda condicionada a que el donatario continúe ejerciendo funciones de dirección en la entidad durante los cinco años siguientes a la formalización de la donación, salvo que fallezca en dicho período; así como al mantenimiento en el patrimonio del donatario, durante el mismo plazo y con la misma excepción, de los bienes resultantes de la donación, o de bienes subrogados de valor equivalente.

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1163-1183`

###### Artículo 25. Base liquidable.

1\. En los términos previstos en el artículo 48 de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, en las adquisiciones lucrativas inter vivos sujetas al Impuesto sobre Sucesiones y Donaciones cuyo rendimiento se entienda producido en el territorio de la Comunidad Autónoma de Canarias, la base liquidable del Impuesto estará constituida por el resultado de aplicar en la base imponible las siguientes reducciones:

a) La reducción por donación de una empresa individual o un negocio profesional, que se establece en el artículo 26 del presente texto refundido, que mejora la reducción análoga del Estado establecida en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

b) La reducción por donación de participaciones en entidades, que se establece en el artículo 26 bis del presente texto refundido, que mejora la reducción análoga del Estado establecida en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

c) La reducción por donación de bienes del Patrimonio Histórico o Cultural, que se establece en el artículo 20.7 de la citada Ley 29/1987, de 18 de diciembre.

d) Las siguientes reducciones propias de la Comunidad Autónoma de Canarias:

– La reducción por la donación de cantidades en metálico con destino a la adquisición o rehabilitación de la vivienda habitual, establecida por el artículo 26 ter del presente texto refundido.

– La reducción por la donación de cantidades en metálico con destino a la constitución o adquisición de una empresa individual o un negocio familiar o para adquirir participaciones en entidades, establecida por el artículo 26 quater del presente texto refundido.

– La reducción por aportaciones a patrimonios protegidos de personas con discapacidad, establecida por el artículo 26 quinquies del presente texto refundido.

2\. No puede aplicarse en ningún caso sobre un mismo bien, o sobre la misma porción de un bien, más de una reducción, ni pueden añadirse a la reducción que se aplique otros beneficios fiscales establecidos precisamente en consideración a la naturaleza del bien bonificado.

3\. No obstante lo anterior, siempre serán de aplicación las reducciones establecidas en la normativa estatal reguladora del Impuesto cuando las mismas determinen unas condiciones más favorables para el obligado tributario.

```catala-metadata
declaration scope IsdCanariasStartupGift:
  input donation_amount content money
  input previous_reduction_base content money
  input from_ascendant content boolean
  input donee_completed_age content integer
  input deed_date content date
  input investment_date content date
  input net_wealth content money
  input local_domiciles content boolean
  input non_passive_entity content boolean
  input new_business content boolean
  input professional_practice content boolean
  input shares_acquired content boolean
  input related_party content boolean
  input turnover content money
  input social_economy_exception content boolean
  input acquired_share content decimal
  input effective_management content boolean
  input management_retained content boolean
  input assets_or_equivalent_retained content boolean
  output startup_reduction content money
```

```catala
scope IsdCanariasStartupGift:
  assertion donation_amount >= $0 and previous_reduction_base >= $0 and turnover >= $0
  assertion donee_completed_age >= 0
  assertion acquired_share >= 0.0 and acquired_share <= 1.0
  assertion not (new_business and shares_acquired)

  definition startup_reduction equals
    let remaining equals Decimal.max of 0.0, (100000.0 - (decimal of previous_reduction_base)) in
    let qualifying_investment equals
      if new_business then true
      else if related_party then false
      else if shares_acquired then
        social_economy_exception or (turnover <= $3,000,000 and acquired_share >= 50%
          and effective_management and management_retained)
      else if professional_practice then turnover <= $1,000,000
      else turnover <= $3,000,000
    in
    if from_ascendant and donee_completed_age < 40 and net_wealth <= $300,000
       and deed_date <= investment_date and investment_date <= (Date.add_round_down of deed_date, 6 month)
       and local_domiciles and non_passive_entity and qualifying_investment and assets_or_equivalent_retained
    then money of ((Decimal.min of (decimal of donation_amount), remaining) * 85%)
    else $0
```
