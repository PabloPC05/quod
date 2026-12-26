> Module Navarre_housing_access_deductions

# W2-NA-42 — Deducciones para facilitar el acceso a una vivienda en régimen de alquiler (art. 68 quinquies)

Texto legal literal copiado de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, norma fijada en `sources/MANIFEST.json`.

## `catala-metadata` congelada por el Planner

Huella `75739ab2f993a835396f739d2cb84c54919e50ecd4fa1c93633ac9fab6b1dd47`.

```catala-metadata
declaration enumeration NavarreHousingAccessCategory:
  -- NotEligible
  -- SocialIntegrationProgram
  -- HousingCensusOrProtectedTenant

declaration scope NavarreHousingAccessDeductions:
  # Art. 68 quinquies.A.1: arrendamiento para emancipación, 50 por 100 con el límite de 280 euros
  # mensuales, entre 23 y 35 años.
  input tenant_completed_age content integer
  input monthly_rent_paid content money
  # Art. 68 quinquies.A.3: rentas que no superen 22.000 euros individuales ni 33.000 conjuntas.
  input taxpayer_income content money
  input family_unit_income content money
  input joint_filing content boolean
  # Art. 68 quinquies.B.1 y B.3: acceso a vivienda en alquiler, con los tramos por ingresos
  # familiares ponderados en veces el indicador SARA.
  input weighted_family_income_over_sara content decimal
  input housing_access_category content NavarreHousingAccessCategory
  # Art. 68 quinquies.B.4: años consecutivos previos con derecho a esta deducción.
  input prior_consecutive_access_deduction_years content integer
  # Art. 68 quinquies.C.2, C.3 y C.5: requisitos de ingresos y de patrimonio.
  input general_base_plus_exempt_income content money
  input transfer_income_last_five_years content money
  input savings_base_declared content money
  input assets_value_excluding_business_assets content money
  input monthly_rent_price content money
  # Art. 68 quinquies.C.7: el 50 por 100 de la renta mensual, o el límite de 280 euros, se divide
  # entre todos los titulares del contrato.
  input contract_holders_count content integer
  # Art. 68 quinquies.C.1: sin abono anticipado solicitado no se genera el derecho.
  input advance_payment_requested content boolean
  internal emancipation_rate content decimal
  internal emancipation_cap content decimal
  internal access_rate content decimal
  internal access_cap content decimal
  internal holders_share content decimal
  output emancipation_deduction content money
  output housing_access_deduction content money
```

## Texto literal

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
scope NavarreHousingAccessDeductions:
  definition emancipation_cap equals 280.0
  definition emancipation_rate equals 0.5
  definition access_rate equals
    match housing_access_category with pattern
    -- NotEligible: 0.0
    -- SocialIntegrationProgram: 0.6
    -- HousingCensusOrProtectedTenant: 0.5
  definition access_cap equals
    match housing_access_category with pattern
    -- NotEligible: 0.0
    -- SocialIntegrationProgram: 360.0
    -- HousingCensusOrProtectedTenant:
      if weighted_family_income_over_sara < 1.0 then 340.0
      else if weighted_family_income_over_sara < 1.4 then 280.0
      else 220.0
  definition holders_share equals
    1.0 / (decimal of (Integer.max of (contract_holders_count, 1)))

  label no_emancipation_deduction
  definition emancipation_deduction equals $0.00
  exception no_emancipation_deduction
  definition emancipation_deduction
  under condition
    tenant_completed_age >= 23
    and tenant_completed_age <= 35
    and (if joint_filing then family_unit_income <= $33,000.00 else taxpayer_income <= $22,000.00)
    and general_base_plus_exempt_income >= $3,000.00
    and advance_payment_requested
    and monthly_rent_paid >= $0.00
    and transfer_income_last_five_years <= $60,000.00
    and savings_base_declared <= $5,000.00
    and assets_value_excluding_business_assets <= $90,000.00
    and monthly_rent_price <= $700.00
  consequence equals
    $1.00 * Decimal.min of (
      (emancipation_rate * (decimal of monthly_rent_paid) * holders_share),
      (emancipation_cap * holders_share))

  label no_housing_access_deduction
  definition housing_access_deduction equals $0.00
  exception no_housing_access_deduction
  definition housing_access_deduction
  under condition
    housing_access_category = SocialIntegrationProgram
    and weighted_family_income_over_sara < 1.7
    and prior_consecutive_access_deduction_years >= 0
    and prior_consecutive_access_deduction_years < 2
    and advance_payment_requested
    and monthly_rent_paid >= $0.00
    and monthly_rent_price <= $700.00
    and transfer_income_last_five_years <= $60,000.00
    and savings_base_declared <= $5,000.00
    and assets_value_excluding_business_assets <= $90,000.00
  consequence equals $1.00 * Decimal.min of (access_cap, access_rate * (decimal of monthly_rent_paid))

  exception no_housing_access_deduction
  definition housing_access_deduction
  under condition
    housing_access_category = HousingCensusOrProtectedTenant
    and weighted_family_income_over_sara < 1.7
    and advance_payment_requested
    and monthly_rent_paid >= $0.00
    and monthly_rent_price <= $700.00
    and transfer_income_last_five_years <= $60,000.00
    and savings_base_declared <= $5,000.00
    and assets_value_excluding_business_assets <= $90,000.00
  consequence equals $1.00 * Decimal.min of (access_cap, access_rate * (decimal of monthly_rent_paid))
```
