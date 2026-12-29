> Module Isd_extremadura_donation_home
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-08 — ISD 2026 · Extremadura · Donaciones · dinero, vivienda y solar

```catala-metadata
declaration scope ExtremaduraIsdDonationHome:
  input descendant content boolean
  input completed_age content integer
  input filing_mode content Fiscal_types.FilingMode
  input income_tax_bases content money
  input preexisting_wealth content money
  input gift_amount content money
  input cash_gift content boolean
  input land_gift content boolean
  input previous_same_donor_gifts content money
  input first_gift_date content date
  input acquisition_date content date
  input deed_date content optional of date
  input completion_date content optional of date
  input correction_in_time content boolean
  input documented_purpose content boolean
  input transfer_proven content boolean
  input first_home_in_region content boolean
  input ownership_compliant content boolean
  input retained_or_death content boolean
  input occupancy_certificate content boolean
  input option_valid content boolean
  input payment_valid content boolean
  input accrual_date content date
  input recorded_maintenance_commitment content boolean
  input donation_date content date
  output first_home_reduction content money
  output first_home_reduction_exact content decimal
  output version_applicable content boolean
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:948-970 -->

###### Artículo 21. Reducción en las donaciones a descendientes de cantidades destinadas a la adquisición de la primera vivienda que vaya a constituir su residencia habitual.

1\. En las donaciones a los hijos y descendientes de cantidades de dinero destinadas a la adquisición de su primera vivienda en propiedad, que vaya a constituir su vivienda habitual, se aplicará una reducción propia de la Comunidad del 100 % sobre las cantidades donadas, en los primeros 200.000 euros, siempre y cuando se cumplan los siguientes requisitos:

a) Que el sujeto pasivo tenga, en la fecha en la que se formalice la donación, menos de 36 años cumplidos.

b) Que la suma de las bases imponibles general y del ahorro del Impuesto sobre la Renta de las personas físicas del donatario no sea superior a 30.000 euros en tributación individual o a 55.000 euros en tributación conjunta.

c) Que la entrega se realice mediante transferencia bancaria, tarjeta de crédito o débito, cheque nominativo o ingreso en cuenta en entidad de crédito.

d) Que la donación, siempre que la cantidad donada supere los 10.000 euros, se formalice en escritura pública. A estos efectos, se computarán todos los negocios jurídicos gratuitos e inter vivos efectuados por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo.

En todo caso, en el documento en que se formalice la donación, público o privado, deberá hacerse constar de manera expresa la voluntad de que el dinero donado se destine a la adquisición de la primera vivienda en propiedad del donatario, destinada a ser su vivienda habitual. E ir acompañado del correspondiente justificante bancario de la entrega.

No se aplicará la reducción si no consta dicho justificante ni declaración en el documento original, ni tampoco cuando se presenten documentos de rectificación que subsanen su omisión una vez vencido el plazo de un mes desde la fecha del devengo del impuesto.

e) Que la vivienda se adquiera en el plazo máximo de seis meses desde la fecha de la donación o desde la fecha de la primera donación, si las hay sucesivas. Esta reducción no es aplicable a donaciones posteriores a la adquisición de la vivienda.

f) Que el donatario adquiera la plena propiedad de la totalidad de la vivienda o, en su caso, de la mitad indivisa, si, en el momento del devengo del impuesto, estuviera casado o formara parte de una pareja de hecho inscrita en alguno de los registros específicos existentes en cualquier estado miembro de la Unión Europea, del Espacio Económico Europeo, de las Comunidades Autónomas o de los Ayuntamientos del lugar de residencia, o constituida mediante documento público.

g) Que la vivienda que se adquiera esté situada en uno de los municipios de Extremadura y que se mantenga en el patrimonio del donatario durante los cinco años siguientes a su adquisición, salvo que fallezca durante ese plazo.

2\. No tienen derecho a esta reducción los contribuyentes con un patrimonio preexistente superior al del primer tramo de la escala establecida en el artículo 22 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:980-1004 -->

###### Artículo 22. Reducción en la donación de vivienda habitual a descendientes.

1\. En las donaciones a los hijos y descendientes de una vivienda que vaya a constituir su residencia habitual, se aplicará una reducción propia de la comunidad del 100 % sobre el valor neto de adquisición de la vivienda, en los primeros 200.000 euros, siempre y cuando se cumplan los siguientes requisitos:

a) Que el sujeto pasivo tenga, en la fecha en la que se formalice la donación, menos de 36 años cumplidos.

b) Que la suma de las bases imponibles general y del ahorro del Impuesto sobre la Renta de las personas físicas del donatario no sea superior a 30.000 euros en tributación individual o a 55.000 euros en tributación conjunta.

c) Que la vivienda esté construida y situada en uno de los municipios de la Comunidad Autónoma de Extremadura.

d) Que la transmisión sea del pleno dominio sobre la totalidad de la vivienda, sin que los donantes puedan reservarse parte del inmueble o derechos de usufructo, uso o habitación.

e) Que sea la primera vivienda que adquiere el donatario, se adquiera en pleno dominio, y constituya su vivienda habitual.

f) Que se conserve en el patrimonio del donatario durante los cinco años siguientes a la donación salvo que fallezca durante ese plazo.

g) En el supuesto de que una misma vivienda se done por los ascendientes a más de uno de sus descendientes, se aplicará esta reducción sobre la porción adquirida a los que individualmente reúnan las condiciones especificadas en los apartados anteriores.

2\. El valor neto de adquisición de la vivienda será el que resulte de la aplicación de las reglas para la determinación de la base imponible establecidas en el artículo 9 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

3\. La aplicación de esta reducción se encuentra condicionada a que se haga constar en la escritura pública en la que se formalice la donación que el inmueble va a constituir la primera vivienda habitual para el donatario o donatarios y el compromiso de no transmitirla en los cinco años siguientes a su adquisición.

No se aplicará la reducción si no consta dicha declaración en el documento, ni tampoco cuando se presenten escrituras de rectificación que subsanen su omisión una vez vencido el plazo de un mes desde el otorgamiento de la escritura inicial.

4\. No tienen derecho a esta reducción los contribuyentes con un patrimonio preexistente superior al del primer tramo de la escala establecida en el artículo 22 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1014-1040 -->

###### Artículo 23. Reducción en la donación a descendientes de un solar o del derecho de sobreedificación destinado a la construcción de la vivienda habitual.

1\. En las donaciones a los hijos y descendientes de un solar o derecho de sobreedificación destinado a la construcción de la primera vivienda que vaya a constituir su residencia habitual, se aplicará una reducción propia de la comunidad del 100 % del valor neto de la adquisición, en los primeros 120.000 euros, siempre y cuando se cumplan los siguientes requisitos:

a) Que el sujeto pasivo tenga, en la fecha en la que se formalice la donación, menos de 36 años cumplidos.

b) Que la suma de las bases imponibles general y del ahorro del Impuesto sobre la Renta de las personas físicas del sujeto pasivo no sea superior a 30.000 euros en tributación individual o a 55.000 euros en tributación conjunta.

c) Que el solar o el derecho de sobreedificación donado esté situado o deba ejercerse en uno de los municipios de la Comunidad Autónoma de Extremadura.

d) Que la transmisión sea del pleno dominio sobre la totalidad del solar o del derecho de sobreedificación, sin que los donantes puedan reservarse derechos de usufructo, uso y habitación.

e) Que la vivienda esté construida en el plazo máximo de cuatro años desde que se otorgue el documento público de donación. A efectos de su acreditación, deberá aportarse la correspondiente cédula de habitabilidad o la licencia de primera ocupación.

f) Que el donatario no sea, ni haya sido, titular de otra vivienda en propiedad en el momento de la formalización de la donación.

g) Que la vivienda construida sobre el solar o tras ejercer el derecho de sobreedificación donado constituya la vivienda habitual del donatario y permanezca en el patrimonio del donatario durante los cinco años siguientes a la fecha de la obtención de la cédula de habitabilidad o la licencia de primera ocupación, salvo que fallezca durante ese plazo o concurran circunstancias que necesariamente exijan el cambio de vivienda, tales como separación matrimonial, traslado laboral, obtención del primer empleo o empleo más ventajoso u otras análogas.

h) En el supuesto de que un mismo solar o derecho de sobreedificación se done por los ascendientes a más de uno de sus descendientes, se aplicará esta reducción sobre la porción adquirida a los que individualmente reúnan las condiciones especificadas en los apartados anteriores.

2\. El valor neto de adquisición será el que resulte de la aplicación de las reglas para la determinación de la base imponible establecidas en el artículo 9 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

3\. La aplicación de esta reducción se encuentra condicionada a que se haga constar en la escritura pública en la que se formalice la donación que sobre el solar o el derecho de sobreedificación donado se va a construir la primera vivienda habitual para el donatario o donatarios.

No se aplicará la reducción si no consta dicha declaración en el documento, ni tampoco cuando se presenten escrituras de rectificación que subsanen su omisión una vez vencido el plazo de un mes desde el otorgamiento de la escritura inicial.

4\. No tienen derecho a esta reducción los contribuyentes con un patrimonio preexistente superior al del primer tramo de la escala establecida en el artículo 22 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1546-1574 -->

###### Artículo 52. Determinación de los conceptos en la aplicación de los Impuestos sobre Sucesiones y Donaciones y Transmisiones Patrimoniales y Actos Jurídicos Documentados.

1\. Para la aplicación de lo dispuesto en los preceptos anteriores, relativos al Impuesto sobre Sucesiones y Donaciones y al Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, se tendrán en cuenta las siguientes reglas:

1.ª Se considera vivienda habitual aquella que se ajusta a la definición y a los requisitos establecidos por la normativa del Impuesto sobre la Renta de las Personas Físicas.

2.ª El grado de discapacidad o la incapacidad permanente se acreditará mediante certificación expedida por el órgano competente en la materia.

3.ª Las limitaciones cuantitativas de la base imponible de la renta se referirán a la que conste en la declaración del Impuesto sobre la Renta de las Personas Físicas relativa al último período impositivo cuyo plazo reglamentario de presentación estuviera concluido a la fecha de devengo.

4.ª La referencia al cónyuge o cónyuges, comprende sólo aquellos que no estén separados legalmente o de hecho.

5.ª Se equiparan a los cónyuges las parejas de hecho que, en el momento del devengo del impuesto, estén inscritas en el registro que regule la normativa autonómica sobre parejas de hecho.

6.ª Salvo que demuestren un grado de discapacidad mayor, quienes en el momento de la adquisición tengan reconocido el derecho a percibir una pensión de incapacidad permanente total, absoluta o gran invalidez y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad, tendrán derecho a la reducción que, según la normativa autonómica, corresponda al tramo inferior establecido para las personas discapacitadas, es decir, cuando el grado de discapacidad fuera igual o superior al 33 % e inferior al 50 %.

7.ª Quienes con anterioridad al momento de la adquisición estuvieran sujetos a curatela representativa declarada judicialmente, de acuerdo con lo dispuesto en el artículo 269 y siguientes del Código Civil, tendrán derecho a la reducción que, según la normativa autonómica, corresponda al tramo superior establecido para las personas discapacitadas, es decir, cuando el grado de discapacidad fuera igual o superior al 65 %.

8.ª El concepto de vivienda protegida será el establecido en la Ley 11/2019, de 11 de abril, de promoción y acceso a la vivienda de Extremadura.

2\. En el supuesto de no cumplirse los requisitos relativos al mantenimiento de la vivienda habitual en los términos regulados en la Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas o del inmueble destinado a desarrollar una actividad económica se aplicará lo dispuesto en el artículo 69.2, de esta Ley.

3\. La aplicación de los beneficios fiscales establecidos por la Comunidad Autónoma de Extremadura en el marco de su competencia normativa, relativos a tributos cedidos, queda condicionada a que el abono de las cantidades satisfechas por el negocio jurídico que origine el derecho a su aplicación se realice mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito.

No obstante, las cantidades que en su caso se satisfagan entre particulares en concepto de arras o señal, podrán abonarse en efectivo con el límite de 3.000 euros. El incumplimiento de este límite conlleva la pérdida de los beneficios fiscales.

4\. Mediante Orden de la Consejería competente en materia de Hacienda, se podrá establecer de manera obligatoria para los colaboradores sociales en la gestión tributaria el pago y presentación por medios telemáticos de los modelos propios de los Impuestos sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados y de Sucesiones y Donaciones, en los términos regulados por la Ley 58/2003, de 17 de diciembre, General Tributaria, el Real Decreto 1065/2007, de 27 de julio, por el que se aprueba el Reglamento General de las actuaciones y los procedimientos de gestión e inspección tributaria y legislación concordante en la materia.

Asimismo, será obligatorio para los sujetos pasivos de los documentos negociados por entidades colaboradoras la presentación telemática de las autoliquidaciones correspondientes.

<!-- sources/isd_29_1987/2026/BOE-A-1987-28141.md:486-515 -->

###### Artículo 22. Cuota tributaria.

1\. La cuota tributaria por este impuesto se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador en función de la cuantía de los tramos del patrimonio preexistente que, conforme a lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas fiscales y administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma y del grupo, según el grado de parentesco, señalado en el artículo 20.

2\. Si la Comunidad Autónoma no hubiese aprobado el coeficiente o la cuantía de los tramos a que se refiere el apartado anterior, o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, se aplicará el que corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco, señalado en el artículo 20:

|  |  |  |  |
| --- | --- | --- | --- |
| Patrimonio preexistente – Euros | Grupos del artículo 20 | Grupos del artículo 20 | Grupos del artículo 20 |
| Patrimonio preexistente – Euros | I y II | III | IV |
| De 0 a 402.678,11 .......................................... | 1,0000 | 1,5882 | 2,0000 |
| De más de 402.678,11 a 2.007.380,43...... | 1,0500 | 1,6676 | 2,1000 |
| De más de 2.007.380,43 a 4.020.770,98... | 1,1000 | 1,7471 | 2,2000 |
| Más de 4.020.770,98...................................... | 1,2000 | 1,9059 | 2,4000 |

Cuando la diferencia entre la cuota tributaria obtenida por la aplicación del coeficiente multiplicador que corresponda y la que resultaría de aplicar a la misma cuota íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que exista entre el importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo del tramo de patrimonio preexistente que motivaría la aplicación del citado coeficiente multiplicador inferior, aquélla se reducirá en el importe del exceso.

En los casos de seguros sobre la vida se aplicará el coeficiente que corresponde al patrimonio preexistente del beneficiario y al grupo en que por su parentesco con el contratante estuviese encuadrado. En los seguros colectivos o contratados por las empresas en favor de sus empleados se estará al coeficiente que corresponda al patrimonio preexistente del beneficiario y al grado de parentesco entre éste y el asegurado.

Si no fuesen conocidos los causahabientes en una sucesión, se aplicará el coeficiente establecido para los colaterales de cuarto grado y extraños cuando el patrimonio preexistente exceda de 4.020.770,98 euros, sin perjuicio de la devolución que proceda una vez que aquéllos fuesen conocidos.

3\. En la valoración del patrimonio preexistente del contribuyente se aplicarán las siguientes reglas:

a) La valoración se realizará conforme a las reglas del Impuesto sobre el Patrimonio.

b) Cuando se trate de adquisiciones "mortis causa", se excluirá el valor de los bienes y derechos por cuya adquisición se haya satisfecho el impuesto como consecuencia de una donación anterior realizada por el causante. La misma regla se aplicará en el caso de acumulación de donaciones.

c) En el patrimonio preexistente se incluirá el valor de los bienes y derechos que el cónyuge que hereda perciba como consecuencia de la disolución de la sociedad conyugal.

4\. En el caso de obligación real de contribuir, el coeficiente multiplicador será el establecido en el apartado 2 anterior. El mismo coeficiente multiplicador será aplicable en el supuesto de obligación personal de contribuir, en los casos de donación de bienes inmuebles situados en el extranjero o cuando el sujeto pasivo o el causante fuesen no residentes en territorio español.

## Cálculo · ADR 084 §§1 y 3

```catala
# Importes por porción. La renta procede del último IRPF con plazo vencido.
# previous_same_donor_gifts es el acumulado documental de tres años.
# correction_in_time acredita la subsanación completa dentro del mes desde el
# devengo (dinero) o el otorgamiento inicial (inmuebles). ownership_compliant
# incluye la mitad indivisa admisible solo en dinero. retained_or_death recoge
# la permanencia de cinco años desde compra, donación o cédula, con las salvedades
# de cada vía, incluido el traslado forzoso del art. 23.1.g.
scope ExtremaduraIsdDonationHome:
  definition version_applicable equals accrual_date >= |2026-08-05|

  definition first_home_reduction_exact equals
    let income_limit equals if filing_mode = Individual then $30,000.00 else $55,000.00 in
    let eligible equals
      version_applicable and descendant and completed_age >= 0 and completed_age < 36
      and income_tax_bases <= income_limit and preexisting_wealth <= $402,678.11
      and option_valid and payment_valid and first_home_in_region and ownership_compliant
      and retained_or_death in
    let formalities_met equals
      if cash_gift then
        let cumulative equals (decimal of gift_amount) + (decimal of previous_same_donor_gifts) in
        (cumulative <= 10000.0 or deed_date != Absent)
        and ((documented_purpose and transfer_proven) or correction_in_time)
        and first_gift_date <= donation_date and donation_date <= acquisition_date
        and acquisition_date <= (Date.add_round_down of first_gift_date, 6 month)
      else
        match deed_date with pattern
        -- Absent: false
        -- Present content deed:
          ((documented_purpose and recorded_maintenance_commitment) or correction_in_time)
          and (if land_gift then
                 match completion_date with pattern
                 -- Absent: false
                 -- Present content completion:
                   occupancy_certificate and completion >= deed
                   and completion <= (Date.add_round_down of deed, 48 month)
               else true) in
    let limit_amount equals if land_gift then 120000.0 else 200000.0 in
    if eligible and formalities_met then
      Decimal.min of limit_amount, (Decimal.max of 0.0, (decimal of gift_amount))
    else 0.0

  assertion (not (cash_gift and land_gift))
  definition first_home_reduction equals $1.00 * first_home_reduction_exact
```
