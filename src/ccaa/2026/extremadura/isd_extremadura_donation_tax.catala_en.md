> Module Isd_extremadura_donation_tax
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-14 — ISD 2026 · Extremadura · Donaciones · cuota estatal y bonificaciones

```catala-metadata
declaration scope ExtremaduraIsdDonationTax:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input multiplier_coefficient content decimal
  input theoretical_liability content money
  input state_bonuses content money
  input state_deductions content money
  input payments_on_account content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input taxable_base content money
  input equivalent_spouse content boolean
  input timely_filing content boolean
  input disabled content boolean
  input prior_same_donor_bases content money
  input public_document content boolean
  input insurance content boolean
  input financial_gift content boolean
  input payment_valid content boolean
  input bank_receipt content boolean
  input funds_origin_recorded content boolean
  input delivery_date content date
  input filing_date content date
  input average_rate_applies content boolean
  input full_acquisition_value content money
  input farm_reduction_exact content decimal
  input accrual_date content date
  input financial_origin_proven content boolean
  input prior_full_value content money
  output tax_liability content money
  output regional_bonus_amount content money
  output net_tax content money
  output tax_payable content money
  output version_applicable content boolean
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1182-1202 -->

###### Artículo 30. Bonificación en la cuota en las adquisiciones inter vivos.

1\. En las adquisiciones inter vivos de los sujetos pasivos incluidos en los grupos I y II de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará una bonificación del 99 % de la cuota tributaria derivada de las mismas si la base liquidable es inferior o igual a 300.000 euros.

La bonificación será del 50 % para la parte de base liquidable que supere los 300.000 euros con el límite de 600.000 euros.

No obstante, cuando el donatario tenga la consideración legal de persona con discapacidad los límites establecidos anteriormente se incrementarán hasta 450.000 euros y 750.000 euros, respectivamente.

Cuando la base imponible sea superior a 10.000 euros será requisito necesario para la aplicación de esta bonificación que la donación se formalice en documento público, salvo que las cantidades donadas deriven de un contrato de seguro. A estos efectos, se computarán todos los negocios jurídicos gratuitos e inter vivos efectuados por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo.

2\. En el caso de donaciones y demás transmisiones inter vivos equiparables, que se realicen de forma sucesiva, se estará a las reglas sobre acumulación de donaciones previstas en el artículo 30 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, a efectos de la determinación del porcentaje de bonificación aplicable.

3\. En los supuestos en que proceda la aplicación del tipo medio efectivo de gravamen, por desmembración de dominio o acumulación de donaciones, el límite de 300.000 euros y 600.000 euros contemplado en el apartado 1 anterior estará referido al valor íntegro de los bienes que sean objeto de adquisición. El mismo criterio resultará de aplicación para las donaciones efectuadas a favor de personas con discapacidad.

4\. Cuando la donación sea en metálico o en cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la bonificación solo resultará aplicable cuando la entrega se haya realizado mediante transferencia bancaria, tarjeta de crédito o débito, cheque nominativo o ingreso en cuenta en entidad de crédito y siempre que, en el plazo de un mes desde que se produjo dicha entrega, se presente la correspondiente declaración o autoliquidación, acompañada del justificante bancario de entrega y del documento, público o privado, en el que se formalice la transmisión.

Será requisito necesario para la aplicación de la bonificación que el origen de los fondos donados esté debidamente justificado y que se haga constar, expresamente, en el documento en que se formalice la donación.

5\. Esta bonificación será incompatible con la reducción establecida en el artículo 28 del Texto Refundido de las disposiciones legales de la Comunidad Autónoma de Extremadura en materia de tributos cedidos por el Estado, aprobado por Decreto Legislativo 1/2018, de 10 de abril.

6\. El disfrute de este beneficio fiscal requiere que los obligados tributarios realicen la presentación de la declaración o autoliquidación del impuesto en el plazo legalmente establecido.

<!-- sources/isd_29_1987/2026/BOE-A-1987-28141.md:426-452 -->

###### Artículo 21. Tarifa.

1\. La cuota íntegra del impuesto se obtendrá aplicando a la base liquidable, calculada según lo dispuesto en el artículo anterior, la escala que, conforme a lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas fiscales y administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, haya sido aprobada por la Comunidad Autónoma.

2\. Si la Comunidad Autónoma no hubiese aprobado la escala a que se refiere el apartado anterior o si aquélla no hubiese asumido competencias normativas en materia de Impuesto sobre Sucesiones y Donaciones o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, la base liquidable será gravada a los tipos que se indican en la siguiente escala:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable - Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0,00 |  | 7.993,46 | 7,65 |
| 7.993,46 | 611,50 | 7.987,45 | 8,50 |
| 15.980,91 | 1.290,43 | 7.987,45 | 9,35 |
| 23.968,36 | 2.037,26 | 7.987,45 | 10,20 |
| 31.955,81 | 2.851,98 | 7.987,45 | 11,05 |
| 39.943,26 | 3.734,59 | 7.987,45 | 11,90 |
| 47.930,72 | 4.685,10 | 7.987,45 | 12,75 |
| 55.918,17 | 5.703,50 | 7.987,45 | 13,60 |
| 63.905,62 | 6.789,79 | 7.987,45 | 14,45 |
| 71.893,07 | 7.943,98 | 7.987,45 | 15,30 |
| 79.880,52 | 9.166,06 | 39.877,15 | 16,15 |
| 119.757,67 | 15.606,22 | 39.877,16 | 18,70 |
| 159.634,83 | 23.063,25 | 79.754,30 | 21,25 |
| 239.389,13 | 40.011,04 | 159.388,41 | 25,50 |
| 398.777,54 | 80.655,08 | 398.777,54 | 29,75 |
| 797.555,08 | 199.291,40 | en adelante | 34,00 |

3\. En el caso de obligación real de contribuir, la tarifa aplicable será la establecida en el apartado anterior. La misma tarifa será aplicable, en el supuesto de obligación personal de contribuir, en los casos de donación de bienes inmuebles situados en el extranjero o cuando el sujeto pasivo o el causante fuesen no residentes en territorio español.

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

<!-- sources/isd_29_1987/2026/BOE-A-1987-28141.md:641-647 -->

###### Artículo 30. Acumulación de donaciones y contratos y pactos sucesorios.

1\. Las donaciones y demás transmisiones ''inter vivos'' equiparables que se otorguen por un mismo donante a un mismo donatario, así como las adquisiciones producidas en vida del causante como consecuencia de contratos y pactos sucesorios formalizados entre las mismas personas, todas ellas dentro del plazo de tres años, a contar desde la fecha de cada una, se considerarán como una sola transmisión a los efectos de la liquidación del impuesto. Para determinar la cuota tributaria se aplicará, a la base liquidable de la actual adquisición, el tipo medio correspondiente a la base liquidable teórica del total de las adquisiciones acumuladas.

2\. Lo dispuesto en el apartado anterior, a efectos de la determinación de la cuota tributaria, será igualmente aplicable a las donaciones y demás transmisiones ''inter vivos'' equiparables y a las adquisiciones producidas en vida del causante como consecuencia de contratos y pactos sucesorios acumulables a la sucesión que se cause por el donante o causante a favor del donatario o sucesor «mortis causa», siempre que el plazo que medie entre ésta y aquéllas no exceda de cuatro años.

3\. A estos efectos se entenderá por base liquidable teórica del total de las adquisiciones acumuladas la suma de las bases liquidables de las donaciones y demás transmisiones ''inter vivos'' equiparables anteriores, de las herencias, legados o cualesquier otros títulos sucesorios y la de la adquisición actual.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1162-1166 -->

###### Artículo 28. Mejora de la reducción en las donaciones de explotaciones agrarias.

En las donaciones a los descendientes y cónyuge de una explotación agraria situada en el territorio de Extremadura o de derechos de usufructo sobre la misma, se elevan al 99 % las reducciones de la base imponible del Impuesto sobre sucesiones y donaciones reguladas en los artículos 9, 10, 11 y 20.2 de la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias siempre que se cumplan los requisitos exigidos en la mencionada ley.

El término «explotación agraria» es el definido en la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias.

## Cálculo · ADR 084 §§1 y 3

```catala
declaration current_liability content decimal
  depends on current_base content money, theoretical_base content money, liability content money
  equals
    if theoretical_base <= $0.00 or current_base <= $0.00 then 0.0
    else (Decimal.max of 0.0, (decimal of liability))
         * (decimal of current_base) / (decimal of theoretical_base)

declaration balance content decimal
  depends on liability content decimal, credits content money
  equals Decimal.max of 0.0, (liability - (Decimal.max of 0.0, (decimal of credits)))

# Longitud de la parte de la adquisición actual que cabe hasta cada corte.
declaration length_below content decimal
  depends on limit_amount content decimal, prior content decimal, current_amount content decimal
  equals Decimal.min of current_amount, (Decimal.max of 0.0, (limit_amount - prior))

declaration weighted_rate content decimal
  depends on base_amount content money, prior_base content money, disability content boolean
  equals
    let amount equals decimal of base_amount in
    let prior equals Decimal.max of 0.0, (decimal of prior_base) in
    let increment equals if disability then 150000.0 else 0.0 in
    let first_band equals length_below of (300000.0 + increment), prior, amount in
    let covered equals length_below of (600000.0 + increment), prior, amount in
    if amount <= 0.0 then 0.0
    else (99% * first_band + 50% * (covered - first_band)) / amount

declaration donation_rate content decimal
  depends on eligible content boolean, documented content boolean, insured content boolean,
    basis content money, previous content money, financial content boolean, bank_proof content boolean,
    origin_proof content boolean, delivered content date, filed content date,
    average content boolean, full_value content money, previous_value content money,
    reduced content money, disability content boolean
  equals
    let document_valid equals
      documented or insured or ((decimal of basis) + (decimal of previous) <= 10000.0) in
    let funds_valid equals
      if financial then
        bank_proof and origin_proof and filed >= delivered
        and filed <= (Date.add_round_down of delivered, 1 month)
      else true in
    if eligible and document_valid and funds_valid then
      if average then weighted_rate of full_value, previous_value, disability
      else weighted_rate of reduced, previous, disability
    else 0.0

scope ExtremaduraIsdDonationTax:
  definition version_applicable equals accrual_date >= |2026-08-05|

  # W5-ISD-05 ya ha corregido el exceso. La íntegra y el coeficiente son
  # datos de contraste, nunca se vuelve a multiplicar la cuota corregida.
  assertion gross_tax >= $0.00 and multiplier_coefficient >= 0.0

  definition tax_liability equals
    $1.00 * (current_liability of reduced_taxable_base, theoretical_taxable_base, theoretical_liability)

  definition regional_bonus_amount equals
    let liability equals current_liability of reduced_taxable_base, theoretical_taxable_base, theoretical_liability in
    let available equals balance of liability, state_bonuses in
    let rate equals donation_rate of
      (version_applicable and timely_filing and payment_valid and farm_reduction_exact = 0.0
       and (relationship_group = GroupI or relationship_group = GroupII or equivalent_spouse)),
      public_document, insurance, taxable_base, prior_same_donor_bases, financial_gift,
      bank_receipt, (financial_origin_proven and funds_origin_recorded), delivery_date, filing_date,
      average_rate_applies, full_acquisition_value, prior_full_value, reduced_taxable_base, disabled in
    let relief equals Decimal.min of available, (liability * rate) in
    $1.00 * relief

  definition net_tax equals
    let liability equals current_liability of reduced_taxable_base, theoretical_taxable_base, theoretical_liability in
    let available equals balance of liability, state_bonuses in
    let rate equals donation_rate of
      (version_applicable and timely_filing and payment_valid and farm_reduction_exact = 0.0
       and (relationship_group = GroupI or relationship_group = GroupII or equivalent_spouse)),
      public_document, insurance, taxable_base, prior_same_donor_bases, financial_gift,
      bank_receipt, (financial_origin_proven and funds_origin_recorded), delivery_date, filing_date,
      average_rate_applies, full_acquisition_value, prior_full_value, reduced_taxable_base, disabled in
    let relief equals Decimal.min of available, (liability * rate) in
    let net equals balance of (available - relief), state_deductions in
    $1.00 * net

  definition tax_payable equals
    let liability equals current_liability of reduced_taxable_base, theoretical_taxable_base, theoretical_liability in
    let available equals balance of liability, state_bonuses in
    let rate equals donation_rate of
      (version_applicable and timely_filing and payment_valid and farm_reduction_exact = 0.0
       and (relationship_group = GroupI or relationship_group = GroupII or equivalent_spouse)),
      public_document, insurance, taxable_base, prior_same_donor_bases, financial_gift,
      bank_receipt, (financial_origin_proven and funds_origin_recorded), delivery_date, filing_date,
      average_rate_applies, full_acquisition_value, prior_full_value, reduced_taxable_base, disabled in
    let relief equals Decimal.min of available, (liability * rate) in
    let net equals balance of (available - relief), state_deductions in
    $1.00 * (net - (decimal of payments_on_account))
```
