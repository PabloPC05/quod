> Module Navarre_energy_and_birth_deductions

# W2-NA-41 — Deducción por el IVPEE y por prestaciones por nacimiento y cuidado de menor (arts. 68 ter y 68 quater)

Texto legal literal copiado de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, norma fijada en `sources/MANIFEST.json`.

## `catala-metadata` congelada por el Planner

Huella `180ea773e86e11e4b5115fa772b7521cf78d5fb8e3d3e78ba888a8c78ced905b`.

```catala-metadata
declaration scope NavarreIvpeeDeduction:
  # Art. 68 ter.1: instalaciones de hasta 100 kW por instalación, con el tope de 500 euros por
  # sujeto pasivo.
  input ivpee_quota_paid content money
  input installed_capacity_kw content decimal
  input co_ownership_share content decimal
  # Cuotas atribuidas al mismo sujeto por otras instalaciones que ya cumplen el umbral
  # individual de 100 kW; la lista se agrega antes del tope por sujeto pasivo.
  input other_eligible_ivpee_quotas content list of money
  internal deductible_amount content decimal
  output ivpee_deduction content money
  output installation_eligible content boolean

declaration scope NavarreBirthAndCareBenefitDeduction:
  # Art. 68 quater.1: 25 por 100 de la prestación hasta 30.000 euros de rentas, con
  # decrecimiento de 10 puntos por cada punto de exceso.
  input birth_and_care_benefit_amount content money
  input taxpayer_income_including_exempt content money
  input maximum_social_security_benefit_per_descendant content money
  input benefit_split_share content decimal
  internal deduction_rate content decimal
  internal base_cap content decimal
  output birth_and_care_deduction content money
  output deduction_percentage content decimal
```

## Texto literal

###### Artículo 68 ter. Deducción por las cuotas tributarias satisfechas por el Impuesto sobre el Valor de la Producción de la Energía Eléctrica.

1\. Una vez fijada la correspondiente cuota diferencial, los sujetos pasivos que sean titulares o cotitulares de instalaciones de producción de energía eléctrica de carácter renovable situadas en Navarra, cuya potencia instalada nominal no supere los 100 kW por instalación, podrán practicar una deducción adicional por las cuotas tributarias satisfechas a la Hacienda Tributaria de Navarra por el Impuesto sobre el Valor de la Producción de la Energía Eléctrica.

2\. La deducción se practicará por las cuotas tributarias que hayan sido satisfechas en el periodo impositivo en el que se haya efectuado el pago, con independencia del periodo impositivo al que correspondan la autoliquidación y el pago fraccionado del Impuesto sobre el Valor de la Producción de la Energía Eléctrica.

3\. En el caso de cotitularidad de las instalaciones de producción de energía eléctrica, la deducción se practicará según las normas o pactos sobre titularidad jurídica aplicables en cada caso y, si aquéllos no constaran de forma fehaciente, la Administración tributaria considerará que la deducción corresponde a partes iguales.

4\. El importe de la deducción no podrá ser superior a 500 euros por sujeto pasivo.

5\. La persona titular del Departamento de Economía, Hacienda, Industria y Empleo regulará por medio de orden foral las disposiciones necesarias para la aplicación de esta deducción.



###### Artículo 68 quater. Deducción por prestaciones por nacimiento y cuidado de menor.

1\. Una vez fijada la correspondiente cuota diferencial, el sujeto pasivo que perciba una prestación pública por nacimiento y cuidado de menor regulada en el capítulo VI del título II del texto refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 8/2015, de 30 de octubre, podrá deducir la cuantía que resulte de aplicar al importe de la prestación el porcentaje que corresponda de acuerdo con lo establecido en las siguientes letras:

a) Sujetos pasivos con rentas hasta 30.000 euros: el 25 por 100.

b) Sujetos pasivos con rentas superiores a 30.000 euros: el 25 por 100 menos el resultado de multiplicar por 10 la proporción que represente el exceso de rentas del sujeto pasivo sobre 30.000 euros respecto de esta última cantidad.

El porcentaje que resulte se expresará redondeado con dos decimales. En el caso de que el resultado sea negativo el porcentaje será cero.

2\. Para la aplicación de lo establecido en este artículo habrán de tenerse en cuenta todas las rentas del sujeto pasivo incluidas la prestación por nacimiento y cuidado de menor y las rentas exentas.

3\. También podrán aplicar esta deducción:

a) Las y los empleados públicos que perciban prestaciones por situaciones idénticas a las establecidas en el apartado 1 procedentes de regímenes públicos o mutualidades que actúen como sustitutivos de la Seguridad Social.

b) Las y los profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos que perciban prestaciones por situaciones idénticas a las establecidas en el apartado 1 procedentes de las mutualidades de previsión social que actúen como alternativas al régimen especial de la Seguridad Social.

c) Las personas socias trabajadoras de cooperativas que perciban prestaciones por situaciones idénticas a las establecidas en el apartado 1 procedentes de entidades de previsión social voluntaria.

4\. La base de la deducción tendrá como límite el importe de la prestación máxima que reconozca la Seguridad Social por cada descendiente que dé derecho a la prestación. En el caso de que la prestación se perciba en dos periodos impositivos, este límite se prorrateará en proporción al importe percibido en cada uno de ellos.

5\. La deducción sólo se podrá aplicar sobre prestaciones por nacimiento y cuidado de menor sujetas y no exentas en el impuesto sobre la renta de las personas físicas.



###### Artículo 68 quinquies. Deducciones para facilitar el acceso a una vivienda en régimen de alquiler.

A. Deducción por arrendamiento para emancipación.

1\. Una vez fijada la correspondiente cuota diferencial, el sujeto pasivo titular de un contrato de arrendamiento de vivienda que constituya su residencia habitual y permanente, que tenga una edad comprendida entre los 23 y los 35 años inclusive, tendrá derecho a una deducción del 50 por 100 de la renta por arrendamiento satisfecha en el periodo impositivo, con un límite máximo de 280 euros mensuales.

2\. El importe de esta deducción se abonará de forma anticipada, previa justificación, ante el departamento competente en materia de vivienda, de la renta satisfecha cada mes.

3\. No tendrá derecho a esta deducción el sujeto pasivo cuyas rentas, incluidas las exentas, sean superiores a 22.000 euros computados de forma individual si el solicitante no es miembro de una unidad familiar o, caso contrario, 33.000 euros conjuntamente con el resto de miembros de la unidad familiar.

A estos efectos se tendrán en cuenta los ingresos, expresados como parte general de la base imponible más rentas exentas, obtenidos en el período impositivo cuyo plazo de presentación de declaraciones del Impuesto sobre la Renta de las Personas Físicas haya concluido en la fecha de solicitud al departamento competente en materia de vivienda del abono de la deducción de forma anticipada.

B. Deducciones por arrendamiento para acceso a vivienda.

1\. Una vez fijada la correspondiente cuota diferencial, el sujeto pasivo titular de un contrato de arrendamiento que constituya su residencia habitual y permanente cuyos ingresos familiares ponderados sean inferiores a 1,7 veces el indicador Suficiencia Adquisitiva por Renta Adecuada (SARA), tendrá derecho a una deducción:

a) del 50 por 100 de la renta por arrendamiento satisfecha en el periodo impositivo si está inscrito en el censo de solicitantes de vivienda protegida con anterioridad al 1 de enero del año en curso en que se realice la solicitud, o si es arrendatario de una vivienda protegida con contrato visado administrativamente antes de dicha fecha.

b) del 60 por 100 de la renta por arrendamiento satisfecha en el periodo impositivo si es beneficiario del programa de vivienda de integración social en arrendamiento de conformidad con lo dispuesto en el artículo 72 del Decreto Foral 61/2013, de 18 de septiembre, por el que se regulan las actuaciones protegibles en materia de vivienda, o norma que lo sustituya, con anterioridad al 1 de enero del año en curso en que se realice la solicitud.

2\. El importe de estas deducciones se abonará de forma anticipada, previa justificación, ante el departamento competente en materia de vivienda, de la renta satisfecha cada mes.

3\. La deducción establecida en el apartado 1.a) no podrá superar los siguientes límites:

a) 340 euros mensuales, en el caso de sujetos pasivos con ingresos familiares ponderados inferiores a una vez el indicador Suficiencia Adquisitiva por Renta Adecuada (SARA).

b) 280 euros mensuales, en el caso de sujetos pasivos con ingresos familiares ponderados iguales o superiores a una vez e inferiores a 1,4 veces el indicador de Suficiencia Adquisitiva por Renta Adecuada (SARA).

c) 220 euros mensuales, en el caso de sujetos pasivos con ingresos familiares ponderados iguales o superiores a 1,4 veces e inferiores a 1,7 veces el indicador de Suficiencia Adquisitiva por Renta Adecuada (SARA).

4\. La deducción establecida en el apartado 1.b) no podrá superar 360 euros mensuales. El plazo máximo de aplicación de esta deducción será de dos años consecutivos.

5\. Para el cálculo de los ingresos familiares ponderados se aplicará el Anexo II del Decreto Foral 61/2013, de 18 de septiembre, por el que se regulan las actuaciones protegibles en materia de vivienda, o norma que lo sustituya, y se tendrán en cuenta las rentas obtenidas en el período impositivo cuyo plazo ordinario de presentación de declaraciones del Impuesto sobre la Renta de las Personas Físicas haya concluido en la fecha de solicitud al departamento competente en materia de vivienda del abono de la deducción de forma anticipada.

C. Normas generales aplicables a las deducciones de este artículo.

1\. Para tener derecho a cualquiera de estas deducciones el sujeto pasivo deberá solicitar al departamento competente en materia de vivienda el abono de la deducción que le corresponda de forma anticipada, de acuerdo con el procedimiento establecido en la letra D. Si no se solicita el abono de la deducción de forma anticipada, no se generará el derecho a aplicar la deducción. Esta se entenderá aplicada desde el momento en que se cobre el primer pago anticipado.

2\. El sujeto pasivo deberá acreditar los siguientes ingresos mínimos, obtenidos en el período impositivo cuyo plazo ordinario de presentación de declaraciones del Impuesto sobre la Renta de las Personas Físicas haya concluido en la fecha de solicitud, al departamento competente en materia de vivienda, del abono de la deducción de forma anticipada:

a) Deducción por arrendamiento para emancipación: 3.000 euros expresados como parte general de la base imponible más rentas exentas.

b) Deducciones por arrendamiento para acceso a vivienda: los ingresos exigidos para poder inscribirse en el censo de solicitantes de vivienda protegida en la modalidad de arrendamiento, o en el caso del programa de vivienda de integración social en arrendamiento los exigidos para el acceso a este programa.

3\. El sujeto pasivo o, en su caso, todos los miembros de la unidad familiar, deberán cumplir los siguientes requisitos:

a) No ser titular del dominio o de un derecho real de uso o disfrute sobre alguna otra vivienda o parte alícuota de la misma, salvo que se cumplan conjuntamente los dos requisitos siguientes:

a') Inadecuación de dicha vivienda para las necesidades de la unidad familiar, conforme lo dispuesto en el Decreto Foral 25/2011, de 28 de marzo, por el que se regula el censo de solicitantes de Vivienda protegida.

b') Aceptación del ofrecimiento de la vivienda o parte alícuota de la misma realizado al Gobierno de Navarra, a una sociedad instrumental del Gobierno de Navarra a la que se encomiende esta función, al Ayuntamiento en que se ubique o a una sociedad instrumental de este último, conforme lo dispuesto en el Decreto Foral 25/2011, de 28 de marzo, por el que se regula el censo de solicitantes de Vivienda protegida, cuando los ingresos generados por la transmisión sean iguales o inferiores a 60.000 euros, calculados conforme lo dispuesto en la normativa foral en materia de vivienda.

b) No haber transmitido el dominio o un derecho real de uso o disfrute sobre alguna vivienda o parte alícuota de la misma, en los últimos cinco años, de forma que dicha transmisión hubiera generado ingresos superiores a 60.000 euros, calculados conforme lo dispuesto en la normativa foral en materia de vivienda.

c) No haber declarado como ingresos de la parte especial del ahorro una cantidad superior a 5.000 euros en la declaración del Impuesto sobre la Renta de las Personas Físicas que corresponda presentar para la acreditación del cumplimiento del requisito de capacidad económica.

d) No tener bienes, derechos o activos financieros por importe superior a 90.000 euros, salvo que estuvieran afectos a una actividad empresarial o profesional.

e) No tener parentesco en primer o segundo grado de consanguinidad o de afinidad con la persona física arrendadora titular del contrato, o con sus socios o partícipes en el caso de tratarse de una persona jurídica.

4\. El sujeto pasivo no podrá tener la consideración de subarrendador o subarrendatario de la vivienda por cuyo arrendamiento solicite alguna de las deducciones reguladas en este artículo.

5\. El precio del alquiler de la mencionada vivienda no podrá superar 700 euros mensuales.

6\. Las deducciones reguladas en este artículo serán incompatibles entre sí y con la deducción por alquiler de vivienda establecida en el artículo 62.2.

Si se solicita y se obtiene cualquiera de las deducciones reguladas en este artículo, no será posible renunciar a la misma para ese periodo impositivo.

7\. Sobre una misma vivienda solo podrá concederse una deducción por arrendamiento para emancipación. No obstante, para determinar el importe individual si existieran varios solicitantes titulares del contrato de arrendamiento, el importe de la deducción que corresponda se prorrateará entre todos ellos por partes iguales, dividiendo el cincuenta por ciento de la renta mensual, o en su caso el límite de 280 euros, entre todos los titulares del contrato, cumplan estos o no los requisitos de acceso a esta deducción.

8\. Sobre una misma vivienda solo podrá concederse una deducción por arrendamiento para acceso a vivienda de la que solo podrá ser beneficiaria una única unidad familiar o solicitante individual.

9\. Sobre una misma vivienda solo podrá concederse, o bien una deducción por arrendamiento para acceso a vivienda, o bien una por arrendamiento para emancipación, pero no ambas simultáneamente.

10\. Por orden foral de la persona titular del departamento competente en materia de vivienda se podrán modificar los porcentajes, cuantías y plazos de abono de forma anticipada de las deducciones previstas en este artículo. Igualmente se podrán modificar los requisitos de ingresos mínimos y máximos para el acceso a las mismas, así como el importe máximo de la renta mensual abonada por el arrendamiento de la vivienda.

D. Procedimiento para la solicitud del abono de las deducciones de forma anticipada.

1\. Las solicitudes de abono de la deducción por arrendamiento para emancipación solo podrán presentarse a través de la plataforma informática habilitada al efecto en el portal web de vivienda del Gobierno de Navarra (www.vivienda.navarra.es), de acuerdo con el proceso requerido en la misma. Para el resto de deducciones se estará a los que disponga con carácter general las normas reguladoras del procedimiento administrativo.

2\. La competencia para su resolución corresponde a la dirección general competente en materia de vivienda, que resolverá motivadamente y notificará la resolución en el plazo máximo de tres meses desde la fecha de presentación de la solicitud. En defecto de la misma, la solicitud se tendrá por desestimada.

3\. El derecho a la deducción y a su abono de forma anticipada se concederá por un año a contar desde la concesión, de acuerdo con el importe mensual de la renta vigente en el momento de solicitar el abono de la deducción, sin perjuicio de la posibilidad de renovar la solicitud o presentar una nueva una vez transcurrido dicho plazo.

4\. El abono de la deducción de forma anticipada se realizará a periodo vencido, previa justificación del pago del arrendamiento. Se exigirá el pago bancario del mismo, y a tal efecto será obligatorio adjuntar copia digitalizada del recibo o transferencia bancaria en el que se deberá especificar la identificación del arrendador, la dirección física de la vivienda y el período al que corresponde el abono.

5\. El abono de la deducción por arrendamiento para emancipación se realizará mensualmente. Se perderá el derecho a la deducción y a su abono de forma anticipada de aquellos meses respecto de los que no se justifique el pago del alquiler antes del día 1 del mes siguiente.

6\. El abono de la deducción por arrendamiento para acceso a vivienda se realizará mensualmente. Se perderá el derecho a la deducción y a su abono de forma anticipada de aquellos meses respecto de los que no se justifique el pago del alquiler antes del día 1 del mes siguiente.

7\. En el mes de enero de cada año el departamento competente en materia de vivienda remitirá a la Hacienda Tributaria de Navarra la relación anual de personas con derecho a la deducción así como de los importes abonados de forma anticipada.

E. Extinción del derecho a las deducciones.

1\. El incumplimiento o la modificación de los requisitos establecidos en este artículo supondrá la extinción del derecho a las deducciones y a su abono de forma anticipada.

2\. El órgano competente para el reconocimiento del derecho a la deducción y a su abono de forma anticipada resolverá de forma motivada sobre su extinción, previa audiencia de la persona interesada. Dicho órgano decidirá sobre la fecha de efectos de la extinción en función de las circunstancias concurrentes en cada caso.

Si los pagos anticipados percibidos en el periodo impositivo han sido superiores al importe de la deducción fiscal correspondiente, el sujeto pasivo deberá regularizar su situación en la cuota diferencial de la autoliquidación por este impuesto correspondiente al periodo impositivo en que haya tenido lugar el incumplimiento, con inclusión de los intereses de demora devengados desde el momento del cobro de la deducción de forma anticipada.

Los sujetos pasivos que no realicen autoliquidación por este impuesto deberán efectuar la regularización y el reintegro en la forma que establezca el departamento competente en materia de vivienda.









## TÍTULO V. Deuda tributaria

```catala
scope NavarreIvpeeDeduction:
  definition installation_eligible equals installed_capacity_kw <= 100.0
  definition deductible_amount equals
    Decimal.min of
      (Decimal.max of 0.0,
        (((decimal of ivpee_quota_paid) *
          (Decimal.max of 0.0, (Decimal.min of 1.0, co_ownership_share)))
        + (Decimal.sum of
          (map each quota among other_eligible_ivpee_quotas to (decimal of quota))))),
      (decimal of $500.00)
  # Art. 68 ter.1: only quotas from installations at or below 100 kW are deductible.
  definition ivpee_deduction equals
    if installation_eligible then $1.00 * deductible_amount else $0.00

scope NavarreBirthAndCareBenefitDeduction:
  label no_birth_and_care_deduction
  definition deduction_percentage equals 0.0
  exception no_birth_and_care_deduction
  definition deduction_percentage
  under condition taxpayer_income_including_exempt <= $30,000.00
  consequence equals 0.25
  exception no_birth_and_care_deduction
  definition deduction_percentage
  under condition taxpayer_income_including_exempt > $30,000.00
  consequence equals
    Decimal.max of 0.0,
      Decimal.round_to_decimal of
        (0.25 - (10.0 * ((decimal of (taxpayer_income_including_exempt - $30,000.00)) / 30000.0))),
        4
  definition deduction_rate equals deduction_percentage

  definition base_cap equals
    Decimal.min of
      (decimal of (Money.max of $0.00, birth_and_care_benefit_amount)),
      ((decimal of (Money.max of $0.00, maximum_social_security_benefit_per_descendant))
       * (Decimal.max of 0.0, (Decimal.min of 1.0, benefit_split_share)))
  definition birth_and_care_deduction equals
    $1.00 * (base_cap * deduction_rate)
```
