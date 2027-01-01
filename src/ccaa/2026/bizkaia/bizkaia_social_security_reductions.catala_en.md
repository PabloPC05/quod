> Module Bizkaia_social_security_reductions
> Using Fiscal_types

# Norma Foral 13/2013 — Reducciones por aportaciones y contribuciones a sistemas de previsión social (arts. 70, 71 y 72)

```catala-metadata
declaration scope BizkaiaSocialSecurityReduction:
  # Art. 70.1: aportaciones y contribuciones a sistemas de previsión social, incluidos los
  # sistemas de empleo y los constituidos a favor de personas con discapacidad (art. 72).
  input individual_contributions content money
  input employer_contributions content money
  input self_employed_employment_system_contributions content money
  input spouse_contributions content money
  # Art. 71.3: «podrán reducir en los cinco ejercicios siguientes las cantidades aportadas que no
  # hubieran podido ser objeto de reducción en la base imponible general por exceder de los
  # límites máximos previstos en las letras a) y c) del apartado 1 de este artículo, respetando los
  # respectivos límites». El exceso se recibe partido por su procedencia: cada parte se acota con
  # su propio límite y con el remanente del límite conjunto del art. 71.1.d).
  input prior_years_excess_of_letter_a content money
  input prior_years_excess_of_letter_c content money
  # Art. 72.1: aportaciones a favor de personas con discapacidad y aportaciones propias.
  input disability_system_contributions_by_third_parties content money
  input disability_system_own_contributions content money
  internal joint_limit_available content money
  output social_security_reduction content money
  output disabled_person_reduction content money
```

```catala
scope BizkaiaSocialSecurityReduction:
  # The limit priority follows art. 71.4: employment-system reductions first.
  definition joint_limit_available equals
    if ((Money.min of (Money.max of $0, employer_contributions), $8,000.00) +
        (Money.min of (Money.max of $0, (self_employed_employment_system_contributions + prior_years_excess_of_letter_c)), $4,000.00)) >= $10,000.00
    then $0.00
    else $10,000.00 -
      ((Money.min of (Money.max of $0, employer_contributions), $8,000.00) +
       (Money.min of (Money.max of $0, (self_employed_employment_system_contributions + prior_years_excess_of_letter_c)), $4,000.00))

  definition social_security_reduction equals
    (if ((Money.min of (Money.max of $0, employer_contributions), $8,000.00) +
         (Money.min of (Money.max of $0, (self_employed_employment_system_contributions + prior_years_excess_of_letter_c)), $4,000.00)) > $10,000.00
     then $10,000.00
     else (Money.min of (Money.max of $0, employer_contributions), $8,000.00) +
          (Money.min of (Money.max of $0, (self_employed_employment_system_contributions + prior_years_excess_of_letter_c)), $4,000.00)) +
    # Art. 70.3: la reducción por el cónyuge es independiente del límite conjunto del art. 71.1.d).
    ((Money.min of joint_limit_available,
      (Money.min of (Money.max of $0, (individual_contributions + prior_years_excess_of_letter_a)), $5,000.00)) +
      (Money.min of (Money.max of $0, spouse_contributions), $2,400.00))

  # Art. 72: own contributions have preference; each third party is already
  # represented by the single aggregate input and is subject to the 8,000 cap.
  definition disabled_person_reduction equals
    Money.min of $24,250.00,
      ((Money.min of (Money.max of $0, disability_system_own_contributions), $24,250.00) +
      (Money.min of (Money.max of $0, disability_system_contributions_by_third_parties), $8,000.00))
```

## Texto legal literal

Artículo 70. Reducciones por aportaciones y contribuciones a sistemas de previsión social.

1. Podrán reducirse de la base imponible general las siguientes aportaciones y contribuciones a sistemas de previsión social:

1. Las aportaciones realizadas por los socios de las entidades de previsión social voluntaria que tengan por objeto la cobertura de las contingencias a que hace referencia el artículo 3 de la Norma Foral 6/1988, de 30 de junio, sobre régimen fiscal de las entidades de previsión social voluntaria, y el desempleo para los socios trabajadores, incluyendo las contribuciones del socio protector que les hubiesen sido imputadas en concepto de rendimiento del trabajo.

2. Las aportaciones realizadas por los partícipes a planes de pensiones, incluyendo las contribuciones del promotor que les hubiesen sido imputadas en concepto de rendimiento del trabajo.

3. Las aportaciones realizadas por los partícipes a los planes de pensiones regulados en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de los fondos de pensiones de empleo, incluidas las contribuciones efectuadas por las empresas promotoras, siempre que se cumplan los siguientes requisitos:

a) Que las contribuciones se imputen fiscalmente al partícipe a quien se vincula la prestación.

b) Que se transmita al partícipe de forma irrevocable el derecho a la percepción de la prestación futura.

c) Que se transmita al partícipe la titularidad de los recursos en que consista dicha contribución.

d) Las contingencias cubiertas deberán ser las previstas en el apartado 6 del artículo 8 del Texto Refundido de la Ley de regulación de los Planes y Fondos de pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre.

4. Las aportaciones y contribuciones a mutualidades de previsión social que cumplan los siguientes requisitos:

a) Requisitos subjetivos:

1.º Las cantidades abonadas en virtud de contratos de seguro concertados con mutualidades de previsión social por profesionales no integrados en alguno de los regímenes de la Seguridad Social, por sus cónyuges o parejas de hecho y familiares consanguíneos en primer grado, así como por los trabajadores de las citadas mutualidades, en la parte que tenga por objeto la cobertura de las contingencias previstas en el apartado 6 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, siempre que no hayan tenido la consideración de gasto deducible para hallar los rendimientos netos de actividades económicas, en los términos que prevé el segundo párrafo de la regla 1.ª del artículo 27 de la presente Norma Foral.

2.º Las cantidades abonadas en virtud de contratos de seguro concertados con mutualidades de previsión social por profesionales o empresarios individuales integrados en cualquiera de los regímenes de la Seguridad Social, por sus cónyuges o parejas de hecho y familiares consanguíneos en primer grado, así como por los trabajadores de las citadas mutualidades, en la parte que tenga por objeto la cobertura de las contingencias previstas en el apartado 6 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

3.º Las cantidades abonadas en virtud de contratos de seguro concertados con mutualidades de previsión social por trabajadores por cuenta ajena o socios trabajadores, incluidas las contribuciones del promotor que les hubiesen sido imputadas en concepto de rendimientos del trabajo, cuando se efectúen de acuerdo con lo previsto en la disposición adicional primera del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por

Real Decreto Legislativo 1/2002, de 29 de noviembre, con inclusión del desempleo para los citados socios trabajadores.

b) Los derechos consolidados de los mutualistas sólo podrán hacerse efectivos en los supuestos previstos, para los planes de pensiones, en el apartado 8 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

5. Las primas satisfechas a los planes de previsión asegurados. Los planes de previsión asegurados se definen como contratos de seguro que deben cumplir los siguientes requisitos:

a) El contribuyente deberá ser el tomador, asegurado y beneficiario. No obstante, en el caso de fallecimiento, podrá generar derecho a prestaciones en los términos previstos en el Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

b) Las contingencias cubiertas deberán ser, únicamente, las previstas en el apartado 6 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, y deberán tener como cobertura principal la de jubilación. Sólo se permitirá la disposición anticipada, total o parcial, en estos contratos en los supuestos previstos en el apartado 8 del artículo 8 del citado texto refundido. En dichos contratos no será de aplicación lo dispuesto en los artículos 97 y 99 de la Ley 50/1980, de 8 de octubre, de Contrato de Seguro.

c) Este tipo de seguros tendrá obligatoriamente que ofrecer una garantía de interés y utilizar técnicas actuariales.

d) En el condicionado de la póliza se hará constar de forma expresa y destacada que se trata de un plan de previsión asegurado.

e) Reglamentariamente se establecerán los requisitos y condiciones para la movilización de la provisión matemática a otro plan de previsión asegurado.

En los aspectos no específicamente regulados en esta Norma Foral y en sus normas de desarrollo, el régimen de las aportaciones, contingencias y prestaciones de estos contratos se regirá por la normativa reguladora de los planes de pensiones, salvo los aspectos financiero-actuariales de las provisiones técnicas correspondientes. En particular, los derechos en un plan de previsión asegurado no podrán ser objeto de embargo, traba judicial o administrativa hasta el momento en que se cause el derecho a la prestación o en que se hagan efectivos en los supuestos de enfermedad grave, desempleo de larga duración o por corresponder a primas abonadas con al menos diez años de antigüedad.

6. Las aportaciones realizadas por los trabajadores a los planes de previsión social empresarial regulados en la disposición adicional primera del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, incluyendo las contribuciones del tomador. En todo caso los planes de previsión social empresarial deberán cumplir los siguientes requisitos:

a) Serán de aplicación a este tipo de contratos de seguro los principios de no discriminación, capitalización, irrevocabilidad de aportaciones y atribución de derechos establecidos en el número 1 del artículo 5 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

b) La póliza dispondrá las primas que, en cumplimiento del plan de previsión social, deberá satisfacer el tomador, las cuales serán objeto de imputación a los asegurados.

c) En el condicionado de la póliza se hará constar de forma expresa y destacada que se trata de un plan de previsión social empresarial.

d) Reglamentariamente se establecerán los requisitos y condiciones para la movilización de la provisión matemática a otro plan de previsión social empresarial.

e) Lo dispuesto en las letras b) y c) del número 5 anterior.

En los aspectos no específicamente regulados en esta Norma Foral y en sus normas de desarrollo, resultará de aplicación lo dispuesto en el último párrafo del número 5 anterior.

7. Las primas satisfechas a los seguros privados que cubran exclusivamente el riesgo de dependencia severa o de gran dependencia conforme a lo dispuesto en la Ley 39/2006, de 14 de diciembre, de promoción de la autonomía personal y atención a las personas en situación de dependencia.

Igualmente, las personas que tengan con el contribuyente una relación de parentesco en línea directa o colateral hasta el cuarto grado inclusive, o por su cónyuge o pareja de hecho o por aquéllas personas que tuviesen al contribuyente a su cargo en régimen de tutela o acogimiento, o quienes ejerzan respecto del mismo la curatela con facultades de representación podrán reducir en su base imponible general las primas satisfechas a estos seguros, teniendo en cuenta el límite de reducción previsto en el artículo siguiente de esta Norma Foral.

El conjunto de las reducciones practicadas por todas las personas que satisfagan primas a favor de un mismo contribuyente, incluidas las del propio contribuyente, no podrán exceder de 5.000 euros anuales.

A estos efectos, cuando concurran varias primas a favor de un mismo contribuyente, habrán de ser objeto de reducción, las primas satisfechas por el propio contribuyente, y sólo si las mismas no alcanzaran el límite de 5.000 euros señalado, podrán ser objeto de reducción las primas satisfechas por otras personas a su favor en la base imponible general de éstas, la cual se realizará, en su caso, de forma proporcional.

Estas primas no estarán sujetas al Impuesto sobre Sucesiones y Donaciones.

El contrato de seguro deberá cumplir en todo caso lo dispuesto en las letras a) y c) del número 5.º anterior.

En los aspectos no específicamente regulados en esta Norma Foral y en sus normas de desarrollo, resultará de aplicación lo dispuesto en el último párrafo del número 5.º anterior.

Tratándose de seguros colectivos de dependencia efectuados de acuerdo con lo previsto en la disposición adicional primera del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, como tomador del seguro figurará exclusivamente la empresa y la condición de asegurado y beneficiario corresponderá al trabajador.

Reglamentariamente se desarrollará lo previsto en este apartado.

2. Las prestaciones percibidas de los sistemas de previsión social previstos en los números 1.º a 7.º del apartado anterior tributarán en su integridad, sin que en ningún caso puedan minorarse en las cuantías correspondientes a los excesos de las aportaciones y contribuciones que no hayan podido ser objeto de reducción.

3. Con independencia de las reducciones realizadas de acuerdo con los límites a que se refiere el artículo siguiente de esta Norma Foral, los contribuyentes cuyo cónyuge o pareja de hecho, no obtenga rentas a integrar en la base imponible general, o las obtenga en cuantía inferior a 8.000 euros anuales, podrán reducir en la base imponible general las aportaciones realizadas a los sistemas de previsión social previstos en este artículo de los que sea socio, partícipe, mutualista o titular dicho cónyuge o pareja de hecho, con el límite máximo de 2.400 euros anuales.

Estas aportaciones no estarán sujetas al Impuesto sobre Sucesiones y Donaciones.

4. Si el contribuyente dispusiera de los derechos consolidados así como de los derechos económicos que se derivan de los diferentes sistemas de previsión social previstos en este artículo, total o parcialmente, en supuestos distintos de los previstos en la normativa de planes y fondos de pensiones o baja voluntaria o forzosa o disolución y liquidación de la entidad, deberá reponer, en los periodos impositivos que correspondan, las reducciones en la base imponible general indebidamente practicadas, devengándose los intereses de demora correspondientes.

Las cantidades percibidas que excedan del importe de las aportaciones realizadas, incluyendo, en su caso, las contribuciones imputadas por el promotor tributarán como rendimiento del trabajo en el periodo impositivo en que se perciban, excepto cuando sea de aplicación lo dispuesto en la letra e) del artículo 37 de esta Norma Foral.

En el caso de que las cantidades señaladas en el párrafo anterior se perciban en forma de renta no será de aplicación lo dispuesto en el número 38 del artículo 9 de la presente Norma Foral.

5. No se podrán reducir de la base imponible las aportaciones y contribuciones a sistemas de previsión social a los que se refieren los apartados 1 y 3 anteriores, que se realicen a partir del inicio del periodo impositivo siguiente a aquél en que los socios, partícipes, mutualistas o asegurados se encuentren en situación de jubilación.

6. Asimismo, respecto de las aportaciones y contribuciones a sistemas de previsión social, a los que se refiere el apartado 1 anterior, que se realicen en el mismo ejercicio en que se cobre una prestación en forma de capital por la contingencia de jubilación o por motivos distintos del acaecimiento de las diferentes contingencias cubiertas o de las situaciones de desempleo de larga duración o de enfermedad, la reducción se verá limitada al importe de las aportaciones realizadas en el ejercicio que se corresponda con las percepciones que se integren efectivamente en la base imponible del mismo.

Lo establecido en este apartado no se aplicará cuando se trate de aportaciones y contribuciones realizadas a planes de pensiones de empleo, a planes de previsión social empresarial, a planes de pensiones regulados en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de los fondos de pensiones de empleo, a mutualidades de previsión social o a entidades de previsión social de empleo, ni a las aportaciones a que se refieren el apartado 3 de este artículo y el artículo 72 de esta Norma Foral.

Artículo 71. Límites de reducción por aportaciones y contribuciones a sistemas de previsión social.

1. Sin perjuicio de los límites financieros establecidos en su normativa específica, los límites de las reducciones por aportaciones y contribuciones a sistemas de previsión social serán los siguientes:

a) 5.000 euros anuales para la suma de las aportaciones realizadas a sistemas de previsión social a que se refiere el artículo anterior y distintos de los previstos en las letras siguientes realizadas por los socios, partícipes, mutualistas o asegurados.

b) 8.000 euros anuales para la suma de las contribuciones empresariales realizadas por los socios protectores, promotores de planes de pensiones de empleo a que se refieren los números 2.º y 3.º del apartado 1 del artículo anterior, mutualidades de previsión social que actúen como instrumento de previsión social empresarial, tomador en los planes de previsión social empresarial o seguros colectivos de dependencia a favor de las personas socias, partícipes, aseguradas o mutualistas e imputadas a las mismas, así como de las aportaciones efectuadas por dichas personas socias, partícipes, aseguradas o mutualistas a los referidos sistemas de previsión social, sean estas aportaciones acordadas en negociación colectiva, deriven del reglamento del plan en el caso de personas socias trabajadoras o de trabajo de sociedades cooperativas y laborales o resulten de una decisión de la persona trabajadora.

Las aportaciones propias que la empresaria o el empresario individual o el o la profesional realice a planes o mutualidades de previsión social, a planes de pensiones de empleo a que se refieren los números 2.º y 3.º del apartado 1 del artículo anterior, o a planes de previsión social empresarial o seguros colectivos de dependencia, de los que a su vez sea promotora y partícipe, o mutualista, tomadora o socia protectora y beneficiario o beneficiaria se entenderán incluidas dentro de este mismo límite, siempre que estas aportaciones guarden un grado de proporcionalidad con las contribuciones que la o el empresario individual o profesional realice a favor de los y las trabajadoras a su cargo, atendiendo a un porcentaje salarial, proporción económica u otras circunstancias análogas.

Las aportaciones a planes de previsión social referidas en el párrafo anterior deberán cumplir los requisitos establecidos reglamentariamente.

c) 4.000 euros anuales para la suma de las aportaciones realizadas a sistemas de previsión social de empleo en los que las y los partícipes o socios y socias de número sean personas trabajadoras por cuenta propia o autónomas.

Las aportaciones realizadas a los sistemas de previsión de empleo por personas trabajadoras por cuenta propia o autónomas que carezcan de trabajadoras y trabajadores a su cargo se entenderán incluidas dentro de este límite.

No se entenderá incluidas dentro del límite previsto en esta letra c) las aportaciones realizadas por personas socias trabajadoras o de trabajo de sociedades cooperativas y laborales.

d) No obstante lo establecido en las letras a), b) y c) anteriores de este apartado 1, y respetando los límites establecidos en las mismas, el límite conjunto de las reducciones por aportaciones y contribuciones empresariales a sistemas de previsión social será de 10.000 euros anuales, con preferencia para las realizadas a sistemas de empleo.

2. Los límites establecidos en el apartado anterior, se aplicarán de forma independiente e individual a cada mutualista, partícipe, o asegurado o socio integrado en la unidad familiar.

3. Las personas socias, partícipes, mutualistas o aseguradas que hubieran efectuado aportaciones a los sistemas de previsión social a que se refiere el apartado 1 del artículo anterior, podrán reducir en los cinco ejercicios siguientes las cantidades aportadas que no hubieran podido ser objeto de reducción en la base imponible general por exceder de los límites máximos previstos en las letras a) y c) del apartado 1 de este artículo, respetando los respectivos límites y siempre que en el ejercicio en que se reduzcan no se encuentren en situación de jubilación.

Del mismo modo se podrá proceder tanto en los supuestos de exceso de aportaciones y contribuciones empresariales respecto del límite establecido en la letra b) del apartado 1 de este artículo, como en el caso de que resulte de aplicación el límite conjunto a que se refiere la letra d) de dicho apartado.

Cuando las aportaciones o las contribuciones no hayan podido ser objeto de reducción en la base imponible general por insuficiencia de la misma, podrán, asimismo, ser objeto de reducción en los cinco ejercicios siguientes, siempre que en el ejercicio en que se reduzcan el socio, partícipe, mutualista o asegurado no se encuentre en situación de jubilación.

Asimismo, las aportaciones realizadas en virtud de lo dispuesto en el apartado 3 del artículo anterior que no hayan podido ser objeto de reducción en la base imponible general por exceder del límite previsto en dicho apartado, podrán reducirse en los cinco ejercicios siguientes, siempre que en el ejercicio en que se reduzcan el cónyuge o pareja de hecho que ostente la condición de socio, partícipe, mutualista o asegurado no se encuentre en situación de jubilación. Cuando las aportaciones o las contribuciones no hayan podido ser objeto de reducción en la base imponible general por insuficiencia de la misma, podrán asimismo ser objeto de reducción en los cinco ejercicios siguientes, sin exceder de las mismas, siempre que en el ejercicio en que se reduzcan el cónyuge o pareja de hecho que ostente la condición de socio, partícipe, mutualista o asegurado no se encuentre en situación de jubilación.

Estas reglas no resultarán de aplicación a las aportaciones y contribuciones que excedan de los límites máximos previstos en su normativa financiera.

4. A los efectos de lo establecido en el presente artículo, cuando en el período impositivo concurran aportaciones y contribuciones empresariales, se aplicará en primer lugar la reducción correspondiente a las aportaciones y contribuciones a sistemas de empleo y a continuación la correspondiente a las aportaciones a sistemas distintos de los de empleo, siendo de aplicación, en todo caso, los límites establecidos en las letras a), b), c) y d) del apartado 1.

Artículo 72. Reducciones por aportaciones a sistemas de previsión social constituidos a favor de personas con discapacidad.

1. Las aportaciones realizadas a sistemas de previsión social a que se refiere el artículo 70 de esta Norma Foral a favor de personas con discapacidad física o sensorial con una grado igual o superior al 65 por 100, psíquica igual o superior al 33 por 100, así como de personas que en el marco de lo dispuesto en el Título XI del Código Civil, se encuentren sujetos a curatela con facultades de representación, podrán ser objeto de reducción en la base imponible general con los siguientes límites máximos:

a) Las aportaciones anuales realizadas a favor de personas con discapacidad, con el límite de 8.000 euros por cada persona aportante. Ello sin perjuicio de las aportaciones que puedan realizar a sus propios sistemas de previsión social, de acuerdo con los límites establecidos en el artículo 71 de esta Norma Foral.

Podrán efectuar aportaciones las siguientes personas:

a') Aquellas que tengan con la persona con discapacidad una relación de parentesco en línea directa o colateral, hasta el cuarto grado inclusive.

b') El o la cónyuge o pareja de hecho de la persona con discapacidad.

c') Aquéllos que estén vinculados a la persona con discapacidad por razones de tutela o acogimiento o quienes ejerzan respecto de la misma la curatela con facultades de representación.

En estos supuestos, las personas con discapacidad habrán de ser designadas beneficiarias de manera única e irrevocable para cualquier contingencia.

No obstante, la contingencia de muerte de la persona con discapacidad podrá generar derecho a prestaciones de viudedad, orfandad o a favor de quienes hayan realizado aportaciones en proporción a la aportación de éstos.

b) Las aportaciones anuales realizadas por las propias personas con discapacidad, con el límite de 24.250 euros.

El conjunto de las reducciones practicadas por todas las personas que realicen aportaciones a favor de una misma persona con discapacidad, incluidas las de la propia persona con discapacidad, no podrá exceder de 24.250 euros anuales. A estos efectos, cuando concurran varias aportaciones a favor de la persona con discapacidad, habrán de ser objeto de reducción, las aportaciones realizadas por la propia persona con discapacidad, y sólo si las mismas no alcanzaran el límite de 24.250 euros señalado, podrán ser objeto de reducción las aportaciones realizadas por otras personas a su favor en la base imponible general de éstas, de forma proporcional, sin que, en ningún caso, el conjunto de las reducciones practicadas por todas las personas que realizan aportaciones a favor de una misma persona con discapacidad pueda exceder de 24.250 euros.

Los límites establecidos en este apartado 1 serán conjuntos para todos los sistemas de previsión social constituidos a favor de personas con discapacidad.

2. Las aportaciones que no hubieran podido ser objeto de reducción en la base imponible general por insuficiencia de la misma o por exceder del límite máximo previsto en la letra a) del apartado anterior se podrán reducir en los cinco ejercicios siguientes.

Esta regla no resultará de aplicación a las aportaciones que excedan de los límites máximos previstos en su normativa financiera.

3. Las aportaciones a que se refiere el presente artículo no estarán sujetas al Impuesto sobre Sucesiones y Donaciones.

4. A los efectos de la percepción de las prestaciones y de la disposición anticipada de derechos consolidados o económicos, en supuestos distintos de los previstos en la normativa de sistemas de previsión social constituidos a favor de personas con discapacidad o baja voluntaria o forzosa o disolución y liquidación de la entidad, se aplicará lo dispuesto en el apartado 4 del artículo 70 de esta Norma Foral.
