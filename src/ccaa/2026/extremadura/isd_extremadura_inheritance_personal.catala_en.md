> Module Isd_extremadura_inheritance_personal
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-04 — ISD 2026 · Extremadura · Sucesiones · mejoras personales

```catala-metadata
declaration scope ExtremaduraIsdInheritancePersonal:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input special_relationship content boolean
  input equivalent_spouse content boolean
  input state_relationship content money
  input disability_rate content decimal
  input recognized_pension content boolean
  input prior_representative_guardianship content boolean
  output relationship_reduction content money
  output relationship_reduction_exact content decimal
  output disability_reduction content money
  output disability_reduction_exact content decimal
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:796-798 -->

###### Artículo 16. Reducciones en la base imponible.

Para el cálculo de la base liquidable resultarán aplicables las reducciones recogidas en el artículo 20.2 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, con las especialidades que se establecen en los artículos siguientes.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:802-804 -->

###### Artículo 17. Mejora de la reducción personal en las adquisiciones por causa de muerte para los causahabientes incluidos en los grupos I y II de parentesco.

Los causahabientes incluidos dentro de los grupos I y II del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, podrán aplicarse una reducción en la base imponible de 500.000 euros.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:808-818 -->

###### Artículo 18. Mejora de la reducción de la base imponible para las personas con discapacidad en las adquisiciones por causa de muerte.

1\. En las adquisiciones por causa de muerte, además de la reducción que les pudiera corresponder en función de su grado de parentesco con el causante, los sujetos pasivos que tengan la consideración legal de personas con discapacidad podrán aplicar sobre la base imponible una reducción de acuerdo con la siguiente escala:

a) 60.000 euros si el grado de discapacidad fuera igual o superior al 33 % e inferior al 50 %.

b) 120.000 euros si el grado de discapacidad fuera igual o superior al 50 % e inferior al 65 %.

c) 180.000 euros si el grado de discapacidad fuera igual o superior al 65 %.

2\. El grado de discapacidad, la incapacidad permanente o la incapacitación serán reconocidas o declaradas por el órgano administrativo o judicial competente, de acuerdo con la normativa aplicable.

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

<!-- sources/isd_29_1987/2026/BOE-A-1987-28141.md:326-386 -->

```markdown
###### Artículo 20. Base liquidable.

1\. En las adquisiciones gravadas por este impuesto, la base liquidable se obtendrá aplicando en la base imponible las reducciones que, conforme a lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas fiscales y administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma. Estas reducciones se practicarán por el siguiente orden: en primer lugar, las del Estado y, a continuación, las de las Comunidades Autónomas.

2\. En las adquisiciones "mortis causa", incluidas las de los beneficiarios de pólizas de seguros de vida, si la Comunidad Autónoma no hubiese regulado las reducciones a que se refiere el apartado anterior o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, se aplicarán las siguientes reducciones:

a) La que corresponda de las incluidas en los grupos siguientes:

Grupo I: adquisiciones por descendientes y adoptados menores de veintiún años, 15.956,87 euros, más 3.990,72 euros por cada año menos de veintiuno que tenga el causahabiente, sin que la reducción pueda exceder de 47.858,59 euros.

Grupo II: adquisiciones por descendientes y adoptados de veintiuno o más años, cónyuges, ascendientes y adoptantes, 15.956,87 euros.

Grupo III: adquisiciones por colaterales de segundo y tercer grado, ascendientes y descendientes por afinidad, 7.993,46 euros.

Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.

Se aplicará, además de las que pudieran corresponder en función del grado de parentesco con el causante, una reducción de 47.858,59 euros a las personas que tengan la consideración legal de minusválidos, con un grado de discapacidad igual o superior al 33 por 100 e inferior al 65 por 100, de acuerdo con el baremo a que se refiere el artículo 148 del texto refundido de la Ley General de la Seguridad Social, aprobado por el Real Decreto Legislativo 1/1994, de 20 de junio ; la reducción será de 150.253,03 euros para aquellas personas que, con arreglo a la normativa anteriormente citada, acrediten un grado de minusvalía igual o superior al 65 por 100.

b) Con independencia de las reducciones anteriores, se aplicará una reducción del 100 por ciento, con un límite de 9.195,49 euros, a las cantidades percibidas por los beneficiarios de contratos de seguros sobre vida, cuando su parentesco con el contratante fallecido sea de cónyuge, ascendiente, descendiente, adoptante o adoptado. En los seguros colectivos o contratados por las empresas a favor de sus empleados se estará al grado de parentesco entre el asegurado fallecido y beneficiario.

La reducción será única por sujeto pasivo cualquiera que fuese el número de contratos de seguros de vida de los que sea beneficiario, y no será aplicable cuando éste tenga derecho a la establecida en la disposición transitoria cuarta de esta ley.

La misma reducción será en todo caso aplicable a los seguros de vida que traigan causa en actos de terrorismo, así como en servicios prestados en misiones internacionales humanitarias o de paz de carácter público, y no estará sometida al límite cuantitativo establecido en el primer párrafo de esta letra, siendo extensible a todos los posibles beneficiarios, sin que sea de aplicación lo previsto en la disposición transitoria cuarta de esta ley.

c) En los casos en los que en la base imponible de una adquisición "mortis causa" que corresponda a los cónyuges, descendientes o adoptados de la persona fallecida, estuviese incluido el valor de una empresa individual, de un negocio profesional o participaciones en entidades, a los que sea de aplicación la exención regulada en el apartado octavo del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, o el valor de derechos de usufructo sobre los mismos, o de derechos económicos derivados de la extinción de dicho usufructo, siempre que con motivo del fallecimiento se consolidara el pleno dominio en el cónyuge, descendientes o adoptados, o percibieran éstos los derechos debidos a la finalización del usufructo en forma de participaciones en la empresa, negocio o entidad afectada, para obtener la base liquidable se aplicará en la imponible, con independencia de las reducciones que procedan de acuerdo con los apartados anteriores, otra del 95 por 100 del mencionado valor, siempre que la adquisición se mantenga, durante los diez años siguientes al fallecimiento del causante, salvo que falleciera el adquirente dentro de ese plazo.

En los supuestos del párrafo anterior, cuando no existan descendientes o adoptados, la reducción será de aplicación a las adquisiciones por ascendientes, adoptantes y colaterales, hasta el tercer grado y con los mismos requisitos recogidos anteriormente. En todo caso, el cónyuge supérstite tendrá derecho a la reducción del 95 por 100.

Del mismo porcentaje de reducción, con el límite de 122.606,47 euros para cada sujeto pasivo y con el requisito de permanencia señalado anteriormente, gozarán las adquisiciones "mortis causa" de la vivienda habitual de la persona fallecida, siempre que los causahabientes sean cónyuge, ascendientes o descendientes de aquél, o bien pariente colateral mayor de sesenta y cinco años que hubiese convivido con el causante durante los dos años anteriores al fallecimiento.

Cuando en la base imponible correspondiente a una adquisición "mortis causa" del cónyuge, descendientes o adoptados de la persona fallecida se incluyeran bienes comprendidos en los apartados uno, dos o tres del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, en cuanto integrantes del Patrimonio Histórico Español o del Patrimonio Histórico o Cultural de las Comunidades Autónomas, se aplicará, asimismo, una reducción del 95 por 100 de su valor, con los mismos requisitos de permanencia señalados en este apartado.

En el caso de no cumplirse el requisito de permanencia al que se refiere el presente apartado, deberá pagarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

3\. Si unos mismos bienes en un período máximo de diez años fueran objeto de dos o más transmisiones "mortis causa" en favor de descendientes, en la segunda y ulteriores se deducirá de la base imponible, además, el importe de lo satisfecho por el impuesto en las transmisiones precedentes. Se admitirá la subrogación de los bienes cuando se acredite fehacientemente.

4\. En el caso de obligación real de contribuir, las reducciones aplicables serán las establecidas en el apartado 2. Las mismas reducciones serán aplicables en el caso de obligación personal de contribuir cuando el sujeto pasivo o el causante fuesen no residentes en territorio español.

5\. En las adquisiciones por título de donación o equiparable, si la Comunidad Autónoma no hubiese regulado las reducciones a que se refiere el apartado 1 o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, la base liquidable coincidirá, en todo caso, con la imponible, salvo lo dispuesto en los siguientes apartados y en la disposición final primera.

6\. En los casos de transmisión de participaciones "ínter vivos", en favor del cónyuge, descendientes o adoptados, de una empresa individual, un negocio profesional o de participaciones en entidades del donante a los que sea de aplicación la exención regulada en el apartado octavo del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se aplicará una reducción en la base imponible para determinar la liquidable del 95 por 100 del valor de adquisición, siempre que concurran las condiciones siguientes:

a) Que el donante tuviese sesenta y cinco o más años o se encontrase en situación de incapacidad permanente, en grado de absoluta o gran invalidez.

b) Que, si el donante viniere ejerciendo funciones de dirección, dejara de ejercer y de percibir remuneraciones por el ejercicio de dichas funciones desde el momento de la transmisión.

A estos efectos, no se entenderá comprendida entre las funciones de dirección la mera pertenencia al Consejo de Administración de la sociedad.

c) En cuanto al donatario, deberá mantener lo adquirido y tener derecho a la exención en el Impuesto sobre el Patrimonio durante los diez años siguientes a la fecha de la escritura pública de donación, salvo que falleciera dentro de este plazo.

Asimismo, el donatario no podrá realizar actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición. Dicha obligación también resultará de aplicación en los casos de adquisiciones "mortis causa" a que se refiere la letra c) del apartado 2 de este artículo.

En el caso de no cumplirse los requisitos a que se refiere el presente apartado, deberá pagarse la parte del impuesto que se hubiere dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

> Véase, en relación a los apartados 2.c) y 6, la Resolución 2/1999, de 23 de marzo, de la Dirección General de Tributos, relativa a la aplicación de las reducciones en la base imponible del Impuesto sobre Sucesiones y Donaciones, en materia de vivienda habitual y empresa familiar. [Ref. BOE-A-1999-8180](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-8180)

7\. La misma reducción en la base imponible regulada en el apartado anterior y con las condiciones señaladas en sus letras a) y c) se aplicará, en caso de donación, a favor del cónyuge, descendientes o adoptados, de los bienes comprendidos en los apartados uno, dos y tres del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, en cuanto integrantes del Patrimonio Histórico Español o del Patrimonio Histórico o Cultural de las Comunidades Autónomas.

A los efectos de las adquisiciones gratuitas de los bienes integrantes del Patrimonio Histórico Español o del Patrimonio Histórico o Cultural de las Comunidades Autónomas, se considerará que el donatario no vulnera el deber de mantenimiento de lo adquirido cuando done, de forma pura, simple e irrevocable, los bienes adquiridos con reducción de la base imponible del impuesto al Estado o a las demás Administraciones públicas territoriales o institucionales.

El incumplimiento de los requisitos exigidos llevará consigo el pago del impuesto dejado de ingresar y los correspondientes intereses de demora.
```

## Cálculo · ADR 084 §§1 y 3

```catala
scope ExtremaduraIsdInheritancePersonal:
  label state_amount
  definition relationship_reduction_exact equals Decimal.max of 0.0, (decimal of state_relationship)

  exception state_amount
  definition relationship_reduction_exact
  under condition relationship_group = GroupI or relationship_group = GroupII
                  or equivalent_spouse or special_relationship
  consequence equals 500000.0

  label certified_rate
  definition disability_reduction_exact equals
    if disability_rate >= 65% then 180000.0
    else if disability_rate >= 50% then 120000.0
    else if disability_rate >= 33% then 60000.0
    else 0.0

  label pension_floor
  exception certified_rate
  definition disability_reduction_exact
  under condition recognized_pension and disability_rate < 50%
  consequence equals 60000.0

  exception pension_floor
  definition disability_reduction_exact
  under condition prior_representative_guardianship
  consequence equals 180000.0

  definition relationship_reduction equals $1.00 * relationship_reduction_exact
  definition disability_reduction equals $1.00 * disability_reduction_exact
```
