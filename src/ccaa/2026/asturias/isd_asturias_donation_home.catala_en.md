> Module Isd_asturias_donation_home
> Using Fiscal_types

```catala-metadata
declaration scope IsdAsturiasHomeGift:
  input donation_amount content money
  input previous_reduction_base content money
  input from_ascendant_or_foster_parent content boolean
  input donee_completed_age content integer
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input income content money
  input iprem content money
  input first_protected_home_in_asturias content boolean
  input deed_confirms_full_destination content boolean
  input first_donation_date content date
  input donation_date content date
  input home_acquisition_date content date
  input home_retention_met content boolean
  output first_home_donation_reduction content money
```

###### Artículo 20. Reducción en las donaciones dinerarias de ascendientes a descendientes para la adquisición de la primera vivienda habitual que tenga la consideración de protegida.

1\. En las donaciones dinerarias de ascendientes a descendientes para la adquisición de su primera vivienda habitual se aplicará una reducción del 95 por ciento del importe de la donación, sin perjuicio de la aplicación de las reducciones estatales que, en su caso, resulten procedentes.

La aplicación de la reducción estará sujeta al cumplimiento de los siguientes requisitos:

a) La donación deberá formalizarse en escritura pública debiendo constar de forma expresa que el dinero donado se destine íntegramente a la adquisición de la primera vivienda habitual del donatario.

b) La vivienda a cuya adquisición se destine el efectivo donado debe estar situada en el territorio del Principado de Asturias y tener la consideración de protegida, conforme a la normativa estatal o autonómica en la materia.

c) El adquirente ha de ser menor de 35 años o con un grado de discapacidad igual o superior al 65 por ciento; en cualquiera de los supuestos, su renta no debe superar 4,5 veces el Indicador Público de Renta de Efectos Múltiples (IPREM).

d) La adquisición de la vivienda deberá realizarse en un plazo de seis meses a contar desde el devengo del impuesto que grava la donación. En caso de llevarse a cabo sucesivas donaciones con el mismo fin, el plazo se computará desde la fecha de la primera. La reducción no se aplicará a donaciones de dinero posteriores a la compra de la vivienda.

e) El adquirente ha de conservar en su patrimonio la vivienda durante los cinco años siguientes a la donación, salvo que fallezca durante ese plazo.

2\. La base máxima de la reducción no podrá exceder de 60.000 euros. En el caso de contribuyentes con un grado de discapacidad igual o superior al 65 por ciento este límite será de 120.000 euros.

3\. Para la aplicación de la presente reducción, se atenderá al concepto de vivienda habitual contenido en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas.

4\. A los efectos de este artículo, será de aplicación el régimen de equiparaciones establecido en el artículo 24.1 letras b) y c) del presente texto refundido.

5\. En caso de incumplimiento de cualquiera de los requisitos establecidos en el apartado 1, el adquirente beneficiario de esta reducción deberá comunicar tal circunstancia a la oficina liquidadora competente, dentro del plazo de 30 días hábiles desde la fecha en que se produzca el incumplimiento, y pagar la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los correspondientes intereses de demora.

###### Artículo 24. Régimen de equiparaciones.

1\. A los efectos de las reducciones en la base imponible previstas en el artículo 20 de la Ley del Impuesto sobre Sucesiones y Donaciones, se establecen las siguientes equiparaciones:

a) Las parejas estables definidas en los términos de la Ley del Principado de Asturias 4/2002, de 23 de mayo, de Parejas Estables, se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente o preadoptivo se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente o preadoptivo se equipararán a los adoptantes.

2\. Se entiende por acogimiento familiar permanente o preadoptivo el constituido con arreglo a la Ley 1/1995, de 27 de enero, de Protección del Menor, y a las disposiciones del Código Civil.

3\. Las mencionadas equiparaciones regirán también para la aplicación de los coeficientes multiplicadores a que se refiere el artículo 22 de la citada Ley del Impuesto sobre Sucesiones y Donaciones.

```catala
scope IsdAsturiasHomeGift:
  assertion donation_amount >= $0 and previous_reduction_base >= $0
  assertion donee_completed_age >= 0 and iprem > $0
  assertion first_donation_date <= donation_date

  definition first_home_donation_reduction equals
    let severe_disability equals taxpayer_disability_level = AtLeast65 in
    if from_ascendant_or_foster_parent and first_protected_home_in_asturias
       and deed_confirms_full_destination and home_retention_met
       and (donee_completed_age < 35 or severe_disability)
       and (decimal of income) <= 4.5 * (decimal of iprem)
       and donation_date <= home_acquisition_date
       and home_acquisition_date <= (Date.add_round_down of first_donation_date, 6 month)
    then
      let ceiling equals if severe_disability then 120000.0 else 60000.0 in
      let remaining equals Decimal.max of 0.0, (ceiling - (decimal of previous_reduction_base)) in
      money of (95% * (Decimal.min of remaining, (decimal of donation_amount)))
    else $0
```
